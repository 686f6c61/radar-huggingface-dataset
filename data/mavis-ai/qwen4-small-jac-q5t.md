# mavis-ai/Qwen4-Small-JAC-Q5T

## Resumen

mavis-ai/Qwen4-Small-JAC-Q5T es una cuantizacion de tipo Q5T, sin entrenamiento adicional, del checkpoint Qwen4-35B-A3B-ja-clean de SkillBridge Inc., que a su vez es un fine-tune del modelo multimodal Qwen4-35B-A3B del equipo Qwen (Alibaba Group). El objetivo del fine-tune original es reducir la contaminacion de idioma en respuestas en japones (fragmentos de chino simplificado, hangul e ingles mezclados), y esta build empaqueta ese modelo junto con el drafter MTP original para su uso en R.E.V.I.S., un sistema operativo cognitivo local para Apple silicon.

El modelo es un MoE multimodal de 35.000 millones de parametros totales con 3.000 millones activos, acompanado de una tabla de embeddings de n-gramas de 20.000 millones de parametros y un modulo MTP de 2.000 millones, con una longitud de contexto nativa de 1.048.576 tokens. La particularidad tecnica de este repositorio es que los expertos enrutados se almacenan como tensores codificados en trellis, lo que exige los kernels de decodificacion trellis de Q.E.L.V.A.R.I. y provoca que el modelo no sea ejecutable en mlx-lm, mlx-vlm, transformers ni vLLM.

La relevancia practica es acotada: se trata de un pack altamente especializado para un motor de inferencia concreto (Q.E.L.V.A.R.I., integrado en R.E.V.I.S. v1.3.6, sobre macOS 27 o posterior) y requiere descargar por separado una tabla NGram de 23,04 GB o 40,96 GB. No es un modelo de proposito general para despliegues estandar en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal hibrida: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de mezcla de expertos; 256 expertos enrutados con 8 activos por token mas 1 experto compartido; hidden size 2048; expert intermediate size 512; vocabulario 248320 |
| Parametros totales | 35B en el modelo principal, mas 20B de la tabla de embeddings de n-gramas y 2B del modulo MTP (recuento sin verificar) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | Q5T (4 bits, segun la etiqueta del repositorio); expertos enrutados en tensores trellis; tabla NGram disponible en 8-bit affine (grupo 32) o BF16 completa |
| Idiomas soportados | Japones (objetivo del fine-tune); el modelo base es multilingue, aunque no se detalla la lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con codificacion trellis; libreria `trellis`; requiere tabla NGram externa en repositorio aparte |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer hibrido con mezcla de expertos. De las 40 capas, 30 emplean Gated DeltaNet (una forma de atencion lineal con estado recurrente) y 10 emplean Qwen Sparse Attention, cada una seguida de una capa MoE con 256 expertos enrutados, 8 activos por token y un experto compartido, con tamano intermedio de experto 512 y hidden size 2048. El vocabulario es de 248320 tokens y el contexto nativo alcanza 1.048.576 tokens. Ademas, el modelo lee una tabla de embeddings de n-gramas (bigramas y trigramas) de 20B de parametros en la capa 2, almacenada como 160.003.584 filas de 128 valores, y dispone de un modulo MTP (multi-token prediction) de 2B que actua como drafter para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. El fine-tune de SkillBridge se describe como un ajuste orientado a limpiar las respuestas en japones de fragmentos de chino simplificado, hangul e ingles; SkillBridge reporta una puntuacion pfgen-bench de 0,7613 frente a 0,7320 del modelo base, y 5 de 300 respuestas en japones con chino simplificado mezclado frente a 138 de 300 del base, en su propia configuracion (NVIDIA H200, vLLM, sin modo thinking, presence penalty 1.5). mavis-ai no ha reproducido estas cifras. Esta build Q5T no aplica ningun tipo de entrenamiento: es una cuantizacion sin datos del checkpoint de SkillBridge (revision `d5e2377554931fe176acede04299d147dbb3fc18`).

## Capacidades

- Generacion de texto multimodal (pipeline `image-text-to-text`), con entrada de imagen y texto.
- Razonamiento, matematicas, codigo y seguimiento de instrucciones heredados del modelo base Qwen4-35B-A3B, segun los benchmarks declarados por SkillBridge (cercanos a los del base).
- Generacion en japones con menor contaminacion de chino, hangul e ingles que el modelo base.
- Decodificacion especulativa mediante el modulo MTP incluido en el pack.
- Contexto largo de hasta 1.048.576 tokens.
- Capacidad de mezcla de expertos con 3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Asistente local en japones sobre Mac con Apple silicon: el pack esta disenado para R.E.V.I.S. v1.3.6 y Q.E.L.V.A.R.I., de modo que se puede desplegar un asistente conversacional completamente local en macOS 27 o posterior sin depender de la nube, aprovechando el contexto de 1.048.576 tokens para conversaciones largas.
- Procesamiento de documentos japoneses extensos: con un millon de tokens de contexto, el modelo puede ingerir contratos, manuales o informes completos en japones y responder preguntas sobre ellos sin troceado agresivo.
- Analisis de imagenes con texto en japones: el pipeline image-text-to-text permite extraer y resumir informacion de capturas, diagramas o documentos escaneados, manteniendo la salida en japones limpio.
- Generacion de codigo asistida en entornos locales: aunque no se documenta tool calling, el modelo hereda capacidades de codigo del base Qwen4-35B-A3B y puede usarse como asistente de programacion dentro de R.E.V.I.S. en flujos de desarrollo local.
- Razonamiento matematico y resolucion de problemas paso a paso: los benchmarks de SkillBridge indican puntuaciones de matematicas cercanas al modelo base, lo que lo hace util para tutoria o resolucion asistida en japones.
- Prototipado de agentes multi-agente locales: R.E.V.I.S. se describe como un sistema operativo cognitivo para IA multi-agente en Mac, por lo que este pack encaja como modelo de razonamiento dentro de ese ecosistema.
- Evaluacion comparativa de cuantizaciones: al ser una build Q5T de un fine-tune conocido, sirve para medir el impacto de la cuantizacion trellis en calidad y velocidad frente al checkpoint original, siempre que se disponga de Q.E.L.V.A.R.I.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por SkillBridge para el modelo base del fine-tune (Qwen4-35B-A3B-ja-clean frente a Qwen4-35B-A3B), medidos en NVIDIA H200 con vLLM, sin modo thinking y con presence penalty 1.5:

