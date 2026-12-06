# amekhrishvili/FRIDA-Decisions-V2-28B-A2.5B-GGUF

## Resumen

FRIDA-Decisions-V2-28B-A2.5B es un modelo de decisión (decision model) desarrollado originalmente por ai-forever, distribuido aquí como cuantización GGUF por el usuario amekhrishvili. A diferencia de un modelo generativo convencional, FRIDA no produce tokens de texto libre: evalúa secuencias candidatas y devuelve puntuaciones escalares para tareas de elección (choice), sí/no (denominado "noul"), puntuaciones ordinales y ranking. Esto lo convierte en una pieza especializada para sistemas de enrutamiento, clasificación y toma de decisiones dentro de pipelines conversacionales.

El modelo base tiene 27.423.355.393 parámetros totales (aproximadamente 27,4 mil millones) y una arquitectura MoE con 2,5 mil millones de parámetros activos, según se desprende del sufijo "28B-A2.5B" y de la referencia a la topología MoE de Qwen en la model card. Soporta entrada de texto e imagen (con un proyector `mmproj` separado) y está orientado a ruso e inglés. La licencia es Apache 2.0.

Esta ficha corresponde específicamente a la conversión GGUF para llama.cpp, que requiere un parche propio (`frida-v2-llamacpp.patch`) sobre un commit fijado de llama.cpp para exponer el endpoint `POST /v1/systemone`. Es relevante porque permite desplegar un modelo de decisión de 27B en una GPU de 32 GB mediante cuantización Q4_K_M, algo que el checkpoint original en BF16 no permitiría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (grafo MoE de Qwen reutilizado por llama.cpp), con capas de atención recurrente y de atención completa; cabeza escalar aprendida en FP32 |
| Parametros totales | 27.423.355.393 |
| Parametros activos | 2,5 mil millones (según denominación A2.5B) |
| Longitud de contexto | No especificada por el modelo; el ejemplo de servidor usa 8.192 tokens totales (2 slots de 4.096) o `-np 1` para contexto único |
| Tipos de cuantizacion | BF16 (export), Q4_K_M (probado), Q8_0 para KV cache (probado); otras cuantizaciones de llama.cpp no documentadas |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio GGUF); checkpoint original en safetensors; proyector de visión en GGUF `mmproj` (F16) |

## Arquitectura y entrenamiento

FRIDA-Decisions-V2 se basa en una arquitectura MoE con 27,4 mil millones de parámetros totales y 2,5 mil millones activos por token. La model card del port menciona explícitamente el uso del "grafo MoE de Qwen" existente en llama.cpp, así como la presencia de al menos una capa recurrente y una capa de atención completa en el checkpoint validado. El modelo incorpora una cabeza escalar aprendida que se mantiene en FP32 durante la conversión, lo que es clave para preservar la precisión de las puntuaciones de decisión.

