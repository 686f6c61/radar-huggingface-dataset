# cxmplex/gemma-4-31B-it-heretic-NVFP4

## Resumen

Gemma-4-31B-it-heretic-NVFP4 es una compilación cuantizada en NVFP4 del modelo multimodal Gemma 4 de Google en su variante instruct (31B), tras pasar por un proceso de "abliteration" (eliminación de rechazos) realizado por coder3101 mediante la herramienta Heretic. El resultado es un modelo de imagen-a-texto conversacional que conserva la torre de visión en BF16 mientras cuantiza el resto del transformer a 4 bits (W4A4, group size 16), empaquetado específicamente para servirse con SGLang e incluyendo el drafter MTP (multi-token prediction) de Google para decodificación especulativa.

El modelo resuelve el problema de desplegar un modelo de 31.273.088.876 parámetros con requisitos de VRAM muy reducidos respecto al BF16 original, manteniendo la capacidad multimodal y añadiendo un modo de razonamiento y tool calling heredados de Gemma 4. La licencia declarada es Apache-2.0, aunque la model card enlaza a la licencia específica de Gemma 4 de Google, lo que conviene verificar antes de uso comercial.

Es relevante ahora porque combina tres tendencias: cuantización de precisión ultra-baja (NVFP4, formato nativo de las GPU Blackwell), decodificación especulativa con drafter MTP y variantes "sin censura" orientadas a investigación. El repo ocupa 21.5 GB y se publicó el 29 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), con torre de visión y drafter MTP para decodificación especulativa |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, group size 16) para el transformer; torre de visión, embeddings y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (compressed-tensors), recipe.yaml, config.json; compatible con transformers y SGLang |

## Arquitectura y entrenamiento

Se trata de un transformer multimodal de tipo imagen-a-texto basado en Gemma 4 (31B, variante instruct). La arquitectura incluye una torre de visión con proyecciones fusionadas (qkv_proj y gate_up_proj en SGLang) que se mantiene en BF16, mientras que el cuerpo del modelo se cuantiza a NVFP4 con LLM Compressor. El checkpoint incorpora además un drafter MTP de Google (google/gemma-4-31B-it-assistant) para decodificación especulativa tipo NEXTN, con 5 pasos especulativos y 6 tokens de borrador por paso.

Sobre el entrenamiento original de Gemma 4 no se aporta información en la ficha (número de tokens, composición del dataset, RLHF/DPO). La modificación "heretic" consiste en una abliteration aplicada por coder3101 sobre el modelo instruct, que elimina las direcciones de rechazo del espacio de activaciones. La cuantización NVFP4 la realizó xdavxd y cxmplex la reempaquetó para SGLang añadiendo una entrada regex al `quantization_config.ignore` para preservar la torre de visión completa en BF16.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y respuesta en texto (pipeline image-text-to-text).
- Razonamiento con modo thinking (la model card cita `--reasoning-parser gemma4`).
- Tool calling / function calling (parser `gemma4` en SGLang).
- Razonamiento multi-paso y uso como agente (soporte de parsers de razonamiento y herramientas).
- Decodificación especulativa con drafter MTP para acelerar la inferencia.
- Comportamiento "sin censura" (uncensored) por la abliteration aplicada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede recibir capturas de pantalla, diagramas o fotos junto a texto y responder en la misma conversación, gracias a la torre de visión en BF16 que evita la degradación típica de cuantizar la visión.
- Automatización de atención al cliente con imágenes: gestión de tickets donde el usuario adjunta una foto de un producto o error, con respuestas multi-turno y contexto conversacional.
- Agente con tool calling en producción: al soportar el parser `gemma4` de SGLang, puede integrarse en pipelines que requieran invocar funciones externas (APIs, bases de datos) dentro de flujos multi-paso.
- Extracción de información de documentos escaneados: OCR semántico y respuesta estructurada a partir de imágenes de facturas, formularios o informes.
- Despliegue de bajo coste en GPU Blackwell: la cuantización NVFP4 reduce la huella de VRAM frente al BF16, permitiendo servir un modelo de 31B en hardware más asequible con SGLang.
- Investigación sobre alineación y seguridad: la variante heretic permite estudiar el comportamiento de un modelo sin rechazos para análisis de sesgos, robustez y evaluación de salvaguardas.
- Generación asistida con latencia reducida: el drafter MTP y la decodificación especulativa NEXTN aceleran la generación en cargas interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 21.5 GB, por lo que la inferencia en NVFP4 requiere aproximadamente 22-24 GB de VRAM para pesos, más KV cache (que puede usar `fp8_e4m3` según la receta de SGLang).
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 5090, RTX PRO 6000) por el soporte nativo de NVFP4; en arquitecturas anteriores el formato puede no ser eficiente o no estar soportado.
- Cabe en GPU consumer de gama alta con 24 GB o más (por ejemplo RTX 5090), siempre que el runtime soporte NVFP4.
- Opciones de despliegue: SGLang es el runtime de referencia (con `--reasoning-parser gemma4`, `--tool-call-parser gemma4`, `--kv-cache-dtype fp8_e4m3`, `--speculative-algorithm NEXTN`); también se declara compatible con transformers. No se indica soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| cxmplex/gemma-4-31B-it-heretic-NVFP4 | 31.273.088.876 | no disponible | NVFP4 (W4A4) | apache-2.0 | Multimodal, abliterated, drafter MTP, SGLang |
| coder3101/gemma-4-31B-it-heretic | 31B (aprox.) | no disponible | BF16 (original) | apache-2.0 | Mismo modelo sin cuantizar, mayor VRAM |
| google/gemma-4-31B-it | 31B (aprox.) | no disponible | BF16 | Gemma 4 license | Modelo base oficial con alineación completa |
| xdavxd/gemma-4-31B-it-heretic-NVFP4 | 31B (aprox.) | no disponible | NVFP4 | apache-2.0 | Cuantización origen, sin reempaquetado SGLang |

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje de 31B, agravado por la cuantización a 4 bits.
- La cuantización NVFP4 puede degradar ligeramente la calidad respecto al BF16 original, especialmente en tareas de razonamiento fino.
- Requiere hardware Blackwell para aprovechar NVFP4; en otras GPU el rendimiento puede ser peor que una cuantización estándar.
- La licencia apache-2.0 declarada convive con un enlace a la licencia de Gemma 4 de Google; conviene verificar los términos reales antes de uso comercial.
- No se dispone de información sobre idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues multi-idioma o de contexto largo.
- El repo tiene muy pocas descargas (42) y cero likes, por lo que no hay validación comunitaria del funcionamiento en producción.
- El checkpoint está empaquetado para SGLang; su uso en otros runtimes (llama.cpp, Ollama) no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cxmplex/gemma-4-31B-it-heretic-NVFP4
- Modelo base (abliterated): https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
- Drafter MTP: https://huggingface.co/google/gemma-4-31B-it-assistant
- Cuantización origen: https://huggingface.co/xdavxd/gemma-4-31B-it-heretic-NVFP4
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
