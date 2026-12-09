# abbuibuibui/kikyokushida-Lora

## Resumen

Kikyo Kushida LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes anime, entrenado por el usuario abbuibuibui para representar al personaje Kikyo Kushida de la serie *Classroom of the Elite*. El repositorio contiene en realidad dos linajes distintos de adaptadores: en la raíz, un LoRA para la arquitectura SDXL pensado para el modelo base waiIllustriousSDXL v17 (familia Illustrious), y en el subdirectorio `moss/`, un LoRA entrenado sobre MOSS-Image Base, una arquitectura distinta que no es SDXL. Ambos comparten el mismo dataset de 99 imágenes etiquetadas manualmente.

El modelo resuelve el problema de consistencia de personaje en pipelines de difusión: permite generar de forma fiable a un personaje concreto con hasta cinco variantes de vestuario (uniforme escolar, ropa de gimnasia, ropa casual, chándal y variantes MOSS). El autor publica siete pesos para el linaje SDXL (E1–E7) y diez para el linaje MOSS (E1–E10), con recomendaciones explícitas basadas en evaluaciones comparativas propias: E3 al 0,8 para SDXL y E9 al 1,0 para MOSS.

Es relevante ahora porque ejemplifica una práctica creciente en la comunidad: publicación de múltiples checkpoints intermedios con evaluación comparativa documentada (semillas fijas, manifiestos con SHA-256), en lugar de entregar únicamente el último epoch. El repositorio ocupa 3,1 GB y acumula 130 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet + doble codificador de texto (linaje SDXL); LoRA dim 32 / alpha 1 solo sobre DiT con codificador de texto congelado (linaje MOSS) |
| Parametros totales | no disponible (adaptador LoRA; rank 32 / alpha 16 en linaje SDXL) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16/fp32 según entrenamiento) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El linaje principal es un LoRA de rango 32 y alpha 16 aplicado sobre UNet y ambos codificadores de texto de un modelo SDXL de la familia Illustrious (base waiIllustriousSDXL v17). Se entrenó con AdamW8bit, learning rate de 1e-4 para el UNet y 5e-5 para el text encoder, scheduler cosine, precisión bf16, buckets de 1024 y batch size 1. El dataset consta de 99 imágenes seleccionadas y revisadas manualmente (64 de uniforme escolar, 14 de ropa de gimnasia, 9 de ropa casual, 12 de chándal) a partir de 293 candidatas originales; las 194 restantes no se incluyeron ni en el entrenamiento ni en el repositorio de datos.

El linaje MOSS-Image es independiente: LoRA de dimensión 32 y alpha 1 que entrena únicamente el DiT, con el codificador de texto congelado, sobre MOSS-Image Base en bf16. Se usaron 99 imágenes con repeats 3, 10 epochs, aproximadamente 743 pasos, AdamW con learning rate constante de 1e-4, VAE en fp32, batch 4 y gradient checkpointing. Las captions de este linaje son frases en lenguaje natural, no las cadenas de etiquetas del dataset SDXL. Las imágenes de muestra se renderizaron con MOSS Cat Tower v2 en bf16 usando Euler, 50 pasos, CFG 3, shift 5, SLG con saltos incondicionales en 22/24/26 y lienzo de 1088×1456.

## Capacidades

- Generación de imágenes anime de un personaje concreto (Kikyo Kushida) con identidad estable: pelo rubio corto tipo bob, flequillo, cinta para el pelo y ojos violeta.
- Control de vestuario mediante palabras de activación específicas: `kikyo_kushida_school_uniform`, `kikyo_kushida_gym_uniform`, `kikyo_kushida_casual` y `kikyo_kushida_tracksuit`.
- Composición de escenas en interiores y exteriores, planos de medio cuerpo y cuerpo entero, poses dinámicas (carrera) y escenas nocturnas.
- Integración con pipelines SDXL/Illustrious/NoobAI mediante etiquetas de estilo tipo Danbooru y prompt negativo convencional.
- Integración con pipelines MOSS-Image mediante prompts en lenguaje natural que comienzan por `kikyo_kushida.`
- Compatibilidad con herramientas de posprocesado como ADetailer para el retocado de rostros.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalities de audio o vídeo: es un adaptador de difusión de imagen.

## Casos de uso

- Ilustración de fan art con consistencia de personaje: el LoRA permite generar variaciones de Kikyo Kushida en distintos escenarios manteniendo rasgos faciales y peinado, usando E3 al 0,8 sobre waiIllustriousSDXL v17 con Euler a, 28 pasos, CFG 4,5 y CLIP skip 2.
- Creación de hojas de personaje y referencias de vestuario: combinando las cuatro palabras de activación de ropa se pueden producir paneles comparativos del mismo personaje en uniforme, gimnasia, casual y chándal para documentación de proyectos.
- Generación de key visuals para proyectos de doujin o fan comics: el control de vestuario y la estabilidad de identidad reducen el número de iteraciones necesarias para obtener una ilustración usable en portada o promoción.
- Prototipado rápido de escenas narrativas: con ventanas de 768×1152 y CFG moderado se generan borradores de viñetas o ilustraciones de escena que luego se retocan externamente.
- Pruebas de pipelines de difusión en investigación: el repositorio sirve como caso de estudio de evaluación por epochs con semillas fijas y manifiestos SHA-256, útil para comparar metodologías de selección de checkpoints.
- Integración en flujos de trabajo con MOSS-Image: para usuarios de esa arquitectura, el LoRA E9 al 1,0 permite generar al personaje con prompts en lenguaje natural, útil en pipelines que no usan etiquetas Danbooru.
- Retoque asistido con ADetailer: incluyendo la identidad y los rasgos físicos en el prompt facial se evita la deriva hacia otros personajes durante el refinado de rostros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud de personaje) en la información disponible. El autor documenta una evaluación comparativa cualitativa entre epochs:

