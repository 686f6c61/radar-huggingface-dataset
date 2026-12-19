# IFM/K2-Horizon-3.7B

## Resumen
K2-Horizon-3.7B es un modelo de lenguaje de tipo decoder-only denso desarrollado por IFM, presentado como el miembro pequeno de la familia K2-Horizon. Cuenta con un nucleo de 3.7B parametros (3.8B sin contar las capas de embedding de entrada y la LM head) y una ventana de contexto nativa de 524.288 tokens (512K), una cifra muy superior a la de la mayoria de modelos de su tamano.

El modelo esta disenado como una linea base solida para tareas agenticas, de programacion y de razonamiento, evaluado con los mismos benchmarks que el resto de la familia. Su propuesta diferencial no es solo el rendimiento, sino la apertura total: datos de entrenamiento, receta, codigo de entrenamiento y recursos de evaluacion son publicos, y se liberan checkpoints intermedios para estudiar la evolucion de capacidades a lo largo del entrenamiento.

Con licencia Apache 2.0, pesos en safetensors y soporte en transformers, esta pensado para desarrolladores e investigadores que necesitan un modelo pequeno, desplegable en hardware asequible, con contexto muy largo y trazabilidad completa del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia k2_horizon) |
| Parametros totales | 3.7B (nucleo, sin embedding ni LM head); 5.058.255.360 tensores almacenados en el Hub (5.1B) |
| Parametros activos | No aplica (modelo denso; 3.7B activos) |
| Longitud de contexto | 524.288 tokens (512K) nativos; extendida durante el midtraining |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 688,0 GB, probablemente por checkpoints intermedios) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, codigo personalizado k2_horizon) |

## Arquitectura y entrenamiento
K2-Horizon-3.7B es un transformer decoder-only denso de 3.7B parametros de nucleo. La model card indica que el midtraining extiende la ventana de contexto hasta 512K tokens y que todos los checkpoints posteriores al final del midtraining soportan esa longitud. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, mecanismo de atencion ni si se emplearon tecnicas como atencion lineal o decodificacion especulativa.

El entrenamiento se realizo sobre cuatro conjuntos de datos publicados por IFM: TxT360-v2 (pretraining de texto), Code-Reasoning, Math-Reasoning y Pretrain-Behaviors. La model card no especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Un aspecto destacable es la transparencia: se publican la receta de entrenamiento, el codigo (repositorio xllm), el codigo de evaluacion (Eval360) y un navegador de datos (DATA_NAVIGATOR), ademas de checkpoints intermedios para analizar cambios de capacidad durante el entrenamiento.

## Capacidades
- Generacion de texto conversacional en ingles (pipeline text-generation, tags conversational).
- Razonamiento y resolucion de problemas matematicos, con datos de entrenamiento especificos de Math-Reasoning.
- Generacion y razonamiento sobre codigo, con datos de Code-Reasoning.
- Comportamiento agentico y multi-paso: el modelo se evalua en los mismos benchmarks agenticos que el resto de la familia K2-Horizon.
- Contexto muy largo: hasta 512K tokens, adecuado para documentos extensos, repositorios de codigo o historiales largos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles.

## Casos de uso
- Analisis de repositorios de codigo completos: con 512K tokens de contexto, el modelo puede ingerir varios ficheros o un repositorio pequeno en una sola pasada para responder preguntas, generar parches o resumir arquitectura.
- Asistentes de programacion en IDE: modelo denso de 3.7B con entrenamiento en Code-Reasoning, desplegable en una GPU consumer, adecuado para autocompletado, explicacion de codigo y generacion de tests.
- Razonamiento matematico asistido: resolucion de problemas paso a paso en entornos educativos o de analisis, aprovechando los datos de Math-Reasoning.
- Procesamiento de documentos legales o tecnicos largos: contratos, informes o manuales de cientos de miles de tokens que no caben en modelos de contexto estandar de 8K-32K.
- Investigacion sobre entrenamiento de modelos: al liberarse checkpoints intermedios, receta y datos, es util para estudiar la emergencia de capacidades y reproducir experimentos.
- Pipelines agenticos de un solo paso o encadenados: el modelo se evalua en benchmarks agenticos, por lo que puede integrarse como agente ligero en tareas de recuperacion, transformacion de datos o ejecucion de comandos en entornos controlados.
- Generacion de codigo en produccion con requisitos de licencia permisiva: Apache 2.0 permite uso comercial sin restricciones de atribucion complejas, adecuado para productos propietarios.

