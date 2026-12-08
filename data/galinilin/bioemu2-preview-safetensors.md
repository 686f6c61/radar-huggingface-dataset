# galinilin/BioEmu2-preview-safetensors

## Resumen

BioEmu-2 (preview) es un modelo de difusión de aproximadamente 500 millones de parámetros desarrollado por Microsoft Research AI for Science, orientado a la generación de ensembles conformacionales de biomoléculas. A diferencia de los predictores de estructura clásicos que devuelven un único plegamiento, BioEmu-2 muestrea un conjunto de estructuras tridimensionales plausibles (todo-átomo) para una misma secuencia, incluyendo complejos multicahema, ligandos y ácidos nucleicos.

Este repositorio concreto, mantenido por el usuario galinilin, no es un modelo nuevo ni un reentrenamiento: es una conversión de formato del checkpoint oficial `bioemu2-preview` de Microsoft, que se distribuye como un pickle de 2,05 GB, a safetensors planos. Se conservan los mismos pesos (1.962 tensores, 511.684.547 parámetros), la misma configuración y el mismo fingerprint, y se añade un `bundle.json` con hashes y procedencia.

La relevancia de esta ficha es doble: por un lado, documenta las capacidades del modelo de Microsoft (difusión sobre estructuras, dependencia de MSA, soporte de ligandos y ácidos nucleicos); por otro, describe una conversión de formato verificada bit a bit que mejora la velocidad de carga y la trazabilidad del checkpoint, algo útil para pipelines de investigación que quieran evitar `torch.load` sobre pickles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (score model) sobre estructuras todo-átomo; clases `bioemu2.model` |
| Parametros totales | 511.684.547 (~500 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No soportada: la cuantización de pesos rompe el kernel fusionado de cuequivariance; la ruta de activación 8-bit falla en cublasLt; el cast global a bf16 falla en rutas fp32-only |
| Idiomas soportados | no aplica (modelo biológico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (1.962 tensores, 2,047 GB), más `config.yaml` y `bundle.json` |
| Precision recomendada | `bf16-mixed` (por defecto del paquete) |
| Dependencias | `torch>=2.11,<2.14`, `bioemu2` con extra `[cuda]` |
| Hardware mínimo probado | NVIDIA con compute capability 7.5 o superior (build CUDA 13) |

## Arquitectura y entrenamiento

BioEmu-2 es un modelo de difusión que aprende una distribución de puntuación (score) sobre coordenadas atómicas y muestrea de ella mediante un proceso iterativo de eliminación de ruido. El checkpoint distribuido contiene los pesos EMA (`model_ema`), es decir, una media exponencial de los pesos a lo largo del entrenamiento, lo que suele estabilizar el muestreo. La inferencia se articula a través de `_InferenceModel`, que encapsula el score model con `num_steps_recycle=3`, autocast en `bf16-mixed` y `matmul_precision="high"`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO, ya que la model card de Microsoft no está incluida en la información proporcionada y el repositorio es solo una conversión de formato. Un detalle técnico relevante es el uso de un kernel fusionado de cuequivariance para la actualización triangular, que consume directamente los pesos de proyección en crudo; esto explica por qué la cuantización de pesos no es viable sin una lista de exclusión para esas capas. La inferencia requiere además un MSA obtenido del servidor público de ColabFold.

## Capacidades

- Muestreo de ensembles conformacionales: genera múltiples estructuras plausibles para una misma biomolécula, no un único plegamiento.
- Estructuras todo-átomo, incluyendo cadenas laterales.
- Manejo de complejos multicahema.
- Soporte de ligandos (con alcance limitado, según las limitaciones declaradas por Microsoft).
- Soporte de ácidos nucleicos.
- Propagación temporal de estructuras (según documenta el proyecto upstream).
- Predicción de estructura para complejos con ligandos o ácidos nucleicos.
- No dispone de tool calling, function calling, capacidades de agente ni multilingüismo: es un modelo biológico, no un LLM.
- No dispone de modo thinking ni de visión o audio en el sentido de los modelos multimodales.

## Casos de uso

- Investigación en dinámica de proteínas: usar `sample_equilibrium` sobre un `System.from_pdb_id(...)` para obtener un ensemble de conformaciones de una proteína de interés y analizar su variabilidad estructural. Adecuado porque el modelo está diseñado precisamente para muestrear la distribución de equilibrio.
- Predicción de estructura de complejos proteína-ligando: construir el sistema con ligandos incluidos y muestrear estructuras para estudiar el ajuste del ligando en el bolsillo, dentro del alcance declarado por el proyecto.
- Estudio de complejos proteína-ácido nucleico: modelar la interfaz y las conformaciones del complejo, aprovechando el soporte de ácidos nucleicos del modelo.
- Propagación temporal de estructuras: partir de una conformación conocida y generar trayectorias conformacionales para análisis de transiciones, según la API documentada por el proyecto upstream.
- Integración en pipelines de investigación reproducibles: cargar el checkpoint en safetensors (0,8 s frente a 2,7 s del pickle) y registrar el `model_fingerprint` y los hashes de `bundle.json` para trazabilidad de experimentos.
- Validación de infraestructura en GPUs de consumo: ejecutar el modelo en una T4 de 16 GB con `bf16-mixed` (pico de 5,06 GiB para un sistema de 214 residuos) para prototipado antes de escalar a A100.
- Comparación de ensembles entre variantes: al ser una conversión bit a bit, sirve como referencia para verificar que otras conversiones o despliegues producen exactamente las mismas coordenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio solo aporta mediciones de infraestructura, que se resumen a continuación:

| Metrica | Valor |
|---|---|
| Tensores en el checkpoint | 1.962 |
| Parametros | 511.684.547 |
| Tamano del archivo safetensors | 2,047 GB |
| Tiempo de carga safetensors | 0,8 s |
| Tiempo de carga pickle | 2,7 s |
| Pico de VRAM en T4 (`bf16-mixed`), sistema de 214 residuos | 5,06 GiB |
| Pico de VRAM en T4 (`32-true`), mismo sistema | 7,35 GiB |
| Tiempo de pared en T4 (`bf16-mixed`) | 116 s |
| Tiempo de pared en T4 (`32-true`) | 117 s |
| Diferencia de coordenadas frente al pickle (PDB 1AKE, seed 1) | 0,0 nm (bit a bit) |

## Requisitos de hardware

- VRAM estimada: 5,06 GiB con `bf16-mixed` y 7,35 GiB con `32-true` para un sistema de 214 residuos en una T4; el consumo crecerá con el tamaño del sistema y el número de muestras.
- GPU recomendadas: NVIDIA A100 de 80 GB es la unidad más pequeña que Microsoft declara haber probado; el README del proyecto lista también la T4 entre las GPUs soportadas.
- GPU de consumo: cabe en una T4 de 16 GB con `bf16-mixed`; no se dispone de mediciones para RTX 4090 u otras consumer.
- Requisito de compute capability: 7.5 o superior para el build de CUDA 13.
- Opciones de despliegue: el paquete `bioemu2` con extra `[cuda]` (PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 116 s de tiempo de pared para 2 conformaciones de un sistema de 214 residuos en T4 con `bf16-mixed`; no hay datos de throughput para otros tamaños.
- Nota: la inferencia requiere acceso a red para obtener el MSA del servidor público de ColabFold y, opcionalmente, la entrada RCSB.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioEmu-2 (preview) | ~500 M | Difusión, ensembles todo-átomo | no aplica | MIT | Hugging Face (pickle y safetensors) |
| AlphaFold 2/3 | no disponible en la información | Predicción de estructura única | no aplica | no disponible | no disponible |
| Otros modelos de ensembles conformacionales | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Es una versión preview: versión de paquete `0.1.0rc0`, sin paper asociado.
- Microsoft declara limitaciones no caracterizadas: dependencia del MSA, sesgo hacia la distribución de entrenamiento, ensembles no calibrados, alcance limitado de ligandos y dificultades con complejos grandes.
- Las estructuras generadas son hipótesis computacionales, no mediciones experimentales.
- No validado para uso clínico ni diagnóstico, y fuera de alcance para el diseño de agentes biológicos peligrosos.
- La inferencia requiere un MSA (servidor público de ColabFold) y una GPU NVIDIA con compute capability 7.5 o superior.
- La cuantización de pesos no está soportada; usar el argumento `precision` del paquete.
- La conversión usa `_InferenceModel`, que es API privada: si una versión futura la cambia, debe usarse `bioemu2.load_model()` sobre el checkpoint original.
- El repositorio es una conversión de formato de terceros (galinilin) con licencia MIT heredada de Microsoft; conviene revisar `LICENSE` y `NOTICE`.
- No hay información sobre sesgos más allá de los declarados por Microsoft, ni sobre riesgos de alucinación en el sentido de los LLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/galinilin/BioEmu2-preview-safetensors
- Modelo base en Hugging Face: https://huggingface.co/microsoft/bioemu2
- Repositorio GitHub del proyecto: https://github.com/microsoft/bioemu2
- Scripts de conversión del autor: https://github.com/galinilin/ml
- Perfil del autor: https://huggingface.co/galinilin
