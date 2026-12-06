# mradermacher/Qwen3-Yoyo-V3-42B-A3B-Thinking-Total-Recall-GGUF

## Resumen

Qwen3-Yoyo-V3-42B-A3B-Thinking-Total-Recall es un modelo de lenguaje de tipo mixture of experts (MoE) derivado de la familia Qwen3, concretamente una finetune de Qwen3-Coder-30B-A3B-Instruct ampliada hasta los 42.370 millones de parametros totales, con 128 expertos de los que 8 permanecen activos por token (activos estimados en torno a 3.000 millones). Lo desarrolla DavidAU y esta orientado a generacion de codigo, razonamiento con modo thinking opcional y conversaciones multi-turno con contexto muy largo, que la model card anuncia en hasta un millon de tokens.

La ficha que nos ocupa corresponde a la cuantizacion GGUF realizada por mradermacher, que publica 11 variantes estaticas desde Q2_K (15,7 GB) hasta Q8_0 (45,2 GB), ademas de una version con imatrix en un repositorio aparte. El modelo base es un finetune experimental ("brainstorm 20x", "Total Recall") que combina capacidades de coder con tecnicas de razonamiento extendido y recall de contexto, manteniendo licencia Apache 2.0.

Es relevante ahora porque permite ejecutar un MoE de ~42B con solo ~3B activos por token en hardware consumer, algo viable con cuantizaciones Q4_K_M (25,8 GB) en GPUs de 24-32 GB, manteniendo un contexto declarado de un millon de tokens y soporte de tool calling heredado de Qwen3-Coder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 128 expertos, 8 activos por token |
| Parametros totales | 42.370.321.152 (~42,4B) |
| Parametros activos | ~3B (8 de 128 expertos; estimado a partir del modelo base Qwen3-30B-A3B) |
| Longitud de contexto | Hasta 1.000.000 tokens (segun la model card del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix en repositorio i1-GGUF |
| Idiomas soportados | Ingles, frances, chino, aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base original |
| Tamano del repositorio | 288,4 GB (incluye todos los quants) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura qwen3_moe: un transformer con capa de mezcla de expertos de 128 expertos por bloque y enrutamiento top-8, lo que da un ratio de activacion de aproximadamente el 6,25 % de los parametros en cada paso. El modelo base, Qwen3-Yoyo-V3-42B-A3B-Thinking-Total-Recall de DavidAU, parte de Qwen3-Coder-30B-A3B-Instruct (que a su vez deriva de Qwen3-30B-A3B) y aplica un proceso de finetune descrito como "brainstorm 20x" y "Total Recall", orientado a reforzar el razonamiento con modo thinking opcional y la retencion de informacion en contextos largos.

No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se especifica la innovacion tecnica concreta del pipeline "brainstorm", mas alla de que el autor la presenta como una tecnica de finetune orientada a razonamiento y recall. La cuantizacion de mradermacher es estatica, con versiones imatrix disponibles por separado para mayor calidad a igual tamano.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion, heredada de la base Qwen3-Coder.
- Razonamiento con modo thinking opcional (etiquetas think) que puede activarse o desactivarse segun la tarea.
- Tool calling y function calling, soportado por la base Qwen3-Coder.
- Razonamiento multi-paso y uso como agente en pipelines con multiples llamadas.
- Contexto muy largo (hasta 1M tokens declarados en la model card del autor), util para analisis de repositorios completos o documentos extensos.
- Capacidades multilingues limitadas a ingles, frances, chino y aleman.
- Generacion de codigo asistida por contexto largo: comprension de bases de codigo completas dentro de la ventana.
- Conversacion multi-turno con memoria de contexto extendida ("Total Recall").

## Casos de uso

- Asistente de programacion en IDE: el modelo puede completar funciones, explicar codigo y generar tests aprovechando el contexto largo para incluir varios ficheros del proyecto en la ventana.
- Revision de codigo automatizada en CI/CD: con tool calling puede consultar el repositorio, ejecutar linters y proponer parches como parte de un pipeline de integracion continua.
- Analisis de repositorios completos: la ventana de hasta 1M tokens permite cargar una base de codigo entera y responder preguntas sobre arquitectura, dependencias o deuda tecnica.
- Agentes autonomos de resolucion de incidencias: el modo thinking opcional y el soporte de multi-step reasoning permiten encadenar diagnosticos y acciones sobre sistemas.
- Generacion de documentacion tecnica multilingue: cubre ingles, frances, chino y aleman, util para equipos distribuidos.
- Chat de soporte tecnico especializado: conversaciones multi-turno con contexto largo para mantener el hilo de incidencias complejas.
- Prototipado local en hardware consumer: las cuantizaciones Q4_K_M (25,8 GB) permiten ejecutarlo en una RTX 4090 o similar para desarrollo offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor y la del cuantizador no incluyen tablas de MMLU, HumanEval, GSM8K ni metricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye pesos y overhead de contexto, aproximada):
  - Q2_K: ~16 GB
  - Q3_K_M: ~21 GB
  - IQ4_XS: ~23 GB
  - Q4_K_M: ~26 GB
  - Q5_K_M: ~30 GB
  - Q6_K: ~35 GB
  - Q8_0: ~45 GB
- GPU recomendadas:
  - Q4_K_M / Q5_K_M: RTX 4090 (24 GB) con offload parcial, RTX 5090 (32 GB), A6000 (48 GB).
  - Q6_K / Q8_0: A100 40/80 GB, H100 80 GB.
  - Q2_K / Q3_K: RTX 3090/4090 con offload parcial a RAM.
- Cabe en GPU consumer: si, en RTX 4090/5090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con offload parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI requieren conversion a safetensors o soporte GGUF especifico.
- Latencia y throughput: no disponibles; al ser un MoE con ~3B activos, la velocidad de generacion deberia ser notablemente superior a la de un denso de 42B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-Yoyo-V3-42B-A3B (este) | ~42,4B | ~3B | 1M (declarado) | Apache 2.0 | GGUF |
| Qwen3-30B-A3B | ~30,5B | ~3B | 128K (nativo Qwen3) | Apache 2.0 | safetensors, GGUF |
| Qwen3-Coder-30B-A3B-Instruct | ~30,5B | ~3B | 256K (extensible) | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-V2-Lite | ~16B | ~2,4B | 128K | DeepSeek License | safetensors, GGUF |

No hay datos de rendimiento comparativo publicados para este finetune, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Finetune experimental de un autor individual: no hay evaluacion independiente ni benchmarks publicados; el rendimiento real puede diferir del modelo base.
- El contexto declarado de 1M tokens no esta verificado de forma independiente; en la practica, la calidad decae en ventanas muy largas y el coste de memoria crece con el contexto.
- Idiomas limitados a ingles, frances, chino y aleman; no se declara soporte de castellano.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en modo thinking extendido sin verificacion.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base (Qwen3) por si imponen restricciones adicionales.
- El repositorio ocupa 288,4 GB; descargar solo el quant necesario.
- Sin garantias de mantenimiento: el autor del finetune es un particular y la model card no documenta el proceso de entrenamiento en detalle.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3-Yoyo-V3-42B-A3B-Thinking-Total-Recall-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3-Yoyo-V3-42B-A3B-Thinking-Total-Recall
- Quants imatrix: https://huggingface.co/mradermacher/Qwen3-Yoyo-V3-42B-A3B-Thinking-Total-Recall-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3-Yoyo-V3-42B-A3B-Thinking-Total-Recall-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
