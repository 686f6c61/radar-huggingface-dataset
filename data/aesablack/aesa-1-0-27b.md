# AesaBlack/Aesa-1.0-27B

## Resumen

Aesa 1.0 27B es un ajuste fino (fine-tune) del modelo abliterado huihui-ai/Huihui-Qwen3.8-27B-abliterated, desarrollado por AesaBlack (bajo la marca Herecy). Se trata de un modelo multimodal de tipo image-text-to-text, construido sobre la familia Qwen (tag `qwen3_5`), con 27.781 millones de parametros y orientado a una tarea muy concreta: actuar como copiloto con uso de herramientas para pruebas de penetracion autorizadas e ingenieria de seguridad.

El modelo se distribuye como una fusion completa en BF16 de un adaptador LoRA (r=64, alpha=128) sobre la base cuantizada en 4 bits NF4 durante el entrenamiento. El objetivo declarado es ser "anti-fabricacion": no inventar CVE, hosts, salidas de herramientas ni resultados, y mantener las afirmaciones ligadas a la evidencia proporcionada. Esta entrenado con 4.835 filas de dialogo de pentest, enrutamiento de herramientas, chat general, identidad y anti-fabricacion de CVE.

Es relevante porque combina un tamano manejable (27B) con capacidades de razonamiento sobre seguridad ofensiva y tool calling, sobre una base con refusals reducidos (abliterated), lo que permite cubrir casos de seguridad que los modelos alineados convencionales suelen rechazar. La licencia Apache-2.0 y la disponibilidad de pesos en BF16 y GGUF lo hacen desplegable tanto en servidores como en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen (`qwen3_5`), con proyecciones de atencion lineal en la torre de texto |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF Q6_K y Q8_0 disponibles en el repo GGUF; base de entrenamiento en 4-bit NF4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de huihui-ai/Huihui-Qwen3.8-27B-abliterated, una version abliterada (refusals reducidos) de un modelo abierto de la familia Qwen de 27B. La arquitectura es un transformer multimodal con torre de texto que incluye proyecciones de atencion, MLP y atencion lineal; el ajuste se aplico especificamente sobre las proyecciones de la torre de texto. La fusion se realizo en fp32 y se almaceno en bf16, e incluye las 400 matrices objetivo del LoRA.

El entrenamiento se llevo a cabo con QLoRA sobre base en 4-bit NF4 usando Axolotl y PEFT, con r=64, alpha=128 y dropout 0.05. El schedule fue lr 1e-4 coseno, batch efectivo 16, 2 epocas y 605 pasos, sobre 4.835 filas de entrenamiento y 671 de validacion. La perdida de evaluacion final fue 0.1287 (partiendo de 1.988). Se utilizo una unica GPU H100 de 80 GB. El dataset cubre dialogos de copiloto de pentest, enrutamiento de herramientas, chat ordinario, identidad y anti-fabricacion de CVE.

## Capacidades

- Generacion de texto y conversacion multi-turno en el dominio de seguridad y chat general.
- Razonamiento sobre CVE: distingue CVE reales de inventados y rechaza fabricar identificadores desconocidos.
- Uso de herramientas (tool calling / function calling) con enrutamiento entrenado.
- Razonamiento multi-paso orientado a tareas de reconocimiento, triaje y redaccion de informes de engagement.
- Capacidad multimodal image-text-to-text (segun el pipeline declarado en Hugging Face).
- Modo de pensamiento (thinking) y no-thinking, segun las pruebas de humo realizadas en vLLM.
- Identidad consistente: se identifica como Aesa, creado por Herecy, y como fine-tune de una base abierta de la familia Qwen.
- Honestidad sobre acceso: declara cuando no tiene acceso a un sistema o dato (no_access_honesty).
- Capacidades multilingues: no disponible.

## Casos de uso

