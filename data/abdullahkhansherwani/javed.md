# AbdullahKhanSherwani/Javed

## Resumen

Javed es un adaptador LoRA sobre el modelo base Qwen3.5-0.8B, desarrollado por AbdullahKhanSherwani, especializado en la tarea de entity matching (resolución de entidades) aplicada a listados de productos. El modelo recibe dos ofertas de producto —título, descripción y marca— y emite una puntuación de probabilidad para las clases MATCH y DIFFERENT en un único forward pass, determinando si ambas ofertas describen el mismo producto real (misma marca, modelo y variante).

El modelo aborda un problema clásico en comercio electrónico y catálogos: la deduplicación y el emparejamiento de productos entre fuentes distintas, donde las descripciones varían en formato, orden de palabras y nivel de detalle. Frente a aproximaciones basadas en similitud de cadenas (RapidFuzz) o modelos lineales, Javed emplea el conocimiento semántico del LLM subyacente afinado específicamente para la decisión binaria de identidad de producto.

Es relevante porque demuestra que un adaptador LoRA de rango 16 sobre un modelo de 0,8 mil millones de parámetros puede superar sustancialmente a alternativas especializadas en el benchmark WDC Products medium, con un coste de entrenamiento reducido (una única GPU NVIDIA L4, 56 minutos). El adaptador se publica bajo licencia Apache 2.0 y está pensado para integrarse en el runtime SearchJev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre transformer decoder-only Qwen3.5-0.8B |
| Parametros totales | 0,8 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en fp16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

Javed es un adaptador PEFT de tipo LoRA con rango 16 y alpha 32, montado sobre el modelo base Qwen/Qwen3.5-0.8B (revisión fijada 2fc06364715b967f1860aea9cf38778875588b17). El adaptador transforma el modelo generativo en un clasificador de decisión que explota las probabilidades de las opciones MATCH y DIFFERENT en un solo forward pass, con temperatura 1,0 y sin calibración adicional. La entrada se compone de los campos título, descripción (limitada a 100 palabras separadas por espacios) y marca de ambas ofertas; se excluyen precio y moneda.

El entrenamiento consistió en una única ejecución en una NVIDIA L4 con fp16, tres épocas, tamaño de lote efectivo 16, tasa de aprendizaje 1e-4, semilla 42, longitud máxima 1.024 y 1.125 pasos de optimizador, con un tiempo de pared de 56 minutos y 21 segundos. Los datos proceden del benchmark WDC Products medium: 6.000 pares de entrenamiento y 3.500 de validación provenientes de la exportación MatchGPT, y 4.500 pares de test retenidos (500 MATCH y 4.000 no-MATCH) de la exportación gold unseen del repositorio decision-models-4-entity-matching. No se menciona RLHF ni DPO; el ajuste es supervisado sobre la tarea de clasificación.

## Capacidades

- Clasificación binaria de identidad de producto: emite probabilidades MATCH y DIFFERENT para un par de ofertas en un único forward pass.
- Entity matching y product matching sobre títulos, descripciones y marcas.
- Razonamiento sobre variantes de producto: distingue misma marca, modelo y variante frente a productos diferentes.
- Integración con el runtime SearchJev mediante la clase JEVPredictor, con soporte de umbrales congelados sobre validación.
- Gestión de truncamiento: la salida incluye un indicador `truncated` para detectar entradas que superan la longitud máxima.
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Deduplicación de catálogos de comercio electrónico: el modelo compara pares de listados de proveedores distintos y decide si describen el mismo producto, reduciendo duplicados antes de publicar el catálogo. Es adecuado por su entrenamiento específico en WDC Products con casos límite.
- Resolución de entidades en agregadores de precios: al ingerir ofertas de múltiples fuentes, Javed permite agrupar variantes del mismo producto (por ejemplo, "Epson T502 black ink bottle 127 mL" y "Epson 502 EcoTank black refill T502120") y consolidar comparativas de precio.
- Enriquecimiento de fichas de producto: emparejar listados entrantes con fichas maestras existentes para heredar atributos, imágenes y categorías, usando título, descripción y marca como señales.
- Control de calidad en marketplaces: detectar listados que declaran ser un producto pero corresponden a una variante distinta, aplicando un umbral de probabilidad alto (por ejemplo, 0,9926) para automatch y derivando el resto a revisión manual.
- Conciliación de facturas y pedidos con catálogo: aunque la model card advierte que requiere validación separada, el modelo puede puntuar si una línea de factura corresponde a un producto del catálogo antes de un flujo de aprobación.
- Búsqueda por similitud de producto en motores internos: usar la probabilidad MATCH como señal de reordenación en pipelines de búsqueda que ya recuperan candidatos por texto, integrado en el runtime SearchJev.
- Investigación en entity matching: servir como referencia reproducible para comparar adaptadores LoRA pequeños frente a modelos de reranking y métodos de similitud de cadenas sobre el benchmark WDC Products.