| Metrica | Qwen4-35B-A3B-ja-clean | Qwen4-35B-A3B (base) |
|---|---|---|
| pfgen-bench | 0,7613 | 0,7320 |
| Respuestas en japones con chino simplificado mezclado | 5 de 300 | 138 de 300 |
| Conocimiento, matematicas, codigo e instrucciones | Cercano al base | Referencia |

mavis-ai no ha reproducido estas cifras y no publica benchmarks propios de esta cuantizacion Q5T. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: el repositorio ocupa 25,4 GB; a ello hay que sumar la tabla NGram obligatoria, de 23,04 GB (8-bit, la estandar) o 40,96 GB (BF16 completa). En total, aproximadamente 48,4 GB en la configuracion estandar o 66,4 GB con la tabla completa, mas overhead de ejecucion.
- GPU recomendadas: no se especifican. El pack esta orientado a Apple silicon (etiqueta `apple-silicon`) y a macOS 27 o posterior mediante Q.E.L.V.A.R.I.; no se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no hay datos. Por el volumen de memoria (mas de 48 GB en la configuracion minima), no cabe en GPUs de consumo con 24 GB o menos; en Apple silicon requeriria configuraciones de memoria unificada de 64 GB o superior, aunque el autor no lo confirma.
- Opciones de despliegue: exclusivamente Q.E.L.V.A.R.I., el motor de inferencia integrado en R.E.V.I.S. v1.3.6. El modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM, segun la model card.
- Latencia y throughput: no disponibles. La model card menciona figuras de velocidad medidas con la tabla NGram de 8 bits, pero no se incluyen valores numericos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mavis-ai/Qwen4-Small-JAC-Q5T | 35B totales, 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Solo en Q.E.L.V.A.R.I. (macOS 27+) | Cuantizacion Q5T trellis; requiere tabla NGram externa |
| satost112/Qwen4-35B-A3B-ja-clean | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | Ejecutable en vLLM, transformers y otros motores estandar | Checkpoint original del fine-tune en japones; sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | Ecosistema amplio (vLLM, transformers, etc.) | Modelo base multimodal; mayor contaminacion de idioma en japones (138/300 respuestas) |

La comparativa se limita a los tres modelos mencionados en la informacion disponible; no se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Compatibilidad muy restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; solo en Q.E.L.V.A.R.I. dentro de R.E.V.I.S. v1.3.6 sobre macOS 27 o posterior.
- Dependencia obligatoria de una tabla NGram externa: sin `mavis-ai/Qwen4-Small-NGram-Q8` o `mavis-ai/Qwen4-Small-NGram` colocada junto al directorio del pack, la carga se rechaza con el codigo `unsupportedProfile`. Una tabla colocada dentro del directorio del pack tampoco se lee.
- El recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion especifico; el modelo base es un LLM generativo y hereda ese riesgo.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Limitaciones de idioma: el fine-tune esta orientado al japones; el comportamiento en otros idiomas no se detalla y podria degradarse respecto al modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los derechos de los modelos subyacentes permanecen con Qwen Team y SkillBridge Inc.; mavis-ai no reclama propiedad y redistribuye bajo Apache 2.0 con avisos en `NOTICE` y `LICENSE`.
- Caveat para produccion: los benchmarks de calidad provienen de SkillBridge en H200 con vLLM y no han sido reproducidos por mavis-ai ni medidos sobre esta cuantizacion Q5T; el rendimiento real de la version cuantizada en Apple silicon no esta documentado.
- El modelo no ha recibido entrenamiento alguno por parte de mavis-ai; cualquier regresion respecto al checkpoint original es atribuible a la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-JAC-Q5T
- Modelo base del fine-tune: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla NGram 8-bit (estandar): `mavis-ai/Qwen4-Small-NGram-Q8` (referenciada en la model card; sin URL directa en la informacion proporcionada)
- Tabla NGram completa: `mavis-ai/Qwen4-Small-NGram` (referenciada en la model card; sin URL directa en la informacion proporcionada)
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Perfil en X de mavis-ai: https://x.com/mavis_ai_jp
