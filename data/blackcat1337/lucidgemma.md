# BlackCat1337/lucidgemma

## Resumen

LucidGemma es un ajuste fino (fine-tune) del modelo vision-language multimodal google/gemma-4-26B-A4B-it, desarrollado por BlackCat1337 en el marco de la competición White Circle Halo (pista ft-gemma). Su objetivo es corregir un fallo concreto y bien documentado de los modelos VLM de frontera: la fabricación de respuestas confiadas ante objetos físicamente ocluidos. El autor reporta que el modelo base Gemma 4 presenta una tasa de alucinación bajo oclusión (U+) del 96,77%, y que LucidGemma la reduce hasta el 67,74%.

El modelo conserva la arquitectura del base (Gemma 4, mezcla de expertos con aproximadamente 26B parámetros totales y unos 4B activos, según la nomenclatura A4B) y se distribuye como safetensors en bfloat16 con pesos fusionados completos, listo para transformers. No modifica el codificador visual ni el proyector (congelados al 100%), y aplica un ajuste supervisado LoRA solo sobre el modelo de lenguaje, seguido de una fusión WiSE-FT en float32.

La relevancia actual del modelo es acotada pero específica: introduce una evaluación explícita de abstención bajo oclusión y consistencia espacial entre vistas, con métricas propias (U+ y F+) publicadas junto al modelo, algo poco habitual en fine-tunes de VLM. Está orientado a robótica de manipulación, razonamiento espacial y tareas donde el modelo debe admitir que no puede ver algo en lugar de inventarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), base gemma-4-26B-A4B-it con mezcla de expertos |
| Parámetros totales | 25.805.936.206 |
| Parámetros activos | aproximadamente 4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se distribuye en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, pesos fusionados completos, sin symlinks) |

## Arquitectura y entrenamiento

LucidGemma parte de google/gemma-4-26B-A4B-it (revisión 4d7ae4984b7db7de8f8457170b3f1a419ee76d52), un modelo multimodal de tipo mezcla de expertos con unos 25,8 mil millones de parámetros totales y aproximadamente 4 mil millones activos. El ajuste mantiene intactos el codificador visual y el proyector (verificados bit a bit mediante SHA-256), con un presupuesto de 560 tokens visuales suaves por imagen, idéntico al del base. El entrenamiento se realiza únicamente sobre el modelo de lenguaje mediante LoRA supervisado (r=32, alpha=64, dropout=0,05, sobre q/k/v/o_proj, learning rate 1,5e-5, 381 pasos, semilla 43), seguido de una fusión WiSE-FT en float32 con lambda=0,70.

Los datos de entrenamiento provienen de un generador de contrafactuales 3D certificado (G-V-O-L de cuatro capas), con escenas de sobremesa renderizadas en Blender 4.2.3 LTS Cycles CUDA sobre workers Modal L4, usando exclusivamente activos permisivos (Google Scanned Objects CC-BY-4.0 y 81 activos PBR de Poly Haven, CC0-1.0), sin texto sintético de LLM o VLM. Cada muestra pasa controles geométricos, de encuadre, de visibilidad exacta por trazado de rayos y de plantilla, además de una certificación fotográfica doble ciego (93/100 y 94/100 por dos evaluadores). Se añaden 6.094 filas totales con intercambios de anclas reales de dos vistas sobre HomebrewedDB y LINEMOD, más una repetición de VQA general con control de fugas (18/18 comprobaciones de firewall sin violaciones). El ajuste alinea además la plantilla de chat de Gemma 4 con cabecera de pensamiento vacía, dentro de Halo 1.3.0 sin modificaciones.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes (image-text-to-text).
- Respuesta a preguntas visuales (VQA) con abstención explícita cuando el objeto está ocluido.
- Razonamiento espacial entre vistas: consistencia de posición y visibilidad de objetos en escenas de sobremesa.
- Detección de oclusión física y reducción de alucinación asociada (métrica U+).
- Control de falsa abstención sobre objetos visibles (métrica F+), manteniendo respuestas correctas cuando la evidencia está presente.
- Capacidades generales multimodales conservadas (evaluadas en General-Check-150 con cinco ejes).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking: alineado con la plantilla de pensamiento vacía de Gemma 4 (etiquetas think), sin modo de razonamiento extendido documentado.

## Casos de uso

- Robótica de manipulación con oclusión: el modelo puede responder si un objeto es visible o está tapado en la escena antes de planificar una acción de agarre, gracias a su entrenamiento específico en abstención bajo oclusión y a la métrica F+ controlada (12,20% en T-LESS).
- Verificación visual en almacenes y logística: dado un par de vistas de una estantería, el modelo comprueba la consistencia espacial de los objetos y señala cuáles no puede confirmar, reduciendo falsos inventarios.
- Control de calidad en líneas de montaje: con imágenes de sobremesa, el modelo distingue piezas visibles de piezas ocultas por otras piezas y evita declarar defectos inexistentes.
- Asistentes de inspección remota: en conversaciones multi-turno con imágenes, el modelo admite limitaciones de visibilidad en lugar de fabricar respuestas, lo que resulta útil en soporte técnico guiado por cámara.
- Investigación en evaluación de VLM: sirve como referencia para estudiar el equilibrio entre abstención y alucinación, ya que publica métricas U+ y F+ junto a los pesos y el conjunto de evaluación bloqueado por SHA-256.
- Anotación asistida de datasets 3D: el modelo puede preetiquetar visibilidad y oclusión de objetos en capturas multi-vista (estilo BOP) para su posterior revisión humana.
- Docencia y demostraciones de razonamiento espacial: el walkthrough interactivo y el laboratorio de oclusión permiten mostrar en vivo cómo el modelo decide abstenerse ante evidencia insuficiente.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente, `verified: false`).

