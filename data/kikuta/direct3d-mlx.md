# kikuta/Direct3D-mlx

## Resumen

Direct3D-mlx es un artefacto experimental publicado por el usuario kikuta que contiene un ajuste fino (fine-tuning) de la capa final del decodificador del modelo Direct3D-V3-1.1 de wushuang98, orientado a la generacion de mallas 3D mediante campos de distancia con signo (SDF) y extraccion con marching cubes. No es un modelo completo ni un LoRA: se distribuyen unicamente seis tensores de reemplazo (153 parametros en total, 137 modificados tras redondeo BF16) que deben aplicarse sobre el checkpoint base de 512 etapas en el ultimo paso de muestreo. El repositorio incluye tambien un "overlay" experimental denominado Rollout v2 con 161 valores para una correccion de normales.

El modelo base Direct3D-V3-1.1 emplea un backbone congelado (DINOv3 ViT-H/16+ de Meta, bajo su propia licencia) y un decodificador entrenado para predecir SDF a partir de caracteristicas de imagen, con un proceso de difusion/flow matching de 15 pasos. El ajuste se entreno sobre formas procedurales sinteticas (uniones de esferas y CSG concavo) con 3.566.336 filas de caracteristicas muestreadas, usando MLX Adam durante 400 lotes de 16.384 con tasa de aprendizaje 0,0005.

La relevancia de esta publicacion es limitada y de caracter puramente investigador: se trata de un experimento reproducible sobre MLX (Apple Silicon) que documenta mejoras marginales en metricas SDF (RMSE de 0,037526 a 0,034236 en test independiente con teacher forcing, -8,77%) pero que el propio autor advierte explicitamente que no constituye una mejora establecida de calidad geometrica ni un checkpoint listo para produccion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone congelado DINOv3 ViT-H/16+ con decodificador de SDF (modelo base Direct3D-V3-1.1); el artefacto distribuido es un ajuste de 6 tensores de la cola del decodificador |
| Parametros totales | No disponible para el modelo base; el overlay distribuido contiene 153 parametros (137 modificados tras BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (mencionado en los experimentos); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de vision/3D, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Direct3D-V3-1.1 es un sistema de generacion 3D basado en campos de distancia con signo (SDF) que combina un backbone visual congelado DINOv3 ViT-H/16+ (de Meta, con licencia y terminos de acceso separados) con un decodificador entrenado mediante flow matching y muestreo en 15 pasos. La extraccion de la malla se realiza con marching cubes disperso sobre el campo SDF resultante, con un isovalor de extraccion de 0,1.

El ajuste publicado en este repositorio congela el backbone y entrena unicamente seis tensores de reemplazo en la cola del decodificador. Los datos de entrenamiento son formas procedurales sinteticas originales: uniones de esferas y CSG concavo, con 3 formas de entrenamiento, 1 de validacion y 1 de test independiente. Se muestrearon 3.566.336 filas de caracteristicas de entrenamiento. El entrenamiento uso MLX Adam, 400 lotes de 16.384, tasa de aprendizaje 0,0005, con regresion TSDF ponderada, margen de signo cerca de la superficie y regularizacion hacia los parametros base. La seleccion de checkpoint se hizo por validacion, sin usar el test independiente. No se emplearon activos de personajes privados ni mallas externas.

La innovacion tecnica principal es el caracter de "overlay" quirurgico: en lugar de reentrenar el modelo, se sustituyen seis tensores solo en el ultimo paso de muestreo (CFG 1), evaluando el modelo base y una segunda pasada con los tensores de reemplazo cargados por nombre exacto. El autor indica explicitamente que el reemplazo en todos los pasos no esta recomendado y que un experimento previo de solo la primera cabeza fallo las pruebas de calidad de generacion y no se distribuye.

## Capacidades

- Generacion de mallas 3D a partir de imagenes mediante campos de distancia con signo (SDF) y extraccion con marching cubes disperso.
- Prediccion de SDF en 512 etapas de muestreo (el modelo base); el overlay solo actua en el ultimo paso.
- Ajuste fino de la cola del decodificador para refinar la geometria cerca de la superficie (margen de signo y regresion TSDF ponderada).
- Rollout v2: correccion dispersa de normales de triangulos mediante un overlay de 161 valores, aplicable con un adaptador PyTorch incluido.
- No es un modelo de texto: no tiene capacidades de generacion de lenguaje, razonamiento simbolico, codigo, matematicas, tool calling ni agentes.
- No dispone de capacidades multilingues en el sentido habitual (no procesa texto).
- No incluye modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Investigacion academica sobre refinamiento de decodificadores SDF: el artefacto permite reproducir el experimento de ajuste de 6 tensores sobre el checkpoint base de 512 etapas y comparar metricas SDF antes y despues, gracias a que se publican los scripts de entrenamiento originales y los informes JSON agregados.
- Estudio de tecnicas de "overlay" o edicion de pesos en modelos generativos 3D: el enfoque de sustituir tensores solo en el ultimo paso de muestreo sirve como caso de estudio metodologico para investigar edicion localizada de decodificadores sin reentrenar el backbone.
- Validacion de pipelines de marching cubes disperso: los scripts y metricas permiten verificar que los indices y conteos de vertices se mantienen identicos al baseline (maxima desplazamiento de vertices del 0,0103% de la extension), util para probar herramientas de extraccion de malla.
- Pruebas de portabilidad a MLX en Apple Silicon: el entrenamiento se realizo con MLX Adam en un M1 Max, por lo que el repositorio es un ejemplo de flujo de trabajo de fine-tuning 3D en hardware Apple.
- Evaluacion de correccion de normales mediante el adaptador PyTorch de Rollout v2: permite medir angulos de normales de triangulos en formas procedurales retenidas frente a un control de nivel cero.
- Referencia para diseno de experimentos controlados: el autor documenta el uso de un control de nivel cero y de un test independiente no usado para seleccion, lo que lo convierte en un ejemplo metodologico de evaluacion rigurosa en generacion 3D.

## Benchmarks y rendimiento

Los resultados publicados por el autor se refieren al test independiente con teacher forcing y a una inferencia completa de 15 pasos sobre una forma concava independiente (semilla 2028, M1 Max, 19.084 parches, BF16).

| Metrica | Base | Final step | Bounded final |
|---|---:|---:|---:|
| SDF RMSE | 1,026504 | 1,021794 | 1,025313 |
| Aristas de frontera | 2667 | 2725 | 2667 |
| Componentes | 74 | 64 | 74 |
| Caras o aristas degeneradas / no manifold | 0 / 0 | 0 / 0 | 0 / 0 |
| Distancia media generado-a-objetivo / extension | 0,006188 | 0,006199 | 0,006189 |

Resultados adicionales en test independiente con teacher forcing: RMSE de 0,037526 a 0,034236 (-8,77%); error de signo cerca de la superficie de 3,8893% a 3,8212%. El autor advierte que estas metricas no miden la calidad de generacion libre y que el resultado acotado ("bounded") mejora ligeramente el RMSE del SDF pero empeora ligeramente las distancias de superficie muestreadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor ejecuto la inferencia completa de 15 pasos en un Apple M1 Max con BF16 y 19.084 parches.
- GPU recomendadas: no disponibles; el flujo esta disenado para MLX, lo que implica Apple Silicon (M1 Max usado en los experimentos). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta (M1 Max confirmado por el autor); no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX (framework principal). El autor menciona que la implementacion en Swift esta en desarrollo en un repositorio privado y que el runtime Swift publico completo aun no se ha publicado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo 3D).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Direct3D-mlx (este artefacto) | Overlay de 153 parametros sobre el decodificador de Direct3D-V3-1.1 | No disponible | RMSE SDF 0,034236 en test independiente (teacher forcing) | MIT | Publico en Hugging Face (0 descargas) |
| Direct3D-V3-1.1 (modelo base) | No disponible | No disponible | Baseline del overlay; RMSE SDF 0,037526 en el mismo test | MIT | Publico en Hugging Face (wushuang98/Direct3D-V3-1.1) |
| Direct3D-V3 (repositorio GitHub) | No disponible | No disponible | No disponible | MIT | Publico en GitHub (DreamTechAI/Direct3D-V3) |

