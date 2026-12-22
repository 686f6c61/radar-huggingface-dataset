# ggufvault/Arch-Router-1.5B-i1-GGUF

## Resumen

Arch-Router-1.5B es un modelo de 1.540 millones de parámetros (1,54 B) desarrollado por Katanemo y orientado a una tarea muy concreta: el enrutamiento de consultas hacia modelos o "rutas" de un sistema multi-modelo, así como la predicción de preferencias. Deriva de Qwen2.5-1.5B-Instruct y conserva la arquitectura Qwen2ForCausalLM con una ventana de contexto de 32.768 tokens.

Esta ficha corresponde a la cuantización GGUF publicada por ggufvault bajo el perfil i1-GGUF (iMatrix), con variantes no lineales IQ4_NL, IQ4_XS e IQ3_M generadas con llama.cpp y protegidas con tensores Q8_0 en salida y embeddings. El objetivo es poder ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan o Open WebUI sin necesidad de GPU de datacenter.

Su relevancia práctica radica en que un router de 1,5 B puede desplegarse en el mismo host que los modelos grandes que enruta, añadiendo latencia mínima a la decisión de enrutado y permitiendo políticas de preferencia personalizables por el operador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parámetros totales | 1.543.714.304 (1,54 B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (perfil i1-GGUF con iMatrix; tensores de salida y embeddings en Q8_0) |
| Idiomas soportados | inglés (en) |
| Licencia | other (licencia personalizada; consultar términos del modelo base) |
| Formato de pesos | GGUF (también safetensors en el modelo base katanemo/Arch-Router-1.5B) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 1,54 B de parámetros densos y ventana de 32.768 tokens. El modelo base, katanemo/Arch-Router-1.5B, se construye sobre Qwen2.5-1.5B-Instruct y está especializado en enrutado y preferencias: dada una consulta, produce una decisión de enrutado hacia una de las rutas o modelos definidos por el operador. La plantilla de chat es ChatML, heredada del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>` y soporte de plantilla Jinja2 (`--jinja`) para llamadas a herramientas.

Esta versión concreta no ha sido entrenada de nuevo: es una cuantización GGUF con perfil i1-GGUF (iMatrix) generada con llama.cpp. La calibración usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, herramientas, código y cadena de razonamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La cuantización emplea perfiles no lineales IQ* con protección de tensores (`sota_protect`) y tensores de salida y embeddings en Q8_0. Los valores por defecto de muestreo del modelo base son `temperature=0.7`, `top_p=0.8`, `top_k=20` y `repetition_penalty=1.1`.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Enrutado de consultas: selección de ruta o modelo destino según la consulta y la política definida por el operador.
- Modelado de preferencias: comparación y selección entre opciones según criterios definidos.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` y `<tool_response>` de la plantilla ChatML.
- Razonamiento multi-paso en la medida en que el modelo base Qwen2.5-1.5B-Instruct lo permite.
- Contexto de 32.768 tokens, útil para incluir catálogos de rutas o descripciones de modelos en el prompt de sistema.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- No dispone de visión, audio ni modo de razonamiento extendido (etiquetas think) documentados.

## Casos de uso

- Enrutado de consultas en arquitecturas multi-modelo: el modelo recibe la consulta del usuario y un catálogo de rutas o modelos descritos en el prompt de sistema, y devuelve la ruta elegida. Con 1,54 B y 32 K de contexto puede convivir con los modelos grandes que enruta en el mismo servidor.
- Puerta de entrada en un gateway de inferencia: integrado en un proxy que decide si una petición va a un modelo pequeño local, a un modelo grande en la nube o a una herramienta externa, reduciendo el coste de enrutado frente a usar un LLM grande para decidir.
- Clasificación de intenciones en asistentes conversacionales: asignar cada turno a un flujo (soporte, ventas, código, búsqueda) antes de invocar el modelo especializado correspondiente.
- Selección de respuestas por preferencia: dado un conjunto de candidatos generados por otros modelos, usar el router para puntuar o elegir la respuesta preferida según una política explícita.
- Despliegue en local con Ollama o LM Studio: al estar en GGUF con cuantizaciones IQ4 e IQ3, cabe en portátiles y equipos de sobremesa sin GPU dedicada, útil para prototipos de enrutado en estaciones de desarrollo.
- Automatización de pipelines con tool calling: usar la plantilla ChatML con `<tool_call>` para que el router emita llamadas estructuradas a funciones de orquestación (por ejemplo, invocar un endpoint concreto con parámetros extraídos de la consulta).
- Evaluación de políticas de enrutado en investigación: al ser un modelo pequeño y cuantizable, permite ejecutar experimentos de enrutado y preferencias con coste bajo y reproducibilidad local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,3 GB en IQ4_NL o IQ4_XS y en torno a 0,8-1,0 GB en IQ3_M, sumando overhead de contexto KV (crece con los 32.768 tokens de ventana).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; para contexto completo conviene disponer de 4-8 GB. En datacenter, A100, H100 o L40S son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también funciona en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja2 lista para `--jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arch-Router-1.5B (i1-GGUF) | 1,54 B | 32.768 | Enrutado y preferencias | other | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Asistente general | licencia Qwen | safetensors y GGUF |
| Modelos de enrutado basados en clasificadores pequeños (p. ej. encoders de 100-400 M) | <1 B | limitado | Clasificación de intención | variable | variable |

La comparación con el modelo base Qwen2.5-1.5B-Instruct es la más directa: misma arquitectura y tamaño, pero Arch-Router está especializado en enrutado y preferencias en lugar de asistencia general. Frente a clasificadores encoder-only, Arch-Router ofrece generación y tool calling a cambio de un coste de cómputo mayor.

## Limitaciones y advertencias

- Idioma: el modelo está declarado solo en inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: como todo modelo generativo de 1,5 B, puede inventar nombres de rutas o argumentos de herramientas si el catálogo del prompt no está bien delimitado.
- Licencia `other`: es una licencia personalizada heredada del modelo base; es imprescindible revisar los términos de katanemo/Arch-Router-1.5B antes de un uso comercial.
- Cuantizaciones IQ3_M e IQ4_XS introducen pérdida de precisión respecto al modelo en safetensors; para decisiones de enrutado críticas conviene validar con Q8_0 o con el modelo base.
- El tamaño de 1,54 B limita el razonamiento complejo y la comprensión de instrucciones largas; no está pensado como modelo de propósito general.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación de estas cuantizaciones.
- La ventana de 32.768 tokens exige gestión cuidadosa de la memoria KV en despliegues con contexto completo en equipos modestos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Arch-Router-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/katanemo/Arch-Router-1.5B
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/Arch-Router-1.5B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
