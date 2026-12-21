# karwin7664/AX-Gemma-4-12B-it-Uncensored-FITQ

## Resumen

AX-Gemma-4-12B-it-Uncensored-FITQ es un conjunto de pesos cuantizados en formato GGUF del modelo Gemma 4 12B IT, derivado de la variante "abliterated" (sin censura) publicada por huihui-ai. Lo desarrolla el usuario karwin7664 y está empaquetado para el runtime AmpereXceed-Dense (`axd`), un motor de inferencia con soporte de decodificación especulativa. El modelo base tiene 11.907.350.320 parámetros (aproximadamente 11,9 mil millones) y una arquitectura densa tipo transformer, con una ventana de contexto de 32.768 tokens según el ejemplo de arranque de la model card.

El paquete incluye dos cuantizaciones FITQ (FITQ_T4 a ~4,13 bits por peso y FITQ_T5 a ~5,13 bpw) junto con un borrador especulativo DFlash de 5 capas y bloque 16, lo que permite acelerar la generación sin pérdida de calidad verificada. La relevancia de esta ficha radica en que es un ejemplo de cuantización nativa orientada a hardware Ampere (V100, RTX 3060, RTX 3090) con verificación en silicio real y métricas de rendimiento publicadas.

El modelo está pensado para despliegues locales en GPU de consumo o de gama profesional media, con énfasis en generación sin filtros de contenido y en rendimiento de decodificación especulativa. La licencia es Gemma, lo que impone restricciones de uso comercial según los términos de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), formato AmpereXceed-Dense |
| Parametros totales | 11.907.350.320 (~11,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (según ejemplo de arranque `--ctx 32768`) |
| Tipos de cuantizacion | FITQ_T4 (~4,13 bpw, SQNR 21,59 dB) y FITQ_T5 (~5,13 bpw, SQNR 26,92 dB) |
| Idiomas soportados | No disponible (la model card menciona generación coherente en inglés y coreano) |
| Licencia | Gemma |
| Formato de pesos | GGUF (cuantización nativa FITQ) |

## Arquitectura y entrenamiento

El modelo es una cuantización nativa del checkpoint `huihui-ai/Huihui-gemma-4-12B-it-abliterated`, que a su vez es una versión "abliterated" de Gemma 4 12B Instruct. La técnica de abliteration elimina direcciones de activación asociadas con el rechazo de contenido, produciendo un modelo sin los filtros de seguridad habituales del modelo original. La arquitectura subyacente es un transformer denso de aproximadamente 11,9 mil millones de parámetros.

La innovación principal del paquete es el formato FITQ (cuantización con verificación de integridad) combinado con un borrador especulativo DFlash de 5 capas y bloque 16 (`z-lab/gemma4-12B-it-DFlash`). La decodificación especulativa permite generar varios tokens por paso de verificación, con una tasa de aceptación E[tau] de 5,80 en código en inglés y 1,93 en prosa en coreano. Todos los artefactos fueron verificados en GPU física con sumas de comprobación en `SHA256SUMS.txt`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y coreano con coherencia verificada en pruebas de silicio real.
- Modo "uncensored": el proceso de abliteration elimina los mecanismos de rechazo, permitiendo respuestas sin filtros de contenido.
- Decodificación especulativa integrada mediante el borrador DFlash, con verificación sin pérdida.
- Inferencia local en GPU con el runtime `axd` (AmpereXceed-Dense).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de contexto de 32.768 tokens según la configuración de arranque.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Generación de código en local: el modelo alcanza 223,52 tok/s en el conjunto de pruebas sparkDash EN Code con temperatura 0,0 sobre una V100 16GB, lo que lo hace adecuado para autocompletado y generación de código en estaciones de trabajo con GPU Ampere sin depender de la nube.
- Prosa creativa sin filtros: la variante abliterated permite generar narrativa y contenido creativo sin los rechazos del modelo original, con 75,04 tok/s en prosa coreana sobre V100.
- Despliegue en GPU de consumo: la cuantización FITQ_T4 ocupa 5,73 GiB y cabe íntegramente en una RTX 3060 de 12GB o una RTX 3090 de 24GB junto con el borrador DFlash (597 MiB de VRAM total), lo que permite inferencia local en hardware asequible.
- Servicio de inferencia con API compatible: el comando `axd serve` expone un endpoint HTTP en el puerto 8080 con contexto de 32.768 tokens, utilizable como backend de aplicaciones que consumen una API de chat.
- Investigación sobre cuantización: los valores de SQNR (21,59 dB para T4 y 26,92 dB para T5) y las métricas de aceptación especulativa permiten evaluar el compromiso entre tamaño, calidad y velocidad en hardware Ampere.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir o analizar documentos extensos en una sola pasada sin troceado.
- Evaluación de modelos sin censura: útil para investigadores que estudian el efecto de la abliteration en el comportamiento del modelo y en la tasa de alucinación.

## Benchmarks y rendimiento

Datos de rendimiento verificados en silicio real (mejor de 3 ejecuciones):

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] / Notas |
|---|---|---|---|---|
| V100 16GB · FITQ_T4 + DFlash | sparkDash EN Code | 0,0 | 223,52 | E[tau]=5,80, sin pérdida |
| V100 16GB · FITQ_T4 + DFlash | sparkDash-KO Prose | 0,0 | 75,04 | E[tau]=1,93, sin pérdida |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,73 GiB para FITQ_T4 y 7,12 GiB para FITQ_T5, más aproximadamente 358 MiB del borrador DFlash (597 MiB de VRAM total en la configuración verificada con T4).
- GPU recomendadas: V100 16GB (verificada), RTX 3060 12GB y RTX 3090 24GB (recomendadas por el autor para carga completa en VRAM con DFlash).
- Cabe en GPU de consumo: sí, en RTX 3060 12GB y superiores.
- Opciones de despliegue: runtime `axd` (AmpereXceed-Dense) mediante `axd serve --model ... --drafter ... --ctx 32768 --port 8080`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 223,52 tok/s en código inglés y 75,04 tok/s en prosa coreana sobre V100 16GB con FITQ_T4 y DFlash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Gemma-4-12B-it-Uncensored-FITQ | ~11,9 B | 32.768 | 223,52 tok/s (código EN, V100) | Gemma | GGUF en HF |
| huihui-ai/Huihui-gemma-4-12B-it-abliterated | ~11,9 B | No disponible | No disponible | Gemma | Checkpoint base en HF |
| Gemma 4 12B IT (original) | ~11,9 B | No disponible | No disponible | Gemma | Disponible en HF |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los filtros de seguridad, por lo que el modelo puede generar contenido inapropiado, dañino o ilegal; no es apto para aplicaciones orientadas al público sin moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; los modelos abliterated suelen mostrar mayor propensión a afirmaciones no verificadas.
- Idiomas: solo se verifica coherencia en inglés y coreano; el soporte de otros idiomas no está documentado.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución según los términos de Google; es necesario revisar la política de uso prohibido antes de desplegar en producción.
- Compatibilidad limitada: los pesos están empaquetados para el runtime `axd` y no se documenta su uso con motores estándar como llama.cpp o vLLM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario.
- La fecha de creación (2026-12-21) y la falta de benchmarks académicos dificultan la comparación objetiva con alternativas.
- El contexto de 32.768 tokens es el configurado en el ejemplo de arranque; no se confirma si es el máximo soportado por la arquitectura.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-12B-it-Uncensored-FITQ
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Borrador especulativo: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Repositorio AmpereXceed-Dense: https://github.com/karwin7664/AmpereXceed-Dense