No se dispone de datos de benchmarks comparativos con otros modelos de generacion 3D (por ejemplo, modelos de malla o de campos de radiancia) en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto no es un checkpoint completo ni un LoRA: solo contiene seis tensores de reemplazo (153 parametros) y requiere el checkpoint base Direct3D-V3-1.1 en la revision exacta `3df0baaf29128ec512e878e4d630489aec72a85d`.
- No incluye pesos del encoder (DINOv3 ViT-H/16+), imagenes privadas, mallas ni estados de caracteristicas capturados. El encoder tiene su propia licencia y terminos de acceso, separados de la MIT del repositorio.
- El propio autor advierte que no constituye una garantia de estanqueidad (watertightness) ni un resultado de calidad de personaje, y que no hay afirmacion de generalizacion ni compatibilidad con 1024/1536.
- El reemplazo de todos los pasos no esta recomendado; el overlay debe aplicarse unicamente en el ultimo paso de muestreo (CFG 1).
- El resultado "bounded" mejora ligeramente el RMSE del SDF pero empeora ligeramente las distancias de superficie muestreadas; no es una mejora establecida de calidad geometrica.
- La correccion no garantiza ausencia de autointersecciones ni precision anatomica.
- El entrenamiento se realizo sobre formas procedurales sinteticas (uniones de esferas y CSG concavo), no sobre activos de personajes reales, lo que limita la transferencia a dominios reales.
- Las metricas publicadas son con teacher forcing y no miden la calidad de generacion libre.
- El runtime Swift completo aun no esta publicado (en desarrollo en un repositorio privado).
- El repositorio tiene 0 descargas y 0 likes, y el tamano es 0,0 GB, lo que refleja su caracter experimental y escasa validacion por la comunidad.
- No se documentan sesgos conocidos ni riesgos de alucinacion en el sentido de modelos de lenguaje, pero al ser un modelo de vision/3D, la calidad geometrica depende de la distribucion de entrenamiento (formas procedurales).

## Enlaces

- Hugging Face: https://huggingface.co/kikuta/Direct3D-mlx
- Modelo base en Hugging Face: https://huggingface.co/wushuang98/Direct3D-V3-1.1
- Repositorio Direct3D-V3 en GitHub: https://github.com/DreamTechAI/Direct3D-V3
- Rollout v2 README (referenciado en la model card): rollout-v2/README.md (ruta relativa dentro del repositorio)
- Overlay de normales v2: rollout-v2/decoder-normal-v2.safetensors (ruta relativa dentro del repositorio)
- Adaptador PyTorch: rollout-v2/apply_surface_overlay.py (ruta relativa dentro del repositorio)
- DINOv3 de Meta (dependencia separada, con su propia licencia): no se proporciona URL en la informacion disponible