| Ronda | Condiciones | Resultado |
|---|---|---|
| Ronda 1: uniforme escolar, medio cuerpo, E1–E7 | seed 20260912, mismo sampler, resolución, CFG y LoRA 0,8 | E1–E2 no estabilizan el uniforme objetivo; desde E3 aparecen correctamente la chaqueta roja y el lazo azul |
| Ronda 2: ropa de gimnasia, cuerpo entero en carrera, E3–E7 | seed 20260913, nueva semilla fija | E3 mantiene mejor la camiseta blanca con ribete rojo y pantalón corto rojo; E4–E5 sobretiñen de rojo la parte superior; E6–E7 recuperan el blanco pero exageran el contorno del pecho |

Los parámetros de evaluación y los hashes SHA-256 de cada imagen están en `evaluation/round1_epoch_compare/manifest.json` y `evaluation/round2_gym_compare/manifest.json`. Para el linaje MOSS solo se publican seis imágenes de muestra seleccionadas de E9, no una matriz completa de evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un LoRA sobre SDXL, los requisitos son los del modelo base (típicamente 8–12 GB en fp16 para 1024×1024, según implementación).
- GPU recomendadas: no especificadas por el autor; cualquier GPU capaz de ejecutar SDXL o MOSS-Image en bf16.
- GPU de consumo: el linaje SDXL es ejecutable en GPUs de consumo con suficiente VRAM para el modelo base; no se confirma compatibilidad con modelos concretos.
- Opciones de despliegue: no se documentan explícitamente; el repositorio usa la librería `diffusers`, y el formato safetensors es compatible con los cargadores habituales de LoRA.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 3,1 GB; el checkpoint E9 del linaje MOSS ocupa 148.825.840 bytes.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los dos linajes del repositorio no son intercambiables: el LoRA de la raíz solo funciona con modelos SDXL de la familia Illustrious; el de `moss/` solo con MOSS-Image. Mezclar pesos, prompts o negativos entre ambos produce resultados incorrectos.
- El linaje SDXL es incompatible con SD 1.5 y SD 2.x.
- El linaje MOSS no debe usarse con waiIllustriousSDXL ni con las cadenas de etiquetas de ese linaje; requiere prompts en lenguaje natural y no admite apilar LoRA de estilo.
- Riesgo de deriva de identidad: al usar ADetailer para retocar rostros, si no se incluyen la identidad y los rasgos físicos en el prompt facial, el personaje puede transformarse en otro.
- Los epochs E4 y E5 del linaje SDXL sobretiñen de rojo la ropa de gimnasia; E6 y E7 exageran el contorno del pecho. El autor recomienda E3 por evaluación, no por número de epoch.
- En el linaje MOSS, el archivo sin numerar `moss/kikyo_kushida.safetensors` corresponde a E10 y no es el recomendado; el peso sugerido es E9.
- La licencia creativeml-openrail-m impone restricciones de uso comercial; deben revisarse sus términos antes de explotación comercial.
- El modelo es una obra derivada no oficial de un personaje con derechos de autor de terceros; la responsabilidad sobre el uso y la legalidad del material de entrenamiento recae en el usuario.
- El autor prohíbe explícitamente usos ilegales, fraudulentos, de acoso o de explotación.
- No se han publicado métricas cuantitativas de calidad ni evaluaciones independientes; las recomendaciones de epoch se basan en pruebas cualitativas del propio autor.
- El dataset de entrenamiento es reducido (99 imágenes), lo que puede limitar la generalización a poses, ángulos y estilos muy alejados de los vistos en entrenamiento.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/abbuibuibui/kikyokushida-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/kikyokushida-Dataset
- README en inglés: https://huggingface.co/abbuibuibui/kikyokushida-Lora/blob/main/README_EN.md
- Comparativa ronda 1 (uniforme escolar): https://huggingface.co/abbuibuibui/kikyokushida-Lora/blob/main/evaluation/round1_epoch_compare/round1_epoch_compare.jpg
- Comparativa ronda 2 (ropa de gimnasia): https://huggingface.co/abbuibuibui/kikyokushida-Lora/blob/main/evaluation/round2_gym_compare/round2_gym_compare.jpg
- Manifiesto ronda 1: https://huggingface.co/abbuibuibui/kikyokushida-Lora/blob/main/evaluation/round1_epoch_compare/manifest.json
- Manifiesto ronda 2: https://huggingface.co/abbuibuibui/kikyokushida-Lora/blob/main/evaluation/round2_gym_compare/manifest.json
