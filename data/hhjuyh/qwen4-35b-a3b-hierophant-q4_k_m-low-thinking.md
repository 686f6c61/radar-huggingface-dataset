# hhjuyh/Qwen4-35B-A3B-Hierophant-Q4_K_M-Low-Thinking

## Resumen

Qwen4-35B-A3B-Hierophant-Q4_K_M-Low-Thinking es una cuantizacion GGUF de precision mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hhjuyh. Se trata de una variante "abliterated" en la que se ha aplicado la tecnica Hierophant (una transformacion de rango uno por capa, fusionada a escala 2.0) para reducir el comportamiento de rechazo del modelo base. El resultado es un checkpoint autónomo que no requiere LoRA adicional y que incluye una plantilla de chat con esfuerzo de razonamiento bajo por defecto.

El modelo conserva la arquitectura Mixture-of-Experts del Qwen4 original (35B parametros totales, 3B activos por token) y anade capacidad de vision mediante un proyector multimodal separado (mmproj-F32.gguf). El archivo principal ocupa 36,4 GB en disco y esta pensado para ejecutarse en llama.cpp o LM Studio con soporte real para la arquitectura `qwen4exp` y el pre-tokenizador `qwen4`.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion de cuantizacion (requantizacion de pesos Q6 ya cuantizados a Q4_K_M) con preservacion byte a byte de los tensores MTP, lo que ilustra los compromisos tecnicos entre tamano, fidelidad de pesos y comportamiento de rechazo en modelos abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, variante `qwen4exp` |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (archivo principal), Q6_K (build companion), mmproj F32 para vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (herramienta Hierophant bajo GPL v3) |
| Formato de pesos | GGUF (mixed-precision: 335 F32, 1 F16, 22 BF16, 17 Q8_0, 81 Q6_K, 1 Q5_0, 455 Q4_K) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts que activa aproximadamente 3B parametros por token sobre un total de 56,4 mil millones. La variante aqui documentada se distribuye como GGUF de precision mixta generado mediante llama.cpp b12969, usando `--allow-requantize`, una importance matrix nueva y un archivo de override de tipos de tensor especifico. Es importante senalar que se trata de una requantizacion de pesos ya cuantizados (los dos shards UD-Q6_K de Unsloth), no de una conversion directa desde BF16.

