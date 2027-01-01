# jeweled/River-1-EXLR8-Discovery

## Resumen

River-1-EXLR8-Discovery es una cuantización independiente del modelo base River-1-Base, desarrollada por el usuario jeweled y publicada en Hugging Face. Se trata de un modelo de arquitectura mixture-of-experts (MoE) con 62 bloques transformer y 95.232 expertos enrutados, sobre el que se ha aplicado un esquema de codificación propietario denominado EXLR8 MCG. El resultado es un checkpoint empaquetado de aproximadamente 75,5 GB en el repositorio, aunque el autor indica que el almacenamiento total de pesos y tablas de búsqueda ronda los 827,17 GB.

El modelo incorpora, además, dos adaptadores LoRA independientes de rango 32 para la identificación de programas sencillos a partir de observaciones, una tarea de descubrimiento simbólico. Es relevante ahora porque propone una técnica de cuantización mixta (2-3 bits por código, con asignación adaptativa de bits inspirada en NariQ) para reducir el coste de almacenamiento de modelos MoE de gran escala, aunque con una verificación todavía incompleta en el Hub y con una licencia derivada que requiere revisión legal.

No se dispone de datos sobre longitud de contexto, idiomas soportados ni resultados de benchmarks generales. La información publicada se limita a una evaluación diagnóstica muy acotada sobre programas sintéticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) basada en transformer, con 62 bloques y 95.232 expertos enrutados |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXLR8 MCG tile coding con 2-3 bits por código (media de 2,25 antes de escalas); tablas Engram en formato de 3 bits con overlay exacto en BF16; resto de tensores en sus dtypes originales |
| Idiomas soportados | no disponible |
| Licencia | river-1-open-model (River-1 Open Model License Agreement, Copyright © River AI Inc.); derivada no afiliada |
| Formato de pesos | Layout personalizado; no compatible directamente con Transformers, PEFT ni cargadores EXLR8 estándar. Índice de banco en `bank-index.json` con checksums |

## Arquitectura y entrenamiento

El modelo parte de River-1-Base y aplica una cuantización post-entrenamiento sobre 62 bloques transformer y 95.232 expertos enrutados. Cada proyección enrutada se codifica con dos o tres bits por código, con una media de 2,25 bits antes de aplicar escalas. La codificación EXLR8 MCG emplea un ancho de haz (beam width) de ocho durante la codificación por teselas. La asignación de bits extra se realiza mediante una estimación local del error de salida ponderada por el enrutamiento, inspirada en NariQ (arXiv:2611.26157), aunque la implementación omite el cálculo completo de curvatura.

Los tensores restantes conservan sus dtypes originales. Dos tablas de búsqueda Engram usan un formato de tres bits con un pequeño overlay exacto en BF16. El almacenamiento total de pesos y tablas de búsqueda es de aproximadamente 827,17 GB, incluyendo signos e índices de página; la memoria en tiempo de ejecución depende del cargador.

Sobre el modelo congelado se han entrenado dos adaptadores LoRA separados de rango 32: uno supervisado y otro de contraste. Cada uno contiene 14.852.096 parámetros en FP32 para los cuatro últimos bloques y la proyección de salida. El checkpoint de contraste ya incluye el entrenamiento supervisado. No se especifican datos de preentrenamiento, número de tokens, composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base River-1-Base (no se detallan capacidades concretas).
- Identificación de programas sencillos a partir de observaciones, mediante los adaptadores LoRA supervisado y de contraste.
- Descubrimiento simbólico acotado: el adaptador de contraste mejora la selección entre dos sensores en mundos sintéticos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo de pensamiento): no disponibles.

## Casos de uso

