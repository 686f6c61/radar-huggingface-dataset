# ggufvault/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Ornith-1.5-9B, desarrollado por ornith-ai y convertida por ggufvault mediante llama.cpp. El modelo base es un transformer de tipo `Qwen3_5ForConditionalGeneration` con aproximadamente 9,65 mil millones de parametros (9.197.093.888 segun los metadatos del Hub), disenado para tareas de generacion de texto conversacional e image-text-to-text, es decir, admite entradas de imagen y texto.

Esta ficha cubre especificamente la edicion cuantizada estatica en K-Quants (`Q6_K`, `Q5_K_M`, `Q4_K_M`), pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La relevancia practica de esta version es que reduce el peso del modelo a un rango manejable para hardware de consumo, manteniendo la plantilla de chat ChatML de Qwen con soporte de vision y de llamadas a herramientas.

La licencia MIT y la disponibilidad de ficheros GGUF listos para usar simplifican la evaluacion por parte de desarrolladores e investigadores que necesitan probar un modelo multimodal de ~9B sin infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants ponderados con iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con fichero mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que procesa texto e imagenes en una unica pila de generacion condicional. La plantilla Jinja2 incluida en el GGUF gestiona contenido multimodal con marcadores `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>` y el bloque `<tools>` para definicion de funciones, lo que confirma soporte de vision (imagen y video) y de function calling. La plantilla tiene 7.756 caracteres y es compatible con `--jinja` en llama.cpp.

La cuantizacion se realizo con llama.cpp usando K-Quants estaticos a partir de `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`. El corpus de calibracion fue `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Entrada multimodal image-text-to-text: procesamiento de imagenes y video mediante marcadores de vision y fichero mmproj.
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt.
- Plantilla "Thinking-Ready", con soporte de etiquetas think en el formato de chat.
- Generacion de codigo y resolucion de problemas matematicos (el corpus de calibracion incluye gsm8k y codigo Python, lo que sugiere capacidad en estas areas).
- Multilingue: no se especifican los idiomas soportados.
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Atencion al cliente automatizada con soporte visual: el modelo puede recibir capturas de pantalla o fotos del producto junto con la consulta del usuario y responder en conversaciones multi-turno gracias a la plantilla ChatML y al bloque de vision.
- Asistentes locales de escritorio: al distribuirse en GGUF con cuantizaciones Q4_K_M y Q5_K_M, puede ejecutarse en portatiles con GPU de consumo integrandose en LM Studio, Jan u Ollama para asistencia offline sin envio de datos a la nube.
- Extraccion de informacion de documentos escaneados: la combinacion de vision y generacion de texto permite transcribir y resumir facturas, formularios o tickets en un pipeline local.
- Agentes con llamadas a herramientas: el soporte de function calling con `<tool_call>` permite construir agentes que consulten APIs, bases de datos o servicios internos y encadenen varios pasos.
- Generacion y revision de codigo en entornos con requisitos de privacidad: el modelo puede integrarse en editores o pipelines de CI/CD para sugerencias de codigo y explicaciones, ejecutandose en infraestructura propia.
- Analisis de imagenes para accesibilidad: descripcion automatica de imagenes y generacion de texto alternativo en aplicaciones web o herramientas de documentacion.
- Prototipado de investigacion en vision-lenguaje: util para experimentar con modelos multimodales de ~9B en entornos academicos con presupuesto de GPU limitado.

## Benchmarks y rendimiento

La model card hace referencia a una imagen de resultados de evaluacion del modelo base (`ornith_9b_eval.png`) copiada de `ornith-ai/Ornith-1.5-9B`, pero no se incluyen cifras numericas en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB para Q4_K_M, 6,5-7 GB para Q5_K_M y 7,5-8 GB para Q6_K, considerando los ~9,65B parametros y el overhead de contexto y del proyector multimodal (mmproj).
- GPU recomendadas: RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para uso en consumo; A100 o H100 para despliegue de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M; 12 GB o mas para Q5_K_M y Q6_K con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio esta etiquetado como compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-GGUF (este) | 9,65B | no disponible | Texto + imagen/video | MIT | GGUF en Hugging Face |
| Ornith-1.5-9B (base) | 9,65B | no disponible | Texto + imagen/video | MIT | Pesos originales en Hugging Face |
| Ornith-1.5-9B-i1-GGUF | 9,65B | no disponible | Texto + imagen/video | MIT | iQuants con iMatrix en Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M y Q5_K_M introduce perdida de precision respecto al modelo base; para tareas sensibles conviene validar con Q6_K o con los pesos originales.
- El corpus de calibracion esta orientado a chat, tool calling, codigo y matematicas; el rendimiento en dominios no cubiertos (por ejemplo, vision medica o tecnica especializada) puede degradarse tras la cuantizacion.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles y del chino (idiomas habituales en la familia Qwen) debe validarse empiricamente.
- Riesgo de alucinacion inherente a modelos de ~9B, especialmente en tareas de razonamiento largo o con contexto extenso.
- La longitud de contexto no esta documentada en la informacion disponible; debe consultarse la model card del modelo base antes de planificar despliegues con ventanas largas.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de calibracion pueden tener condiciones adicionales que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de calidad de las cuantizaciones.
- El soporte de video en la plantilla Jinja2 puede no estar implementado en todos los runtimes GGUF; verificar compatibilidad de llama.cpp y del fichero mmproj.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio iQuants: https://huggingface.co/ggufvault/Ornith-1.5-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/resolve/main/assets/ornith_9b_eval.png