El funcionamiento no es autoregresivo en el sentido habitual: el servidor evalúa cada secuencia candidata con el formato de prompt de FRIDA y devuelve puntuaciones sin generar tokens. El scheduler de llama.cpp permite compartir el prefijo común entre candidatos, lo que reduce el coste de evaluar múltiples opciones. La validación del port se realizó sobre una porción del checkpoint con tensores reales (una capa recurrente, una de atención completa, ocho expertos por capa, tokenizer, cabeza y una capa de visión), logrando una coincidencia con la referencia de PyTorch dentro de 0,00006 de probabilidad absoluta en casos de texto e imagen en ruso, incluido un prompt de 2.600 tokens. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Evaluación de decisiones por elección entre opciones (choice) con criterios definidos por el usuario.
- Clasificación binaria sí/no (denominada "noul" en la model card).
- Puntuaciones ordinales y ranking de candidatos.
- Devolución de puntuaciones escalares por candidato sin generación de tokens.
- Entrada multimodal de imagen: hasta ocho imágenes por petición, enviadas como cadenas base64 en el array `images`, mediante el proyector `mmproj` separado.
- Soporte de prompts largos por candidato (validado con 2.600 tokens; el ejemplo de servidor reserva 4.096 tokens por slot).
- Multilingüe limitado a ruso e inglés.
- Integración con llama.cpp mediante el endpoint `POST /v1/systemone` y compatibilidad con endpoints (tag `endpoints_compatible`).
- Compartición de prefijo común entre candidatos mediante el decision scheduler de llama.cpp.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el estado de la conversación (por ejemplo, "el cliente no puede iniciar sesión") y un conjunto de rutas candidatas con criterios, y devuelve la puntuación de cada ruta. El ejemplo de la model card muestra exactamente este escenario con las categorías `login` y `billing`.
- Clasificación binaria en moderación o filtros: usar el modo sí/no ("noul") para decidir si un contenido cumple una política, sin generar explicaciones, lo que reduce latencia y coste.
- Ranking de respuestas candidatas en un sistema conversacional: puntuar varias respuestas generadas por otro modelo y seleccionar la mejor según criterios configurables.
- Triaje multimodal: enviar capturas de pantalla o fotos (hasta ocho por petición) junto con el estado textual para decidir la categoría de una incidencia, aprovechando la capa de visión.
- Evaluación ordinal de calidad: asignar puntuaciones ordinales a salidas de un pipeline para priorizar revisiones humanas.
- Automatización de decisiones en backoffice: integrar el endpoint `/v1/systemone` en servicios internos que necesiten decisiones auditables y reproducibles (puntuaciones numéricas en lugar de texto libre).
- Sistemas de atención al cliente en ruso: el soporte nativo de ruso y los ejemplos de la model card lo hacen adecuado para mercados de habla rusa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validación de fidelidad numérica del port: coincidencia con la referencia de PyTorch dentro de 0,00006 de probabilidad absoluta en casos de texto e imagen en ruso, incluido un prompt de 2.600 tokens. También indica que el rendimiento completo en CUDA, la VRAM y la calidad en Q4 requieren medición en la GPU objetivo.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial indica que Q4_K_M cabe en una GPU de 32 GB con `-ngl all`, dos slots y 8.192 tokens de contexto total. El checkpoint BF16 completo requiere aproximadamente 55 GB solo en pesos, por lo que no cabe en GPUs de consumo de 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16; para Q4_K_M, una GPU de 32 GB como la V100 32 GB, A100 40 GB o RTX 5090 (32 GB). No se confirma compatibilidad con GPUs de 24 GB.
- GPU de consumo: Q4_K_M no está pensado para GPUs de 24 GB según la guía oficial (que apunta a 32 GB); no se documenta una cuantización menor probada.
- Despliegue: llama.cpp con el parche `frida-v2-llamacpp.patch` sobre el commit `0c8a9726cb38c1136401241f965f21be0368a6fb`; compilación con `-DGGML_CUDA=ON`, `-DGGML_CUDA=OFF` para CPU o Metal para Apple Silicon. El modelo base dispone de un plugin vLLM propio con su propia contabilidad de peticiones empaquetadas.
- Almacenamiento: aproximadamente 150 GB libres para el checkpoint fuente y los ficheros GGUF juntos; `--use-temp-file` requiere espacio adicional en el directorio temporal.
- Latencia y throughput: no disponibles. La model card no publica cifras y remite a medición en la GPU objetivo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. FRIDA-Decisions es un modelo de decisión especializado (scoring de candidatos) y no un modelo generativo al uso, por lo que las comparaciones directas con LLMs conversacionales de tamaño similar no serían homogéneas. Los datos de parámetros, contexto, rendimiento y disponibilidad de alternativas equivalentes figuran como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FRIDA-Decisions-V2-28B-A2.5B (GGUF) | 27,4B totales / 2,5B activos | No especificado (ejemplo: 8.192) | Apache 2.0 | GGUF | Modelo de decisión con scoring, texto e imagen |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no genera texto: devuelve puntuaciones de candidatos. No debe emplearse como chatbot generativo.
- Requiere un build parcheado de llama.cpp; cargar el GGUF de decisión en un llama.cpp estándar no funcionará según la model card.
- Idiomas limitados a ruso e inglés; el rendimiento en castellano no está documentado ni validado.
- La validación publicada se hizo sobre una porción del checkpoint en CPU, no sobre el modelo completo en CUDA; el rendimiento y la calidad en Q4_K_M a escala completa no están medidos.
- El límite de contexto del servidor se aplica por secuencia candidata, no de forma global, lo que puede afectar al diseño de peticiones con muchos candidatos.
- El límite de ocho imágenes por petición es una restricción explícita de la API de decisión.
- Riesgo de sesgo y alucinación: no documentado en la información disponible; al no generar texto, el riesgo de alucinación textual es bajo, pero la calibración de las puntuaciones en dominios no vistos no está evaluada.
- Licencia Apache 2.0 permite uso comercial, pero el parche y el commit fijado de llama.cpp deben verificarse para cumplimiento y mantenimiento a largo plazo.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación comunitaria.

## Enlaces

- [Modelo GGUF en Hugging Face](https://huggingface.co/amekhrishvili/FRIDA-Decisions-V2-28B-A2.5B-GGUF)
- [Checkpoint original y referencia de inferencia (ai-forever/FRIDA-Decisions-V2-28B-A2.5B)](https://huggingface.co/ai-forever/FRIDA-Decisions-V2-28B-A2.5B/tree/877bbc0d3d4250ffcd848b997de628fd3e8fa6b1)
- [Revisión de llama.cpp fijada por el port](https://github.com/ggml-org/llama.cpp/tree/0c8a9726cb38c1136401241f965f21be0368a6fb)
