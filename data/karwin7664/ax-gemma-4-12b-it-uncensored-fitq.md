# karwin7664/AX-Gemma-4-12B-it-Uncensored-FITQ

## Resumen

AX-Gemma-4-12B-it-Uncensored-FITQ es una cuantización GGUF del modelo huihui-ai/Huihui-gemma-4-12B-it-abliterated, publicada por el usuario karwin7664. Se trata de una variante "abliterated" de Gemma 4 12B IT, es decir, una version a la que se ha aplicado la tecnica de abliteration para eliminar total o parcialmente los mecanismos de rechazo (refusal) del modelo original, orientada a generar contenido sin los filtros habituales. La cuantización se ha realizado con el esquema FITQ (FITQ_T4 y FITQ_T5) y esta pensada para ejecutarse de forma nativa con los motores del ecosistema CUDAXceed / AmpereXceed-Dense (`axd`).

El modelo tiene 11.907.350.320 parametros (aproximadamente 11,9 mil millones) y se distribuye en un repositorio de 14,2 GB que contiene dos variantes cuantizadas del modelo principal (FITQ_T4 de ~4,13 bpw y FITQ_T5 de ~5,13 bpw) y un drafter de decodificacion especulativa DFlash de 5 capas con bloque 16. La relevancia actual radica en que combina tres elementos poco habituales en modelos abiertos de este tamano: cuantizacion nativa de bajo bit con verificacion de integridad, decodificacion especulativa integrada y una variante sin censura bajo la licencia Gemma.

