# Hache-dev/swam-transformer-quantization-benchmark

## Resumen

SWAM (Pure-Python Transformer Quantization Benchmark) es un artefacto de investigación publicado por el usuario Hache-dev en Hugging Face. No es un modelo de lenguaje entrenado, sino un banco de pruebas reproducible escrito íntegramente en Python estándar (sin dependencias externas) que mide la propagación del error de cuantización Int8, Int4 y NF4 a través de un bloque Transformer completo (QKV + FFN). Su propósito es cuantificar cómo el ruido introducido al cuantizar pesos se atenúa o amplifica al atravesar la corriente residual y la normalización RMSNorm.

El benchmark emplea una configuración sintética fija (`seed=42`, `d_model=32`, 4 cabezas de atención, LoRA de rango 4) y reporta tres métricas principales: error de pesos, error en la salida del bloque y observaciones auxiliares como el ahorro de memoria en KV-Cache Int4 (62,5 %) y la latencia de intercambio en caliente de adaptadores LoRA multi-tenant (913,5 µs de media). El autor advierte explícitamente que los resultados de atenuación obtenidos en este bloque sintético no se generalizan a modelos reales: la validación posterior sobre Llama 3.2 1B mostró una degradación de perplejidad del +8,27 %.

Su relevancia actual reside en que ofrece una metodología transparente y reproducible para estudiar la propagación de error de cuantización en Transformers sin necesidad de infraestructura GPU ni frameworks de terceros, lo que facilita la auditoría y la experimentación educativa. No obstante, su alcance es estrictamente el de un experimento de juguete con dimensiones reducidas, no el de un modelo desplegable en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bloque Transformer sintético (QKV + FFN) con RMSNorm y corriente residual; benchmark en Python puro |
| Parámetros totales | No disponible (configuración fija `d_model=32`, 4 cabezas, LoRA rank=4; no se reporta el recuento total) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Int8, Int4, NF4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el artefacto es código Python y una visualización SVG; no se publican pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto implementa un bloque Transformer reducido con proyecciones QKV, red feed-forward, normalización RMSNorm y conexión residual, parametrizado con `d_model=32` y 4 cabezas de atención. Sobre esta base se aplican esquemas de cuantización Int8, Int4 y NF4 a los pesos y se mide la propagación del error hasta la salida del bloque. La semilla está fijada a 42 para garantizar reproducibilidad, y todo el código usa exclusivamente la biblioteca estándar de Python, sin NumPy ni PyTorch.

No se trata de un modelo entrenado con datos reales: no hay corpus de entrenamiento, número de tokens, ni fases de RLHF o DPO. El autor menciona además una validación externa sobre Llama 3.2 1B que arrojó una degradación de perplejidad del +8,27 %, evidencia de que la atenuación observada en el bloque sintético no se traslada a LLMs completos. Como innovaciones metodológicas destacan la observación del umbral de dimensión de enlace donde se rompe la ley de área (χ_c = 2), presentado como análogo matemático del umbral de colapso por cuantización, y la medición de latencia de intercambio en caliente de LoRA multi-tenant.

## Capacidades

- Medición del error de cuantización a nivel de pesos y a nivel de salida de bloque para Int8, Int4 y NF4.
- Cálculo del ahorro de memoria en KV-Cache con Int4 (62,5 % reportado).
- Benchmark de latencia de intercambio en caliente de adaptadores LoRA en escenario multi-tenant (913,5 µs de media).
- Visualización de entrelazamiento mediante un SVG incluido en el repositorio.
- Ejecución sin dependencias externas (solo stdlib de Python), lo que facilita su reproducción en cualquier entorno.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe: no es un modelo de lenguaje.

## Casos de uso

- Investigación educativa sobre cuantización: el benchmark permite a estudiantes y docentes reproducir paso a paso cómo el ruido de cuantización se propaga por un bloque Transformer sin instalar frameworks pesados.
- Auditoría de metodologías de cuantización: sirve como referencia mínima para contrastar implementaciones propias de Int8, Int4 y NF4 en un entorno controlado con semilla fija.
- Estudio de la atenuación por RMSNorm y corriente residual: el código aísla el efecto de estos componentes sobre el error, útil para investigar por qué ciertos esquemas toleran mejor la cuantización.
- Evaluación de estrategias de KV-Cache: la métrica del 62,5 % de ahorro con Int4 puede servir de base para dimensionar memoria en prototipos de despliegue.
- Pruebas de latencia de hot-swap de LoRA: el dato de 913,5 µs orienta el diseño de arquitecturas multi-tenant que intercambian adaptadores en caliente.
- Docencia en cursos de machine learning: el carácter autocontenido y reproducible lo hace adecuado para prácticas de laboratorio sobre cuantización y propagación de error.

## Benchmarks y rendimiento

| Esquema | Error de pesos | Error de salida de bloque |
|---|---|---|
| Int8 | 0,595 % | 0,036 % |
| Int4 | 9,734 % | 0,567 % |
| NF4 | 9,256 % | 0,703 % |

Configuración: `seed=42`, `d_model=32`, 4 cabezas, LoRA rank=4. El autor señala que en este bloque sintético la corriente residual y RMSNorm atenúan el ruido más de 10 veces, pero que la validación sobre Llama 3.2 1B mostró un aumento de perplejidad del +8,27 %, por lo que los resultados no se generalizan a LLMs completos. Datos adicionales reportados: ahorro de memoria en KV-Cache Int4 del 62,5 % y latencia media de intercambio de LoRA de 913,5 µs.

## Requisitos de hardware

- VRAM: no aplica; el benchmark se ejecuta en CPU con Python estándar y dimensiones reducidas (`d_model=32`).
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- GPU de consumo: irrelevante para este artefacto, ya que no ejecuta inferencia de un modelo entrenado.
- Despliegue: ejecución directa del script Python; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no publica pesos.
- Latencia y throughput: no disponibles para inferencia; solo se reporta la latencia de hot-swap de LoRA (913,5 µs).

## Comparativa con modelos similares

No disponible. SWAM no es un modelo de lenguaje ni un artefacto de inferencia, por lo que no existen alternativas comparables en términos de parámetros, contexto o rendimiento. Podría contrastarse con otras herramientas de análisis de cuantización (por ejemplo, suites de evaluación de GPTQ o AWQ), pero no se dispone de datos en la información proporcionada para establecer una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo desplegable: carece de pesos, tokenizador y pipeline de inferencia; no genera texto ni realiza tareas de NLP.
- Los resultados de atenuación proceden de un bloque sintético con `d_model=32` y no se generalizan a LLMs reales, como demuestra la degradación de perplejidad del +8,27 % en Llama 3.2 1B.
- El repositorio registra 0 descargas y 0 likes, sin validación independiente por parte de la comunidad.
- No se especifican sesgos, idiomas ni datos de entrenamiento porque no hay entrenamiento implicado.
- Licencia MIT: permite uso comercial y modificación, pero al no haber modelo no aplica a despliegue de inferencia.
- Las métricas de hot-swap de LoRA y KV-Cache Int4 provienen de un único entorno sintético y no deben extrapolarse a producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Hache-dev/swam-transformer-quantization-benchmark
- Visualización de entrelazamiento incluida en el repositorio: `./visualizacion_entrelazamiento.svg`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
