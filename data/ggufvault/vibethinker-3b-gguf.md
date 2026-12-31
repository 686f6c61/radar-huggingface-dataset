# ggufvault/VibeThinker-3B-GGUF

## Resumen

VibeThinker-3B-GGUF es la distribucion cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-3B, publicada por el usuario ggufvault. Se trata de un modelo de 3,09 mil millones de parametros con arquitectura Qwen2ForCausalLM, especializado en razonamiento matematico, generacion de codigo y tareas de tipo GPQA, y derivado de la estirpe Qwen/Qwen2.5-Coder-3B. El repositorio ofrece pesos estaticos K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de GPU de gama alta.

El valor practico de esta publicacion reside en que empaqueta el modelo original en cuantizaciones de bajo peso con una plantilla de chat ChatML compatible con tool calling y un corpus de calibracion hibrido que mezcla chat multi-turno, llamadas a funciones, cadenas de razonamiento y codigo. Con una ventana de contexto de 131.072 tokens y licencia MIT, el modelo resulta adecuado para despliegues locales en equipos de consumo, prototipado de agentes y pipelines de generacion de codigo con coste de inferencia reducido.

La relevancia actual del modelo estriba en su relacion tamano-rendimiento: un modelo de 3B con contexto de 128K, soporte de etiquetas think para razonamiento explicito y cuantizaciones que caben en tarjetas graficas de 6-8 GB de VRAM. En el momento de la publicacion acumula 3.376 descargas y el repositorio ocupa 10,2 GB en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edicion estatica); IQ4_NL, IQ4_XS, IQ3_M en el repositorio i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat ChatML embebida en tokenizer.chat_template |
| Modelo base | WeiboAI/VibeThinker-3B |
| Linea de ascendencia | Qwen/Qwen2.5-Coder-3B |
| Plantilla de chat | ChatML (2.426 caracteres, compatible con --jinja) |
| Tokens de parada | <|im_end|>, <|im_start|> |
| Repositorio | ggufvault/VibeThinker-3B-GGUF (10,2 GB) |
| Descargas | 3.376 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2ForCausalLM: un transformer decoder-only de 3,09B de parametros con atencion completa y soporte de contexto extendido hasta 131.072 tokens. No se trata de un modelo MoE ni de una arquitectura hibrida o SSM, sino de un transformer denso convencional derivado de la estirpe Qwen2.5-Coder-3B, sobre el que WeiboAI aplico un proceso de entrenamiento de razonamiento y ajuste instructivo orientado a matematicas, codigo y preguntas de tipo GPQA.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO en el modelo original. Lo que si documenta la model card es el proceso de cuantizacion: los pesos se convirtieron con llama.cpp mediante K-Quants estaticos, calibrados con el corpus bartowski_v6 (GGUFVault v6 Hybrid), que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La calibracion empleo --chunks 40 y --chunk 512, aproximadamente 20.480 tokens de calibracion, lo que explica la mezcla deliberada de chat, tool calling, razonamiento matematico y codigo en los cuantos.

