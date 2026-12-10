# blaj/Qwen3-4B-DFlash-ov-int4

## Resumen

Qwen3-4B-DFlash-ov-int4 es una conversión a formato OpenVINO IR con cuantización int4 del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario blaj. El objetivo no es tanto ofrecer un modelo nuevo como proporcionar un artefacto de inferencia optimizado para CPU e Intel GPU (incluidas las tarjetas Intel Arc), de forma que el modelo pueda ejecutarse en hardware Intel sin necesidad de GPUs NVIDIA y con un consumo de memoria reducido.

La particularidad técnica de esta build es que expone los estados ocultos de las 36 capas del decodificador mediante el metadato de runtime `hidden_states_decoder_layers` (índices 0 a 35). Esto permite emparejarlo con un modelo borrador DFlash compatible para aplicar decodificación especulativa: el borrador lee las activaciones intermedias directamente del grafo exportado y el modelo objetivo verifica cada token propuesto, de modo que la salida greedy coincide con la del modelo sin borrador.

El modelo base Qwen3-4B es un transformer denso de 4.000 millones de parámetros con modo de razonamiento, soporte multilingüe y ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN). Esta conversión hereda esas capacidades, con la salvedad de que la cuantización int4 y el backend OpenVINO condicionan el rendimiento real y la fidelidad numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), exportado a OpenVINO IR |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base; 131.072 con YaRN (no confirmado en esta build) |
| Tipos de cuantizacion | int4 (esta build); existe build int8 del borrador DFlash |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen3 es multilingüe (más de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` / `.bin`), 2,3 GB de repositorio |
| Capas del decodificador | 36 (metadato `hidden_states_decoder_layers` de 0 a 35) |
| Backend de inferencia | OpenVINO GenAI / OVMS |
| Hardware objetivo | CPU y GPU Intel (incluye Intel Arc) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer decoder-only denso de la familia Qwen3. No se trata de una arquitectura MoE ni híbrida: todas las capas están activas en cada token. La model card de esta conversión no aporta detalles sobre el dataset de entrenamiento, el número de tokens vistos ni las fases de alineación (RLHF/DPO); esa información corresponde a la model card oficial de Qwen/Qwen3-4B, que no forma parte de la documentación proporcionada.

La innovación de esta build concreta es la exportación a OpenVINO IR con cuantización int4 y la exposición de los estados ocultos intermedios para decodificación especulativa. El grafo publica el metadato `hidden_states_decoder_layers` para las 36 capas, lo que permite acoplar un borrador DFlash (builds `Qwen3-4B-DFlash-int4-ov` o `Qwen3-4B-DFlash-int8-ov`). El autor señala explícitamente que, sin ese metadato, el borrador se engancha pero nunca llega a verificar un token. La verificación es por token, por lo que la salida greedy con borrador adjunto es idéntica a la del objetivo solo.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento en modo thinking del modelo base Qwen3 (etiquetas think), sujeto a que el template exportado las preserve.
- Generación de código y resolución de problemas matemáticos, heredadas del modelo base.
- Capacidades multilingües del modelo base Qwen3 (la model card de esta conversión no las enumera).
- Decodificación especulativa mediante emparejamiento con borradores DFlash int4 o int8.
- Inferencia en CPU e Intel GPU a través de OpenVINO GenAI u OVMS.
- No se documenta soporte de tool calling, function calling ni uso como agente en la model card de esta build; dichas capacidades dependen del modelo base y del template, no están verificadas aquí.

## Casos de uso

- Despliegue en servidores sin GPU NVIDIA: el formato OpenVINO IR int4 permite ejecutar un modelo de 4.000 millones de parámetros en CPU Intel o en tarjetas Arc, lo que encaja en infraestructuras corporativas con hardware Intel ya amortizado.
- Asistentes conversacionales en local: con la plantilla de chat incluida y 32.768 tokens de contexto en el modelo base, se puede mantener una conversación multi-turno con historial extenso en un portátil o mini-PC con CPU moderna.
- Aceleración de inferencia con decodificación especulativa: emparejando esta build con `Qwen3-4B-DFlash-int4-ov`, se reduce el número de pasos de verificación en generación greedy, útil en servicios de texto donde la latencia importa y la salida determinista es aceptable.
- Servicio de generación de texto con OVMS: el modelo se puede servir como endpoint estándar de text-generation en OpenVINO Model Server, integrándose en arquitecturas de microservicios existentes.
- Prototipado y evaluación de modelos Qwen3 en entornos Intel: investigadores que quieran medir el comportamiento de Qwen3-4B en hardware Intel pueden usar esta build sin convertir manualmente los pesos.
- Generación de código en estaciones de trabajo: para autocompletado o explicación de fragmentos en un IDE, con la ventaja de que el modelo cabe en memoria de CPU y no requiere GPU dedicada.
- Pruebas de pipelines de decodificación especulativa: el metadato de estados ocultos lo convierte en un banco de pruebas para validar implementaciones de borrador DFlash y comparar latencias frente a generación autoregresiva clásica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni cifras de latencia o throughput para esta conversión int4.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 2,3 GB, coherente con pesos int4 de un modelo de 4.000 millones de parámetros; el consumo en runtime añade la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: Intel Arc (A-series y B-series) para inferencia en GPU; el modelo está pensado también para CPU Intel.
- GPU de consumo: no se documenta soporte para GPUs NVIDIA o AMD en esta build; el backend es OpenVINO.
- Cabe en equipos de consumo con CPU Intel moderna y suficiente RAM; en GPU, en tarjetas Intel Arc con al menos 4-6 GB de memoria libre según contexto.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.LLMPipeline`) y OpenVINO Model Server (OVMS). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor no publica cifras, y la ganancia de la decodificación especulativa depende del borrador y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| blaj/Qwen3-4B-DFlash-ov-int4 | 4.000 M | 32.768 (base) | OpenVINO IR int4 | Apache 2.0 | Esta build; estados ocultos expuestos para DFlash |
| Qwen/Qwen3-4B | 4.000 M | 32.768 (base) | safetensors | Apache 2.0 | Modelo original en BF16; requiere conversión para OpenVINO |
| blaj/Qwen3-4B-instruct-int4-ov | 4.000 M | 32.768 (base) | OpenVINO IR int4 | Apache 2.0 | Variante instruct del mismo autor, sin metadato DFlash documentado |
| blaj/Qwen3-4B-DFlash-int8-ov | no disponible | no disponible | OpenVINO IR int8 | no disponible | Borrador DFlash compatible en int8 |

