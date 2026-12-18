# easyminnn/univtac-grasp-classify-roi-crop-v2-preserve-s4-bs256-5k

## Resumen

`univtac-grasp-classify-roi-crop-v2-preserve-s4-bs256-5k` es un checkpoint de pesos finales (EMA, iteración 5000) publicado por el usuario `easyminnn` en Hugging Face. Por la nomenclatura del repositorio y de la model card, se trata de una política entrenada dentro del framework `cosmos-framework` (rama `alin-dev`), asociada a una tarea de robótica táctil denominada "univtac", concretamente una variante de clasificación de agarre ("grasp-classify") con recorte de región de interés ("roi-crop") y preservación de datos ("preserve"), entrenada con tamaño de lote 256 durante 5k iteraciones.

El artefacto no es un modelo de lenguaje generativo, sino un conjunto de pesos de política en formato bf16 y torch DCP (Distributed Checkpoint), sin estado del optimizador, destinado a ser cargado con el código del repositorio `github.com/jiminlx/cosmos-framework` en el commit `b903e790b5e76ecc11e06003b60994137860e930`. El repositorio ocupa 32,0 GB, lo que sugiere un modelo de gran tamaño o con múltiples componentes (posiblemente un modelo de mundo o política multimodal con backbone visual y táctil).

La relevancia es limitada fuera de su contexto de investigación: no hay pipeline declarado, ni licencia, ni idiomas, ni descargas ni likes, y la model card se limita a documentar la procedencia de los pesos y la configuración de entrenamiento. Es un artefacto de reproducibilidad para un experimento concreto, no un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de robótica táctil dentro de `cosmos-framework`, presumiblemente transformer multimodal; no confirmado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint) en bf16, sin estado del optimizador |
| Tamano del repositorio | 32,0 GB |
| Iteracion del checkpoint | 5000 (EMA final) |
| Commit del codigo | `b903e790b5e76ecc11e06003b60994137860e930` (rama `alin-dev`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. La información disponible indica que los pesos provienen de un entrenamiento gestionado por `FinalEMAWeights` dentro del framework `cosmos-framework`, con un fichero de configuración `config.yaml` y un `launch_info.yaml` que documentan el lanzamiento. El nombre del run (`univtac-grasp-classify-roi-crop-v2-preserve-s4-bs256-5k`) codifica la tarea (clasificación de agarre táctil con recorte de ROI), la variante (`v2-preserve`), el tamaño de lote (256) y el número de iteraciones (5k).

No se dispone de datos sobre el número de tokens o episodios de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá del uso de pesos EMA finales y del formato de checkpoint distribuido de PyTorch. El código de referencia se encuentra en el repositorio `cosmos-framework`, rama `alin-dev`, en el commit indicado.

## Capacidades

- Clasificación de agarre en entornos táctiles ("grasp-classify"), según la nomenclatura del run.
- Procesamiento de regiones de interés ("roi-crop") sobre entradas sensoriales, presumiblemente imágenes táctiles o visuales.
- Integración con el framework `cosmos-framework` para carga de políticas y ejecución de inferencia.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos de pensamiento.
- No se documenta soporte de audio ni de otras modalidades más allá de la tarea táctil implícita.

## Casos de uso

- Reproducción de experimentos de investigación en agarre robótico táctil: el checkpoint permite recuperar exactamente el estado EMA de la iteración 5000 para comparar resultados con otras variantes del mismo run (`v2-preserve`, `bs256`, `5k`) dentro de `cosmos-framework`.
- Evaluación de políticas de clasificación de agarre en bancos de pruebas táctiles: los pesos pueden cargarse con el código del commit indicado para medir precisión de clasificación sobre episodios de agarre.
- Ablación de componentes de preprocesado: la variante `roi-crop` sugiere que el modelo está pensado para compararse frente a versiones sin recorte de ROI, permitiendo aislar el efecto de esa técnica.
- Estudio de la estabilización por EMA: al publicarse únicamente los pesos EMA finales, el artefacto sirve para analizar el efecto de la media móvil exponencial sobre la política final frente a checkpoints intermedios.
- Base para fine-tuning en tareas táctiles relacionadas: el checkpoint puede actuar como inicialización para nuevas tareas de manipulación dentro del mismo framework, siempre que se respete la configuración de entrenamiento original.
- Auditoría de reproducibilidad: la model card documenta rutas de origen (NAVER DDN), commit y ficheros de configuración, lo que facilita la trazabilidad en publicaciones científicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB en bf16, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos, más el overhead de activaciones y del framework.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, GPUs con 40-80 GB de VRAM (A100 40/80 GB, H100 80 GB) son las candidatas razonables, pero no está confirmado en la documentación.
- Cabe en GPU de consumo: no confirmado. Un checkpoint de 32 GB en bf16 no cabe en GPUs de consumo típicas (RTX 4090 con 24 GB) sin cuantización o sharding, y no se documentan métodos de cuantización.
- Opciones de despliegue: carga mediante el código de `cosmos-framework` (commit `b903e790b5e76ecc11e06003b60994137860e930`) y torch DCP. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas táctiles de clasificación de agarre dentro de `cosmos-framework`), ni se documentan alternativas con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia, por lo que el uso comercial y la redistribución quedan sin marco legal explícito.
- Sin pipeline declarado: el repositorio no expone un pipeline de Hugging Face, lo que dificulta su uso fuera del framework original.
- Dependencia fuerte del código: los pesos son torch DCP y requieren el commit exacto de `cosmos-framework` para cargarse correctamente; cambios en el código pueden romper la compatibilidad.
- Sin estado del optimizador: solo se publican pesos EMA finales, por lo que no es posible reanudar el entrenamiento desde este checkpoint.
- Sin documentación de arquitectura ni de datos: no se pueden evaluar sesgos, riesgo de alucinación ni comportamiento fuera de la tarea táctil.
- Tamaño de 32,0 GB: requiere hardware de gama alta para inferencia y almacenamiento considerable.
- Sin métricas publicadas: no hay evidencia cuantitativa de rendimiento en la información disponible.
- Artefacto de investigación: descargas y likes nulos, sin señales de adopción ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-grasp-classify-roi-crop-v2-preserve-s4-bs256-5k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
