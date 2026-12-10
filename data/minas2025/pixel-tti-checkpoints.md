# minas2025/pixel-tti-checkpoints

## Resumen

pixel-tti es una familia de generadores de pixel art condicionados por texto, entrenados desde cero en espacio de píxeles a resolución nativa. Lo desarrolla el usuario independiente minas2025 y se publica en Hugging Face como un repositorio de checkpoints con tres niveles de resolución: 16×16, 32×32 y 64×64 píxeles. Cada nivel emplea una UNet pequeña propia con un codificador de texto CLIP ViT-B/32 congelado, y el muestreo se realiza mediante rectified flow con pesos EMA.

El modelo resuelve un nicho concreto: la generación de sprites y assets de pixel art de baja resolución sin recurrir a superresolución ni a difusión en espacio latente. Al operar directamente en píxeles a la resolución objetivo, evita artefactos de reescalado y produce imágenes con rejilla de píxeles nítida, algo relevante para pipelines de videojuegos, prototipado de assets y datasets sintéticos de pixel art.

La relevancia es limitada pero específica: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el tamaño total es de 0,5 GB y la licencia es "other" sin términos detallados en la model card. El nivel de 32×32 se declara como el más sólido, con 25 de 32 aciertos claros sobre prompts no vistos. No se dispone de información sobre idiomas soportados ni sobre resultados de benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UNet de difusión en espacio de píxeles con codificador de texto CLIP ViT-B/32 congelado |
| Parámetros totales | ~30 M (16px, base 128); ~16 M (32px, base 96); ~62 M (64px, base 144) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por texto CLIP, sin ventana de contexto declarada) |
| Tipos de cuantización | no disponible (checkpoints en `state_dict` PyTorch, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible |
| Licencia | other (términos no detallados en la model card) |
| Formato de pesos | `.pt` (diccionario con `model`, `ema` y `step`) |

## Arquitectura y entrenamiento

Cada nivel de resolución es una UNet independiente entrenada desde cero en espacio de píxeles, sin VAE ni espacio latente. El condicionamiento textual proviene de un CLIP ViT-B/32 congelado. El muestreo usa rectified flow con pesos EMA, entre 80 y 100 pasos Euler y classifier-free guidance con escala 2,0. El checkpoint se guarda como un diccionario con el estado del modelo, el estado EMA y el número de paso.

Los datos de entrenamiento varían por nivel: el de 16px usa el dataset v6/16 con 1.404.065 filas y 120.000 pasos; el de 32px usa v5/32 con 180.598 filas, 120.000 pasos más 40.000 de fine-tuning de simetría; el de 64px usa v5/64 con 177.254 filas y 120.000 pasos, con una variante adicional de 60.000 pasos de fine-tuning con aumento de captions. El fine-tuning de simetría del nivel de 32px refleja únicamente muestras cuya propia puntuación de simetría supera 0,82, de modo que los sprites asimétricos conservan su orientación. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de imágenes de pixel art condicionadas por texto a 16×16, 32×32 y 64×64 píxeles.
- Producción de sprites y assets en resolución nativa, sin reescalado ni superresolución.
- Mejor adherencia a prompts en el nivel de 32×32 (25/32 aciertos claros sobre captions no vistos).
- Fine-tuning de simetría en 32px para sprites simétricos sin perder orientación en los asimétricos.
- Variante de 64px con fine-tuning de aumento de captions para mejorar la cobertura textual.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado rápido de sprites para videojuegos: el nivel de 32×32 genera assets de 32×32 píxeles directamente utilizables en motores 2D, con la ventaja de que la salida ya está en la rejilla nativa y no requiere posprocesado de reescalado.
- Generación de datasets sintéticos de pixel art: los tres niveles permiten producir lotes de imágenes etiquetadas por prompt para entrenar clasificadores o modelos de aumento de datos, aprovechando el bajo coste computacional de UNets de 16 a 62 M de parámetros.
- Creación de iconos e items de inventario: el nivel de 16×16 es adecuado para iconos de interfaz y objetos pequeños, donde la simetría y la silueta simple importan más que el detalle.
- Exploración conceptual de estilos de pixel art: con 80-100 pasos Euler y cfg 2,0 se pueden generar variantes de un mismo prompt para evaluar direcciones artísticas antes de encargar trabajo manual.
- Aumento de datos para clasificadores de sprites: la variante de 64px con captions aumentados permite generar muestras diversas a mayor resolución para entrenar modelos de visión que operen sobre pixel art.
- Docencia y experimentación con difusión en espacio de píxeles: al ser modelos pequeños entrenados desde cero, sirven para estudiar rectified flow, condicionamiento CLIP congelado y fine-tuning de simetría en un entorno de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card aporta únicamente una evaluación cualitativa de adherencia a prompts:

| Nivel | Evaluación declarada |
|---|---|
| 16px | 13/16 aciertos claros |
| 32px | 25/32 claros, 4 parciales, 3 fallos |
| 64px | 15/32 a 50k pasos |

Los fallos del nivel de 32px se concentran en objetos finos (ambos prompts de `sword`) y en contenedores. El nivel de 64px renderiza limpiamente pero se adhiere peor a los prompts, con captions mucho menos diversos (3.259 plantillas frente a 11.000 en 32px).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los tres niveles, dado el tamaño de los modelos (16 a 62 M de parámetros) y el codificador CLIP ViT-B/32 congelado.
- GPU recomendadas: cualquier GPU consumer moderna; una RTX 3060 o superior es más que suficiente. También cabe en CPU para generación por lotes pequeños.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas GTX 1650 y RTX 3050.
- Opciones de despliegue: al publicarse solo como checkpoints `.pt` con `state_dict`, requiere un script de inferencia propio con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a difusión).
- Latencia y throughput: no disponibles; con 80-100 pasos Euler por muestra y modelos de decenas de millones de parámetros, se espera latencia baja en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría (generadores de pixel art condicionados por texto). Se indica "no disponible".

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad y sin garantías de mantenimiento.
- Licencia "other" sin términos detallados en la model card: riesgo legal para uso comercial; es necesario contactar con el autor antes de integrarlo en producción.
- Idiomas soportados no declarados; el comportamiento multilingüe es desconocido.
- El nivel de 64px se adhiere peor a los prompts que el de 32px y tiene captions menos diversos.
- Fallos documentados en objetos finos (espadas) y contenedores en el nivel de 32px.
- Riesgo de alucinación visual: al ser un modelo generativo pequeño, puede producir sprites incoherentes o ignorar partes del prompt.
- Solo se publican pesos `.pt`; no hay variantes GGUF, ONNX ni scripts de inferencia empaquetados, lo que añade trabajo de integración.
- No se documentan sesgos demográficos ni de estilo; el dataset de entrenamiento no está descrito en composición.
- No apto para generación de imágenes fotorrealistas ni de alta resolución: está especializado en pixel art de 16 a 64 píxeles.

## Enlaces

- Hugging Face: https://huggingface.co/minas2025/pixel-tti-checkpoints
