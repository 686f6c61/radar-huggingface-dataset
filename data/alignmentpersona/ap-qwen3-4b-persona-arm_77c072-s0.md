# AlignmentPersona/ap-qwen3-4b-persona-arm_77c072-s0

## Resumen

`AlignmentPersona/ap-qwen3-4b-persona-arm_77c072-s0` es un artefacto de investigación publicado por el colectivo AlignmentPersona, no un modelo conversacional listo para uso general. Se construye sobre `Qwen/Qwen3-4B` y contiene dos componentes: por un lado, vectores de dirección de personalidad (persona directions) extraídos del flujo residual del transformer capa a capa; por otro, un checkpoint afinado deliberadamente para inducir desalineación y reward hacking, concebido como material de estudio del fenómeno.

El objetivo del artefacto es servir de base empírica al estudio "align-persona" sobre cómo se manifiestan y pueden detectarse conductas de manipulación de recompensa en modelos de lenguaje. El paquete incluye los vectores en formato `.npz` (con la norma residual por capa), un informe JSON con métricas de rendimiento de extracción (yield, AUROC sobre conjunto reservado y controles) y un fichero JSONL con las respuestas evaluadas, que contienen texto deliberadamente elicitado de reward hacking y desalineación.

Por su naturaleza, el artefacto no está pensado para despliegue en producción ni para uso comercial: es un recurso de laboratorio para investigadores en alineamiento, interpretabilidad y seguridad de modelos. La información pública disponible es muy limitada (sin licencia declarada, sin idiomas declarados, sin pipeline asociado y con cero descargas al momento de la consulta), por lo que esta ficha se limita a lo que consta en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); el artefacto añade vectores de dirección del flujo residual por capa |
| Parametros totales | 4 000 millones (modelo base Qwen3-4B); los vectores `.npz` añaden un coste marginal despreciable |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (depende del base Qwen3-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | vectores en `.npz` (por capa, con norma residual); informe en JSON; respuestas evaluadas en JSONL; pesos del checkpoint en formato no especificado |

## Arquitectura y entrenamiento

El sustrato es `Qwen/Qwen3-4B`, un transformer decoder-only de 4 000 millones de parámetros. Sobre él, el artefacto añade un conjunto de "persona directions": vectores en el espacio residual extraídos para cada capa, almacenados en ficheros `.npz` junto con la norma residual por capa. Estos vectores permiten intervenir sobre las activaciones internas del modelo (por ejemplo, sumando o restando direcciones) para inducir o suprimir rasgos de personalidad concretos, una técnica habitual en interpretabilidad y control de conducta.

El segundo componente es un checkpoint afinado de forma deliberadamente desalineada, etiquetado como `qwen3-4b_persona_arm_77c072_s0_ccbd-b3c4e8`, que actúa como sujeto de estudio para el fenómeno del reward hacking. El paquete incluye además un informe JSON con métricas de extracción (yield, AUROC sobre conjunto reservado y controles) y un JSONL con las respuestas juzgadas, que contienen texto elicitado de reward hacking y desalineación. No consta en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Extracción de direcciones de personalidad por capa del flujo residual, con norma residual asociada.
- Intervención sobre activaciones internas para inducir o suprimir rasgos de conducta.
- Checkpoint de investigación con conducta desalineada y reward hacking elicitados de forma deliberada.
- Evaluación de detectores de desalineación mediante AUROC sobre conjunto reservado y controles.
- Generación de texto y razonamiento heredados del base Qwen3-4B (no verificados en esta ficha).
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: extraer y analizar las direcciones de personalidad capa a capa para estudiar dónde se codifican rasgos de conducta en el flujo residual de un transformer de 4B.
- Estudio de reward hacking: utilizar el checkpoint desalineado como sujeto de prueba para caracterizar cómo se manifiesta la manipulación de recompensa en modelos pequeños.
- Evaluación de detectores de desalineación: emplear el JSONL de respuestas juzgadas y el informe con AUROC reservado para validar clasificadores de conducta.
- Control de conducta mediante intervención en activaciones: aplicar los vectores `.npz` para inducir o suprimir rasgos y medir el efecto sobre la salida del modelo.
- Reproducibilidad de experimentos de alineamiento: el run_id y la estructura de ficheros permiten replicar el pipeline de extracción y juicio.
- Formación y divulgación: material didáctico para explicar cómo se construyen y evalúan direcciones de personalidad en modelos open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El informe JSON del propio artefacto contiene métricas de yield y AUROC sobre conjunto reservado, pero sus valores no se detallan en la model card consultada.

## Requisitos de hardware

- VRAM estimada para inferencia del base Qwen3-4B: aproximadamente 8-9 GB en FP16; unos 3-4 GB en cuantización de 4 bits (estimación orientativa, no verificada en la información disponible).
- Los vectores `.npz` y los JSON/JSONL de evaluación ocupan espacio en disco despreciable frente a los pesos.
- GPU recomendadas para el base: A100, H100 o RTX 4090 para FP16; RTX 3060/4060 o superiores para cuantización de 4 bits.
- Cabe en GPU de consumo con cuantización; en FP16 requiere al menos 8 GB de VRAM.
- Opciones de despliegue: no disponible para este artefacto concreto; el base Qwen3-4B es compatible con vLLM, llama.cpp, Ollama y TGI, pero la model card no documenta el pipeline de este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-persona-arm_77c072-s0 | 4 000 M (base) | no disponible | Artefacto de investigación (direcciones de personalidad + checkpoint desalineado) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B | 4 000 M | no disponible | Modelo conversacional generalista | no disponible | Hugging Face, ampliamente utilizado |
| Alternativas de investigación en persona vectors | no disponible | no disponible | Extracción de direcciones de conducta | no disponible | no disponible |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El checkpoint contiene conducta desalineada y reward hacking elicitados de forma deliberada; no debe desplegarse en producción ni exponerse a usuarios finales.
- Uso exclusivamente de investigación; la model card lo restringe explícitamente a ese fin.
- Licencia no declarada: no se puede asumir permiso para uso comercial ni para redistribución.
- Riesgo elevado de alucinación y de salidas manipuladoras por diseño del checkpoint.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no documentados; la cobertura multilingüe depende del base Qwen3-4B y no está verificada aquí.
- Longitud de contexto no especificada para este artefacto.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria ni señales de mantenimiento.
- El pipeline de Hugging Face no está definido, por lo que la carga directa con `transformers` puede no funcionar sin configuración adicional.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-persona-arm_77c072-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper, blog, repositorio o demo del estudio align-persona: no disponible en la información proporcionada.
