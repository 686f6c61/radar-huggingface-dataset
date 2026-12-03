# kjarni-ai/Llama-3.1-8B-Instruct

## Resumen

Llama-3.1-8B-Instruct (Kjarni) es un rehosting sin modificaciones del modelo Meta Llama 3.1 8B Instruct, publicado por kjarni-ai en Hugging Face. No se trata de un fine-tuning ni de una variante entrenada por el autor: los pesos son idénticos byte a byte al checkpoint oficial de Meta en la revisión `0e9e39f249a16976918f6564b8830bc894c89659`, salvo el README y un fichero NOTICE. Su razón de ser es distributiva: permitir que el runtime nativo Kjarni descargue el modelo sin requerir cuenta ni token de Hugging Face.

El modelo subyacente es un transformer decoder-only denso de 8.030.261.248 parámetros (unos 8 B), ajustado por instrucciones y optimizado para diálogo multilingüe. Soporta una ventana de contexto de hasta 128.000 tokens y cubre oficialmente ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés. Es relevante para desarrolladores que quieran ejecutar un modelo de chat de 8 B en local mediante una biblioteca nativa (Rust, Python, C#, C++, Go) sin pila Python ni servicio en la nube.

La ficha describe el modelo efectivo (Llama 3.1 8B Instruct) y las particularidades de este rehosting: formato de pesos, licencia heredada y opciones de cuantización que ofrece el runtime Kjarni.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 (8 B) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Pesos originales en safetensors (BF16); 4-bit GGUF vía runtime Kjarni, procedente de bartowski/Llama-3.1-8B-Instruct-GGUF |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy de Meta) |
| Formato de pesos | safetensors (repo de 16,1 GB); GGUF 4-bit como opción de descarga en Kjarni |
| Parametros activos | no aplica (modelo denso) |
| Libreria / runtime | kjarni (0.8.3 o superior) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Pipeline | text-generation |
| Descargas | 146 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de 128.256 entradas, entrenado por Meta y publicado en julio de 2024. El ajuste por instrucciones incluye fases de SFT y RLHF con preferencias humanas, orientadas a conversación y seguimiento de instrucciones. El modelo lee hasta 128.000 tokens de contexto.

Este repositorio no aporta cambios de arquitectura, datos ni entrenamiento: es una copia exacta del checkpoint oficial. La única diferencia operativa es el empaquetado para el runtime Kjarni, que permite cargar los safetensors en GPU o, con cuantización 4-bit GGUF, en CPU. Para detalles de dataset, número de tokens de entrenamiento y evaluaciones de seguridad, la model card remite a la ficha oficial de Meta.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones en lenguaje natural.
- Razonamiento general, resúmenes, redacción y respuesta a preguntas.
- Generación y explicación de código en lenguajes habituales.
- Capacidades multilingües en los ocho idiomas soportados oficialmente (en, de, fr, it, pt, hi, es, th).
- Manejo de contextos largos de hasta 128.000 tokens (documentos extensos, historiales largos).
- Ejecución local mediante biblioteca nativa en Rust, Python, C#, C++ y Go, con CLI incluida.
- Modo GPU (`--gpu` / `device="gpu"`) y modo cuantizado 4-bit (`--gguf` / `quantized=True`) para CPU.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente en la información disponible.
- Visión y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Asistente de chat local sin dependencia de la nube: el modelo se ejecuta con el runtime Kjarni en la máquina del usuario, útil en entornos con requisitos de privacidad o sin acceso a APIs externas.
- Procesamiento de documentos largos: con 128.000 tokens de contexto se pueden resumir contratos, informes o hilos de correo completos en una sola pasada.
- Generación de código en herramientas de desarrollo: el modelo produce y explica fragmentos de código; se puede invocar desde scripts en Python, Go o Rust mediante la API de Kjarni.
- Atención al cliente automatizada: conversaciones multi-turno en español, inglés, alemán, francés, italiano, portugués, hindi o tailandés con historial largo dentro de la ventana de contexto.
- Traducción y localización entre los ocho idiomas soportados, especialmente en pares con el inglés como pivote.
- Prototipado rápido en CLI: la instalación de una línea y el comando `kjarni chat -m llama3.1-8b-instruct` permiten probar prompts sin escribir código.
- Integración en aplicaciones de escritorio o embebidas: los bindings de C#, C++ y Go permiten incorporar el chat a aplicaciones nativas sin runtime Python.
- Ejecución en CPU con cuantización 4-bit: despliegue en portátiles o servidores sin GPU para tareas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este repositorio. Al ser una copia idéntica del checkpoint oficial, los resultados aplicables son los de meta-llama/Llama-3.1-8B-Instruct, que la model card remite a la ficha de Meta; no se reproducen aquí porque no se han proporcionado cifras verificables en la información disponible.

