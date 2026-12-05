# ayushgawai/data266-lab2-sd15-rank8

## Resumen

`data266-lab2-sd15-rank8` es un adaptador LoRA de rango 8 entrenado sobre Stable Diffusion 1.5 para generación de imágenes texto-a-imagen con estética anime, concretamente sobre el dataset `lambda/naruto-blip-captions`. Lo desarrolla el usuario `ayushgawai` en el contexto de un trabajo de laboratorio del curso DATA 266, y no constituye un modelo base autónomo: requiere cargar el checkpoint original de SD1.5 y aplicar los pesos LoRA sobre el pipeline.

El adaptador modifica únicamente las capas de atención del UNet con un rango y alpha de 8, sumando 1.594.368 parámetros entrenables sobre los aproximadamente 860 millones del UNet de SD1.5. El entrenamiento se realizó con 3.000 actualizaciones, batch físico 1 y acumulación 8 (batch efectivo 8), durante 1.731 horas-GPU y con un pico de 3,72 GiB de memoria asignada.

Su relevancia es limitada y estrictamente académica: el autor lo describe como un "default de ingeniería" de bajo rango, no como un modelo seleccionado por calidad, y restringe el uso a investigación no comercial. El dataset de origen no declara licencia y contiene personajes con derechos de autor, lo que impide cualquier redistribución o uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (atención) sobre UNet de Stable Diffusion 1.5 (difusión latente, transformer convolucional) |
| Parámetros totales | No disponible (adaptador: 1.594.368 parámetros entrenables) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; prompt sin ventana de contexto definida) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | No disponible (los prompts del dataset son captions BLIP en inglés) |
| Licencia | CreativeML OpenRAIL-M (heredada del modelo base); dataset de origen sin licencia declarada |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`, 6.414.992 bytes) |
| Rank / alpha LoRA | 8 / 8 |
| Resolución de entrenamiento | 512×512 (resize RGB y center crop) |
| Modelo base | `stable-diffusion-v1-5/stable-diffusion-v1-5@451f4fe16113bff5a5d2269ed5ad43b0592e9a14` |
| Revisión del adaptador | `a2ef155a86e06d4be13f5caa9aeaac895e817c49`, subcarpeta `adapter-003000` |
| SHA256 de pesos | `5a0c930302e673f5168095e94c629420f9c091e5fdc1ebbacc5eed30bbba2663` |

## Arquitectura y entrenamiento

El adaptador emplea Low-Rank Adaptation (LoRA, arXiv:2106.09685) aplicada a las capas de atención del UNet de SD1.5, con rango y alpha fijados en 8. Los pesos maestros y del adaptador se mantienen en float32 mientras la autocast se realiza en bf16. El entrenamiento usó AdamW con learning rate 5e-05, calentamiento de 150 pasos y schedule coseno, durante 3.000 actualizaciones con semilla 266. El coste total fue de 6.234,624 segundos (1,731840 horas-GPU) con un pico de 3,721233 GiB de memoria asignada.

Los datos provienen de `lambda/naruto-blip-captions@1ed13e8ef280bd45e3bbac4cfa8bbd9d64ec9f89`: 1.221 imágenes limpias sin corruptos ni duplicados exactos, divididas en 1.099 de entrenamiento y 122 de test reservado (excluidas del entrenamiento). Las imágenes se redimensionaron y recortaron a 512×512. El autor advierte que el contenido es anime muy estrecho y que los captions BLIP son repetitivos, lo que limita la generalización. No se menciona RLHF, DPO ni ningún proceso de alineación adicional.

## Capacidades

- Generación de imágenes texto-a-imagen en el dominio anime/Naruto sobre el que fue entrenado.
- Especialización de estilo: modifica la estética del UNet de SD1.5 hacia el dominio del dataset, no añade capacidades nuevas al modelo base.
- Compatibilidad con el pipeline `diffusers` mediante `load_lora_weights`, incluyendo revisión y subcarpeta fijas.
- Integración con el safety checker original de SD1.5, que el autor mantiene activado en todas las generaciones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión de entrada, audio ni capacidades multimodales más allá del texto-a-imagen.
- Capacidades multilingües: no documentadas; los captions de entrenamiento están en inglés.

## Casos de uso

- Investigación académica sobre fine-tuning con LoRA: el adaptador sirve como referencia reproducible de un entrenamiento de rango 8 con hiperparámetros e infraestructura documentados (semilla, LR, schedule, horas-GPU), útil para comparar configuraciones en un curso o paper.
- Estudio de evaluación de modelos generativos: el autor publica métricas KID, CLIP y LPIPS con protocolo fijo (DDIM, 30 pasos, CFG 7.5, 512 px, 20 prompts congelados y semillas 0/1), lo que permite reproducir el experimento y analizar la variabilidad de estimadores en muestras pequeñas.
- Auditoría de seguridad y sesgos: los recuentos de flags del safety checker (0/4/3 sobre 40 generaciones para base/rank8/rank32) permiten estudiar cómo el fine-tuning altera la tasa de activación del filtro.
- Análisis de memorización: el autor compara diez salidas de rank8 con las 1.099 imágenes de entrenamiento mediante similitud CLIP más cercana, un caso práctico para estudiar riesgo de copia en adaptadores de bajo rango.
- Docencia sobre pipelines de difusión: el uso con `pipe.load_lora_weights` y revisión fijada es un ejemplo concreto de gestión de versiones y reproducibilidad en `diffusers`.
- Prototipado de estética anime en contexto privado de curso: generación de ilustraciones de estilo Naruto para demostraciones internas, siempre que se respeten las restricciones de licencia y derechos de imagen.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| KID | 0,03367935 | DDIM, 30 pasos, CFG 7.5, 512 px; 17 imágenes in-domain vs 122 de test |
| KID (desviación estándar de subconjuntos) | 0,00893697 | 100 subconjuntos de 17 |
| CLIP score | 32,560404 | 100 × max(0, coseno) sobre 36 imágenes sin bloquear |
| LPIPS medio (dos semillas) | 0,75099598 | 17 pares |
| Tasa de flags del safety checker | 4 de 40 | Rank8; base 0/40, rank32 3/40 |
| Win rate humano estilo/prompt | Pendiente | No se han recogido votos reales |

El autor advierte explícitamente que la estimación de KID es ruidosa por el tamaño muestral y que la desviación estándar de subconjuntos no es un intervalo de confianza. No se han publicado comparaciones con otros adaptadores en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador añade un coste despreciable; el pipeline SD1.5 completo en fp16 requiere aproximadamente 4-6 GB de VRAM, aunque este dato no está confirmado en la información disponible.
- Entrenamiento: pico de 3,721233 GiB de memoria asignada con batch físico 1, acumulación 8 y autocast bf16, según el autor.
- GPU recomendadas: no especificadas; por el uso de bf16 se infiere compatibilidad con GPUs Ampere o superiores (A100, RTX 30xx/40xx), aunque no se documenta.
- Cabe en GPU de consumo: probablemente sí para inferencia en fp16 (no confirmado); el entrenamiento reportado con menos de 4 GiB asignados sugiere viabilidad en GPUs de gama media.
- Opciones de despliegue: `diffusers` con `load_lora_weights`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| data266-lab2-sd15-rank8 | LoRA sobre SD1.5 | 1.594.368 entrenables | 512×512 | CreativeML OpenRAIL-M + restricciones del dataset | Pesos privados según el autor |
| Stable Diffusion 1.5 (base) | Difusión latente | ~860 M (UNet) | 512×512 | CreativeML OpenRAIL-M | Público en Hugging Face |
| Adaptadores LoRA genéricos sobre SD1.5 | LoRA | Variable | 512×512 | Variable | Público en Hugging Face |

No se dispone de datos de rendimiento comparables con otros adaptadores en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy estrecho: solo anime/Naruto; el autor reconoce que el contenido limitado y los captions BLIP repetitivos reducen la generalización.
- Fallos en recuento de objetos y relaciones espaciales en los ejemplos guardados.
- Riesgo de memorización: la similitud CLIP con las imágenes de entrenamiento es solo diagnóstica y no descarta copia del material original.
- Licencia del dataset no declarada y con personajes con derechos de autor: no se conceden derechos sobre el material fuente ni sobre la propiedad intelectual de los personajes.
- Uso restringido a investigación no comercial; cualquier redistribución o uso más allá del contexto privado del curso requiere aclarar los derechos del dataset.
- Los pesos son privados según el autor; el acceso a la cuenta no garantiza acceso del evaluador.
- El safety checker de SD1.5 está activado y las sustituciones por imagen negra se conservan y excluyen de las métricas, lo que puede reducir la calidad aparente en algunos prompts.
- No hay validación humana: los win rates de estilo y coincidencia con el prompt están pendientes y no se han recogido votos.
- Rank 8 fue fijado antes de las métricas como default de ingeniería; el autor no lo presenta como ganador de calidad frente a rank 32.
- No se documentan sesgos específicos más allá de los inherentes al dataset y al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayushgawai/data266-lab2-sd15-rank8
- Modelo base SD1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/lambda/naruto-blip-captions
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Paper sobre memorización: https://arxiv.org/abs/2301.13188
