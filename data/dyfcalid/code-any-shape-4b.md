# Dyfcalid/code-any-shape-4b

## Resumen

Code-Any-Shape-4B es un modelo vision-lenguaje de 4.539 millones de parámetros (4,54B en bf16) desarrollado por Dyfcalid, un fine-tune completo de Qwen3.5-4B. Su tarea es convertir una única imagen de un objeto sin textura en un programa GeoFunc escrito en Python que, al ejecutarse en Blender, reconstruye la geometría 3D del objeto. El modelo resuelve el problema de la generación 3D feedforward desde una sola vista, sustituyendo la salida de mallas o nubes de puntos por código procedural editable.

La relevancia del modelo está en su enfoque: en lugar de predecir geometría directamente, escribe un programa paramétrico donde las dimensiones clave quedan como constantes nombradas, de modo que el resultado se puede editar modificando el código. Según la model card, en CAS-Bench (2.000 formas) recupera el 80,7% de las formas con una distancia Chamfer de 0,02, frente al 47,5% del mejor modelo frontera generando Python de Blender en una sola pasada sin herramientas.

El modelo se entrenó con supervisión sobre el split de entrenamiento de CAS-600K (617K tripletas imagen-3D-programa verificadas por ejecución, en 19.8K categorías) y después con aprendizaje por refuerzo GSPO usando recompensas derivadas de la ejecución del código. La licencia es Apache-2.0, la misma del modelo base, y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (fine-tune de Qwen3.5-4B), sin pesos MTP |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la generación se limita a 12.288 tokens nuevos) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; compatible con vLLM) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer vision-lenguaje, y se ajusta con todos los parámetros (fine-tune completo, no LoRA). La entrada es una renderización en escala de grises de 518 × 518 píxeles de un objeto sin textura sobre fondo negro, centrado y escalado para que su lado más largo mida 1, con cámara en azimut 315° y 35° de elevación a distancia 2.0 (Blender, Cycles). La salida es un programa GeoFunc en Python generado en una sola pasada hacia adelante.

El entrenamiento combina dos fases: primero SFT sobre el split de entrenamiento de CAS-600K, un conjunto de 617K tripletas imagen-3D-programa verificadas por ejecución en 19.8K categorías; después, aprendizaje por refuerzo con GSPO cuyas recompensas provienen de ejecutar el código generado. La decodificación es greedy, con hasta 12.288 tokens nuevos y parada en `<|im_end|>`; el modelo funciona con thinking desactivado (`enable_thinking=False`) y no incluye pesos MTP.

## Capacidades

- Generación de código Python procedural (GeoFunc) a partir de una imagen de un objeto.
- Reconstrucción 3D implícita: el programa ejecutado en Blender reconstruye la forma.
- Programas editables: las dimensiones clave se conservan como constantes nombradas.
- Modelado procedural en Blender y CAD.
- Síntesis de programas verificable por ejecución.
- Conversacional multimodal imagen-texto (pipeline image-text-to-text).
- Sin soporte declarado de tool calling, function calling ni agentes multi-paso.
- Sin capacidades de audio ni thinking mode (se recomienda desactivarlo).
- Multilingüe: no, solo inglés.

## Casos de uso

- Reconstrucción 3D desde un render: dado un render de 518 × 518 de un objeto, el modelo emite un programa GeoFunc que, ejecutado en Blender 5.0.1 con GeoFunc 1.0.1, reconstruye la malla; útil para prototipado rápido de assets.
- Modelado procedural editable: al mantener las dimensiones como constantes nombradas, un diseñador puede ajustar medidas editando el código en lugar de remodelar a mano.
- Generación de assets para pipelines de Blender: integración del programa generado en flujos de trabajo existentes de Blender para producir geometría paramétrica.
- Automatización CAD: conversión de bocetos o renders de piezas en programas paramétricos que describen la geometría con dimensiones explícitas.
- Docencia y análisis de geometría: el programa generado sirve como explicación legible de la estructura del objeto, verificable por ejecución.
- Benchmarking de síntesis de programas: el modelo y CAS-Bench permiten evaluar generación de código verificable por ejecución con métrica Chamfer.
- Investigación en visión-lenguaje para 3D: base para estudiar recompensas basadas en ejecución (GSPO) en tareas de reconstrucción.

## Benchmarks y rendimiento

| Benchmark | Metrica | Code-Any-Shape-4B | Mejor modelo frontera (Python de Blender, una pasada, sin herramientas) |
|---|---|---|---|
| CAS-Bench (2.000 formas) | % de formas recuperadas con Chamfer ≤ 0,02 | 80,7% | 47,5% |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,1 GB solo para pesos (tamaño del repo), más overhead de activaciones y del procesador visual; en la práctica, alrededor de 12-16 GB.
- GPU recomendadas: A100, H100 o GPUs con al menos 16-24 GB de VRAM para bf16 sin cuantizar.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (por ejemplo, RTX 4090 de 24 GB); en 12 GB requeriría cuantización, no documentada oficialmente.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`) y vLLM; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación puede alcanzar 12.288 tokens nuevos por programa, lo que condiciona el tiempo de respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Code-Any-Shape-4B | 4,54B | no disponible | Imagen a programa 3D (GeoFunc) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | Vision-lenguaje general | no disponible | Hugging Face |
| Modelos frontera de Python de Blender (sin nombre en la card) | no disponible | no disponible | Imagen a código Blender en una pasada | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto y rendimiento con alternativas específicas de la misma categoría.

## Limitaciones y advertencias

- Entrenado y evaluado solo con renderizaciones de objetos únicos sin textura desde un único punto de vista; el rendimiento en fotografías reales u otras poses puede ser limitado.
- Al ver una sola vista, debe inferir las caras ocultas del objeto.
- Las formas orgánicas y los programas muy largos siguen siendo difíciles.
- Requiere mantener el prompt de entrenamiento sin cambios y con thinking desactivado; desviarse puede degradar la salida.
- Solo inglés; no se declara soporte multilingüe.
- Riesgo de alucinación geométrica y de código no ejecutable; la verificación por ejecución en Blender es necesaria.
- La licencia del modelo es Apache-2.0, pero el dataset CAS-600K incluye un 7,9% de objetos con licencia no comercial y los objetos traducidos conservan la licencia y atribución de sus fuentes; conviene revisar la dataset card antes de uso comercial.
- El checkpoint no incluye pesos MTP.
- Sesgos concretos no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Paper (arXiv): https://arxiv.org/abs/2612.11712
- Página del paper en Hugging Face: https://huggingface.co/papers/2612.11712
- Página del proyecto: https://dyfcalid.github.io/code-any-shape/
- Repositorio GitHub: https://github.com/dyfcalid/code-any-shape
- Dataset CAS-600K: https://huggingface.co/datasets/Dyfcalid/CAS-600K
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Dyfcalid/code-any-shape
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paquete GeoFunc en PyPI: https://pypi.org/project/geofunc/
