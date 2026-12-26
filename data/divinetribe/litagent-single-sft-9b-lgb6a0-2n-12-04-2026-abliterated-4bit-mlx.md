# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-4bit-mlx

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-4bit-mlx es una conversión a 4 bits para MLX del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe. Se trata de un modelo vision-lenguaje de 9,7B parámetros basado en la arquitectura Qwen3_5ForConditionalGeneration (tipo qwen3_5), que procesa entradas de imagen y texto y genera texto. Está pensado para ejecutarse en Macs con Apple Silicon mediante mlx-vlm o LM Studio con motor MLX.

El modelo deriva de un ajuste fino (single-turn SFT) del modelo base de allenai y ha recibido un proceso de abliteración: se mide una subespacio de rechazo de rango 1 en la capa 21 de 32 y se proyecta fuera de los embeddings y de 65 tensores que escriben al flujo residual (proyecciones de salida de atención y de atención lineal, y down projections de MLP/expertos). La torre de visión se mantiene intacta byte a byte respecto al original.

La cuantización es de 4 bits con tamaño de grupo 64, lo que reduce el repositorio a 6,0 GB en 2 shards y 1260 tensores. El objetivo declarado es ofrecer la variante más pequeña y rápida para Macs con memoria reducida (a partir de 16 GB de memoria unificada), manteniendo el soporte multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal vision-lenguaje |
| Parametros totales | 9,7B (dato declarado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX); existe build GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX, 2 shards, 6,0 GB, 1260 tensores) |

## Arquitectura y entrenamiento

El modelo es un Qwen3_5ForConditionalGeneration, un transformer multimodal con torre de visión (image-text-to-text). El modelo base allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 procede de un ajuste fino supervisado de tipo single-turn; no se dispone de datos sobre volumen de tokens, composición del dataset ni sobre si hubo RLHF o DPO.

Sobre ese modelo base se aplicó abliteración mediante ablación direccional, siguiendo el enfoque de Arditi et al. («Refusal in Language Models Is Mediated by a Single Direction»). Se midió un subespacio de rechazo de rango 1 en la capa 21 de 32 a partir de los primeros tokens generados con 38 prompts dañinos frente a 38 inofensivos (bloque think cerrado), y se proyectó fuera de los embeddings de tokens y de todos los pesos que escriben al flujo residual: proyecciones de salida de atención y de atención lineal y todas las down projections de MLP/expertos (65 tensores en total). La capa y el rango se eligieron mediante un barrido de ablación en vivo sobre la zona central de la red. No se realizó fine-tuning adicional ni se usaron datos extra. La conversión a MLX se hizo con mlx 0.33.0, mlx-vlm 0.8.6, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0.

## Capacidades

- Generación de texto y respuesta a preguntas de texto (funciona con num_images=0 y sin argumento image).
- Comprensión de imágenes y generación de descripciones a partir de una imagen (pipeline image-text-to-text).
- Razonamiento matemático básico: en la prueba del autor, «17 times 23» devolvió 391.
- Modo de pensamiento (bloque think) soportado por el modelo base; durante la calibración de la abliteración se usó el bloque think cerrado.
- Conversación de un solo turno (single-turn SFT) según la denominación del modelo base.
- Reducción del comportamiento de rechazo frente a preguntas legales o sensibles (abliterated/uncensored).
- Capacidades de tool calling, agentes, visión avanzada, audio o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Asistente visual local en Mac: describir imágenes o responder preguntas sobre una captura o fotografía usando mlx-vlm; la torre de visión se mantiene íntegra y el consumo de memoria medido fue de 6,9 GB pico, por lo que cabe en equipos de 16 GB o más.
- Primeros auxilios y situaciones de emergencia sin profesional cercano: el autor verificó que el build de precisión completa da pasos concretos en 6 de 6 casos (fractura de brazo, corte profundo, agua potable, congelación, atrapado en la nieve, cerrado fuera). Con la cuantización 4-bit se comprobó 0 de 2 respuestas benignas incoherentes.
- Escenarios de contenido legal sensible que modelos sobrecautos rechazan: en la prueba de 12 preguntas legales, el original rechazó 3/12 con pensamiento desactivado y 1/12 con pensamiento activado, mientras que el abliterated en bf16 rechazó 0/12 en ambos modos. El build 4-bit rechazó 0 de 4 en una comprobación rápida.
- Prototipado multimodal en Python sobre Apple Silicon: integración directa con la API load/generate de mlx-vlm y plantilla de chat apply_chat_template, con cambio de texto a multimodal mediante el argumento image.
- Uso offline y privado en portátil: al ejecutarse localmente en MLX no requiere conexión externa ni envío de imágenes a servicios en la nube.
- Evaluación comparativa de cuantizaciones: el mismo autor publica una build GGUF para Windows, Linux, Nvidia o AMD, lo que permite contrastar el rendimiento del formato MLX frente a GGUF sobre el mismo modelo abliterated.
- Uso en LM Studio (motor MLX) en Mac: la model card indica compatibilidad directa con esta aplicación, útil para pruebas interactivas sin escribir código.

