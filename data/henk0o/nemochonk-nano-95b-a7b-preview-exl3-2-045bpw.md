# Henk0o/NemoChonk-Nano-95B-A7B-Preview-EXL3-2.045bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-EXL3-2.045bpw es una cuantización comunitaria de solo texto del modelo Mistral 5 Nano Preview (mistralai/NemoChonk-Nano-95B-A7B-Preview), publicada por el usuario Henk0o. Se trata de un modelo de mezcla de expertos (MoE) de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token (denominación A7B), comprimido a una tasa global de 2,044534 bits por peso mediante la codificación EXL3 MCG de ExLlamaV3 1.5.4.

El interés de esta ficha radica en que reduce el peso de un modelo MoE de 95B a 24,33 GB (22,66 GiB) repartidos en 73 archivos safetensors, lo que permite plantear su despliegue en hardware de gama alta de consumo o en una única GPU profesional, a costa de una pérdida medible de calidad (perplejidad de 6,436 frente a 5,901 del modelo fuente decodificado). Está dirigida explícitamente a desarrolladores de runtimes: requiere implementar la arquitectura Nano (recurrencia gated delta product, atención dispersa, enrutamiento shortcut, tres flujos residuales, bancos de expertos con tasas mixtas y tokenizador Tekken v15), y la carga directa en Trellis o en ExLlamaV3 estándar no está verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con recurrencia gated delta product, atención dispersa, enrutamiento shortcut y tres flujos residuales |
| Parametros totales | 95.192.439.007 (modelo fuente); 12.158.401.759 según metadatos del Hub para los pesos publicados |
| Parametros activos | Aproximadamente 7B (denominación A7B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 MCG con tasas mixtas: K1, K2, K4, K5 y K6; tasa global de 2,044534 bits por peso |
| Idiomas soportados | No disponibles (el corpus de calibración cubre 49 idiomas) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta Hub: other) |
| Formato de pesos | Safetensors (73 archivos, 24,33 GB / 22,66 GiB) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Tokenizador | Tekken v15 |
| Vision y cabezas MTP especulativas | Excluidas de la cuantización |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de Mistral con 95.192.439.007 parámetros de texto en el modelo fuente, del que se activan aproximadamente 7B por token. La arquitectura Nano incorpora elementos poco convencionales: una recurrencia gated delta product, atención dispersa, enrutamiento shortcut, tres flujos residuales y bancos de expertos con tasas de cuantización mixtas. La cuantización conserva los nombres de módulo originales de Mistral y aplica codificación EXL3 MCG de ExLlamaV3 1.5.4.

La asignación de precisión es heterogénea: las proyecciones W1 enrutadas (14.336) usan K2; las W2 enrutadas se reparten entre 6.560 en K1 y 7.776 en K2; la atención densa y la FFN usan K4, con la salida de atención y las proyecciones latentes enrutadas en K5; la cabeza del modelo de lenguaje usa K6; y embeddings, routers, indexadores, normas y pesos no alineados se mantienen en la precisión fuente. Cada matriz codificada almacena un trellis con escalas FP16 con signo y un marcador MCG.

La calibración partió de los pesos BF16 y de los expertos MXFP4 del modelo fuente, decodificados directamente. El corpus propio cubre 49 idiomas con diálogo, código, razonamiento, datos estructurados y prosa, con una parte importante procedente de etiquetas y descripciones de Wikidata bajo CC0. Se usaron 384 secuencias cortas de 192 tokens (73.728 posiciones) y 4.096 muestras de entrada estratificadas por proyección densa. El enrutamiento natural top-10 alcanzó 14.276 de las 14.336 instancias de experto; para 2.782 instancias con menos de 128 asignaciones se añadieron las 128 puntuaciones de router más altas por experto antes del truncado. Los 60 expertos no vistos retuvieron K2 en ambas proyecciones. El cuantizador empleó LDLQ de EXL3 y reajuste de escalas, con una diagonal de dos teselas para la búsqueda de escalas de experto.

## Capacidades

- Generación de texto en modo solo texto (la visión y las cabezas MTP especulativas están excluidas).
- Razonamiento y diálogo, según la composición del corpus de calibración (diálogo, razonamiento, prosa).
- Generación de código y manejo de datos estructurados, presentes en el corpus de calibración.
- Capacidad multilingüe: el corpus de calibración abarca 49 idiomas, aunque la model card no publica la lista de idiomas soportados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Visión y audio: no soportados en esta cuantización.
- Decodificación especulativa MTP: no incluida en el export.

## Casos de uso

- Investigación de runtimes de inferencia: el modelo está pensado para desarrolladores que implementan la arquitectura Nano (recurrencia gated delta product, atención dispersa, enrutamiento shortcut, tres flujos residuales, bancos de expertos de tasa mixta y Tekken v15) en motores propios o adaptaciones de ExLlamaV3/Trellis, sirviendo como caso de prueba de carga de pesos EXL3 MCG.
- Despliegue de un MoE de 95B en una única GPU: con 24,33 GB de pesos, un servidor con una GPU de 48 GB o 80 GB puede alojar el modelo con margen para caché KV, estado recurrente y buffers de runtime, algo inviable con los pesos BF16 originales.
- Evaluación comparativa de cuantizaciones extremas: la tasa de 2,045 bpw y las métricas publicadas (perplejidad 6,436 frente a 5,901; KL media 0,1322 nats; acuerdo top-1 del 82,14 %) permiten analizar el compromiso entre tamaño y fidelidad de predicción en modelos MoE.
- Generación de texto multilingüe en entornos con memoria limitada: el corpus de calibración cubre 49 idiomas con diálogo y prosa, por lo que es adecuado para prototipos de generación textual en varios idiomas, siempre que se valide la calidad por idioma.
- Asistencia a la generación de código en herramientas internas: el corpus de calibración incluye código y datos estructurados; puede integrarse en entornos de desarrollo con recursos de GPU acotados, aunque la calidad a nivel de tarea no está verificada.
- Banco de pruebas para cuantización de expertos: la asignación diferenciada K1/K2 en proyecciones W2 y el tratamiento de expertos poco activos (60 expertos no vistos retenidos en K2) lo convierten en un caso de estudio para técnicas de asignación de bits guiada por energía de activación y masa de enrutamiento.
- Experimentación académica con modelos de pesos abiertos bajo licencia Mistral: útil para trabajos que necesitan un MoE grande con requisitos de memoria reducidos y aceptan las condiciones de la licencia.

