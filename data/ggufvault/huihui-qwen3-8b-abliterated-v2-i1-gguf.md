# ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF

## Resumen

Huihui-Qwen3-8B-abliterated-v2-i1-GGUF es una cuantización en formato GGUF del modelo Huihui-Qwen3-8B-abliterated-v2, que a su vez deriva del Qwen3-8B de Alibaba. El repositorio lo publica el usuario ggufvault y ofrece únicamente variantes IQ4_NL e IQ4_XS generadas con llama.cpp mediante calibración iMatrix (perfil i1). El modelo base ha sido sometido a una técnica de "abliteration" que elimina o atenúa los mecanismos de rechazo del modelo original, dando lugar a una variante sin censura orientada a conversación.

Con 8.190.735.360 parámetros (8,19 B) y una ventana de contexto máxima de 40.960 tokens, el modelo emplea la arquitectura Qwen3ForCausalLM con plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con llamada a herramientas. Se distribuye bajo licencia Apache 2.0 y está pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Su relevancia actual radica en que permite ejecutar un modelo de 8 B con contexto de 40 K en hardware de consumo, con cuantizaciones de 4 bits optimizadas para reducir el impacto en calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (calibracion iMatrix, perfil i1); las variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio separado |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only de 8,19 B parámetros con ventana de contexto de 40.960 tokens. Hereda del Qwen3-8B original de Alibaba las capacidades de razonamiento en modo think y de llamada a herramientas mediante plantilla ChatML. Sobre esa base, huihui-ai aplica abliteration, una técnica de edición de pesos que suprime direcciones asociadas a comportamientos de rechazo, produciendo la variante "abliterated-v2".

La cuantización de este repositorio se ha realizado con llama.cpp usando calibración iMatrix sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se emplearon `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibración. Las cuantizaciones IQ aplican protección de tensores de salida y de embedding en Q8_0 (`sota_protect`). Los parámetros de muestreo por defecto del modelo base son temperatura 0,6, top_p 0,95 y top_k 20.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento (etiquetas think) heredado de Qwen3, con campo `reasoning_content` en la plantilla Jinja2.
- Llamada a funciones y herramientas (tool calling) mediante bloques XML `<tool_call>` y `<tool_response>`, con soporte de multi-step tool use.
- Razonamiento matemático y resolución de problemas (el corpus de calibración incluye GSM8K).
- Generación de código (el corpus de calibración incluye instrucciones de código Python).
- Comportamiento sin censura (abliterated): menor tendencia a rechazar peticiones.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Qwen3 es multilingüe, pero no se detalla en esta ficha).

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede atender conversaciones multi-turno con hasta 40.960 tokens de contexto, adecuado para usuarios que necesitan un asistente sin rechazos en entornos privados.
- Agentes con tool calling en local: la plantilla ChatML con bloques `<tool_call>` y `<tool_response>` permite integrar el modelo en flujos de agente que invocan APIs o funciones, ejecutándose en Ollama o llama.cpp sin dependencia de la nube.
- Generación de código en entornos aislados: con 8,19 B parámetros y cuantización IQ4, puede ejecutarse en una GPU de consumo para autocompletado y generación de scripts en pipelines de desarrollo sin conexión.
- Razonamiento matemático asistido: el modo think permite resolver problemas paso a paso; útil en herramientas educativas o de análisis que requieren trazas de razonamiento.
- Investigación sobre alineación y seguridad: la variante abliterated sirve para estudiar el efecto de la supresión de direcciones de rechazo en el comportamiento del modelo, comparándola con el Qwen3-8B original.
- Despliegue en estaciones de trabajo con LM Studio o Jan: la disponibilidad de GGUF IQ4 permite a desarrolladores probar el modelo en portátiles con GPU de 8-12 GB de VRAM.
- Chatbot de dominio específico con contexto largo: los 40 K tokens permiten incluir documentación extensa en el prompt para tareas de recuperación aumentada en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4 (4 bits), aproximadamente 4,5-5,5 GB para los pesos, más overhead de contexto KV; con 40 K tokens de contexto el consumo total puede acercarse a 8-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para uso en consumo; A100 o H100 para despliegue en servidor con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando IQ4_XS o IQ4_NL y contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (según la model card).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-i1-GGUF (este) | 8,19 B | 40.960 | apache-2.0 | GGUF IQ4 | Variante abliterated cuantizada con iMatrix |
| Qwen/Qwen3-8B | 8,19 B | 40.960 | apache-2.0 | safetensors | Modelo original con alineación estándar |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19 B | 40.960 | apache-2.0 | safetensors | Base sin cuantizar de este repositorio |
| ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF | 8,19 B | 40.960 | apache-2.0 | GGUF K-quants | Mismo modelo con Q8_0, Q6_K, Q5_K_M, Q4_K_M |

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado; no es adecuado para aplicaciones expuestas a usuarios sin moderación adicional.
- Riesgo de alucinación inherente a modelos de 8 B; conviene validar salidas en tareas críticas.
- La cuantización IQ4 introduce pérdida de precisión frente al modelo en safetensors; para tareas sensibles se recomienda Q8_0 o el modelo base sin cuantizar.
- La información sobre idiomas soportados no está disponible en esta ficha; aunque Qwen3 es multilingüe, no se garantiza el rendimiento en castellano sin evaluación propia.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de plataformas o normativas sectoriales; se recomienda revisión legal antes de producción.
- El repositorio solo ofrece IQ4_NL e IQ4_XS; para otras cuantizaciones hay que acudir al repositorio de K-quants del mismo autor.
- El modelo base tiene fecha de creación 2026-12-15 según metadatos del Hub; verificar disponibilidad y mantenimiento del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo original Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
