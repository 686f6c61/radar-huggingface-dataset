# ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF

## Resumen

Qwen3.5-0.8B-weight-space-programming-GGUF es la version cuantizada en formato GGUF del modelo RikiyaT/Qwen3.5-0.8B-weight-space-programming, un ajuste fino de Qwen/Qwen3.5-0.8B orientado a tareas de programacion en espacio de pesos (weight-space programming). La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp con el metodo de K-Quants estaticos, generando variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M listas para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 873 millones de parametros (772.845.888 segun los metadatos del Hub) y arquitectura Qwen3_5ForConditionalGeneration, lo que indica un modelo multimodal con capacidad de vision e image-text-to-text. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de desarrollo.

Su relevancia actual radica en combinar un tamano muy reducido (sub-1000M) con capacidades multimodales y de tool calling, lo que permite ejecutarlo en hardware de consumo con requisitos de memoria muy bajos, algo util para prototipado rapido, entornos con recursos limitados y despliegues en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con vision) |
| Parametros totales | 873M (772.845.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, una arquitectura transformer multimodal que procesa entradas de texto e imagen (pipeline image-text-to-text). El repositorio GGUF incluye ficheros mmproj para el proyector de vision, lo que confirma el soporte multimodal. El modelo base es un ajuste fino de Qwen/Qwen3.5-0.8B realizado por RikiyaT, especializado en weight-space programming, una tecnica que implica manipular o programar directamente los pesos de la red en lugar de solo el texto de entrada.

La cuantizacion se ha realizado con llama.cpp mediante K-Quants estaticos. El corpus de calibracion empleado es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, una mezcla estratificada multidominio que cubre chat multiturno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML de Qwen, lista para modo thinking (etiquetas think).
- Capacidad multimodal de vision: procesamiento de imagenes y texto (image-text-to-text), con ficheros mmproj para el proyector visual.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON.
- Soporte de conversaciones multiturno con system prompt, user y assistant.
- Razonamiento con cadena de pensamiento (el corpus de calibracion incluye GSM8K y CoT).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con los principales runtimes GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente de codigo local en portatil: con 873M de parametros y cuantizacion Q4_K_M, el modelo cabe en equipos con 8 GB de RAM o menos, permitiendo autocompletado y explicacion de codigo sin conexion a la nube.
- Atencion al cliente automatizada en el borde: el soporte de tool calling y ChatML permite construir agentes conversacionales que invocan funciones (consultas a bases de datos, APIs) en entornos con recursos limitados.
- Prototipado rapido de pipelines multimodales: la capacidad image-text-to-text permite validar flujos de vision (descripcion de imagenes, extraccion de informacion de capturas) antes de escalar a modelos mayores.
- Analisis de documentos con imagenes en entornos sin GPU: al ser un modelo pequeno y cuantizable, puede ejecutarse en CPU con llama.cpp para tareas de extraccion de texto de imagenes y resumenes.
- Generacion de codigo asistida en CI/CD: el soporte de function calling y el formato ChatML permiten integrarlo en scripts de automatizacion para generar tests o explicaciones de cambios.
- Educacion y demostraciones de weight-space programming: al ser un ajuste fino especifico de esta tecnica, sirve para experimentar con manipulacion de pesos y comparar comportamiento frente al modelo base Qwen3.5-0.8B.
- Despliegue en dispositivos de borde (edge computing): el bajo consumo de memoria de las variantes Q4_K_M y Q5_K_M lo hace adecuado para Raspberry Pi, mini-PCs y entornos embebidos con Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9-1,0 GB para Q8_0; 0,7-0,8 GB para Q6_K; 0,6-0,7 GB para Q5_K_M; 0,5-0,6 GB para Q4_K_M (estimacion a partir de 873M de parametros; incluye overhead de contexto).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en GPUs de gama baja e integradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja con soporte `--jinja` y ficheros mmproj para vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-weight-space-programming-GGUF (este) | 873M | no disponible | Si (vision) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | Si (vision) | Apache 2.0 | HF |
| RikiyaT/Qwen3.5-0.8B-weight-space-programming | ~0,8B | no disponible | Si (vision) | Apache 2.0 | Safetensors en HF |
| Modelos sub-1B de la familia Qwen3 (Qwen3-0.6B) | ~0,6B | no disponible | no disponible | Apache 2.0 | HF |

La comparativa se limita a la familia Qwen3.5 y al modelo base, ya que no se dispone de datos de benchmarks ni de contexto para comparar con alternativas de otros fabricantes. La ventaja principal de esta ficha es la disponibilidad en GGUF con multiples cuantizaciones para despliegue local.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-0.8B hereda los sesgos del modelo base y del corpus de ajuste fino.
- Riesgo de alucinacion: elevado en modelos de menos de 1000M de parametros, especialmente en tareas de razonamiento complejo y generacion de codigo extenso.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base y el ajuste fino deben cumplir tambien sus respectivas licencias.
- Caveat para produccion: el modelo es un ajuste fino especifico de weight-space programming; su comportamiento fuera de ese dominio puede degradarse respecto al modelo base. Verificar la calidad de las cuantizaciones Q4_K_M y Q5_K_M en tareas criticas, ya que las K-Quants estaticas pueden introducir perdida de precision en modelos pequenos.
- El repositorio tiene 0 likes y 2089 descargas, lo que sugiere una validacion comunitaria limitada; no se han publicado benchmarks que respalden el rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF
- Modelo base (ajuste fino): https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variantes iQuant: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
