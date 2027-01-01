# ggufvault/Qwen3-4B-Base-GGUF

## Resumen

Qwen3-4B-Base-GGUF es una redistribucion en formato GGUF del modelo base Qwen/Qwen3-4B-Base, publicada por el usuario ggufvault. No se trata de un modelo entrenado desde cero, sino de una conversion cuantizada mediante llama.cpp del checkpoint original de Qwen, con parametros totales de 4.022.468.096 (aproximadamente 4,02 mil millones). El objetivo es facilitar el despliegue local en entornos sin GPU de gran capacidad, ofreciendo variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El modelo emplea la arquitectura Qwen3ForCausalLM con una ventana de contexto maxima de 32.768 tokens y una plantilla de chat ChatML con soporte para razonamiento (etiquetas think) y llamadas a herramientas. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo hace atractivo para integraciones en produccion.

Su relevancia actual reside en que permite ejecutar un modelo de 4B con contexto de 32K en hardware de consumo (por ejemplo, una RTX 4090 o incluso CPU con llama.cpp), manteniendo el formato de prompt y las capacidades conversacionales del Qwen3 original. El repositorio ocupa 13,3 GB e incluye cuantizaciones estaticas K-Quant calibradas con un corpus mixto (chat, tool calling, code y razonamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3ForCausalLM, un transformer decoder-only de 4,02 mil millones de parametros con una ventana de contexto de 32.768 tokens. La plantilla de chat es ChatML con soporte para etiquetas think (razonamiento) y tool calling mediante etiquetas XML `tool_call`. La plantilla Jinja2 se copia del modelo base Qwen/Qwen3-4B-Base y es compatible con `--jinja` en llama.cpp.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se proporcionan en la informacion disponible. Lo que si se documenta es el proceso de cuantizacion: se usaron cuantizaciones estaticas K-Quant mediante llama.cpp, calibradas con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus busca cubrir chat multi-turno, tool calling, matematicas con cadena de pensamiento y fragmentos de codigo.

## Capacidades

- Generacion de texto en formato conversacional con plantilla ChatML.
- Razonamiento y cadena de pensamiento mediante etiquetas think (soporte en la plantilla de chat).
- Soporte de tool calling / function calling con etiquetas `tool_call` y formato JSON.
- Capacidad de agentes multi-paso (la plantilla maneja multiples turnos de tool_response).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Matematicas y resolucion de problemas (corpus GSM8K usado en calibracion).
- Contexto largo de 32.768 tokens para conversaciones o documentos extensos.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, lo que permite mantener historiales largos y consultar bases de conocimiento extensas sin perder el hilo.
- Generacion de codigo en produccion: con soporte de tool calling y una plantilla ChatML, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o sugerir correcciones a partir de fragmentos de codigo.
- Asistente de documentacion tecnica: al soportar contexto de 32K, puede ingerir articulos, manuales o referencias completas y responder preguntas concretas sobre ellos, siendo util en herramientas de soporte interno.
- Agente de automatizacion con herramientas externas: la plantilla de chat incluye manejo de tool_response multi-paso, lo que permite encadenar llamadas a APIs (busqueda, calculo, consulta de bases de datos) en un bucle de agentes.
- Prototipado local de chatbots sin GPU dedicada: al estar en GGUF y con cuantizaciones Q4_K_M o Q5_K_M, puede ejecutarse en CPU con llama.cpp u Ollama, ideal para entornos de desarrollo sin acceso a GPUs.
- Analisis de texto con razonamiento: la plantilla soporta etiquetas think, por lo que puede usarse en tareas que requieren descomposicion en pasos (clasificacion compleja, extraccion estructurada, matematicas de nivel medio).
- Educacion y tutoria interactiva: su tamano compacto y contexto largo permiten mantener sesiones de aprendizaje con historial de preguntas y respuestas, ejecutandose en un portatil con cuantizacion Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni otras metricas comparativas para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion y tamano de 4,02B): Q8_0 aproximadamente 4,5-5 GB; Q6_K aproximadamente 3,5-4 GB; Q5_K_M aproximadamente 3-3,5 GB; Q4_K_M aproximadamente 2,5-3 GB (valores orientativos, no codificados en la informacion proporcionada).
- GPU recomendadas: para Q8_0, GPUs con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para Q4_K_M, GPUs con 4-6 GB (GTX 1650, RTX 3050) o incluso CPU con RAM suficiente.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes, usando cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (segun la model card).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-Base-GGUF | 4,02B | 32K | Apache 2.0 | GGUF | Cuantizacion de Qwen3-4B-Base |
| Qwen/Qwen3-4B-Base | 4,02B | 32K | Apache 2.0 | Safetensors | Modelo original sin cuantizar |
| ggufvault/Qwen3-4B-Base-i1-GGUF | no disponible | no disponible | no disponible | GGUF | Variante con iQuants (IQ4_NL, IQ4_XS, IQ3_M) mencionada en la model card |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion puede introducir degradacion adicional en tareas de precision, aunque no se cuantifica.
- Limitaciones de contexto o idioma: la ventana de 32.768 tokens es finita; los idiomas soportados no estan disponibles en la informacion proporcionada, por lo que no se puede garantizar un rendimiento multilingue equilibrado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de incluir aviso de licencia y atribucion.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M pueden reducir la calidad en tareas de codigo o matematicas; se recomienda validar con benchmarks propios. La plantilla de chat incluye etiquetas think, por lo que el parseo de respuestas debe manejar correctamente el contenido de razonamiento. El repositorio ocupa 13,3 GB, lo que implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante iQuants: https://huggingface.co/ggufvault/Qwen3-4B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion bartowski_v6: no disponible como enlace directo en la informacion proporcionada.
- Dataset OpenHermes-2.5: no disponible como enlace directo en la informacion proporcionada.
- Dataset GSM8K: no disponible como enlace directo en la informacion proporcionada.
- Dataset python_code_instructions_18k_alpaca: no disponible como enlace directo en la informacion proporcionada.