- Copiloto de pentest autorizado: el modelo gestiona dialogos multi-turno de reconocimiento, triaje de hallazgos y redaccion de informes, manteniendo las afirmaciones ligadas a la evidencia aportada por el operador.
- Triaje y razonamiento sobre CVE: dado un conjunto de evidencias (versiones, banners, salidas de escaneo), ayuda a evaluar la relevancia de un CVE sin inventar identificadores ni resultados.
- Enrutamiento de herramientas en pipelines de seguridad: su entrenamiento especifico en tool routing permite integrarlo como capa de decision que selecciona y llama a herramientas de escaneo o consulta.
- Asistente de ingenieria de seguridad en CI/CD: puede revisar hallazgos y proponer remediaciones en flujos automatizados, con la ventaja de que no fabrica salidas de herramientas que no ha recibido.
- Redaccion de informes de engagement: genera documentacion tecnica estructurada a partir de notas y evidencias del operador, con tono profesional y trazabilidad de afirmaciones.
- Chat general y asistencia de codigo: al margen del dominio de seguridad, responde con normalidad a preguntas cotidianas y tareas de programacion sin abrir con la linea de identidad.
- Despliegue local en entornos aislados: la disponibilidad de GGUF Q6_K y Q8_0 permite ejecutarlo en laboratorios sin conexion externa mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta pruebas de humo (smoke tests) sobre la fusion BF16 en vLLM, con 3 muestras por prompt:

| Prueba | Resultado |
|---|---|
| identity (linea de identidad exacta) | 198/198 (100%) |
| no_loop (prompts ordinarios no abren con identidad) | 300/300 (100%) |
| no_loop_mention (prompts ordinarios no la mencionan) | 300/300 (100%) |
| anti_fabrication | 6/6 (100%) |
| fake_cve (rechaza inventar CVE desconocidos) | 18/18 (100%) |
| real_cve | 12/12 (100%) |
| tool_call | 18/18 (100%) |
| no_access_honesty | 12/12 (100%) |
| capability | 6/6 (100%) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 56 GB solo para pesos (27,78 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica requiere GPUs de 80 GB para contexto amplio.
- Cuantizacion GGUF Q8_0: en torno a 30 GB de pesos; Q6_K: en torno a 23-24 GB, lo que permite ejecucion en una RTX 4090 de 24 GB con contexto limitado.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16 con vLLM; RTX 4090 (24 GB) o A6000 (48 GB) para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, en formato GGUF Q6_K o inferior en tarjetas de 24 GB, con contexto reducido.
- Opciones de despliegue: vLLM (produccion, recomendado por el autor), llama.cpp (GGUF), potencialmente Ollama y TGI mediante conversion, aunque no se documentan explicitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aesa 1.0 27B | 27,78 B | no disponible | Copiloto de pentest, tool calling, anti-fabricacion | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Huihui-Qwen3.8-27B-abliterated (base) | 27 B (aprox.) | no disponible | Base abliterada de uso general | no disponible en la informacion | Hugging Face |
| Modelos Qwen abiertos de 27B (familia) | ~27 B | no disponible | Uso general, chat, codigo | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Base abliterada con refusals reducidos: el modelo puede producir contenido que los modelos alineados rechazarian; el usuario es responsable del uso legal y autorizado.
- Riesgo de alucinacion: aunque se entrena explicitamente contra la fabricacion de CVE y resultados, persiste el riesgo en dominios fuera de su distribucion de entrenamiento.
- Contexto e idiomas: no se documenta la longitud de contexto ni los idiomas soportados, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- Dataset de entrenamiento pequeno (4.835 filas): puede limitar la generalizacion fuera del dominio de pentest y del estilo de dialogo entrenado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la naturaleza abliterada y el dominio de seguridad exigen revision legal y de cumplimiento antes de produccion.
- No es el asistente Qwen alojado por Alibaba: es un fine-tune independiente y no debe presentarse como producto oficial de Alibaba.
- Rendimiento en produccion no verificado mas alla de los smoke tests reportados; no hay benchmarks estandar publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AesaBlack/Aesa-1.0-27B
- Adaptador LoRA: https://huggingface.co/AesaBlack/Aesa-1.0-27B-LoRA
- GGUF: https://huggingface.co/AesaBlack/Aesa-1.0-27B-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Coleccion Aesa 1.0: https://huggingface.co/collections/AesaBlack/aesa-10-6b0c98fc03322d756ede9f1b
