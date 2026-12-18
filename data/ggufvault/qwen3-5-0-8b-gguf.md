# ggufvault/Qwen3.5-0.8B-GGUF

## Resumen

Qwen3.5-0.8B-GGUF es la version cuantizada en formato GGUF del modelo Qwen3.5-0.8B, publicado por el usuario ggufvault. Se trata de una conversion de los pesos originales de Qwen (Alibaba) a ficheros compatibles con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con el objetivo de facilitar la ejecucion local del modelo en hardware modesto. El modelo base es multimodal (pipeline image-text-to-text) y esta orientado a conversacion, con soporte de plantilla ChatML y de llamadas a herramientas.

El modelo cuenta con aproximadamente 773 millones de parametros segun los metadatos del Hub (873M segun la model card del cuantizador) y se distribuye bajo licencia Apache 2.0. La relevancia de esta version radica en que permite ejecutar un modelo conversacional multimodal de menos de mil millones de parametros en equipos de consumo, algo poco habitual en modelos con capacidad de vision. El repositorio incluye ficheros en cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M, ademas de un fichero mmproj para el codificador visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 772.845.888 (metadatos Hub); 873M segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Qwen3_5ForConditionalGeneration, una arquitectura de transformer multimodal que combina un modelo de lenguaje con un codificador visual (mmproj en el formato GGUF). El pipeline declarado es image-text-to-text, lo que indica que acepta imagenes y texto como entrada y genera texto. La plantilla de chat es ChatML con soporte de etiquetas think, copiada del modelo original Qwen/Qwen3.5-0.8B.

La cuantizacion se ha realizado con llama.cpp mediante cuantizacion estatica. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). Este corpus mezcla chat multi-turno, llamadas a funciones, razonamiento matematico y codigo. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes (pipeline image-text-to-text) mediante el fichero mmproj.
- Soporte de tool calling / function calling con formato `<tool_call>` y `<function=...>`.
- Plantilla Jinja2 con soporte de imagenes y videos en el contenido de los mensajes.
- Modo de razonamiento (thinking) mediante etiquetas think en la plantilla de chat.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Generacion de codigo y matematicas: el corpus de calibracion incluye datos de codigo y GSM8K, pero no se confirma capacitad especifica.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno en equipos de consumo gracias a su tamano reducido (menos de 1.000 millones de parametros) y a las cuantizaciones Q4_K_M y Q5_K_M, que reducen el uso de memoria.
- Descripcion y analisis de imagenes en local: con el fichero mmproj, el modelo puede recibir imagenes y responder preguntas sobre ellas sin enviar datos a servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Automatizacion con llamadas a herramientas: el formato de tool calling permite integrar el modelo en agentes que invocan funciones externas (APIs, bases de datos) en flujos de automatizacion.
- Prototipado rapido en entornos de desarrollo: al ser compatible con Ollama, llama.cpp y LM Studio, se puede desplegar en portatiles para probar ideas de aplicaciones conversacionales antes de escalar a modelos mayores.
- Educacion y demostraciones: su tamano permite ejecutarlo en aulas o talleres con hardware basico, facilitando la ensenanza de conceptos de inferencia local y cuantizacion.
- Asistencia en tareas de codigo y matematicas basicas: el modelo fue calibrado con datos de codigo y GSM8K, por lo que puede servir como asistente auxiliar en tareas sencillas, aunque sin garantias de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta eval-results, pero no incluye tablas ni cifras concretas de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q4_K_M, 0,6 GB en Q5_K_M, 0,7 GB en Q6_K y 0,9 GB en Q8_0, mas el codificador visual (mmproj) y el contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe en GTX 1650, RTX 3050, RTX 4060 y superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna y en muchos portatiles.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-GGUF (este) | ~773M-873M | no disponible | Si (image-text-to-text) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~773M-873M | no disponible | Si | Apache 2.0 | Pesos originales en Hugging Face |
| ggufvault/Qwen3.5-0.8B-i1-GGUF | ~773M-873M | no disponible | Si | Apache 2.0 | GGUF con iQuants en Hugging Face |

No se dispone de datos de rendimiento para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo pequeno, es probable que presente sesgos heredados del modelo base, pero no se documentan.
- Riesgo de alucinacion: elevado en modelos de menos de mil millones de parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se puede garantizar un buen rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen/Qwen3.5-0.8B.
- Caveats para produccion: la cuantizacion introduce perdida de precision respecto a los pesos originales; el fichero mmproj es necesario para las capacidades de vision; la plantilla de chat requiere `--jinja` en llama.cpp para funcionar correctamente.
- El modelo es una conversion de terceros (ggufvault), no una publicacion oficial de Qwen; la calidad de la cuantizacion depende del proceso de calibracion descrito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio i1-GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