Como innovacion tecnica destacable, el paquete GGUF incluye una plantilla Jinja2 completa para ChatML con soporte nativo de tool calling y tool responses, asi como etiquetas think para razonamiento explicito. La model card indica que la plantilla esta lista para --jinja y que los archivos son compatibles con Ollama, LM Studio, Jan y Open WebUI.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML multi-turno.
- Razonamiento explicito mediante etiquetas think, orientado a problemas de matematicas y cadenas de pensamiento.
- Generacion y comprension de codigo, heredada de la linea Qwen2.5-Coder-3B.
- Resolucion de preguntas de tipo GPQA (razonamiento cientifico de nivel avanzado).
- Tool calling y function calling con formato JSON dentro de etiquetas tool_call y tool_response.
- Soporte de agentes y razonamiento multi-paso mediante el protocolo de tool calls y respuestas de herramientas.
- Instrucciones y seguimiento conversacional (instruction-following) en ingles.
- Contexto extendido de 131.072 tokens para documentos largos y conversaciones extensas.
- Despliegue portable en multiples runtimes: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente de programacion local: el modelo genera y explica codigo en ingles con 128K de contexto, suficiente para mantener ficheros completos y conversaciones de refactorizacion en el IDE sin enviar datos a la nube.
- Agente de automatizacion con tool calling: gracias a la plantilla ChatML embebida y al soporte de etiquetas tool_call, puede invocar funciones JSON en pipelines de orquestacion local (Ollama, Open WebUI) para tareas como consultas a bases de datos o ejecucion de comandos.
- Tutor de matematicas paso a paso: el modelo usa etiquetas think para desplegar cadenas de razonamiento y explicar la resolucion de problemas de aritmetica y algebra, adecuado para plataformas educativas self-hosted.
- Clasificacion y resolucion de preguntas cientificas: su entrenamiento orientado a GPQA permite usarlo como filtro o asistente en tareas de QA tecnico en dominios como fisica y biologia.
- Generacion de codigo en CI/CD: al ser desplegable con llama.cpp u Ollama en servidores sin GPU dedicada, puede integrarse en pipelines de revision automatica o generacion de tests sin coste de API.
- Prototipado de chatbots con contexto largo: la ventana de 128K tokens permite cargar manuales tecnicos o transcripciones extensas como contexto de sistema en un asistente interno.
- Experimentacion de investigacion en razonamiento: los Cuantos Q4_K_M y Q5_K_M permiten ejecutar ablaciones de razonamiento en una sola GPU de consumo, util para estudiar comportamientos con y sin etiquetas think.
- Despliegue en entornos air-gapped: la licencia MIT y el formato GGUF facilitan el empaquetado en redes aisladas donde no se permite acceso a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye cifras de MMLU, HumanEval, GSM8K ni GPQA, ni comparaciones numericas con otros modelos. Tampoco se documentan mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q8_0 aproximadamente 3,5-4 GB; Q6_K aproximadamente 3-3,5 GB; Q5_K_M aproximadamente 2,5-3 GB; Q4_K_M aproximadamente 2-2,5 GB (estimaciones orientativas calculadas a partir de 3,09B parametros; no figuran en la model card).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 2060, RTX 3060 6GB, RTX 4060) para cuantos Q4_K_M y Q5_K_M; 8 GB o mas (RTX 3070, RTX 4060 Ti, RTX 4070) para Q8_0 con contexto amplio; A100, H100 o L40S no son necesarias pero permiten contexto de 128K completo con mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB de VRAM con las cuantizaciones mas bajas; tambien es viable en CPU (AVX2) con llama.cpp y en Apple Silicon con Metal.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y cualquier runtime compatible con GGUF. El repositorio indica compatibilidad con endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VibeThinker-3B-GGUF | 3,09B | 131.072 | Razonamiento, matematicas, codigo, GPQA | MIT | GGUF (Q8_0 a Q4_K_M) en ggufvault |
| Qwen2.5-Coder-3B | no disponible en la informacion | no disponible en la informacion | Codigo | no disponible en la informacion | no disponible en la informacion |
| Resto de alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica referencia comparativa explícita en la informacion es Qwen/Qwen2.5-Coder-3B, del que VibeThinker-3B deriva, pero la busqueda no aporta sus cifras de parametros, contexto, rendimiento ni licencia, por lo que no se puede establecer una comparacion cuantitativa fiable. No se dispone de datos de benchmarks para comparar el rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles: la model card declara exclusivamente el idioma en, por lo que no debe esperarse un rendimiento fiable en castellano sin evaluacion previa.
- El modelo base Qwen2.5-Coder-3B y su ajuste por WeiboAI no documentan en la informacion disponible sesgos especificos; al ser un modelo pequeno, se espera riesgo de alucinacion en preguntas fuera de su dominio y en knowledge factual.
- Contexto de 128K en un modelo de 3B: aunque la ventana maxima es de 131.072 tokens, los modelos de este tamano suelen degradar su atencion efectiva a contextos muy largos; conviene validar calidad en usos con mas de 16K-32K tokens.
- Las etiquetas think implican modos de razonamiento explicito: en produccion debe gestionarse la longitud de salida para evitar costes de generacion elevados y respuestas que expongan el razonamiento interno al usuario final.
- Al ser una cuantizacion K-Quant estatica, los cuantos Q4_K_M pueden reducir la precision en tareas de matematicas finas; para evaluaciones sensibles se recomienda Q8_0 o el repositorio i1-GGUF con iQuants.
- La licencia MIT permite uso comercial sin restricciones, pero es una licencia del repositorio de cuantizacion; conviene verificar la licencia del modelo base WeiboAI/VibeThinker-3B antes de un despliegue comercial.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que cualquier afirmacion de rendimiento frente a otros modelos debe validarse mediante evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-3B-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Repositorio de iQuants: https://huggingface.co/ggufvault/VibeThinker-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Linea de ascendencia: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