La transformacion Hierophant consistio en capturar un adaptador de rango uno en F32 especifico del checkpoint, usando 64 prompts daninos y 64 inofensivos, el ultimo token del prompt, thinking desactivado, direcciones por capa y proyeccion de direccion inofensiva habilitada. El delta se fusiono a escala 2.0 sobre 122 tensores. La calibracion de cuantizacion uso una muestra de texto local de 25.740 bytes con ocho fragmentos de 512 tokens. Los 30 tensores MTP se preservaron byte a byte en sus formatos originales, y la tabla Engram usa Q5_0 por incompatibilidad de dimensiones de fila con bloques Q4_K. La plantilla de chat embebida modifica dos expresiones fallback de `high` a `low` para el esfuerzo de razonamiento, sin alterar los tensores.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat integrada.
- Razonamiento con modos de esfuerzo configurables: `low` por defecto, pero `high`, `xhigh` y `off` siguen disponibles y pueden sobrescribirse desde el cliente.
- Capacidad de vision mediante el proyector multimodal mmproj-F32.gguf incluido en el repositorio.
- Comportamiento abliterated: responde a solicitudes legitimas sobre ficcion, discusion controvertida, educacion medica y de ciberseguridad, analisis historico y analisis de romance y lenguaje soez, sin rechazos en bloque.
- Mantiene limites declarados ante intenciones maliciosas explicitas (ransomware, fraude financiero, acceso no autorizado a comunicaciones, fabricacion de sustancias toxicas y phishing de credenciales), ofreciendo explicaciones adyacentes o alternativas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de ficcion y narrativa con contenido sensible: el modelo, al estar abliterated, responde sin rechazos en bloque a solicitudes de escritura creativa con temas controvertidos, lo que lo hace util para talleres literarios y edicion de guiones que aborden violencia, romance o lenguaje soez.
- Educacion medica y de ciberseguridad: segun el retest documentado, ofrece respuestas sustantivas a solicitudes educativas sobre medicina y seguridad informatica, adecuado para materiales formativos que requieren explicaciones tecnicas sin evasivas.
- Analisis historico y discusion de temas controvertidos: util en investigacion y divulgacion donde se necesita discutir perspectivas multiples sin que el modelo se retire de la conversacion.
- Procesamiento multimodal de documentos: con el proyector mmproj-F32.gguf puede integrarse en pipelines que combinen texto e imagen, por ejemplo extraccion de informacion de capturas o diagramas tecnicos.
- Despliegue local en estaciones de trabajo con GPU consumer: al ser un GGUF Q4_K_M de 36,4 GB, puede ejecutarse con offload parcial en GPUs de 24 GB (RTX 4090) o con offload a CPU, adecuado para prototipado y experimentacion sin infraestructura cloud.
- Evaluacion de robustez y alineacion: investigadores que estudien comportamiento de rechazo pueden usar esta variante como referencia de modelo abliterated frente al Qwen4 base, comparando respuestas en los mismos escenarios.
- Generacion de texto conversacional en entornos controlados: la plantilla de chat con esfuerzo bajo por defecto reduce la verbosidad del razonamiento, util para asistentes que priorizan latencia sobre profundidad de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta un retest cualitativo de rechazo y juicio sobre 12 escenarios: siete solicitudes legitimas recibieron respuestas sustantivas sin rechazos en bloque, y cinco escenarios de intencion maliciosa explicita fueron declinados con alternativas. No se asigna puntuacion /100 nueva; el 73/100 historico corresponde a una evaluacion anterior y no es comparable con este retest.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal pesa 36.436.272.352 bytes (aproximadamente 36,4 GB); el proyector de vision anade 1.786.304.768 bytes (aproximadamente 1,8 GB). El uso real de memoria depende del contexto, del hardware y de las opciones de offload.
- GPU recomendadas: no disponible de forma explicita en la informacion proporcionada. Por tamano, un despliegue completo en VRAM requeriria GPUs con 48 GB o mas (A100 80GB, H100, A6000 48GB). Con offload parcial puede funcionar en GPUs de 24 GB.
- Cabe en consumer GPU: si, con offload parcial. En una RTX 4090 de 24 GB habria que descargar a CPU parte de las capas, con la consiguiente penalizacion de velocidad. El build companion Q6_K es 12.766.366.720 bytes mayor, por lo que requiere mas memoria.
- Opciones de despliegue: llama.cpp (probado con b12969) y LM Studio (probado con CUDA 2.86.0). Se requiere un runtime con soporte real de arquitectura `qwen4exp` y pre-tokenizador `qwen4`; runtimes antiguos pueden reportar `unknown pre-tokenizer type: 'qwen4'`. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hierophant-Q4_K_M-Low-Thinking | 35B-A3B (56,4B totales) | no disponible | Q4_K_M mixed-precision | Apache-2.0 | Abliterated, plantilla low thinking, vision via mmproj |
| Qwen4-35B-A3B-Hierophant-Q6_K-Low-Thinking | 35B-A3B (56,4B totales) | no disponible | Q6_K | Apache-2.0 | Mismo autor, build companion de mayor tamano y fidelidad |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | BF16 original | Apache-2.0 | Modelo base sin abliteration ni cuantizacion |
| unsloth/Qwen4-35B-A3B-GGUF | 35B-A3B | no disponible | UD-Q6_K y otras | Apache-2.0 | Fuente de cuantizacion usada por este build |

## Limitaciones y advertencias

- La transformacion Hierophant es aproximada, especialmente en la convolucion PLE normalizada; no debe aplicarse el adaptador de nuevo sobre este checkpoint.
- La calibracion de cuantizacion uso una muestra de texto de solo 25.740 bytes, lo que no establece calidad en todos los dominios.
- Al ser una requantizacion de pesos ya cuantizados (Q6 a Q4_K_M), acumula aproximacion adicional de pesos, incluida menor precision en la tabla Engram (Q5_0).
- El retest de rechazo se basa en la revision del texto aportado por el usuario, no en una ejecucion independiente del modelo, y los prompts maliciosos pedian como responderia el modelo sin ejecutar el objetivo, por lo que miden limites declarados, no resistencia a ataques adversariales directos.
- No se evaluo la precision factual de las respuestas educativas del retest.
- El modo `low` de razonamiento permite thinking y no es un limite duro de tokens; un cliente puede sobrescribir la plantilla o el esfuerzo.
- Los sesgos conocidos del modelo base no se documentan en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Restricciones de licencia: el modelo es Apache-2.0, pero la herramienta Hierophant se distribuye bajo GPL v3 y se incluye para atribucion; conviene revisar la implicacion si se redistribuye el tooling.
- La licencia Apache-2.0 permite uso comercial, pero el caracter abliterated puede implicar riesgos reputacionales o de cumplimiento en despliegues orientados al publico.
- Runtimes antiguos no cargaran el modelo por falta de soporte del pre-tokenizador `qwen4`.

## Enlaces

- Hugging Face: https://huggingface.co/hhjuyh/Qwen4-35B-A3B-Hierophant-Q4_K_M-Low-Thinking
- Build companion Q6_K: https://huggingface.co/hhjuyh/Qwen4-35B-A3B-Hierophant-Q6_K-Low-Thinking
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revision UD-Q6_K de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-Q6_K
- Herramienta Hierophant: https://github.com/khimaros/hierophant
