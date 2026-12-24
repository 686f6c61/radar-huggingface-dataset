# CUDAOUTOFMEMORY/CLEAR

## Resumen

CLEAR es un modelo multimodal unificado orientado a la comprensión de imágenes degradadas (baja resolución, ruido, desenfoque, compresión, etc.), desarrollado por el autor de Hugging Face CUDAOUTOFMEMORY (Xiangzhao Hao y colaboradores) y presentado en AAAI 2027. Se construye como un ajuste fino de `ByteDance-Seed/BAGEL-7B-MoT`, aprovechando la ruta generativa interna del modelo base como mecanismo de razonamiento visual intermedio para reconstruir evidencia visual antes de responder preguntas sobre la imagen.

El checkpoint publicado es la variante final de un pipeline en dos etapas: un SFT con conciencia de degradación más un puente de representación latente, seguido de un entrenamiento con GRPO intercalado. El resultado es un modelo de 14.607 millones de parámetros totales (configuración MoE heredada de BAGEL-7B-MoT) que mejora de forma consistente al Bagel-7B base en benchmarks de comprensión multimodal degradada (MMD-Bench AVG 64,97 frente a 59,57; R-Bench 67,07 frente a 61,64).

Es relevante porque plantea un enfoque distinto al restaurado clásico: en lugar de reconstruir la imagen a nivel de píxel, el modelo genera hipótesis visuales latentes que alimentan el razonamiento posterior, lo que reduce el coste de preprocesado y mantiene el pipeline dentro del propio modelo unificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal unificada tipo BAGEL (LLM + ViT + VAE generativo, MoE) |
| Parametros totales | 14.607.260.128 (14,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (incluye `model.safetensors` y VAE FLUX `ae.safetensors`) |

## Arquitectura y entrenamiento

CLEAR hereda la arquitectura unificada de `ByteDance-Seed/BAGEL-7B-MoT`, que combina un modelo de lenguaje Mixture-of-Experts con un codificador visual ViT y un VAE generativo (FLUX) para producción de latentes de imagen. Sobre esa base, CLEAR añade un mecanismo adaptativo que decide cuándo invocar la ruta generativa interna: si la evidencia visual de la imagen degradada es insuficiente, el modelo genera latentes de denoising y los inyecta en el razonamiento posterior en lugar de responder directamente.

El entrenamiento se realizó en dos fases: (1) un SFT con conciencia de degradación (`Degradation-Aware SFT`) acompañado de un puente de representación latente (`Latent Representation Bridge`), y (2) un ajuste con `Interleaved GRPO` para refinar la política de invocación generativa. El checkpoint publicado corresponde a la variante `CLEAR-RL`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre RLHF/DPO.

## Capacidades

- Comprensión visual de imágenes degradadas (ruido, desenfoque, compresión, baja resolución) mediante razonamiento generativo intermedio.
- Generación de latentes visuales internos (VAE FLUX) como hipótesis de evidencia para el razonamiento.
- Visual Question Answering (VQA) multimodal de un solo turno.
- Razonamiento multimodal en benchmarks como MMBench, MM-Vet, MMVP, CV-Bench, MMStar, RealWorldQA, MMD-Bench y R-Bench.
- Capacidad generativa de imágenes heredada del backbone BAGEL (no destacada en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponibles de forma explícita.
- Multilingüe: limitado a inglés según los metadatos (`language: en`).

## Casos de uso

- **VQA sobre imágenes de vigilancia o CCTV**: el modelo puede responder preguntas sobre fotogramas con ruido o baja resolución sin requerir un restaurado previo, gracias a su ruta generativa interna que sintetiza evidencia visual antes de responder.
- **Análisis de imágenes médicas degradadas (investigación)**: útil en escenarios donde la adquisición es ruidosa y se requiere descripción o clasificación asistida; el modelo evalúa la evidencia y genera hipótesis visuales cuando la señal es pobre.
- **Procesado de capturas históricas o documentos escaneados**: soporta preguntas de comprensión sobre imágenes comprimidas o con artefactos, integrable en pipelines de digitalización donde no se puede aplicar restauración por imagen individual.
- **Sistemas de accesibilidad**: descripción automática de imágenes subidas por usuarios con calidad irregular (móviles, compresión agresiva) sin necesidad de preprocesado específico.
- **Verificación visual en comercio electrónico**: revisión de fotos de producto con baja calidad para responder a preguntas del comprador; el modelo compensa la pérdida de detalle mediante la generación de latentes internos.
- **Investigación en opinión multimodal**: punto de partida para experimentos sobre razonamiento adaptativo y uso de caminos generativos en modelos unificados, con código y dataset `MMD-Bench` liberados.
- **Robótica o visión embarcada (prototipado)**: escenarios con sensores de baja calidad donde el modelo decide si necesita "reimaginar" la escena antes de actuar; requiere adaptación por el tamaño del modelo.

## Benchmarks y rendimiento

Tabla publicada en la model card (los valores corresponden a MMD-Bench Hard y R-Bench):

| Modelo | MMBench | MM-Vet | MMVP | CV-Bench | MMStar | RealWorldQA | MMD AVG | R-Bench |
|---|---|---|---|---|---|---|---|---|
| Bagel-7B (base) | 67,88 | 45,09 | 65,66 | 64,81 | 55,53 | 58,43 | 59,57 | 61,64 |
| CLEAR-SFT | 72,06 | 47,56 | 70,33 | 70,51 | 57,67 | 60,13 | 63,04 | 65,65 |
| CLEAR-RL (este checkpoint) | 72,52 | 51,97 | 71,33 | 72,25 | 60,67 | 61,05 | 64,97 | 67,07 |

## Requisitos de hardware

- Modelo de 14,6 B parámetros en formato safetensors; el repo ocupa 29,5 GB, coherente con fp16/bf16 de los pesos más el VAE FLUX.
- VRAM estimada para inferencia en bf16: alrededor de 30-35 GB solo para pesos, más activaciones; en cuantización 8 bits rondaría los 15-18 GB y en 4 bits unos 8-10 GB (estimaciones a partir del tamaño, no confirmadas en la documentación del modelo).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000. Fuera de rango para GPUs consumer de gama alta sin cuantización intensa (RTX 4090 con 24 GB no carga el modelo en bf16).
- En GPUs consumer podría ejecutarse con cuantización de 4 bits (RTX 4090 o superior) si el código custom del repositorio soporta cuantización; no confirmado.
- Opciones de despliegue: el modelo requiere el código custom del repositorio `haoxiangzhao12138/CLEAR` (la model card indica explícitamente que no es compatible con `AutoModelForCausalLM`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- La instalación documentada requiere `flash-attn==2.7.4.post1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMD AVG | R-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CLEAR-RL | 14,6 B | no disponible | 64,97 | 67,07 | Apache-2.0 | HF (CUDAOUTOFMEMORY/CLEAR) |
| CLEAR-SFT | 14,6 B | no disponible | 63,04 | 65,65 | Apache-2.0 | misma familia |
| Bagel-7B-MoT | ~14 B (7 B activos en MoE, según nombre) | no disponible | 59,57 | 61,64 | Apache-2.0 | HF (ByteDance-Seed/BAGEL-7B-MoT) |

No se dispone de comparativas con otros modelos de restauración de imagen o VQA degradado en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto estrictamente de investigación en VQA sobre imágenes degradadas y razonamiento multimodal; no está pensado como restaurador de imagen a nivel de píxel.
- Los latentes generados representan hipótesis útiles para la tarea, no una restauración fiel de escenas no observadas; puede haber alucinación visual plausible pero incorrecta.
- Solo soporta inglés según los metadatos.
- No es compatible con librerías estándar como `transformers` (`AutoModelForCausalLM`); requiere el código custom del repo de CLEAR, lo que complica el despliegue en producción.
- Licencia Apache-2.0 en pesos y código, sujeta a los términos aguas arriba de `ByteDance-Seed/BAGEL-7B-MoT` (también Apache-2.0) y a componentes de terceros del repositorio de código.
- Adopción muy baja (14 descargas, 0 likes al momento de la ficha); documentación de despliegue, cuantización y contexto poco desarrollada.
- No se documentan sesgos conocidos, aunque hereda los del backbone BAGEL y los datos de entrenamiento multimodal subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CUDAOUTOFMEMORY/CLEAR
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Paper (arXiv): https://arxiv.org/abs/2604.04780
- Código: https://github.com/haoxiangzhao12138/CLEAR
- Página del proyecto: https://haoxiangzhao12138.github.io/CLEAR/
- Dataset MMD-Bench: https://huggingface.co/datasets/CUDAOUTOFMEMORY/MMD-Bench
