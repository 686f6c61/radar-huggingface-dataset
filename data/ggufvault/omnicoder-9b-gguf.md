# ggufvault/OmniCoder-9B-GGUF

## Resumen

OmniCoder-9B-GGUF es la version cuantizada en formato GGUF del modelo Tesslate/OmniCoder-9B, un modelo multimodal de tipo image-text-to-text derivado de la linea Qwen3.5-9B. Lo publica el usuario ggufvault, que actua como cuantizador, no como autor original del modelo base. El modelo combina capacidades de generacion de codigo, razonamiento y agentes con soporte de vision, lo que permite procesar imagenes y texto de forma conjunta.

Con 8.953.803.264 parametros (aproximadamente 9,41B segun la model card del cuantizador) y arquitectura Qwen3_5ForConditionalGeneration, el modelo se presenta como una opcion de despliegue local para tareas de programacion asistida, agentes con tool calling y analisis de imagenes. La cuantizacion estatica en GGUF (Q8_0, Q6_K, Q5_K_M y Q4_K_M) permite ejecutarlo en llama.cpp, Ollama, LM Studio y otros runtimes compatibles, reduciendo los requisitos de VRAM frente al modelo original en precision completa.

Es relevante ahora porque combina dos demandas crecientes en el ecosistema open source: modelos de codigo con capacidad de agente y modelos multimodales, todo bajo licencia Apache 2.0, lo que facilita su uso comercial. El repositorio incluye tambien archivos mmproj para el componente de vision y una plantilla de chat ChatML compatible con el modo thinking y con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, familia Qwen3.5) |
| Parametros totales | 8.953.803.264 (aprox. 9,41B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivos mmproj para vision) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3_5ForConditionalGeneration, un transformer multimodal de la familia Qwen3.5, con un componente de vision acoplado mediante proyector (mmproj en el formato GGUF). El modelo base Tesslate/OmniCoder-9B procede de Qwen/Qwen3.5-9B y ha sido sometido a un proceso de SFT (supervised fine-tuning) orientado a codigo y agentes, segun las etiquetas del repositorio. La plantilla de chat es ChatML, compatible con el modo thinking y con tool calling, e incluye tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`).

La cuantizacion la realiza ggufvault con llama.cpp mediante cuantizacion estatica. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico (gsm8k) y codigo (python_code_instructions_18k_alpaca), con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Generacion y asistencia de codigo, con SFT especifico para tareas de programacion.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` y la plantilla ChatML con bloque `<tools>`.
- Capacidad de agente y razonamiento multi-paso, con plantilla preparada para modo thinking.
- Capacidades multimodales de vision: procesamiento de imagenes (image-text-to-text) y soporte de video en la plantilla de chat.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- Compatibilidad con inferencia local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar y revisar codigo en entornos sin conexion a la nube, cuantizado en Q4_K_M o Q5_K_M para caber en GPU de consumo, con soporte de chat multi-turno e instrucciones largas.
- Agentes de desarrollo con tool calling: integrable en pipelines donde el modelo llama a funciones (ejecucion de comandos, acceso a APIs, consultas a repositorios) gracias al formato `<tool_call>` y a la plantilla ChatML con bloque de herramientas.
- Revision de capturas de pantalla y diagramas: al ser image-text-to-text, puede analizar imagenes de interfaces, diagramas de arquitectura o errores en pantalla y responder con explicaciones o parches de codigo.
- Automatizacion de atencion al cliente tecnica: gestion de conversaciones multi-turno con contexto de codigo y documentacion, desplegado en Ollama o LM Studio para evitar costes de API.
- Generacion de tests y documentacion: a partir de fragmentos de codigo o de imagenes de especificaciones, el modelo puede producir pruebas unitarias y documentacion tecnica.
- Prototipado de agentes de investigacion: combinacion de vision y razonamiento matematico (se reportan resultados en AIME 2025) para tareas de analisis de datos y resolucion de problemas en local.
- Despliegue en estaciones de trabajo con GPU consumer: al ofrecer cuantizaciones Q4_K_M y Q5_K_M, es adecuado para entornos de desarrollo individuales sin infraestructura de servidor.

## Benchmarks y rendimiento

Los unicos datos de benchmarks disponibles provienen del modelo base Tesslate/OmniCoder-9B, copiados en la model card del cuantizador:

| Benchmark | Score |
|---|---:|
| AIME 2025 (pass@5) | 90 |
| AIME 2025 (pass@1) | 83.8 |
| AIME 2025 (pass@3) | 86.4 |
| AIME 2025 (pass rate) | 28.1 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible, ni datos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~9,4B en GGUF, Q4_K_M suele rondar 5-6 GB, Q5_K_M 6-7 GB, Q6_K 7-8 GB y Q8_0 9-10 GB, mas el componente mmproj para vision.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPU consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) en cuantizaciones Q4_K_M y Q5_K_M, y en A100/H100 para Q8_0 con mayor margen.
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M y Q5_K_M segun el tamano estimado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (segun la model card); el repositorio incluye archivos mmproj para el componente de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OmniCoder-9B-GGUF (este) | ~9,41B | no disponible | apache-2.0 | GGUF en HF (ggufvault) | Multimodal, cuantizado, tool calling |
| Tesslate/OmniCoder-9B | ~9,41B | no disponible | apache-2.0 | Pesos originales en HF | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | HF | Linea upstream del modelo |
| ggufvault/OmniCoder-9B-i1-GGUF | ~9,41B | no disponible | apache-2.0 | GGUF en HF | Variante con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado principalmente en ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: presente como en cualquier LLM; no se han publicado evaluaciones especificas de fidelidad para esta version cuantizada.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Tesslate/OmniCoder-9B y de Qwen3.5-9B por si anaden terminos adicionales.
- Caveats para produccion: la cuantizacion puede introducir perdida de calidad frente al modelo original, especialmente en Q4_K_M; la model card no reporta evaluaciones de la version cuantizada. El repositorio ocupa 32,0 GB, por lo que conviene descargar solo los archivos necesarios. La plantilla de chat debe usarse con `--jinja` para el soporte completo de tool calling y vision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OmniCoder-9B-GGUF
- Modelo base: https://huggingface.co/Tesslate/OmniCoder-9B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante iQuant: https://huggingface.co/ggufvault/OmniCoder-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
