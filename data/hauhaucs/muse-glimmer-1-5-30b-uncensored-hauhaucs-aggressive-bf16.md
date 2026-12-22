# HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16 es un ajuste fino sin censura del modelo multimodal Muse-Glimmer-1.5-30B, publicado por HauhauCS. El modelo original lo desarrolla meta-models y esta orientado a tareas de razonamiento, codigo, uso de herramientas y conversacion multimodal con entrada de imagen y video. El ajuste se presenta como una version "descensurada" que elimina los rechazos del modelo base sin modificar el dataset ni las capacidades originales.

Tecnicamente es un modelo denso de 29,8B parametros (27,85B en el decodificador de texto y 1,92B en el codificador de vision ViT-G/14 de resolucion dinamica nativa), con una ventana de contexto de 1.048.576 tokens. La arquitectura combina capas de atencion de ventana deslizante con capas globales sin codificacion posicional (NoPE), lo que permite un contexto extremadamente largo. Se distribuye en BF16 en 12 shards de safetensors, con una licencia personalizada que exige atribucion y divulgacion de checksums SHA-256 para uso comercial.

Su relevancia actual radica en que ofrece capacidades multimodales y agenticas de un modelo de escala 30B con contexto de 1M tokens, y en que el ajuste "Aggressive" esta disenado para entornos donde se necesita que el modelo responda sin rechazos, como roleplay o generacion creativa sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (decodificador de texto + ViT-G/14) |
| Parametros totales | 29.776.626.688 (29,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | BF16 nativo; GGUFs oficiales Q2_K_P a Q8_K_P, IQ2_M a IQ4_XS, F16 vision mmproj |
| Idiomas soportados | Ingles y multilingue |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiquetada como "other") |
| Formato de pesos | safetensors (12 shards, 1.436 tensores, 59,55 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 52 capas con un patron de atencion hibrido: 13 bloques que combinan 3 capas de Sliding-Window RoPE Gated-GQA con ventana de 2.048 tokens seguidas de 1 capa global Full NoPE Gated-GQA. Usa 32 cabezas de consulta y 2 cabezas KV (head_dim = 128) con atencion con compuerta sigmoide, y un bloque SwiGLU con tamano intermedio de 19.968. La dimension oculta es de 6.656 y el vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales). El codificador visual es un ViT-G/14 de resolucion dinamica nativa que procesa imagen y video.

El ajuste de HauhauCS no modifica los datos de entrenamiento ni las capacidades del modelo base; se centra en eliminar los rechazos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La variante "Aggressive" esta pensada para que el modelo vaya directo a la respuesta sin negociar la conformidad, aunque puede anadir avisos breves heredados del entrenamiento del modelo base.

## Capacidades

- Generacion de texto, razonamiento y conversacion multi-turno.
- Generacion de codigo y matematicas con ajuste de esfuerzo de razonamiento.
- Entrada multimodal: imagen y video mediante el codificador ViT-G/14.
- Tool calling / function calling nativo mediante etiquetas `<atem:function_calls>`.
- Razonamiento agentico y multi-paso.
- Cuatro niveles configurables de `reasoning_effort`: `low`, `medium`, `high` y `xhigh`.
- Capacidades multilingues (ingles y multilingue).
- Orientacion a roleplay y generacion creativa sin rechazos.
- Compatible con vLLM y con el pipeline `image-text-to-text` de transformers.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: soporta tool calling nativo y puede integrarse en pipelines de CI/CD para generar, revisar o corregir codigo con `reasoning_effort` alto.
- Agentes autonomos: el razonamiento multi-paso y las llamadas a funciones permiten construir agentes que planifican y ejecutan tareas encadenadas.
- Analisis de imagen y video: el codificador ViT-G/14 permite describir, resumir o extraer informacion de imagenes y videos en aplicaciones de accesibilidad o moderacion.
- Roleplay y narrativa interactiva: el ajuste "Aggressive" evita rechazos y esta orientado a personajes y ficcion sin restricciones.
- Asistencia de investigacion con documentos largos: el contexto de 1M tokens permite procesar libros, informes o repositorios completos en una sola pasada.
- Generacion creativa y escritura tecnica: con temperatura 1.0 y top_p 0.95, adecuado para redaccion de articulos, guiones y documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos, mas memoria para el contexto KV (que crece con la ventana de 1M tokens).
- GPU recomendadas: H100 80GB o A100 80GB para BF16 con contexto largo; multiples GPU con `device_map="auto"`.
- En GPU de consumo: no cabe en BF16; con cuantizacion GGUF (Q4_K_P o inferior) podria ejecutarse en tarjetas de 24 GB como RTX 4090, segun el contexto utilizado.
- Opciones de despliegue: transformers (requiere soporte `muse_glimmer`), vLLM, llama.cpp con GGUFs oficiales K_P, y un drafter especulativo companion DFlash-2 de 2,8B.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16 | 29,8B denso | 1.048.576 | Si (imagen y video) | apache-2.0-with-hauhaucs-attribution | Hugging Face (BF16 y GGUFs) |
| meta-models/Muse-Glimmer-1.5-30B | 29,8B denso | 1.048.576 | Si | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive (GGUFs) | 29,8B denso | 1.048.576 | Si | apache-2.0-with-hauhaucs-attribution | Hugging Face (cuantizado) |

## Limitaciones y advertencias

- La variante "Aggressive" elimina los rechazos, lo que implica riesgo de generar contenido danino o inapropiado sin filtros; requiere moderacion propia en produccion.
- Puede anadir avisos breves heredados del entrenamiento del modelo base, aunque no son rechazos.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- La licencia exige atribucion explicita a HauhauCS y divulgacion publica de los checksums SHA-256 en cualquier uso comercial, API alojada, SaaS o redistribucion/re-cuantizacion.
- El uso personal, academico y no comercial se rige por Apache 2.0 estandar.
- El soporte de idiomas se limita a ingles y multilingue sin detalle de cobertura por idioma.
- Requiere una version reciente de transformers con soporte `muse_glimmer`.
- El contexto de 1M tokens implica un coste de memoria KV muy elevado en BF16.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16
- Hugging Face (GGUFs oficiales): https://huggingface.co/HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Discord del autor: https://discord.gg/SZ5vacTXYf
- NOTICE (checksums): https://huggingface.co/HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16/resolve/main/NOTICE
- Manifiesto de release: https://hu... (enlace truncado en la informacion proporcionada)