## Benchmarks y rendimiento
La model card incluye una figura comparativa y una tabla de resultados frente a Qwen3.5-4B, G9v3-3B, Granite 4.2-3B y Nemotron 3 Nano-4B, pero en la informacion proporcionada solo se ha extraido la cabecera de la tabla (parametros, parametros activos y arquitectura), no las puntuaciones numericas de cada benchmark. Por tanto:

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica que el modelo se evalua en benchmarks agenticos, de programacion y de razonamiento junto al resto de la familia, y que la tabla completa esta en la propia model card y en el repositorio Eval360.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 7,4 GB solo para pesos (3.7B x 2 bytes), mas KV cache; con 512K de contexto la KV cache puede ser muy grande y requerir tecnicas de atencion eficiente o cuantizacion de cache.
- Cuantizacion a 8 bits: ~3,8 GB de pesos; a 4 bits: ~1,9 GB de pesos, mas KV cache.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 512K; RTX 4090 (24 GB) para contexto moderado en bf16 o contexto largo con cuantizacion.
- Cabe en GPU consumer: si, en tarjetas con 8-12 GB o mas en cuantizacion 4/8 bits para contextos normales; para 512K tokens se recomienda 24 GB o mas.
- Opciones de despliegue: transformers (soporte oficial con codigo personalizado k2_horizon); vLLM, llama.cpp, Ollama o TGI: no confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-3.7B | 3.7B (5.1B con embedding y LM head) | Densa | 512K | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen3.5-4B | 4B | Densa | No disponible | No disponible | Referencia en la tabla de la model card |
| G9v3-3B | 3B | Densa | No disponible | No disponible | Referencia en la tabla de la model card |
| Granite 4.2-3B | 3B | Densa | No disponible | No disponible | Referencia en la tabla de la model card |
| Nemotron 3 Nano-4B | 4B | Densa | No disponible | No disponible | Referencia en la tabla de la model card |

Los datos de rendimiento comparado no estan disponibles en la informacion extraida; la model card remite a la figura y tabla completas.

## Limitaciones y advertencias
- Solo soporta ingles; no se garantiza calidad en castellano u otros idiomas.
- Modelo de 3.7B: capacidad de razonamiento y conocimiento factual inferior a modelos de decenas de billones de parametros; riesgo de alucinacion en preguntas factuales o especializadas.
- Aunque el contexto nativo es de 512K, el rendimiento efectivo en contextos muy largos no esta cuantificado en la informacion disponible; la KV cache a 512K puede consumir mucha memoria.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse principalmente con datos en ingles, es esperable sesgo cultural anglosajon.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no impone restricciones de uso mas alla de las estandar.
- El repo de Hugging Face ocupa 688,0 GB, probablemente por la inclusion de checkpoints intermedios; hay que seleccionar cuidadosamente los ficheros a descargar.
- Requiere codigo personalizado (k2_horizon) en transformers; puede no funcionar en versiones antiguas de la libreria.
- Soporte de tool calling, modo de razonamiento explicito y despliegue en vLLM/llama.cpp no confirmados; verificar antes de usar en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/IFM/K2-Horizon-3.7B
- Codigo de entrenamiento: https://github.com/ifm-ai/xllm
- Codigo de evaluacion: https://github.com/ifm-ai/Eval360
- Navegador de datos de entrenamiento: https://github.com/ifm-ai/DATA_NAVIGATOR
- Paper (arXiv): https://arxiv.org/abs/2611.21003
