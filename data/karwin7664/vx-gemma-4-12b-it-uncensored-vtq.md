# karwin7664/VX-Gemma-4-12B-it-Uncensored-VTQ

## Resumen

VX-Gemma-4-12B-it-Uncensored-VTQ es un repositorio de pesos cuantizados en formato GGUF del modelo Gemma 4 12B IT en su variante "abliterated" (sin censura), publicado por el usuario karwin7664 bajo el ecosistema VoltaXceed-Dense (`vxd`). No es un modelo entrenado desde cero, sino una conversión cuantizada directamente desde `huihui-ai/Huihui-gemma-4-12B-it-abliterated`, un derivado de Gemma 4 12B Instruct al que se le ha aplicado la técnica de abliteration para eliminar los mecanismos de rechazo del modelo original.

El repositorio incluye dos cuantizaciones del modelo principal (VTQ_T4 de ~4,13 bpw y VTQ_T5 de ~5,13 bpw) y un drafter de decodificación especulativa DFlash de 5 capas con bloque 16, empaquetado junto al modelo. La propuesta técnica se centra en maximizar el throughput en GPUs de gama media como la V100 de 16 GB mediante decodificación especulativa sin pérdida, alcanzando hasta 490,60 tok/s en tareas estructuradas según los benchmarks del autor.

El modelo base tiene 11.907.350.320 parámetros (~11,9B) y el repositorio ocupa 14,2 GB. Su relevancia radica en combinar tres elementos poco habituales: una variante sin censura de un modelo Gemma, cuantización nativa orientada a GPU (VTQ) y decodificación especulativa integrada con un drafter dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 12B, derivado abliterated) |
| Parametros totales | 11.907.350.320 (~11,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de `vxd serve --ctx 32768`) |
| Tipos de cuantizacion | VTQ_T4 (~4,13 bpw, SQNR 22,31 dB) y VTQ_T5 (~5,13 bpw, SQNR 28,37 dB); drafter DFlash en VTQ_T4 |
| Idiomas soportados | Ingles y coreano verificados en los benchmarks del autor; el resto no disponible |
| Licencia | Gemma (licencia de Google para modelos Gemma) |
| Formato de pesos | GGUF (cuantizacion nativa VoltaXceed-Dense) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B Instruct, un transformer denso de ~11,9B parámetros. Sobre él, `huihui-ai` aplicó abliteration, una técnica de edición de pesos que identifica y proyecta fuera la dirección de rechazo en las capas del modelo para reducir los comportamientos de negativa ante peticiones sensibles. No se dispone de información sobre el dataset de entrenamiento original de Gemma 4, el número de tokens, ni si hubo RLHF o DPO; estos datos no están disponibles en la información proporcionada.

La innovación técnica del repositorio es la integración de un drafter de decodificación especulativa DFlash (5 capas, bloque de 16 tokens) cuantizado en VTQ_T4, que acompaña al modelo principal. La decodificación especulativa permite generar varios tokens por paso del modelo grande verificándolos de forma sin pérdida, lo que multiplica el throughput en GPUs con ancho de banda limitado como la V100. El autor reporta verificación end-to-end en hardware físico (GPU real) con checksums en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto en inglés y coreano (verificado por el autor); otros idiomas no confirmados.
- Modo "uncensored" (abliterated): menor probabilidad de rechazo ante peticiones que el modelo original rechazaría.
- Decodificación especulativa sin pérdida mediante el drafter DFlash incluido.
- Generación de código (verificado en benchmarks con tareas como `binary_search`).
- Generación de JSON estructurado y salidas estructuradas (verificado en benchmarks "Free JSON" y "Structured").
- Generación de prosa (verificado en benchmarks "Prose").
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- No se dispone de información sobre tool calling, function calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Generación de código en producción con alta concurrencia: el modelo soporta decodificación especulativa con DFlash, alcanzando 326,27 tok/s en tareas de código en una V100 16 GB, lo que lo hace adecuado para servicios de autocompletado o generación de código donde la latencia importa.
- Generación de JSON estructurado a gran velocidad: con 278,45 tok/s en modo "Free JSON" en V100 16 GB, es útil para pipelines de extracción de datos, clasificación y transformación de documentos donde se necesita salida estructurada rápida.
- Despliegue en GPUs de gama media: la cuantización VTQ_T4 (5,73 GiB) cabe en GPUs de 12 GB o más, permitiendo servir el modelo en hardware como la V100 16 GB o RTX 3060 12 GB sin necesidad de GPUs de datacenter de gama alta.
- Aplicaciones que requieren menor censura: la variante abliterated es adecuada para investigación en seguridad, red teaming, generación de contenido creativo sin restricciones o evaluación de sesgos, donde el modelo original rechazaría peticiones.
- Procesamiento de conversaciones multi-turno con contexto largo: con 32K tokens de contexto, puede gestionar conversaciones extensas o documentos largos en una sola pasada.
- Servicio de inferencia compatible con API de endpoints: el tag `endpoints_compatible` indica que puede desplegarse como servicio HTTP mediante `vxd serve` en el puerto 8080, integrándose en aplicaciones existentes.
- Benchmarking y evaluación de decodificación especulativa: el repositorio incluye el drafter DFlash y benchmarks verificados, siendo útil como referencia para investigar técnicas de aceleración de inferencia.