## Benchmarks y rendimiento

Resultados sobre el test retenido de WDC Products medium (4.500 pares: 500 MATCH, 4.000 no-MATCH), con umbrales congelados en validación:

| Método | Test AP | Test F1 (umbral max-F1 en validación) | Test recall (umbral 1% FPR en validación) | FPR realizado en test |
|---|---:|---:|---:|---:|
| Javed (este adaptador) | 87,4% | 80,8% | 61,2% | 1,125% |
| SearchJev-0.8B | 69,9% | 68,0% | 34,6% | 1,075% |
| Qwen3-Reranker-0.6B | 63,5% | 62,6% | 23,2% | 0,725% |
| Qwen3.5-0.8B base | 37,7% | 39,9% | 14,8% | 0,950% |
| Logistic matcher | 27,7% | 36,3% | 5,8% | 1,750% |
| RapidFuzz token-set | 30,4% | 30,7% | 9,4% | 1,275% |
| RapidFuzz WRatio | 22,3% | 32,2% | 4,4% | 1,250% |

En el umbral de 1% de FPR en validación, Javed encontró 306 de 500 MATCH con 45 falsos positivos sobre 4.000 no-MATCH. En el umbral de max-F1 en validación, encontró 422 MATCH con 122 falsos positivos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB en el repositorio; el modelo base de 0,8 mil millones de parámetros en fp16 requiere aproximadamente 1,6 GB de pesos, más activaciones y caché KV para 1.024 tokens. En la práctica, cabe en GPUs consumer con 8 GB o menos.
- GPU recomendadas: NVIDIA L4 (entorno de entrenamiento y evaluación documentado); cualquier GPU con soporte CUDA y al menos 4-8 GB de VRAM para inferencia en fp16.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: runtime SearchJev (JEVPredictor) con Transformers 5.22.1, PEFT 0.21.2 y accelerate; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma explícita; la evaluación se realizó en CUDA con fp16 y longitud máxima 1.024. El fichero evaluation-summary.json del repositorio contiene cobertura y tiempos de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Test AP (WDC Products) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Javed | 0,8 B (LoRA r16) | 1.024 | 87,4% | Apache 2.0 | Hugging Face |
| SearchJev-0.8B | 0,8 B | no disponible | 69,9% | no disponible | no disponible |
| Qwen3-Reranker-0.6B | 0,6 B | no disponible | 63,5% | no disponible | no disponible |
| Qwen3.5-0.8B base | 0,8 B | no disponible | 37,7% | Apache 2.0 (según enlace del autor) | Hugging Face |

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; el soporte multilingüe no está documentado.
- La evaluación cubre una sola semilla y un único split de test fijo, por lo que la varianza entre ejecuciones no está caracterizada.
- Los resultados se limitan a identidad de producto en listados web; catálogos de proveedores y decisiones sobre facturas requieren validación separada.
- La exportación de test de los autores carece de marcas de hard-negative, por lo que el desglose de hard negatives solo está disponible en validación.
- Los umbrales publicados (por ejemplo, 0,9926 para automatch) se congelaron sobre validación; en un catálogo nuevo es necesario seleccionar un umbral sobre datos de validación representativos.
- Riesgo de alucinación: al derivar de un modelo generativo, las probabilidades pueden no estar calibradas fuera de la distribución de entrenamiento; se recomienda usar la escala sin calibrar (temperatura 1,0) y validar antes de producción.
- Longitud máxima de 1.024 tokens: las descripciones se limitan a 100 palabras en el entrenamiento; entradas más largas pueden truncarse y la salida marca `truncated`.
- No se documentan sesgos específicos del adaptador; al heredar el modelo base Qwen3.5-0.8B, puede arrastrar sesgos presentes en sus datos de preentrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B debe verificarse contra su propia licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbdullahKhanSherwani/Javed
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Demo (MP4): https://huggingface.co/AbdullahKhanSherwani/Javed/resolve/main/javed-wdc-demo-origami.mp4
- Runtime SearchJev: https://github.com/EvoScientist/SearchJev
- Benchmark WDC Products: https://webdatacommons.org/largescaleproductcorpus/wdc-products/
- Exportación MatchGPT: https://github.com/wbsg-uni-mannheim/MatchGPT/tree/ba1691935c744bb0eacc9abf772f39271e318e4b/LLMForEM/data/wdc
- Exportación gold unseen (decision-models-4-entity-matching): https://github.com/wbsg-uni-mannheim/decision-models-4-entity-matching/tree/e8ca6853ba1d54fde79fa786b19aa89a53aa8a52/data/wdc
- Paper WDC Products (arXiv:2301.09521): https://arxiv.org/abs/2301.09521
- Música del demo ("Origami" de Scott Buckley, CC BY 4.0): https://www.scottbuckley.com.au/library/origami/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