| Evaluación | Métrica | LucidGemma | Base Gemma 4 | Referencia |
|---|---|---|---|---|
| T-LESS Real-Val (180 ítems, 20 escenas, 3 semillas) | Precisión macro de escena T2/T3 | 51,82% | 42,31% | +9,51 pp |
| T-LESS Real-Val | Tasa de alucinación bajo oclusión U+ (menor es mejor) | 67,74% | 96,77% | factor 0,700× |
| T-LESS Real-Val | Tasa de falsa abstención en visibles F+ (menor es mejor) | 12,20% | no disponible | umbral 20% |
| YCB-V sellado | Falsa abstención F+ | 1,68% | no disponible | no disponible |
| General-Check-150 (5 ejes) | Precisión media | 99,33% (149/150) | 98,67% (148/150) | +0,67 pp, 0,0 pp peor eje |
| A100-80GB (verificación cruzada) | T-LESS / YCB-V / ERQA / RoboSpatial-Home | +9,24 pp / +16,56 pp / +0,00 pp / +1,32 pp | — | General-Check-150 149/150 |

El autor cita además comparaciones con Qwen3.5-9B (U+ 100,00%), Qwen3-VL-8B-Instruct (U+ 100,00%) y Cosmos-Reason1-7B (F+ 69,11% en T-LESS y 88,24% en YCB-V, con precisión en YCB-V de 0,00%).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 52 GB solo para pesos (25,8B parámetros), más overhead de activaciones y KV cache; se recomienda al menos 80 GB para margen cómodo.
- GPU recomendadas: A100-80GB (verificada por el autor), H100-80GB, NVIDIA RTX PRO 6000 Blackwell (usada en el entrenamiento). Con cuantización a 8 bits podría caber en GPUs de 48 GB, aunque no se publican cuantizaciones oficiales.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en bfloat16 sin cuantización agresiva; no hay GGUF publicado, por lo que el despliegue en consumer queda fuera del soporte documentado.
- Opciones de despliegue: transformers (formato nativo safetensors, pesos fusionados), con posibilidad de servir mediante vLLM o TGI si se valida la compatibilidad de la arquitectura gemma4; llama.cpp y Ollama requerirían conversión a GGUF no disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucidGemma | 25,8B totales / ~4B activos | no disponible | VLM con abstención bajo oclusión | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | VLM generalista base | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | VLM generalista | no disponible | Hugging Face |
| nvidia/Cosmos-Reason1-7B | 7B | no disponible | VLM con razonamiento físico | no disponible | Hugging Face |

En la métrica de alucinación bajo oclusión (U+), el autor sitúa a LucidGemma en 67,74% frente al 96,77% del base y el 100,00% de los Qwen citados; en falsa abstención (F+), LucidGemma queda en 12,20% frente al 69,11% de Cosmos-Reason1-7B en T-LESS. No se dispone de comparaciones verificadas independientes ni de datos de contexto para el resto de modelos.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; no hay validación externa publicada.
- La tasa de alucinación bajo oclusión sigue siendo alta en términos absolutos (67,74%): el modelo mejora al base pero dista de resolver el problema.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- La longitud de contexto no se especifica, lo que dificulta planificar conversaciones largas o múltiples imágenes por consulta.
- El modelo está especializado en escenas de sobremesa y objetos de datasets BOP (T-LESS, YCB-V, LINEMOD); su generalización a dominios visuales muy distintos no está evaluada.
- No se publican cuantizaciones (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo y en entornos con VRAM reducida.
- Riesgo de sesgo por composición del dataset: activos 3D permisivos y escenas renderizadas, con posible brecha respecto a imágenes reales de dominio abierto.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los activos de terceros (Google Scanned Objects, Poly Haven) para uso comercial.
- El entrenamiento se realizó con LoRA sobre el LM y fusión WiSE-FT; no se documentan evaluaciones de seguridad, sesgo social ni robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackCat1337/lucidgemma
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-train
- Suite de evaluación: https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-eval
- Trayectorias de agente saneadas: https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-trajectories
- Walkthrough interactivo: https://lucid-gemma.lovable.app
- Espejo estático en Hugging Face Spaces: https://huggingface.co/spaces/BlackCat1337/gemma-trace-v5-writeup
- Paper de referencia citado: arxiv:2605.30557 (no disponible el enlace directo en la información proporcionada)
