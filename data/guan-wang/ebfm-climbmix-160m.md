# guan-wang/EBFM-ClimbMix-160M

## Resumen

EBFM-ClimbMix-160M (etiquetado internamente como EBFM-ClimbMix-135M) es un modelo de lenguaje basado en energia (energy-based language model, EBFM) de la familia OpenEBFM, desarrollado por el autor guan-wang y publicado en Hugging Face bajo licencia MIT. Se trata de un checkpoint de preentrenamiento exportado al formato de Transformers con codigo remoto propio, orientado a la tarea de relleno de mascaras (fill-mask).

El modelo emplea una arquitectura personalizada de 12 bloques transformer con dimension de embedding de 768 y 6 cabezas de atencion, con una longitud de contexto de 2048 tokens y un vocabulario de 32768 tokens. Segun los metadatos del Hub, cuenta con 135.390.720 parametros, lo que lo situa en la escala de 135M-160M, adecuada para experimentacion en investigacion y despliegue en hardware modesto.

Su relevancia radica en que explora una formulacion alternativa a los modelos autorregresivos clasicos: en lugar de predecir el siguiente token mediante una distribucion softmax estandar, modela la probabilidad mediante una funcion de energia. El codigo y la configuracion se mantienen en el repositorio OpenEBFM, lo que facilita la reproducibilidad de experimentos de investigacion sobre este paradigma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizado OpenEBFM (variante d12), modelo de lenguaje basado en energia |
| Parametros totales | 135.390.720 (metadatos del Hub); etiqueta de escala 135M / nombre de repo 160M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors); repo de 1.8 GB |
| Bloque transformer | 12 |
| Dimension de embedding | 768 |
| Cabezas de atencion | 6 |
| Tamano de vocabulario | 32768 |
| Tarea (pipeline) | fill-mask |
| Libreria | transformers (con codigo remoto, trust_remote_code=True) |
| Tokenizador | Serializado en tokenizer.pkl y tokenizer_config.json (requiere tiktoken) |

## Arquitectura y entrenamiento

El modelo usa una implementacion personalizada de OpenEBFM identificada como variante d12, con 12 bloques transformer, dimension de embedding de 768, 6 cabezas de atencion y contexto de 2048 tokens. La pieza clave es la formulacion energy-based: en lugar de una cabeza softmax autorregresiva convencional, la probabilidad se obtiene a partir de una funcion de energia, lo que exige codigo propio para el calculo de logits (modeling_ebfm.py y configuration_ebfm.py). El checkpoint exportado incluye ademas una tabla de bytes de tokens (token_bytes.pt) empleada por las metricas de OpenEBFM.

El entrenamiento corresponde a la fase de preentrenamiento sobre el dataset ClimbMix, segun la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de ajuste como RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal. El modelo se carga mediante AutoModelForMaskedLM y AutoTokenizer con trust_remote_code=True, y su uso previsto es el relleno de mascaras (fill-mask) segun la etiqueta del pipeline.

## Capacidades

- Relleno de mascaras (fill-mask): tarea principal declarada en el pipeline del Hub.
- Modelado de lenguaje basado en energia mediante funcion de energia en lugar de softmax autorregresivo estandar.
- Exportacion compatible con la libreria transformers mediante codigo remoto (trust_remote_code=True).
- Tokenizacion compatible con tiktoken.
- Soporte multilingue: no disponible (los idiomas no estan declarados en el repo).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento, vision o audio: no disponible.

## Casos de uso

- Investigacion en modelos de lenguaje basados en energia: el modelo sirve para reproducir y evaluar la formulacion EBFM frente a transformers autorregresivos clasicos, usando el codigo de OpenEBFM y la tabla token_bytes.pt para metricas.
- Relleno de mascaras en textos tecnicos: con contexto de 2048 tokens, permite completar huecos en frases o parrafos para tareas de evaluacion linguistica o generacion asistida.
- Experimentos de preentrenamiento a pequena escala: al ser un checkpoint de preentrenamiento de 135M parametros entrenado sobre ClimbMix, es adecuado como punto de partida para afinar y comparar metodologias contra modelos de tamano similar.
- Prototipado academico en CPU o GPU consumer: el tamano reducido (135M, repo de 1.8 GB en safetensors) permite cargar el modelo en entornos de investigacion con recursos limitados.
- Evaluacion de codigo remoto en pipelines de transformers: permite probar integraciones con trust_remote_code=True en entornos controlados antes de adoptar esta familia en flujos de despliegue.
- Estudios de cuantizacion y eficiencia: el checkpoint sirve como banco de pruebas para medir impacto de tecnicas de compresion sobre arquitecturas no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,54 GB solo de pesos (135M parametros); en FP16/BF16, alrededor de 0,27 GB. No se ha publicado informacion sobre cuantizacion (GGUF o similar).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para el checkpoint; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, de forma holgada en GPUs como RTX 3060 o superiores; tambien en CPU.
- Opciones de despliegue: transformers con trust_remote_code=True (documentado); vLLM, llama.cpp, Ollama o TGI no disponibles en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Resultados | Disponibilidad |
|---|---|---|---|---|---|---|
| EBFM-ClimbMix-160M (este modelo) | 135.390.720 | 2048 | Transformer EBFM personalizado (d12) | MIT | No disponible | Hugging Face, codigo remoto |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta analisis de sesgos en la model card.
- Riesgo de alucinacion: el modelo es un checkpoint de preentrenamiento de 135M, por lo que la generacion libre precisa es limitada y la probabilidad de incoherencias es alta; su uso previsto es fill-mask.
- Limitaciones de contexto o idioma: contexto maximo de 2048 tokens; los idiomas no estan declarados, por lo que la cobertura linguistica no puede garantizarse.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; sin embargo, el codigo de modelado es remoto y debe revisarse antes de su uso en produccion.
- Caveats para produccion: el modelo requiere trust_remote_code=True, lo que implica ejecutar codigo Python remoto del repositorio; se recomienda auditar modeling_ebfm.py y configuration_ebfm.py antes de su despliegue.
- Discrepancia de nomenclatura: el ID del repo indica 160M mientras que la model card se titula "EBFM-ClimbMix-135M" y los metadatos indican 135.390.720 parametros, lo que puede generar confusion en inventarios.
- Formato de tokenizador no estandar (tokenizer.pkl y token_bytes.pt) y dependencia de tiktoken, lo que complica la portabilidad a otros frameworks inferencia.
- No se han publicado resultados de benchmarks ni datos de evaluacion de calidad, por lo que no es posible cuantificar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/guan-wang/EBFM-ClimbMix-160M
- Repositorio OpenEBFM en GitHub: https://github.com/datamllab/openebfm
- Paper, blogs, demos: no disponibles en la informacion proporcionada.
