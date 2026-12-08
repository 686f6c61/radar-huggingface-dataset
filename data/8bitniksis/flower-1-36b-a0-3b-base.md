# 8bitniksis/Flower-1.36B-A0.3B-Base

## Resumen

Flower-1.36B-A0.3B-Base es un modelo de lenguaje autorregresivo bilingüe (ruso e inglés) entrenado desde cero por el desarrollador independiente 8bitniksis. Se trata de un checkpoint base experimental, exportado tras 122.000 pasos de preentrenamiento sobre aproximadamente 499,7 millones de posiciones de token procesadas, y está pensado para continuación de texto e investigación, no para uso en producción directa.

Su rasgo más distintivo es la arquitectura Flower Looped MoE: un transformer con mezcla de expertos en el que los cuatro bloques centrales se ejecutan dos veces, de modo que el modelo tiene 16 bloques distintos pero 20 ejecuciones de bloque. Cada bloque contiene 16 expertos enrutados con top-2 y un experto compartido. El total de parámetros únicos es de 1.359.258.624, mientras que los pesos activos por token (incluida la proyección de salida) oscilan entre 302.294.016 y 340.042.752, dependiendo de los expertos seleccionados en la segunda pasada.

La relevancia de este modelo es fundamentalmente investigadora: explora el enrutamiento MoE combinado con el reciclaje de bloques (looping) en un presupuesto de cómputo reducido y con un vocabulario BPE compacto de 32.776 tokens. Sin embargo, su utilidad práctica está muy limitada por una ventana de contexto de solo 2.048 tokens, un runtime propietario de acceso restringido y la ausencia de datos de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flower Looped MoE (transformer con mezcla de expertos y reciclaje de bloques) |
| Parametros totales | 1.359.258.624 |
| Parametros activos | 302.294.016–340.042.752 por token (incluida la proyección de salida) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuye bundle nativo FP16) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | Bundle nativo Flower FP16 (requiere runtime `flower-lm`); no se distribuye en safetensors ni GGUF |
| Vocabulario BPE | 32.776 tokens |
| Bloques distintos / ejecuciones de bloque | 16 / 20 |
| Configuracion por bloque | 16 expertos enrutados, top-2, un experto compartido |
| Pasos de preentrenamiento | 122.000 |
| Posiciones de token procesadas | 499.712.000 |
| Version de pesos | v0.1.0-snapshot.1 |
| Tamano del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura denominada Flower Looped MoE. La estructura base es un transformer con 16 bloques distintos, pero los cuatro bloques centrales se ejecutan dos veces, lo que da lugar a 20 ejecuciones de bloque por token. Cada bloque incorpora 16 expertos enrutados con enrutamiento top-2 más un experto compartido, un esquema habitual en modelos MoE modernos que busca equilibrar capacidad total y coste de cómputo por token. Los embeddings de entrada y la proyección de salida comparten pesos, lo que reduce el recuento de parámetros únicos. El número exacto de pesos activos por token varía entre 302 y 340 millones porque depende de qué expertos se seleccionan en la segunda pasada de los bloques reciclados.

El preentrenamiento se realizó desde cero durante 122.000 pasos, procesando 499.712.000 posiciones de token, sobre un corpus bilingüe ruso-inglés que incluye, según la model card, el dataset Wikimedia Wikipedia. No se documenta el uso de RLHF, DPO ni ninguna fase de ajuste posterior; se trata de un checkpoint puramente base. Tampoco se especifican la composición detallada del dataset, la mezcla de proporciones entre idiomas ni innovaciones de inferencia como decodificación especulativa o atención lineal. El runtime necesario para ejecutar los pesos (`flower-lm`, con soporte CUDA) tiene el código fuente restringido, lo que limita la reproducibilidad y la auditoría del modelo.

## Capacidades

- Generación de texto autorregresiva y continuación de texto en ruso e inglés, que es el uso declarado por el autor.
- Razonamiento básico de siguiente token; al ser un modelo base, no dispone de ajuste por instrucciones ni de modo conversacional.
- Capacidades multilingües limitadas a ruso e inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito (thinking mode).
- No se documenta capacidad específica de código o matemáticas más allá de la que pueda surgir del preentrenamiento genérico.

## Casos de uso

- Investigación sobre arquitecturas MoE con reciclaje de bloques: el modelo sirve como banco de pruebas para estudiar cómo afecta la doble ejecución de bloques centrales al enrutamiento de expertos y a la calidad de la generación en un presupuesto de cómputo reducido.
- Estudio de eficiencia de parámetros activos: con 1,36B de parámetros totales y unos 300M activos por token, es útil para analizar el equilibrio entre capacidad almacenada y coste de inferencia en modelos pequeños.
- Experimentos de tokenización bilingüe ruso-inglés: su vocabulario BPE de 32.776 tokens permite investigar el impacto de un vocabulario compacto en la calidad de la generación en dos idiomas con alfabetos distintos.
- Continuación de texto en ruso para tareas de investigación lingüística: dado el soporte declarado de ruso, puede emplearse para generar continuaciones y analizar fenómenos morfológicos o de coherencia en corpus rusos.
- Reproducción y verificación de checkpoints: los checksums SHA-256 del `manifest.json` permiten validar la integridad de los pesos en estudios de reproducibilidad.
- Línea base para comparativas de preentrenamiento: al estar entrenado desde cero con un número de tokens documentado, puede servir como referencia en experimentos que comparen recetas de preentrenamiento a pequeña escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: el repositorio ocupa 2,7 GB, por lo que se necesita al menos ese espacio más el overhead del runtime y de la caché KV; una estimación razonable es de 4 a 6 GB de VRAM en FP16 para el modelo completo.
- GPU recomendadas: no se especifican. Por tamaño, cabría en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100, aunque no hay datos oficiales de compatibilidad.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del bundle, pero no está confirmado por el autor.
- Opciones de despliegue: únicamente el runtime propietario `flower-lm` con CUDA, cuyo código fuente está restringido. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ni pesos en formatos estándar que permitan usarlos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flower-1.36B-A0.3B-Base | 1,36B | ~0,30–0,34B | 2.048 | no disponible | Runtime propietario restringido |
| Modelos MoE pequeños comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. El modelo es un checkpoint experimental con escasa documentación pública, sin benchmarks y con un runtime cerrado, lo que impide contrastarlo de forma fiable con otros modelos MoE de tamaño similar.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- El autor advierte explícitamente de que el texto generado puede contener hechos inventados, repeticiones y respuestas incompletas.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para la mayoría de aplicaciones de producción con documentos largos.
- Solo soporta ruso e inglés; no hay evidencia de capacidades en castellano.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribución.
- El runtime necesario (`flower-lm`) tiene el código fuente restringido, lo que impide auditoría, despliegue estándar y reproducibilidad independiente.
- No se distribuyen pesos en safetensors ni GGUF, lo que bloquea el uso con herramientas habituales del ecosistema.
- Entrenado con solo ~500 millones de posiciones de token, un volumen muy reducido en comparación con modelos actuales, lo que limita la calidad y la cobertura del conocimiento.
- Riesgo elevado de sesgos derivados del corpus de preentrenamiento (Wikipedia y fuentes no detalladas) sin documentación sobre filtrado o mitigación.
- Sin benchmarks publicados, no es posible evaluar su rendimiento de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/8bitniksis/Flower-1.36B-A0.3B-Base
- Version de pesos v0.1.0-snapshot.1: https://huggingface.co/8bitniksis/Flower-1.36B-A0.3B-Base/blob/main/releases/v0.1.0-snapshot.1.json
- Dataset Wikimedia Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
