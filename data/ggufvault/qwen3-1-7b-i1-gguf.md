# ggufvault/Qwen3-1.7B-i1-GGUF

## Resumen

Qwen3-1.7B-i1-GGUF es la version cuantizada a formato GGUF del modelo Qwen/Qwen3-1.7B, publicada por ggufvault. Se trata de una reedicion con cuantizacion no lineal de tipo IQ (en concreto IQ4_XS) generada con llama.cpp y calibrada mediante el metodo imatrix, pensada para ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de GPU dedicada.

El modelo original es un transformer causal de la familia Qwen3 con 2.031.739.904 parametros (2,03 B) y una ventana de contexto maxima de 40.960 tokens. Resuelve tareas de generacion de texto conversacional, razonamiento con modo de pensamiento, generacion de codigo y llamada a funciones, todo ello con licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos propios.

Su relevancia ahora radica en que permite desplegar un modelo conversacional de 2 B con contexto de 40 K en hardware de consumo, manteniendo la plantilla de chat ChatML de Qwen lista para modo "thinking" y para tool calling. El repositorio ocupa 1,4 GB y acumula 338 descargas desde su publicacion el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 2.031.739.904 (2,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (no lineal, con proteccion Q8_0 en tensores de salida y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only con atencion causal. La version publicada aqui no reentrena el modelo: aplica cuantizacion post-entrenamiento a pesos de tipo GGUF mediante llama.cpp, usando cuantizacion no lineal del grupo IQ (IQ4_XS) y protegiendo los tensores de salida y de embedding en Q8_0 para reducir la perdida de calidad. El perfil de cuantizacion se identifica como `kaggle_27b_q8` con corpus de referencia `bartowski_v6`.

La calibracion de la matriz de importancia (imatrix) se realizo sobre un corpus hibrido denominado GGUFVault v6, compuesto por Bartowski `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla cubre conversacion multiturno, llamada a funciones y herramientas, razonamiento matematico con cadena de pensamiento y fragmentos de codigo, de modo que los pesos cuantizados preservan mejor el comportamiento en esos dominios. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML de Qwen.
- Modo de razonamiento con etiquetas think, soportado por la plantilla Jinja2 embebida en el GGUF (requiere `--jinja` en llama.cpp).
- Llamada a funciones y herramientas (tool calling) mediante bloques `<tool_call>` con nombre y argumentos en JSON.
- Razonamiento multi-paso y encadenamiento de llamadas a herramientas, con gestion de respuestas `<tool_response>`.
- Generacion de codigo, incluyendo el dominio de Python presente en el corpus de calibracion.
- Razonamiento matematico basico y problemas de tipo GSM8K.
- Contexto largo de hasta 40.960 tokens para conversaciones y documentos extensos.
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidades de vision, audio y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener conversaciones multiturno con hasta 40.960 tokens de contexto, lo que permite recordar el historial completo de una sesion larga sin truncar mensajes previos.
- Agente de automatizacion con herramientas: gracias al soporte de tool calling con bloques `<tool_call>`, puede invocar funciones externas (consultas a bases de datos, APIs REST, calculadoras) y encadenar varias llamadas en una misma tarea.
- Generacion de codigo en entornos de desarrollo: su calibracion sobre instrucciones de Python y codigo lo hace adecuado para autocompletar funciones, generar tests o explicar fragmentos dentro de un IDE o un pipeline de CI/CD.
- Procesamiento de documentos largos: con 40 K de contexto puede resumir informes, extraer datos estructurados o responder preguntas sobre contratos y manuales tecnicos en una sola pasada.
- Chatbot de atencion al cliente en local: al ejecutarse con IQ4_XS en equipos de consumo, permite desplegar un asistente sin costes de API y sin enviar datos a terceros, algo relevante por privacidad.
- Prototipado rapido en investigacion: los archivos GGUF se cargan directamente en llama.cpp u Ollama, lo que facilita comparar prompts, plantillas y temperaturas sin infraestructura de servidor.
- Educacion y demos interactivas: el modelo cabe en portatiles y equipos sin GPU, de modo que se puede usar en aulas o talleres para mostrar tecnicas de prompting y modo de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion empleado (Bartowski v6 hibrido con chat, herramientas, codigo y cadena de pensamiento) y los parametros de muestreo por defecto (`temperature=0.6`, `top_p=0.95`, `top_k=20`), sin cifras de MMLU, HumanEval, GSM8K ni comparaciones.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 1,4 GB en cuantizacion IQ4_XS, por lo que la inferencia requiere del orden de 1,5 a 2 GB de memoria, mas el espacio para la cache KV segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; modelos como RTX 3050, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente.
- GPU de consumo: si, cabe en practicamente cualquier GPU consumer moderna y tambien en CPU con cuantizaciones de 4 bits, aunque el throughput sera menor.
- Opciones de despliegue: llama.cpp (con `--jinja` para la plantilla de chat), Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: la ventana de 40.960 tokens puede consumir memoria adicional significativa en la cache KV, especialmente con cuantizacion de cache desactivada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3-1.7B-i1-GGUF | 2,03 B | 40.960 | IQ4_XS (imatrix) | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B (original) | 2,03 B | 40.960 | pesos completos (safetensors) | apache-2.0 | Hugging Face |
| ggufvault/Qwen3-1.7B-GGUF | 2,03 B | 40.960 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | apache-2.0 | GGUF en Hugging Face |

Comparado con el modelo original, esta version no anade capacidades nuevas: reduce el tamano a 1,4 GB mediante IQ4_XS para facilitar el despliegue local. Frente a la variante GGUF estandar del mismo autor, la diferencia esta en el metodo de cuantizacion (imatrix no lineal frente a K-quants estaticos), orientado a conservar calidad en dominios de chat, codigo y herramientas. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Alucinacion: es un modelo de 2 B parametros, por lo que puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual o matematicas complejas.
- Cuantizacion: IQ4_XS introduce perdida de precision respecto a los pesos originales; para tareas sensibles a la exactitud conviene usar cuantizaciones mayores o el modelo original.
- Idiomas: la informacion disponible no detalla los idiomas soportados, aunque el modelo base pertenece a la familia Qwen; no se garantiza calidad uniforme fuera de ingles y chino.
- Contexto: aunque la ventana es de 40.960 tokens, el rendimiento puede degradarse en los extremos de la ventana y el consumo de memoria de la cache KV crece con la longitud.
- Plantilla de chat: el uso correcto de tool calling y del modo de razonamiento depende de aplicar la plantilla Jinja2 embebida (en llama.cpp, flag `--jinja`); una plantilla incorrecta provoca respuestas mal formateadas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3-1.7B y cualquier termino adicional del autor original.
- En produccion: al estar cuantizado para ejecucion local, el throughput en CPU puede ser bajo; para servicios con muchas peticiones concurrentes es preferible GPU o un runtime optimizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Lineage upstream: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Variante K-quants del mismo autor: https://huggingface.co/ggufvault/Qwen3-1.7B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