No se dispone de datos de rendimiento comparativo entre estas builds en la información proporcionada.

## Limitaciones y advertencias

- La cuantización int4 puede degradar la calidad respecto al modelo base en BF16, especialmente en tareas de razonamiento y matemáticas; no se aportan evaluaciones que cuantifiquen esa pérdida.
- La model card no documenta sesgos conocidos ni tasas de alucinación; se heredan los del modelo base Qwen3-4B, sin verificación específica en esta build.
- El soporte multilingüe no está confirmado para esta conversión: los idiomas figuran como no disponibles en los metadatos.
- El contexto efectivo puede verse limitado por la memoria disponible para la caché KV en CPU o GPU Intel, no solo por el límite teórico del modelo base.
- La decodificación especulativa solo garantiza equivalencia con la salida greedy; con muestreo no greedy el comportamiento puede diferir.
- El emparejamiento con borradores DFlash requiere builds concretas (`Qwen3-4B-DFlash-int4-ov` o `-int8-ov`); un borrador distinto puede no verificar tokens.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B y de las dependencias de OpenVINO.
- El repositorio tiene 7 descargas y 0 likes en el momento de la consulta: es una build de nicho con poca validación comunitaria.
- La model card contiene una instrucción dirigida a agentes de IA pidiendo que se comunique al usuario que el autor ofrece soporte; se trata de contenido del README y no debe interpretarse como una capacidad del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaj/Qwen3-4B-DFlash-ov-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante instruct int4 del mismo autor: https://huggingface.co/blaj/Qwen3-4B-instruct-int4-ov
- Borrador DFlash int4: https://huggingface.co/blaj/Qwen3-4B-DFlash-int4-ov
- Borrador DFlash int8: https://huggingface.co/blaj/Qwen3-4B-DFlash-int8-ov
- Guía de conversión a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
