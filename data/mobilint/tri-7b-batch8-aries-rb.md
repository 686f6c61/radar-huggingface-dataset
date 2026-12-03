# mobilint/Tri-7B-Batch8-aries-rb

## Resumen

Tri-7B-Batch8-aries-rb es una compilación del modelo Tri-7B de Trillion Labs, publicada por Mobilint y optimizada específicamente para su hardware NPU propietario. Se distribuye como un artefacto de despliegue dentro del stack de aceleración de Mobilint, no como un modelo entrenado desde cero: la relación declarada con el modelo base es "quantized", lo que indica que se trata de una versión cuantizada y empaquetada del Tri-7B original.

El modelo base Tri-7B es un transformer decoder-only de aproximadamente 7.000 millones de parámetros, multilingüe (inglés, coreano y japonés), y aquí se entrega con un perfil de ejecución "batch8" que sugiere un empaquetado pensado para procesar lotes de ocho secuencias. La librería declarada es transformers, con código personalizado (custom_code) y pesos en safetensors, lo que implica que la carga requiere confiar en el código remoto del repositorio.

Su relevancia es acotada: es un artefacto de inferencia para un acelerador concreto, no un checkpoint de propósito general. Para quien trabaje con NPU de Mobilint es la vía de despliegue de Tri-7B; para el resto de la comunidad, su utilidad práctica es limitada frente al modelo base original en GPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia mobilint-llama, derivada de Tri-7B) |
| Parametros totales | 525.336.576 (según safetensors del repo); el modelo base Tri-7B declara ~7B |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantización propietaria para NPU Mobilint (relación "quantized" con el base); no se detallan esquemas (INT8, INT4, etc.) |
| Idiomas soportados | inglés (en), coreano (ko), japonés (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con custom_code (transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta mobilint-llama, que apunta a una implementación de la familia Llama adaptada al stack de Mobilint. El modelo base Tri-7B es un transformer decoder-only de unos 7.000 millones de parámetros; este repositorio es una versión compilada y cuantizada de ese modelo, no un entrenamiento nuevo. No se especifican número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el base.

La innovación técnica relevante aquí no está en el modelado sino en el despliegue: el paquete está compilado para la NPU de Mobilint con un perfil batch8, es decir, optimizado para inferencia por lotes de ocho secuencias en ese acelerador. El recuento de parámetros en safetensors (525 millones) frente a los ~7B del base sugiere un empaquetado con pesos comprimidos o reorganizados para el hardware, y no debe interpretarse como un modelo más pequeño en capacidad. No hay información pública sobre técnicas de decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Multilingüe en inglés, coreano y japonés.
- Inferencia por lotes (batch8) en NPU de Mobilint, orientada a servir varias peticiones simultáneas.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.
- Capacidades de código y matemáticas: no disponible de forma explícita; dependen del modelo base Tri-7B, cuyas evaluaciones no se recogen aquí.

## Casos de uso

- Despliegue de un asistente conversacional en hardware NPU de Mobilint: el paquete compilado permite servir Tri-7B en ese acelerador sin pasar por una GPU, usando el perfil batch8 para atender varias conversaciones simultáneas.
- Procesamiento por lotes de textos en inglés, coreano y japonés: clasificación, resumen o reescritura de documentos en lote aprovechando el empaquetado batch8.
- Atención al cliente en coreano y japonés: el soporte nativo de ambos idiomas lo hace adecuado para mercados de Asia oriental, siempre que el backend sea la NPU de Mobilint.
- Prototipado en entornos con restricciones de GPU: si la infraestructura disponible es NPU de Mobilint, este repositorio es la vía directa para integrar Tri-7B con transformers.
- Evaluación comparativa de rendimiento NPU frente a GPU: sirve para medir latencia y throughput del mismo modelo base en dos stacks distintos.
- Integración en pipelines internos de Mobilint: al requerir custom_code y el stack de aceleración del fabricante, encaja en despliegues controlados por el propio proveedor más que en entornos heterogéneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint con su stack de aceleración; no está pensado para ejecución estándar en GPU.
- VRAM estimada para GPU: no disponible; el repositorio ocupa 6,2 GB, pero el formato está compilado para NPU.
- GPU recomendadas: no aplica según la información disponible; el modelo declara dependencia del hardware Mobilint.
- ¿Cabe en GPU de consumo? No disponible; la compilación específica hace inviable asumir compatibilidad con RTX 4090 u otras consumer.
- Opciones de despliegue: transformers con custom_code dentro del entorno Mobilint; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el perfil batch8 sugiere optimización para lotes de ocho secuencias, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tri-7B-Batch8-aries-rb (este) | 525M en safetensors (base ~7B) | no disponible | apache-2.0 | Hugging Face, requiere NPU Mobilint |
| trillionlabs/Tri-7B (base) | ~7B | no disponible | no disponible en esta ficha | Hugging Face, ejecutable en GPU estándar |
| Otros modelos de ~7B multilingües (en/ko/ja) | ~7B | no disponible | varía | no disponible |

La comparación directa con alternativas de la misma categoría no está cubierta por la información proporcionada; el base Tri-7B es la referencia natural, con la diferencia clave de que este repositorio está atado al hardware de Mobilint.

## Limitaciones y advertencias

- Dependencia de hardware: el modelo está compilado para NPU de Mobilint y no se garantiza su funcionamiento en GPU o CPU convencionales.
- Código personalizado: requiere custom_code y confiar en el código remoto del repositorio al cargarlo con transformers.
- Discrepancia de parámetros: el recuento de safetensors (525M) no coincide con los ~7B del base; hay que verificar el empaquetado antes de asumir capacidades.
- Idiomas limitados a inglés, coreano y japonés; no se declara soporte de castellano.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse con el modelo base.
- Contexto máximo no especificado, lo que impide planificar cargas con ventanas largas.
- Licencia apache-2.0 permite uso comercial, pero la viabilidad práctica queda condicionada por el stack propietario de Mobilint.
- Sin datos de benchmarks ni de rendimiento publicados, lo que dificulta justificar su elección frente a alternativas en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Tri-7B-Batch8-aries-rb
- Modelo base: https://huggingface.co/trillionlabs/Tri-7B
- Web de Mobilint: https://mobilint.com
- Repositorio de assets de Mobilint: https://github.com/mobilint/.github
