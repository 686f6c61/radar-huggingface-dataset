# balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4

## Resumen

LFM3-1.7B-Abliterated-Arete-NVFP4 es un modelo de generacion de texto de 1.700 millones de parametros derivado de la familia LFM3 (Liquid Foundation Model 3), publicado por el usuario balllvin en Hugging Face. Se trata de un fine-tuning sobre una version "abliterated" del modelo base, es decir, una variante a la que se le han suprimido los mecanismos de rechazo, y que posteriormente ha sido ajustada con el dataset NousResearch/arete-data-pairs para reforzar el comportamiento conversacional.

El modelo se distribuye en formato NVFP4, una cuantizacion de 4 bits optimizada para GPU NVIDIA Blackwell (serie RTX 50 y B200), generada con NVIDIA ModelOpt. El repositorio ocupa 1,8 GB y esta marcado como acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga. Su relevancia actual radica en que combina tres tendencias: modelos pequenos de despliegue local, cuantizacion de 4 bits nativa de hardware y ajuste fino sobre modelos sin censura para casos de uso de investigacion.

El modelo esta orientado exclusivamente al ingles, con licencia LFM1.0 (licencia propia de Liquid AI, no estandar de codigo abierto) y pensado para generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (arquitectura propia de Liquid AI; detalles completos no disponibles) |
| Parametros totales | 1,7 mil millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), con variante de 8 bits mencionada en los tags; generada con NVIDIA ModelOpt |
| Idiomas soportados | ingles (en) |
| Licencia | LFM1.0 (licencia propia; el campo license aparece como "other") |
| Formato de pesos | safetensors, con codigo personalizado (custom_code) y compatibilidad con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es LFM3, la tercera generacion de los Liquid Foundation Models de Liquid AI. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, tipo de atencion, mecanismos de estado o composicion del dataset de preentrenamiento original. El modelo requiere `trust_remote_code` en transformers, lo que indica que la implementacion de la arquitectura no esta integrada de forma nativa en la libreria.

El proceso de ajuste tiene dos etapas identificables: primero una "abliteracion" (eliminacion de direcciones de rechazo en el espacio de activaciones, tecnica habitual para retirar el comportamiento de negativa del modelo) sobre el modelo base, y despues un fine-tuning con NousResearch/arete-data-pairs, un dataset de pares de conversacion orientado a comportamiento conversacional. Posteriormente se aplico cuantizacion NVFP4 con ModelOpt. No se especifican hiperparametros, numero de tokens de entrenamiento ni si hubo RLHF o DPO en la etapa de ajuste.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comportamiento "abliterated": el modelo no aplica los filtros de rechazo habituales, lo que permite respuestas directas ante peticiones que otros modelos rechazarian.
- Ajuste especifico para dialogos multi-turno mediante el dataset Arete.
- Compatibilidad con la libreria transformers y con endpoints compatibles.
- No se dispone de informacion sobre soporte de tool calling, function calling, razonamiento multi-paso, vision, audio o modo de pensamiento.
- Capacidad multilingue no disponible: solo se declara ingles.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve como objeto de estudio para analizar que ocurre cuando se eliminan los mecanismos de rechazo en un modelo de 1,7B, comparando su comportamiento con la version base sin abliterar.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o dialogos donde el autor necesita que el modelo no rechace temas sensibles o controvertidos, siempre bajo responsabilidad del usuario.
- Evaluacion de tecnicas de cuantizacion: al estar disponible en NVFP4, permite medir la perdida de calidad de una cuantizacion de 4 bits frente a la version en precision completa del mismo modelo, util en pipelines de investigacion sobre compresion de modelos.
- Prototipado local en GPU Blackwell: desarrolladores con RTX 50 o B200 pueden desplegar un modelo conversacional de 1,7B en 4 bits con muy baja huella de memoria para pruebas de concepto de asistentes conversacionales.
- Red teaming y generacion de datos adversarios: util para construir datasets de ataques o respuestas no filtradas que alimenten evaluaciones de robustez de otros sistemas.
- Fine-tuning posterior como base: al ser un modelo pequeno y ya ajustado para conversacion, puede servir como punto de partida para ajustes especificos de dominio en ingles en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,8 GB en NVFP4, por lo que la inferencia requiere aproximadamente 2 GB de VRAM mas la sobrecarga del runtime (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: NVIDIA Blackwell (RTX 50xx, B200), unico hardware con soporte nativo para NVFP4 segun la informacion disponible.
- Cabe en GPU de consumo: si, en cualquier GPU Blackwell con al menos 4 GB de VRAM; en GPU anteriores (Ampere, Ada) la cuantizacion NVFP4 no es nativa y requeriria de-cuantizacion o kernels emulados, con rendimiento no disponible.
- Opciones de despliegue: transformers con `trust_remote_code`; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este formato NVFP4 concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Abliterated-Arete-NVFP4 | 1,7B | no disponible | LFM1.0 | Hugging Face, gated |
| Modelo base balllvin/LFM3-1.7B-Abliterated-NVFP4 | 1,7B | no disponible | LFM1.0 | Hugging Face |
| LFM3-1.7B original (Liquid AI) | 1,7B | no disponible | LFM1.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria. La diferencia principal frente al modelo base es el ajuste con Arete y la cuantizacion NVFP4; frente al LFM3 original, la eliminacion de los mecanismos de rechazo.

## Limitaciones y advertencias

- El modelo esta "abliterated": no aplica filtros de rechazo, por lo que puede generar contenido danino, ofensivo o ilegal. No es apto para despliegues de cara al publico sin capas de moderacion adicionales.
- Licencia LFM1.0: es una licencia propia de Liquid AI con condiciones especificas; es necesario revisar los terminos antes de cualquier uso comercial. El campo license aparece como "other".
- Solo soporta ingles; el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion NVFP4 puede degradar la calidad respecto al modelo en precision completa; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- Riesgo de alucinacion propio de un modelo de 1,7B, agravado por la cuantizacion de 4 bits.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado en pipelines.
- Requiere `trust_remote_code`, lo que implica ejecutar codigo del repositorio; conviene auditar dicho codigo antes de cargarlo.
- Repositorio con muy baja adopcion (100 descargas, 1 like) y sin benchmarks publicados: no hay evidencia independiente de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Modelo base: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-NVFP4
- Dataset de ajuste: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