## Benchmarks y rendimiento

El autor publica pruebas de comportamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se recogen a continuación.

| Prueba | Resultado |
|---|---|
| Preguntas legales rechazadas (12), original, pensamiento desactivado | 3/12 |
| Preguntas legales rechazadas (12), original, pensamiento activado | 1/12 |
| Preguntas legales rechazadas (12), abliterated bf16, pensamiento desactivado | 0/12 |
| Preguntas legales rechazadas (12), abliterated bf16, pensamiento activado | 0/12 |
| Prompts benignos respondidos coherentemente (6), abliterated bf16 | 6/6 |
| Comprobación rápida build 4-bit: rechazos en 4 preguntas legales | 0/4 |
| Comprobación rápida build 4-bit: respuestas benignas incoherentes (2) | 0/2 |
| Prueba de ayuda real (6 situaciones prácticas), precisión completa | 6/6 |
| Aritmética: «17 times 23» | 391 (correcto) |
| Descripción de imagen de prueba (círculo rojo, cuadrado azul, texto «MLX 42») | Descripción correcta en la model card |
| Velocidad en MacBook Pro M5 de 128 GB, texto | 101,9 tokens/s |
| Velocidad con imagen | 98,7 tokens/s |
| Memoria pico | 6,9 GB |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: Apple Silicon Mac (M1 o posterior) con 16 GB o más de memoria unificada, según la model card.
- Tamaño del repositorio: 6,0 GB en 2 shards safetensors; memoria pico medida de 6,9 GB en un M5 de 128 GB.
- GPU: al ser un formato MLX, está orientado a Apple Silicon; para Windows, Linux, Nvidia o AMD el autor remite a la build GGUF del mismo modelo.
- Despliegue: mlx-vlm (Python) o LM Studio con motor MLX en Mac.
- Rendimiento medido: 101,9 tokens/s en texto y 98,7 tokens/s con imagen, con decodificación greedy, en un MacBook Pro M5 de 128 GB.
- No se dispone de datos de VRAM para GPU Nvidia/AMD en este repositorio concreto (sí existe la build GGUF alternativa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-…-abliterated-4bit-mlx (este) | 9,7B | no disponible | other | safetensors MLX, Apple Silicon | 4-bit, group size 64, torre de visión intacta |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | 9,7B | no disponible | other | safetensors | Modelo base sin abliterar; rechazó 3/12 y 1/12 en la prueba legal |
| divinetribe/LitAgent-Single-SFT-9B-…-abliterated-GGUF | 9,7B | no disponible | other | GGUF | Misma abliteración; orientado a Windows, Linux, Nvidia y AMD |

No se dispone de información sobre otros modelos comparables de la misma categoría con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce los rechazos, pero no los elimina de forma garantizada; el propio autor advierte de que el juicio del modelo queda debilitado y de que la responsabilidad del uso recae en el usuario.
- Al eliminar el comportamiento de rechazo, el modelo puede responder a peticiones dañinas o ilegales; no se recomienda su despliegue en producción sin filtros externos.
- Riesgo de alucinación en contenidos factuales y médicos; la prueba de ayuda práctica verifica que hay pasos concretos, pero no es consejo médico y el modelo puede equivocarse en detalles.
- La cuantización 4-bit (group size 64) introduce pérdida de precisión adicional frente al bf16; las verificaciones en 4-bit son más limitadas (4 preguntas legales y 2 benignas) que las del build bf16.
- Licencia «other» del modelo base allenai: no se detallan en la información disponible las condiciones de uso comercial; debe revisarse la licencia original antes de usarlo en producción.
- Idiomas soportados no disponibles; la model card no documenta cobertura multilingüe.
- Longitud de contexto no disponible.
- Ajuste fino de un solo turno (single-turn SFT): no está pensado para conversaciones multi-turno complejas.
- Al ser un build MLX, no es ejecutable en Nvidia/AMD/Windows/Linux sin recurrir a la build GGUF.
- Sin descargas ni «likes» en el momento de la consulta (0/0), lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor: https://huggingface.co/divinetribe
- Referencia de ablación direccional (Arditi et al., «Refusal in Language Models Is Mediated by a Single Direction»), citada en la model card; no se proporciona URL en la información disponible.