- Investigación en cuantización de modelos MoE: el checkpoint permite estudiar el impacto de la codificación EXLR8 MCG de 2-3 bits sobre expertos enrutados, comparando la salida frente a la referencia en BF16 en entornos controlados.
- Evaluación de técnicas de asignación adaptativa de bits: la estimación ponderada por enrutamiento inspirada en NariQ puede reproducirse y contrastarse con otras estrategias de cuantización mixta en modelos de gran escala.
- Experimentos de descubrimiento simbólico: los adaptadores LoRA permiten reproducir el benchmark diagnóstico de identificación de programas simples a partir de observaciones parciales, útil para estudiar el uso de evidencia en modelos.
- Estudio de adaptadores de contraste: el checkpoint de contraste, que incluye el entrenamiento supervisado, sirve para analizar cómo el entrenamiento contrastivo mejora la discriminación entre hipótesis en tareas sintéticas.
- Banco de pruebas de cargadores personalizados: dado que el layout no es compatible con Transformers ni PEFT estándar, el repositorio es útil para desarrollar y validar cargadores que interpreten el formato EXLR8 y el overlay BF16.
- Análisis de coste en almacenamiento: permite medir la reducción de tamaño (de cientos de GB a ~75 GB en el repo) y el impacto en perplejidad (aumento del 5,85% en el diagnóstico publicado) para decidir si la técnica es viable en producción.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a una comparación congelada sobre 675 objetivos de programa correctos en 20 contextos sintéticos:

| Métrica | Referencia BF16 | Modelo empaquetado |
|---|---|---|
| Tokens correctos | 438 | 431 |
| Coincidencia con la opción top de la referencia | — | 602 tokens |
| Incremento de perplejidad del programa | — | +5,85% |

En 200 pares adicionales de mundos sintéticos, el entrenamiento de contraste mejoró la identificación correcta en ambos mundos de 4 pares a 99. Una estadística de sensor centrada resolvió 125 pares. Estos datos constituyen un diagnóstico estrecho del uso de evidencia y no establecen calidad general del modelo ni descubrimiento autónomo.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El almacenamiento total de pesos y tablas es de ~827,17 GB; el repositorio ocupa 75,5 GB. La memoria en tiempo de ejecución depende del cargador.
- GPU recomendadas: no especificadas. Por el volumen de almacenamiento (~827 GB), la inferencia completa exige múltiples aceleradores de clase centro de datos (A100/H100 con 80 GB o superior) o sistemas con memoria agregada suficiente.
- Cabe en GPU de consumo: no disponible; el tamaño de almacenamiento lo hace inviable en GPUs de consumo individuales.
- Opciones de despliegue: no compatibles con Transformers, PEFT ni cargadores EXLR8 estándar; se requiere un cargador personalizado para el layout propietario. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| River-1-EXLR8-Discovery | no disponible (MoE, 62 bloques, 95.232 expertos) | no disponible | Diagnóstico sintético: +5,85% perplejidad frente a BF16 | river-1-open-model (derivada) | Hugging Face, verificación en curso |
| River-1-Base | no disponible | no disponible | Referencia BF16 del diagnóstico | River-1 Open Model License | Hugging Face |
| NariQ (técnica de referencia) | no aplica (método de cuantización) | no aplica | no disponible | no disponible | arXiv:2611.26157 |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Subida incompleta: el autor advierte de que el checkpoint completo aún no ha sido verificado en el Hub; debe esperarse el aviso de finalización antes de descargar el repositorio completo.
- Incompatibilidad de formato: el layout personalizado impide abrir el modelo con Transformers, PEFT o cargadores EXLR8 estándar; se necesita un cargador propio.
- Evaluación muy limitada: los únicos resultados son diagnósticos sobre programas y mundos sintéticos; no hay evidencia de calidad general, razonamiento ni rendimiento en tareas reales.
- Degradación medida: el modelo empaquetado pierde 7 tokens correctos frente a la referencia BF16 sobre 675 y aumenta la perplejidad un 5,85%.
- La implementación de la asignación de bits omite el cálculo completo de curvatura, por lo que no reproduce íntegramente el método NariQ.
- Licencia derivada: el modelo se distribuye bajo la River-1 Open Model License Agreement y es una obra no afiliada a River AI Inc.; deben revisarse los términos de uso comercial en LICENSE y NOTICE.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la documentación; el diagnóstico sintético no lo cubre.
- Idiomas y contexto: no disponibles, lo que impide garantizar su comportamiento multilingüe o con ventanas largas.
- El modelo de contraste y el supervisado deben cargarse de uno en uno.

## Enlaces

- Hugging Face: https://huggingface.co/jeweled/River-1-EXLR8-Discovery
- Modelo base: https://huggingface.co/riverai-org/River-1-Base
- Índice de banco: bank-index.json (en el repositorio)
- Artículo de referencia NariQ: https://arxiv.org/abs/2611.26157
- Licencia: LICENSE y NOTICE en el repositorio