## Benchmarks y rendimiento

La model card publica una comprobación de contexto corto sobre 4.289 tokens de texto puntuados en 54 ejemplos fuera de calibración, comparando el modelo fuente decodificado con el export EXL3:

| Medida | Fuente decodificada | EXL3 |
|---|---:|---:|
| Perplejidad (menor es mejor) | 5,901 | 6,436 |
| Divergencia KL media hacia delante en nats (menor es mejor) | 0 | 0,1322 |
| Acuerdo top-1 con la fuente (mayor es mejor) | 100 % | 82,14 % |

El autor advierte que el acuerdo top-1 mide deriva de predicción, no exactitud de respuestas, y que el comportamiento en contexto largo, la generación libre en Trellis y la calidad a nivel de tarea no se han probado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM mínima para los pesos: 24,33 GB (22,66 GiB) en 73 archivos safetensors; hay que sumar buffers de runtime, estado recurrente, caché KV y memoria del sistema operativo.
- GPU recomendadas: una GPU de 48 GB (A6000, L40S) o de 80 GB (A100, H100) permite cargar el modelo con margen; en 32 GB el margen es muy ajustado o inexistente.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) por el tamaño de los pesos más el estado y la caché KV; sería necesario repartir entre varias GPU o reducir aún más la precisión, algo no documentado.
- Opciones de despliegue: ExLlamaV3 1.5.4 (decodificador EXL3) para reconstruir las matrices; la carga directa y la generación en Trellis o en ExLlamaV3 estándar no están verificadas. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el comportamiento en generación libre no se ha probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-EXL3-2.045bpw (este) | 95B totales / ~7B activos; 24,33 GB en disco | No disponible | Perplejidad 6,436; KL 0,1322; top-1 82,14 % frente a la fuente | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 0 descargas, 1 like |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (fuente) | 95B totales / ~7B activos | No disponible | Perplejidad 5,901 en la comprobación del autor | Mistral 5 Ecosystem Open-Weight License | Hugging Face (repositorio oficial) |
| Otras cuantizaciones comunitarias del mismo modelo base | No disponible | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | No disponible en la información proporcionada |

No se dispone de datos de modelos comparables de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad medible: la perplejidad sube de 5,901 a 6,436 y el acuerdo top-1 con la fuente cae al 82,14 %, con una divergencia KL media de 0,1322 nats; la tasa de 2,045 bpw es muy agresiva.
- Calidad a nivel de tarea sin verificar: el autor indica explícitamente que no se ha probado la calidad en tareas concretas ni el comportamiento en contexto largo.
- Estado de integración: la carga directa y la generación en Trellis o en ExLlamaV3 estándar no están verificadas; se requiere un loader que implemente la arquitectura Nano y el tokenizador Tekken v15.
- Memoria adicional: los buffers de runtime, el estado recurrente, la caché KV y el sistema operativo exigen memoria por encima de los 24,33 GB de pesos.
- Evaluación limitada: la comprobación se hizo con 4.289 tokens en 54 ejemplos de contexto corto, algunos con muestras de idioma desiguales, y esos mismos ejemplos se usaron para comparar cuantizaciones anteriores.
- Referencia no idéntica a producción: la referencia decodificada omite el redondeo de activaciones MXFP8 y la caché KV en FP8 que usa producción.
- Capacidades eliminadas: la visión y las cabezas MTP especulativas no están incluidas, por lo que no hay decodificación especulativa ni entrada de imágenes.
- Idiomas: la model card no publica la lista de idiomas soportados; solo se sabe que la calibración cubrió 49 idiomas, sin garantía de calidad homogénea.
- Licencia: se aplica la Mistral 5 Ecosystem Open-Weight License; es obligatorio conservar la atribución y el aviso de permiso en las copias, y las condiciones de uso comercial y sus excepciones están en las secciones 2 y 3 de LICENSE.md.
- Sesgos conocidos: no disponibles en la información proporcionada; el riesgo de alucinación no está cuantificado.
- Madurez del artefacto: 0 descargas y 1 like en el momento de la consulta; es una publicación comunitaria reciente (creada el 17 de diciembre de 2026) sin validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Henk0o/NemoChonk-Nano-95B-A7B-Preview-EXL3-2.045bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- ExLlamaV3 (versión 1.5.4): https://github.com/turboderp-org/exllamav3/tree/v1.5.4
- Notas de integración: EXL3_TRELLIS.md (en el repositorio del modelo)
- Resultados detallados de evaluación: evaluation.json (en el repositorio del modelo)
- Sumas de verificación: SHA256SUMS (en el repositorio del modelo)
- Licencia: LICENSE.md (en el repositorio del modelo)
- Wikidata (licencia de datos de calibración): https://www.wikidata.org/wiki/Wikidata:Licensing
