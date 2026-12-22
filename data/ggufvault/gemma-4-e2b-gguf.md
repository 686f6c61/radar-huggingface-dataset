# ggufvault/gemma-4-E2B-GGUF

## Resumen

Gemma-4-E2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal google/gemma-4-E2B, publicada por el usuario ggufvault. Se trata de un modelo de tipo image-text-to-text (acepta imagen y texto como entrada y genera texto) con arquitectura Gemma4ForConditionalGeneration y 5,12 mil millones de parametros segun la model card (los metadatos del Hub reportan 4.647.450.147 parametros de pesos completos). La cuantizacion se ha realizado con llama.cpp e incluye proyector multimodal mmproj, lo que permite ejecutar inferencia vision-lenguaje en local.

El modelo resuelve el problema de desplegar un modelo multimodal de ~5B en hardware de consumo, ofreciendo cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) que reducen el peso a entre 4,09 GB y 4,96 GB, con requisitos de VRAM/RAM de entre ~5,0 GB y ~6,1 GB. Es relevante ahora porque permite ejecutar un modelo de vision y texto en GPUs consumer de 8 GB o en CPU con llama.cpp, Ollama, LM Studio o Jan, sin depender de infraestructura en la nube.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial. El repositorio ocupa 17,9 GB e incluye los distintos archivos GGUF y el proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 5,12B segun model card; 4.647.450.147 en metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el Modelfile de ejemplo usa num_ctx 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con mmproj para vision |

## Arquitectura y entrenamiento

La arquitectura es Gemma4ForConditionalGeneration, un modelo multimodal que combina un codificador de vision con un modelo de lenguaje transformer para tareas image-text-to-text. El repositorio no detalla la composicion interna (numero de capas, dimensiones, tipo de atencion) ni el proceso de entrenamiento del modelo base google/gemma-4-E2B; esa informacion no esta disponible en la model card proporcionada.

Lo que si se documenta es el proceso de cuantizacion: se han generado cuantizaciones estaticas GGUF con llama.cpp usando un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought). La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parametros de calibracion --chunks 40 y --chunk 512 (~20.480 tokens de calibracion). El formato de prompt es el formato de turnos de Gemma 4, con tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto como entrada (pipeline image-text-to-text) y genera texto.
- Razonamiento y matematicas: el corpus de calibracion incluye gsm8k, lo que sugiere soporte para razonamiento matematico de cadena de pensamiento.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python.
- Tool calling / function calling: la model card menciona soporte nativo de tool calling al habilitar --jinja en llama-server, y el corpus de calibracion incluye datos de function/tool calling.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision: si, mediante el proyector multimodal mmproj incluido en el repositorio.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de productos) gracias a su soporte image-text-to-text, integrándose en un backend llama-server con API compatible con OpenAI.
- Analisis de documentos e imagenes en local: procesar capturas de pantalla, diagramas o fotos para extraer texto y responder preguntas, ejecutando el modelo con llama-mtmd-cli y el proyector mmproj sin enviar datos a la nube.
- Asistente de codigo en IDE: con cuantizacion Q4_K_M (~4,09 GB) cabe en GPUs consumer de 8 GB y puede servir como asistente local de codigo con tool calling nativo via --jinja.
- Razonamiento matematico asistido: el modelo se calibro con gsm8k, por lo que es adecuado para resolver problemas aritmeticos paso a paso en un entorno local con Ollama o LM Studio.
- Prototipado de agentes multi-paso: el soporte de tool calling y el formato de turnos Gemma 4 permiten construir agentes que encadenan llamadas a funciones en pipelines de automatizacion.
- Despliegue en estaciones de trabajo sin GPU dedicada: con cuantizacion Q4_K_M (~5,0 GB de RAM minima), el modelo puede ejecutarse en CPU con llama.cpp u Ollama, util para entornos de desarrollo o pruebas.
- Integracion en Open WebUI: mediante conexion OpenAI-compatible a llama-server, el modelo puede usarse como backend de un chat web interno con capacidad de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion (datos de la model card):
  - Q8_0: 4,96 GB de pesos, ~6,1 GB minimos de VRAM/RAM.
  - Q6_K: 4,51 GB de pesos, ~5,5 GB minimos.
  - Q5_K_M: 4,29 GB de pesos, ~5,2 GB minimos.
  - Q4_K_M: 4,09 GB de pesos, ~5,0 GB minimos (recomendado como equilibrio calidad/velocidad).
- GPU recomendadas: no se especifican modelos concretos en la informacion; por el tamano (~5-6 GB) cabe en GPUs consumer de 8 GB o superiores (por ejemplo, RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, RTX 4090), asi como en A100/H100 si se busca mayor throughput.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_M a Q8_0 en tarjetas de 8 GB o mas.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli, llama-server), Ollama, LM Studio, Jan, Open WebUI (via API OpenAI-compatible), llama-swap.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-GGUF | 5,12B (model card) / 4,65B (metadatos) | no disponible | apache-2.0 | GGUF + mmproj | Cuantizacion multimodal de google/gemma-4-E2B |
| google/gemma-4-E2B | no disponible | no disponible | apache-2.0 | safetensors (base) | Modelo base original en transformers |
| ggufvault/gemma-4-E2B-i1-GGUF | mismo base | no disponible | apache-2.0 | GGUF (iQuants) | Variante con cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo derivado de Gemma 4, hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como todo modelo generativo de ~5B, puede producir contenido incorrecto, especialmente en tareas de vision o matematicas complejas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el ejemplo de Modelfile usa num_ctx 8192, pero no confirma el maximo real. Los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base google/gemma-4-E2B (la model card declara apache-2.0 para el repositorio cuantizado).
- Caveats para produccion: las cuantizaciones K-quant introducen perdida de precision respecto a BF16; la model card indica que Q8_0 es practicamente indistinguible de BF16, pero no aporta metricas. El soporte de tool calling requiere habilitar --jinja en llama-server. Los archivos pueden estar divididos en shards (00001-of-0000N) y debe pasarse solo el primer shard al runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de cuantizaciones iQuant: https://huggingface.co/ggufvault/gemma-4-E2B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