## Benchmarks y rendimiento

Los benchmarks proporcionados por el autor se ejecutaron en una V100 16 GB con el conjunto `sparkDash` (inglés) y `sparkDash-KO` (coreano), best-of-3, temperatura 0,0 salvo indicación:

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] / Notas |
|---|---|---:|---:|---|
| VTQ_T4 (Pure AR) | sparkDash EN Code | 0,0 | 73,18 | 1,00 (baseline) |
| VTQ_T4 + DFlash | sparkDash EN Structured (1→200) | 0,0 | 436,39 | E[τ]=10,20, sin pérdida |
| VTQ_T4 + DFlash | sparkDash EN Code (binary_search) | 0,0 | 326,27 | E[τ]=7,73, sin pérdida |
| VTQ_T4 + DFlash | sparkDash EN Prose (hash-map) | 0,0 | 130,61 | E[τ]=3,07, sin pérdida |
| VTQ_T4 + DFlash | sparkDash EN Free JSON | 0,0 | 278,45 | E[τ]=6,54, sin pérdida |
| VTQ_T4 + DFlash | sparkDash-KO Structured | 0,0 | 490,60 | E[τ]=11,59, sin pérdida |
| VTQ_T4 + DFlash | sparkDash-KO Code | 0,0 | 311,25 | E[τ]=7,50, sin pérdida |
| VTQ_T4 + DFlash | sparkDash-KO Prose (hash-map) | 0,0 | 85,72 | E[τ]=2,02, sin pérdida |
| VTQ_T4 + DFlash | sparkDash EN Code | 0,7 | 131,52 | E[τ]=7,73, sin pérdida |
| VTQ_T4 + DFlash | sparkDash EN Prose | 0,7 | 56,29 | E[τ]=2,83, sin pérdida |
| VTQ_T5 + DFlash | sparkDash EN Code | 0,0 | 192,79 | E[τ]=6,38, sin pérdida |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: VTQ_T4 ocupa 5,73 GiB de pesos; con el drafter DFlash (~358 MiB, ~597 MiB totales de VRAM) y KV cache de 32K, el autor indica que cabe en una V100 16 GB o GPU de 12 GB o más con 100% en VRAM.
- VTQ_T5 ocupa 7,12 GiB de pesos; recomendado para V100 16 GB con DFlash en modo "near-lossless".
- GPUs recomendadas: V100 16 GB (verificado por el autor), GPUs de 12 GB o más (RTX 3060 12 GB, RTX 4070, etc. por capacidad, no verificadas explícitamente).
- Cabe en GPU consumer: sí, en GPUs de 12 GB o más con VTQ_T4.
- Opciones de despliegue: `vxd serve` (VoltaXceed-Dense, librería propietaria del autor) con soporte de drafter DFlash y contexto configurable; no se indica compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput estimados: según los benchmarks del autor, de 73,18 tok/s (Pure AR) a 490,60 tok/s (Structured con DFlash) en V100 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Gemma-4-12B-it-Uncensored-VTQ | ~11,9B | 32.768 | Hasta 490,60 tok/s en V100 16 GB con DFlash | Gemma | Hugging Face (0 descargas, 0 likes) |
| huihui-ai/Huihui-gemma-4-12B-it-abliterated | ~11,9B | No disponible | No disponible | Gemma | Hugging Face (modelo base) |
| Gemma 4 12B IT (original) | ~11,9B | No disponible | No disponible | Gemma | Hugging Face / Google |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La variante abliterated reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; no es apta para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje de ~12B; no se han publicado evaluaciones de fidelidad factual.
- Idiomas verificados: solo inglés y coreano; el comportamiento en castellano u otros idiomas no está confirmado.
- La licencia Gemma impone restricciones de uso comercial y requiere cumplir con los términos de Google; es necesario revisar la licencia antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de adopción comunitaria ni de mantenimiento continuado.
- El despliegue depende de la librería `voltaxceed-dense` (`vxd`), una herramienta del autor; no se indica compatibilidad con ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- Los benchmarks son del propio autor y no han sido replicados de forma independiente; las cifras de throughput deben tomarse con cautela.
- El drafter DFlash está acoplado al modelo base concreto; no es intercambiable con otros modelos.
- No se dispone de información sobre tool calling, agentes, visión ni modo thinking, por lo que no deben asumirse estas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-12B-it-Uncensored-VTQ
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Drafter DFlash: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Repositorio VoltaXceed-Dense: https://github.com/karwin7664/VoltaXceed-Dense