## Requisitos de hardware

- Pesos completos en safetensors: 16,1 GB en disco; en BF16 requieren aproximadamente 16 GB de VRAM solo para pesos, más memoria para el contexto KV (crece con la longitud de contexto, hasta 128.000 tokens).
- Cuantización 4-bit GGUF: reduce el peso a una fracción del original; según la model card, genera más rápido en CPU y permite ejecución sin GPU.
- GPU recomendadas para pesos completos: A100, H100 o GPUs consumer con 24 GB o más (RTX 3090, RTX 4090) para contextos moderados; contextos muy largos exigen más memoria.
- GPU consumer: el modelo en 4-bit puede caber en GPUs de 8-12 GB; en BF16 requiere al menos 24 GB para uso práctico.
- Despliegue: runtime Kjarni 0.8.3 o superior (CLI, Python, Rust, C#, C++, Go). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en este repositorio, aunque los safetensors son compatibles con herramientas estándar al ser el checkpoint oficial.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (Kjarni) | 8 B | 128.000 | Llama 3.1 Community | Hugging Face, runtime Kjarni |
| meta-llama/Llama-3.1-8B-Instruct | 8 B | 128.000 | Llama 3.1 Community | Hugging Face (requiere token) |
| Mistral 7B Instruct | 7 B | 32.000 (v0.3) | Apache 2.0 | Hugging Face |
| Qwen2.5 7B Instruct | 7 B | 131.072 | Apache 2.0 | Hugging Face |

La diferencia principal frente al checkpoint oficial de Meta es la ausencia de requisito de token y la integración con el runtime Kjarni; los pesos y el rendimiento son idénticos. Frente a Mistral 7B y Qwen2.5 7B, la ventaja es el contexto de 128.000 tokens y el soporte multilingüe oficial de ocho idiomas, mientras que la licencia Llama 3.1 es más restrictiva que Apache 2.0.

## Limitaciones y advertencias

- Alucinaciones: como cualquier LLM, puede generar información plausible pero incorrecta; no se han publicado evaluaciones específicas en este repositorio.
- Sesgos: hereda los sesgos de los datos de entrenamiento de Meta; no se documentan análisis adicionales en esta ficha.
- Licencia: Llama 3.1 Community License impone restricciones y obliga a cumplir la Acceptable Use Policy de Meta; revisar antes de uso comercial.
- Afiliación: kjarni-ai no está afiliado ni respaldado por Meta; el soporte del modelo corresponde a Meta.
- Idiomas: fuera de los ocho oficiales el rendimiento puede degradarse; no se garantiza calidad en otros idiomas.
- Contexto largo: usar 128.000 tokens incrementa mucho el consumo de memoria KV y la latencia; no siempre es práctico en hardware consumer.
- Tool calling y agentes: no documentados en la información disponible; verificar antes de diseñar flujos que dependan de ello.
- Runtime: la ejecución está pensada para Kjarni 0.8.3 o superior; otras herramientas requieren cargar los safetensors directamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Llama-3.1-8B-Instruct
- Modelo base oficial: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Web de Kjarni: https://kjarni.ai
- Pesos GGUF 4-bit: https://huggingface.co/bartowski/Llama-3.1-8B-Instruct-GGUF
- Instalador Kjarni (Unix): https://kjarni.ai/install.sh
- Instalador Kjarni (Windows): https://kjarni.ai/install.ps1
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
