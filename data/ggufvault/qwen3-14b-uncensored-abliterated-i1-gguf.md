# ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF

## Resumen

Qwen3-14B-uncensored-abliterated-i1-GGUF es una redistribucion cuantizada en formato GGUF del modelo yyyy614/Qwen3-14B-uncensored-abliterated, una variante "abliterated" (con las direcciones de rechazo suprimidas) de Qwen3-14B. La publica el usuario ggufvault y esta pensada para inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante archivos IQ4_NL e IQ4_XS generados con el metodo iMatrix de llama.cpp.

El modelo cuenta con 14.768.307.200 parametros (14,77 B) y una arquitectura Qwen3ForCausalLM, con una ventana de contexto maxima de 40.960 tokens segun la model card. Incorpora plantilla ChatML compatible con razonamiento ("thinking-ready") copiada del modelo base, con soporte de tool calling mediante etiquetas XML y un Jinja2 embebido en el GGUF.

Es relevante porque ofrece una via practica de desplegar un modelo de ~15 B con contexto de 40 K en hardware de consumo, con cuantizaciones no lineales de baja precision protegidas con tensores Q8_0 en salida y embeddings, y sin las restricciones de rechazo tipicas del modelo original. La licencia declarada es "other" y los idiomas no estan especificados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 14.768.307.200 (14,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); variantes K-quants estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (repo de 36,1 GB) |
| Metodo de calibracion | iMatrix, corpus bartowski_v6 (chat + tool + code + CoT), --chunks 40 --chunk 512 (~20.480 tokens) |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 4.168 caracteres, --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Sampling por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Modelo base | yyyy614/Qwen3-14B-uncensored-abliterated |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only de 14,77 B de parametros densos (sin mezcla de expertos). La model card no detalla la composicion del entrenamiento del modelo base ni si hubo fases de RLHF, DPO o instruction tuning especificas; solo indica que se trata de una variante "uncensored-abliterated" de Qwen3-14B, lo que implica una modificacion de pesos orientada a suprimir el comportamiento de rechazo.

El proceso de cuantizacion si esta documentado: ggufvault ha generado archivos IQ4_NL e IQ4_XS con el metodo iMatrix de llama.cpp, usando un corpus de calibracion hibrido (Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca) con 40 chunks de 512 tokens (~20.480 tokens totales). Se aplica proteccion de tensores Q8_0 en las capas de salida y embeddings (perfil sota_protect), lo que reduce la degradacion tipica de las cuantizaciones de 4 bits no lineales. El Jinja2 del chat template incluye logica de multi-step tool calling y separacion de contenido de razonamiento mediante etiquetas think.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo "thinking" (etiquetas think) heredado de Qwen3.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON.
- Multi-step tool use: la plantilla Jinja2 detecta respuestas de herramientas (`<tool_response>`) y encadena llamadas.
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python).
- Razonamiento matematico (calibrado con gsm8k).
- Capacidades multilingues: no disponibles en los metadatos; dependen del modelo base Qwen3.
- Sin capacidades de vision ni audio segun la informacion disponible.
- Comportamiento sin filtros de rechazo (variante abliterated).

## Casos de uso

- Asistente local sin conexion: el modelo puede ejecutarse en Ollama o LM Studio con cuantizacion IQ4_NL en una unica GPU de consumo, gestionando conversaciones multi-turno de hasta 40 K tokens de contexto.
- Generacion de codigo en local: el soporte de ChatML con tool calling y la calibracion con instrucciones de Python lo hacen apto para autocompletado y generacion de funciones integradas en editores via llama.cpp.
- Agentes con function calling: la plantilla Jinja2 encadena llamadas a herramientas con bloques `<tool_call>` y `<tool_response>`, util para flujos de automation que consultan APIs externas.
- Analisis de documentos largos: la ventana de 40.960 tokens permite procesar informes extensos o bases de codigo pequenas en una sola pasada sin truncar el contexto.
- Razonamiento matematico asistido: el modo thinking y la calibracion con gsm8k permiten resolver problemas de varios pasos con trazas de razonamiento intermedias.
- Procesamiento de texto sin restricciones de contenido: en entornos de investigacion donde se requiere estudiar comportamiento de modelos sin los filtros de seguridad del modelo original, evitando respuestas de rechazo sistematicas.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve como contraste frente al Qwen3-14B original para medir el impacto de la supresion de rechazos en utilidad y sesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en IQ4_NL/IQ4_XS: aproximadamente 8-9 GB para weights en 4 bits, mas overhead de contexto KV para 40.960 tokens (que puede anadir varios GB segun configuracion de cache).
- GPU recomendadas para produccion: A100 40 GB, H100 80 GB o L40S con vLLM/llama.cpp server; para uso personal, RTX 4090 (24 GB) o RTX 4080 (16 GB).
- Cabe en GPU de consumo: si, en GPUs con 12 GB o mas con cuantizacion IQ4 y contexto reducido; en 8 GB solo con contexto corto (4-8 K tokens).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidor compatible con endpoints segun tag endpoints_compatible. vLLM y TGI no estan confirmados para GGUF en esta model card.
- Latencia y throughput: no disponibles.
- Tamano del repo completo: 36,1 GB (incluye todas las variantes IQ4_NL e IQ4_XS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-uncensored-abliterated-i1-GGUF (este) | 14,77 B | 40.960 | other | GGUF (IQ4_NL, IQ4_XS) | Hugging Face, ~2.893 descargas |
| Qwen3-14B-uncensored-abliterated (base) | 14,77 B | no disponible | other | safetensors (original) | Hugging Face |
| Qwen3-14B-uncensored-abliterated-GGUF (K-quants) | 14,77 B | 40.960 | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face |
| Qwen3-14B oficial | ~14 B | 32 K / 128 K segun variante | Apache 2.0 (Qwen) | safetensors | Hugging Face |

## Limitaciones y advertencias

- Al ser una variante "abliterated", el comportamiento sin filtros de rechazo puede generar contenido inapropiado o fuera de politica en produccion; no se recomienda su uso directo en sistemas expuestos al publico sin capa de moderacion.
- La licencia "other" no detalla las condiciones de uso comercial; es necesario consultar el modelo base para confirmar restricciones.
- Riesgo de alucinacion inherente a modelos de 14 B en tareas complejas; la cuantizacion IQ4 puede degradar aun mas la precision.
- Idiomas soportados no disponibles: no hay garantia documentada de calidad multilingue fuera del ingles y chino tipicos de Qwen3.
- La ventana de 40.960 tokens requiere planificacion de memoria KV; en GPUs de consumo puede reducirse el contexto efectivo.
- Los archivos IQ4_NL e IQ4_XS son cuantizaciones no lineales de 4 bits: en tareas de razonamiento pueden producirse degradaciones frente a Q8_0 o a los pesos originales.
- El repositorio pesa 36,1 GB, por lo que es necesario descargar solo la variante de interes.
- No hay benchmarks publicados para esta cuantizacion concreta; su calidad no esta verificada de forma independiente.

## Enlaces

- Hugging Face (repo cuantizado): https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/yyyy614/Qwen3-14B-uncensored-abliterated
- Repo con K-quants estaticos: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
