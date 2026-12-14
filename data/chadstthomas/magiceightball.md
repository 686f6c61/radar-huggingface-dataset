# chadstthomas/MagicEightBall

## Resumen

MagicEightBall es un modelo de decisión extremadamente compacto publicado por el usuario chadstthomas en Hugging Face. No es un modelo de lenguaje generativo al uso, sino un motor de reglas empaquetado como artefacto de inferencia que devuelve tres campos estructurados: `may_route` (booleano), `category` (categoría) y `action` (acción propuesta o nulo). El host se encarga de contar tokens y extraer la evidencia; el modelo solo ejecuta la cabeza de decisión sobre esa evidencia.

Su rasgo más distintivo es el tamano: el build nativo compacto ocupa 480 bytes y el build estándar 512 bytes, ambos ejecutables sobre el Intel Neural Compute Stick original (Myriad 2) mediante OpenVINO 2020.3.2. Existe también una variante ONNX de 192 bytes, una GGUF de 1.024 bytes y una referencia densa FP32 de 1.832 bytes. El modelo declara soportar hasta 131.072 tokens de contexto de entrada (Needle 3), aunque ese conteo lo realiza el host, no la red.

Es relevante como ejemplo de diseño de políticas de decisión ultra-ligeras para hardware de borde obsoleto, y como referencia de ingeniería de empaquetado (compilación nativa, cuantización fp16, despliegue en aceleradores de bajo consumo). No debe confundirse con un LLM: no genera texto libre ni razona sobre lenguaje natural de forma abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión basado en reglas (rule engine) con cabeza de decisión compilada; variantes densa, radix gather, convolución empaquetada, lookup y compuertas booleanas |
| Parametros totales | no disponible (no se expresan en parámetros; el artefacto se mide en bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (conteo y extracción de evidencia en el host) |
| Tipos de cuantizacion | FP16 (build nativo NCS1); FP32 en la referencia densa; contenedores ONNX, GGUF y tablas de lookup |
| Idiomas soportados | inglés (en) |
| Licencia | MIT y Apache 2.0 (mit-and-apache-2.0) |
| Formato de pesos | ejecutable nativo NCS1 (.m8b), ONNX, GGUF, FP32 denso, tablas de lookup |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un SSM: es una política de decisión compilada a distintas representaciones según el backend. La model card describe seis builds nativos sobre el mismo policy: compacto (480 bytes), radix Gather estándar (512 bytes), convolución empaquetada (1.536 bytes), lookup (1.728 bytes), compuertas booleanas (3.776 bytes) y referencia densa (4.480 bytes). En CPU portátil se ofrecen ONNX radix Gather (192 bytes), GGUF (1.024 bytes) y FP32 denso (1.832 bytes). Los datos de decisión en CPU ocupan 46 bytes para el diagrama y 128 bytes para la tabla de lookup.

No se documenta un proceso de entrenamiento con tokens, dataset o RLHF/DPO; el artefacto se comporta como un motor de reglas con evidencia extraída por el host. La innovación técnica destacable es el empaquetado extremo: compilación nativa para Myriad 2 con OpenVINO 2020.3.2, uso de radix Gather para reducir huella, y separación estricta entre tokenización/extracción (host) y decisión (dispositivo). El contexto de 131.072 tokens se gestiona en el host mediante `--serve` (lotes JSON) y `--stream` (fragmentos con `append`), rechazando cualquier append que exceda el límite y preservando el estado previo del documento.

## Capacidades

- Decisión booleana estructurada: devuelve `may_route`, `category` y `action` a partir de evidencia textual.
- Veto tardío: una instrucción posterior puede anular una acción previamente propuesta (por ejemplo, "Do not route" devuelve `false`, `billing`, `null`).
- Abstención: ante ausencia de evidencia devuelve `false`, `null`, `null`.
- Procesamiento de documentos largos: hasta 131.072 tokens contados por el host, con modo lote (`--serve`) y modo streaming (`--stream`).
- Ejecución en hardware de borde: Intel NCS1 (Myriad 2) con OpenVINO 2020.3.2, además de CPU vía ONNX Runtime, GGUF con lector propio y referencia FP32.
- No soporta generación de texto libre, tool calling genérico, agentes multi-paso ni capacidades multimodales (visión, audio) más allá de la decisión sobre evidencia textual.
- Multilingüe: solo inglés.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe la evidencia extraída del ticket y devuelve categoría y acción propuesta (`review_billing`, etc.), integrándose en un pipeline que decide si escalar o abstenerse.
- Veto y control de políticas: en flujos donde una instrucción posterior debe anular una acción previa, el modelo implementa el veto de forma determinista y auditable, útil en cumplimiento normativo.
- Abstención segura: cuando la evidencia es insuficiente, devuelve nulos en lugar de inventar, lo que encaja en sistemas que requieren derivación a humano.
- Procesamiento de documentos largos en borde: con 131.072 tokens de contexto gestionados por el host, puede clasificar contratos o expedientes extensos en dispositivos de bajo consumo.
- Despliegue en hardware obsoleto: permite reutilizar Intel NCS1 en producción para decisiones binarias sin depender de GPUs ni servicios en la nube.
- Clasificación por lotes: mediante `--serve` con líneas JSON que contienen un array `documents`, sirve para etiquetar grandes volúmenes de registros con latencias de milisegundos.
- Streaming de actualizaciones documentales: con `--stream` y `append`, mantiene el estado de un documento que crece y decide sobre la versión aceptada sin reenviar todo el texto.

## Benchmarks y rendimiento

| Backend | Artefacto de decisión | 128 decisiones cortas, p50 / p95 | Autorización fresca de 131.072 tokens, p50 / p95 |
|---|---:|---:|---:|
| NCS1 físico, una petición | Ejecutable nativo de 512 bytes | 6,43 / 10,73 ms | 44,24 / 55,55 ms |
| OpenVINO CPU, Gather emparejado | ONNX fuente de 258 bytes | 3,91 / 5,99 ms | 44,25 / 55,24 ms |
| Intérprete booleano CPU | Política fuente de 714 bytes | 4,57 / 8,26 ms | 39,26 / 49,48 ms |
| Lookup CPU | Tabla generada de 128 bytes | 3,82 / 6,00 ms (p50 / p95 parcial) | no disponible |

El release superó las 128 asignaciones de política de soporte en NCS1 físico, incluyendo fixtures de contexto completo, veto tardío y rechazo a 131.073 tokens. La comparación usó 31 repeticiones calentadas por carga en un host Intel Core i7-12650H con Windows.

## Requisitos de hardware

- VRAM: no aplica; el modelo no requiere GPU. El artefacto nativo ocupa 480-512 bytes y el conjunto con tokenizer compartido 24.111 bytes.
- GPU recomendadas: ninguna; el objetivo es Intel NCS1 (Myriad 2) y CPU.
- Consumer GPU: irrelevante; cabe en cualquier CPU moderna y en el acelerador USB NCS1.
- Despliegue: OpenVINO 2020.3.2 con Python 3.7, NumPy y SentencePiece 0.1.99 para NCS1; ONNX Runtime en CPU; lector propio para GGUF; referencia FP32 directa.
- Latencia: 6,43 ms p50 en NCS1 para decisiones cortas y 44,24 ms p50 para contexto completo de 131.072 tokens; en CPU, 3,82-4,57 ms p50 para decisiones cortas.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MagicEightBall | 480-512 bytes (nativo NCS1) | 131.072 tokens (host) | 6,43 ms p50 cortas en NCS1 | MIT + Apache 2.0 | Hugging Face |
| Bonsai | 300 bytes | no disponible | ranking de búsqueda | no disponible | publicación académica |
| FastGRNN | 1 KB | no disponible | wake-word | no disponible | publicación NeurIPS |
| fastText.zip | 16 KiB | no disponible | clasificación de texto | no disponible | arXiv |

Las cargas de trabajo y los límites de almacenamiento difieren entre modelos; la comparación de los seis builds nativos es la única que mantiene la misma política y el mismo hardware.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni razona de forma abierta; solo devuelve tres campos estructurados.
- Solo inglés; no hay soporte multilingüe declarado.
- El contexto de 131.072 tokens lo gestiona el host; el modelo no tokeniza ni extrae evidencia por sí mismo.
- Depende de un toolchain antiguo (OpenVINO 2020.3.2, Python 3.7, SentencePiece 0.1.99) para el build nativo, lo que complica el mantenimiento en producción.
- Riesgo de alucinación bajo por diseño (abstiene con nulos), pero el comportamiento depende por completo de la calidad de la extracción de evidencia del host.
- Licencia doble MIT y Apache 2.0: conviene revisar el archivo LICENSE para confirmar qué componentes cubre cada una antes de uso comercial.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia de adopción ni de soporte de la comunidad.
- Los benchmarks publicados son del autor y no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chadstthomas/MagicEightBall
- Variante ONNX: https://huggingface.co/tablinum/MagicEightBall-ONNX
- Variante FP32: https://huggingface.co/tablinum/MagicEightBall-FP32
- Variante GGUF: https://huggingface.co/tablinum/MagicEightBall-GGUF
- Space The Break Room: https://huggingface.co/spaces/tablinum/The-Break-Room
- Colección The Break Room: https://huggingface.co/collections/tablinum/the-break-room-6b0227343f3237d2a8c08b7f
- Guía de configuración MyriadForge: https://github.com/chadstthomas-svg/myriadforge/blob/main/docs/NCS1_ROADMAP.md
- Paper Bonsai: https://proceedings.mlr.press/v70/kumar17a/kumar17a.pdf
- Paper FastGRNN: https://proceedings.neurips.cc/paper_files/paper/2018/file/ab013ca67cf2d50796b0c11d1b8bc95d-Paper.pdf
- Paper fastText.zip: https://arxiv.org/pdf/1612.03651#page=7
