# ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF

## Resumen

Huihui-Qwen3-8B-abliterated-v2-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo Huihui-Qwen3-8B-abliterated-v2, publicado por el usuario ggufvault. El modelo original es una variante "abliterated" (eliminación de dirección de rechazo en los pesos) del Qwen3-8B de Alibaba Qwen, mantenida por huihui-ai. Esta versión i1-GGUF emplea cuantizaciones IQ4_NL e IQ4_XS generadas con llama.cpp e imatrix calibrado sobre un corpus híbrido de chat, tool calling, código y razonamiento.

El modelo tiene 8.190.735.360 parámetros (8,19 B), arquitectura Qwen3ForCausalLM (transformer decoder-only) y una ventana de contexto máxima de 40.960 tokens. Está etiquetado como "uncensored" y "abliterated", lo que indica que se ha reducido el filtrado de seguridad mediante modificación de pesos; esto es relevante para uso en investigación sobre alineamiento o para aplicaciones donde los filtros del modelo original resultan excesivos.

Su relevancia práctica ahora radica en que se distribuye en formato GGUF listo para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con licencia Apache 2.0 y plantilla ChatML con soporte de herramientas y de etiquetas think copiada del modelo base. Con 40.960 tokens de contexto y ~8 B de parámetros cuantizados en IQ4, es desplegable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix, con proteccion de tensores de salida/embedding en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla ChatML con soporte de herramientas y etiquetas think |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B (Qwen3ForCausalLM), un transformer decoder-only con plantilla de chat ChatML y compatibilidad con razonamiento (etiquetas think). Sobre ese modelo, huihui-ai aplica un proceso de abliteration que elimina la dirección de rechazo de los pesos, dando lugar a Huihui-Qwen3-8B-abliterated-v2. No se ha publicado en la informacion disponible el detalle de los datos de entrenamiento originales de Qwen3-8B (número de tokens, composición, RLHF/DPO).

Esta repositorio es una post-cuantizacion hecha con llama.cpp e imatrix: el corpus de calibración bartowski_v6 combina el archivo de calibración de Bartowski, OpenHermes-2.5, GSM8K y Python Code Instructions 18k, con 40 chunks de 512 tokens (~20.480 tokens de calibración). El perfil de cuantizacion protege tensores de salida y embedding a Q8_0 (sota_protect). Los parámetros de muestreo recomendados son temperature 0.6, top_p 0.95 y top_k 20.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla ChatML.
- Razonamiento por pasos y modo pensamiento (etiquetas think) heredado de Qwen3-8B.
- Soporte de tool calling / function calling con formato XML `<tool_call>` y bloque `<tools>` en el prompt.
- Soporte de multi-step tool reasoning segun la plantilla Jinja2 incrustada (gestión de `<tool_response>`).
- Generacion de codigo y resolución de problemas matematicos de la familia Qwen3.
- Capacidades multilingues heredadas de Qwen3-8B; sin embargo, los idiomas concretos no se listan en la informacion disponible.
- Comportamiento "abliterated/uncensored": menor tendencia de rechazo ante peticiones, orientado a uso de investigación o despliegues sin filtros estrictos.
- Integracion directa con runners locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Desarrollo local en estación de trabajo: los cuantizados IQ4_NL/IQ4_XS permiten ejecutar el modelo en GPU de consumo con llama.cpp o LM Studio y una ventana de 40.960 tokens, adecuado para tareas de programación con contexto de proyecto amplio.
- Atención al cliente conversacional: la plantilla ChatML con soporte de multi-turno y 40 K de contexto permite gestionar historiales largos de diálogo con un modelo de 8,19 B ejecutable en hardware modesto.
- Automatización con tool calling: el modelo emite llamadas `<tool_call>` en JSON válido; puede conectarse a agentes que invoquen APIs externas, bases de datos o funciones locales en pipelines de automatización.
- Investigación sobre alineamiento y seguridad: al ser una variante abliterated, es útil para comparar respuestas frente al Qwen3-8B original en estudios sobre sesgos, rechazo y jailbreaking.
- Procesamiento de código en pipelines de CI/CD: con soporte de tool calling y generación de código, puede integrarse en revisores automáticos, generadores de pruebas o asistencia a desarrolladores sin acceso a APIs en la nube.
- Prototipado offline sin conexión: al ejecutarse con Ollama o llama.cpp en local, sirve para entornos aislados con requisitos de privacidad donde no se permite enviar datos a servicios externos.
- Generación de resúmenes y extracción de información sobre documentos largos: los 40.960 tokens de contexto permiten procesar contratos, informes o transcripciones sin segmentación agresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en IQ4_NL/IQ4_XS de 8,19 B, aproximadamente 4,5-5,5 GB de VRAM para pesos, más overhead de contexto KV (aumenta con los 40.960 tokens de ventana). El repositorio ocupa 10,4 GB en total por incluir varias cuantizaciones.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) con margen holgado para contexto largo; A100/H100 para despliegue de mayor concurrencia. GPU con 8 GB pueden ejecutar el modelo con contexto reducido.
- Cabida en GPU de consumo: sí, en tarjetas con 8-12 GB de VRAM en cuantizaciones IQ4 con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con servidores tipo vLLM usando el modelo base, aunque este repositorio está orientado a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-i1-GGUF (este) | 8,19 B | 40.960 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantizacion imatrix de variante abliterated |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19 B | 40.960 | Apache 2.0 | safetensors (pesos originales) | Modelo base sin cuantizar |
| Qwen/Qwen3-8B | ~8 B | 40.960 | Apache 2.0 (segun modelo base) | safetensors | Modelo original con alineamiento de seguridad estándar |
| ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF | 8,19 B | 40.960 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante con K-quants estáticos en lugar de IQ |

## Limitaciones y advertencias

- El modelo es "abliterated/uncensored": se han eliminado direcciones de rechazo, por lo que puede producir contenido no filtrado. Debe revisarse antes de usar en producción orientada al público.
- Riesgo de alucinación presente, como en todo modelo de 8 B sin herramientas de verificación.
- Idiomas soportados no especificados en la información disponible; puede degradarse en idiomas distintos del inglés y el chino.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento tras la abliteration.
- Las cuantizaciones IQ4_NL/IQ4_XS introducen pérdida de precisión respecto a los pesos originales; para tareas sensibles a precisión se recomienda usar las versiones K-quant más altas o el modelo safetensors.
- El contexto efectivo puede degradarse a longitudes cercanas a 40.960 tokens; no hay benchmarks publicados que confirmen el rendimiento real en contexto largo.
- La plantilla usa etiquetas think heredadas de Qwen3; algunos runners deben configurarse con `--jinja` para aplicar correctamente el formato.
- Modelo base: la información no detalla datos de entrenamiento ni evaluación de seguridad posterior a la abliteration.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio con K-quants estáticos: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Organización cuantizadora: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Corpus GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Corpus Python Code Instructions 18k: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