La informacion disponible procede exclusivamente de la model card y los metadatos del Hub; no hay detalles sobre la arquitectura interna del modelo base, los datos de entrenamiento ni evaluaciones de calidad en benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (denominacion del autor: AmpereXceed-Dense); detalles internos no disponibles |
| Parametros totales | 11.907.350.320 (~11,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue (`--ctx 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | FITQ_T4 (~4,13 bpw, SQNR 21,59 dB) y FITQ_T5 (~5,13 bpw, SQNR 26,92 dB); drafter DFlash FITQ_T4 |
| Idiomas soportados | No disponibles (la verificacion del autor menciona generacion coherente en ingles y coreano) |
| Licencia | Gemma |
| Formato de pesos | GGUF (pesos cuantizados nativos para `axd` / CUDAXceed) |

## Arquitectura y entrenamiento

El modelo deriva de huihui-ai/Huihui-gemma-4-12B-it-abliterated, una version abliterated de Gemma 4 12B IT. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni composicion del dataset de entrenamiento del modelo base. La cuantizacion aplicada es FITQ (FITQ 1.0 / FITQ-128, segun el repositorio fitq-Volta), un esquema de cuantizacion en rejilla (trellis) que produce ficheros GGUF con precision efectiva de ~4,13 y ~5,13 bits por peso respectivamente.

Junto al modelo principal se incluye un drafter de decodificacion especulativa DFlash (5 capas, bloque 16) procedente de z-lab/gemma4-12B-it-DFlash, cuantizado tambien en FITQ_T4. La decodificacion especulativa permite que el modelo grande verifique en paralelo las predicciones del drafter, reduciendo el coste por token generado. El autor afirma haber verificado la integridad de todos los artefactos en hardware fisico con generacion coherente en ingles y coreano y verificacion especulativa sin perdida, con sumas de comprobacion en `SHA256SUMS.txt`.

## Capacidades

- Generacion de texto en ingles y coreano verificada por el autor; otros idiomas no documentados.
- Generacion de codigo (la suite de benchmark `sparkDash EN Code` obtiene el mayor rendimiento medido).
- Generacion de prosa (suite `sparkDash-KO Prose`).
- Respuestas sin filtros de rechazo (variante abliterated): el autor la etiqueta como "uncensored".
- Decodificacion especulativa con drafter DFlash incluido, con ganancias de rendimiento verificadas en GPU.
- Ejecucion nativa en GPUs NVIDIA Ampere (A100, CMP 170HX, RTX 30), Volta (V100, Titan V), Turing, Ada Lovelace y Blackwell mediante los motores del ecosistema CUDAXceed.
- Tool calling / function calling: no disponible.
- Capacidades de agentes, vision o audio: no disponibles.

## Casos de uso

- Generacion de codigo autoalojada en GPU Ampere o Volta: con FITQ_T4 + DFlash el autor reporta 223,52 tok/s en una V100 16GB sobre la suite de codigo, lo que permite usarlo como asistente de codigo en entornos con GPUs modestas.
- Despliegue en una unica RTX 3060 12GB: FITQ_T4 ocupa 5,73 GiB y DFlash 358 MiB, cabe completo en VRAM con contexto de hasta 32.768 tokens.
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo Gemma 4 abliterated frente a su version original para analizar sesgos y cambios en las tasas de rechazo.
- Evaluacion de esquemas de cuantizacion de bajo bit: la disponibilidad simultanea de FITQ_T4 (SQNR 21,59 dB) y FITQ_T5 (SQNR 26,92 dB) facilita comparar el impacto de la cuantizacion en la calidad de salida.
- Inferencia acelerada con verificacion sin perdida: el drafter DFlash y el flujo especulativo permiten medir el speedup en entornos donde la latencia importa, como servidores de chat interactivo.
- Generacion creativa sin restricciones editoriales: util en tareas de escritura ficticia o simulacion de dialogos donde los filtros estandar del modelo original son un obstaculo.
- Servidor HTTP local con `axd serve --ctx 32768 --port 8080`: despliegue rapido en estaciones de trabajo con GPU NVIDIA para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de rendimiento de inferencia en hardware real (mejor de 3 ejecuciones, temperatura 0.0):

| Configuracion | Suite | Throughput (tok/s) | Notas |
|---|---|---|---|
| V100 16GB · FITQ_T4 + DFlash | sparkDash EN Code | 223,52 | E[tau] = 5,80, sin perdida |
| V100 16GB · FITQ_T4 + DFlash | sparkDash-KO Prose | 75,04 | E[tau] = 1,93, sin perdida |

Ademas, se indica SQNR de 21,59 dB para FITQ_T4 y 26,92 dB para FITQ_T5, como indicador de fidelidad de la cuantizacion frente al modelo base.

## Requisitos de hardware

- VRAM estimada: FITQ_T4 ocupa 5,73 GiB; FITQ_T5 ocupa 7,12 GiB; el drafter DFlash ocupa 358 MiB (~597 MiB de VRAM total con el drafter, segun la model card).
- GPUs recomendadas por el autor: RTX 3060 12GB o RTX 3090 24GB para ejecucion completa en VRAM con DFlash; tambien A100 y CMP 170HX como arquitecturas Ampere soportadas. Se documenta ejecucion verificada en V100 16GB (Volta).
- Capacidad en GPU de consumo: si, en RTX 3060 12GB tanto con T4 como con T5.
- Motores de despliegue: `axd` (AmpereXceed-Dense), CUDAXceed como hub unificado, y los forks VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense y BlackwellXceed-Dense. No se menciona compatibilidad con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: 223,52 tok/s en codigo y 75,04 tok/s en prosa coreana sobre V100 16GB con FITQ_T4 + DFlash; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Gemma-4-12B-it-Uncensored-FITQ | ~11,9B | 32.768 (segun ejemplo) | GGUF FITQ | Gemma | Modelo abliterated cuantizado con drafter especulativo integrado |
| huihui-ai/Huihui-gemma-4-12B-it-abliterated | ~11,9B (no disponible en detalle) | No disponible | Pesos originales (no disponible) | Gemma | Modelo base directo, sin cuantizar |
| z-lab/gemma4-12B-it-DFlash | No disponible | No disponible | No disponible | No disponible | Drafter especulativo de 5 capas usado por este modelo |
| Alternativas de 12B sin censura | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration altera los mecanismos de rechazo del modelo: puede producir respuestas inapropiadas, daninas o inexactas que el modelo original rechazaria. No se recomienda su uso en produccion orientada a usuarios finales sin moderacion adicional.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad ni benchmarks que lo cuantifiquen; el propio proceso de abliteration puede afectar a la calidad de las respuestas.
- Cobertura de idiomas no documentada: la verificacion del autor solo cubre ingles y coreano.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso, aviso y politica de uso aceptable; el uso comercial esta permitido bajo los terminos de dicha licencia, pero las directrices de la licencia Gemma pueden entrar en conflicto con el proposito "uncensored" del modelo.
- Dependencia del ecosistema CUDAXceed: los pesos estan en formato GGUF FITQ nativo para `axd`; no hay evidencia de que funcionen en otros motores sin conversion.
- El repositorio y la tarjeta pertenecen a un autor individual con pocas senales de actividad de la comunidad (0 likes y 2916 descargas en la fecha de consulta); la verificacion se limita a lo reportado por el autor.
- Los nombres "Gemma 4" y "DFlash" proceden de los metadatos del Hub; no hay informacion independiente disponible para verificar las caracteristicas del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-12B-it-Uncensored-FITQ
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Drafter especulativo: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
