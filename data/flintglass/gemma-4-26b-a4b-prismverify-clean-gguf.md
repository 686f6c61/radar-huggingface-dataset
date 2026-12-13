# flintglass/Gemma-4-26B-A4B-PrismVerify-Clean-GGUF

## Resumen

Gemma-4-26B-A4B-PrismVerify-Clean es un modelo de lenguaje especializado en la deteccion de alucinaciones y la verificacion de fidelidad (faithfulness) en pipelines de generacion aumentada por recuperacion (RAG). Lo desarrolla Flintglass Labs como un ajuste fino del modelo base Google Gemma 4 26B A4B, una arquitectura Mixture of Experts (MoE) con 25.233.142.046 parametros totales y aproximadamente 4.000 millones de parametros activos por token. El modelo parte de la familia Gemma 4 de Google y se distribuye bajo licencia Apache-2.0.

El problema que resuelve es concreto: dado un par formado por un contexto recuperado y una afirmacion generada, el modelo clasifica si la afirmacion esta respaldada por el contexto, no lo esta o es ambigua, con el objetivo de detectar alucinaciones antes de que lleguen al usuario final. La model card reporta una precision pairwise del 96,80 % y un F1 de alucinacion del 98,39 % sobre un conjunto de evaluacion de 500 pares y 1.000 afirmaciones en BF16, frente al 4,00 % y 28,96 % respectivamente del modelo base sin ajustar.

Esta ficha cubre la version cuantizada en GGUF, publicada para inferencia local con llama.cpp, Ollama y LM Studio. El repositorio incluye dos cuantizaciones (Q4_K_M y Q5_K_M) y ocupa 35,9 GB en total. Es relevante ahora porque permite desplegar un verificador de fidelidad de 26B en hardware de consumo, algo que el modelo en BF16 no permite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Google Gemma 4 |
| Parametros totales | 25.233.142.046 (25,2B) |
| Parametros activos | aproximadamente 4B por token (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,64 GB), Q5_K_M (17,82 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Gemma 4 26B A4B de Google: 25,2B parametros totales con unos 4B activos por token, lo que reduce el coste computacional por token frente a un transformer denso del mismo tamano. Sobre esa base, Flintglass Labs aplica un ajuste fino orientado a la verificacion de fidelidad, entrenado sobre el corpus `flintglass/PrismVerify-Clean-Corpus`. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion principal no es arquitectonica sino de comportamiento: el modelo esta calibrado para emitir respuestas cortas (47,5 tokens de media en la evaluacion, frente a 202,1 del modelo base) y para clasificar en tres clases (respaldado, no respaldado, ambiguo), lo que lo hace adecuado como componente de verificacion dentro de un pipeline y no como generador generalista. El ajuste se midio sobre pesos fusionados en BF16 y las cuantizaciones GGUF se validaron con pruebas de humo mediante `llama-cli`.

## Capacidades

- Verificacion de fidelidad: clasifica si una afirmacion esta respaldada por un contexto dado (tres clases) y detecta alucinaciones.
- Puntuacion pairwise: compara pares contexto-afirmacion y emite un juicio de respaldo.
- Deteccion de alucinaciones en RAG: etiquetado de afirmaciones no soportadas por las fuentes recuperadas.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Respuestas concisas: disenado para producir salidas breves (media de 47,5 tokens), lo que reduce latencia y coste.
- Despliegue local: compatible con llama.cpp, Ollama y LM Studio mediante GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun los metadatos.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion de respuestas en RAG: tras recuperar documentos y generar una respuesta, el modelo comprueba cada afirmacion contra el contexto recuperado y marca las no soportadas antes de mostrarla al usuario. Su F1 de alucinacion del 98,39 % lo hace adecuado como filtro de salida.
- Moderacion de contenido factual en atencion al cliente: integrado en un chatbot, valida que las respuestas sobre productos o politicas esten respaldadas por la base de conocimiento y bloquea las inventadas.
- Auditoria de resumenes automaticos: dado un documento y su resumen, verifica que cada frase del resumen tiene respaldo en el original; util en entornos legales o financieros donde la fidelidad es critica.
- Evaluacion de calidad de pipelines RAG en CI/CD: como juez automatico en pruebas de regresion, comparando la fidelidad de las respuestas entre versiones del sistema antes de desplegar.
- Verificacion en local con privacidad: al ejecutarse en GGUF sobre hardware propio, permite auditar documentos sensibles sin enviarlos a APIs externas, con Q4_K_M en 15,64 GB.
- Filtrado de datasets sinteticos: validar pares contexto-afirmacion generados por otros modelos para descartar los no respaldados antes de usarlos en entrenamiento.
- Investigacion en faithfulness: servir como baseline reproducible con licencia Apache-2.0 para experimentos de deteccion de alucinaciones.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre `PrismVerify-Clean` (n = 500 pares / 1.000 afirmaciones, evaluacion en BF16):

| Modelo | Precision pairwise ↑ | F1 alucinacion ↑ | Precision 3 clases ↑ | FPR ↓ | FinQA pairwise ↑ | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismVerify-Clean (BF16) | 96,80 % | 98,39 % | 98,10 % | 1,20 % | 93,78 % | 47,5 |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 4,00 % | 28,96 % | 21,40 % | 89,00 % | 4,78 % | 202,1 |

Las metricas se midieron sobre pesos fusionados en BF16; las cuantizaciones GGUF solo se validaron con pruebas de humo en `llama-cli`, por lo que no hay cifras de rendimiento especificas para Q4_K_M ni Q5_K_M.

## Requisitos de hardware

- VRAM estimada: unos 16 GB para Q4_K_M (15,64 GB de pesos) y unos 18 GB para Q5_K_M (17,82 GB), mas overhead de contexto y cache KV.
- GPU recomendadas: A100 o H100 para produccion con contexto largo y concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q5_K_M con margen.
- GPU de consumo: Q4_K_M cabe en GPUs de 24 GB (RTX 4090, RTX 3090, RTX 4080 Super de 16 GB al limite) y puede ejecutarse en configuracion hibrida CPU+GPU con menos VRAM, a costa de latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; vLLM y TGI requieren conversion a otro formato y no estan documentados para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismVerify-Clean (este) | 25,2B totales / ~4B activos | no disponible | Verificacion de fidelidad y deteccion de alucinaciones | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26b-a4b-it (base) | 25,2B totales / ~4B activos | no disponible | Generacion generalista | licencia Gemma (no verificada en esta ficha) | Hugging Face |
| flintglass/Gemma-4-26B-A4B-PrismVerify-Clean (BF16) | 25,2B totales / ~4B activos | no disponible | Verificacion de fidelidad | Apache-2.0 | Safetensors en Hugging Face |

El modelo base sin ajustar obtiene un 4,00 % de precision pairwise en la tarea de verificacion, lo que confirma que el ajuste fino es lo que aporta la capacidad especifica. No se dispone de datos de otros verificadores de alucinaciones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: los metadatos declaran `en` como unico idioma; el rendimiento en castellano no esta evaluado.
- Tarea acotada: esta disenado para verificacion de fidelidad, no como generador generalista; usarlo fuera de ese dominio puede dar resultados pobres.
- Riesgo de alucinacion residual: aunque el FPR reportado es del 1,20 %, sigue existiendo un porcentaje de afirmaciones no soportadas que pasan el filtro.
- Evaluacion limitada: los benchmarks se midieron en BF16 sobre 500 pares; no hay cifras para las cuantizaciones GGUF, que pueden degradar ligeramente la precision.
- Contexto maximo no documentado: se desconoce la ventana de contexto efectiva, lo que complica dimensionar el cache KV en produccion.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Gemma 4 de Google del que deriva.
- Cero adopcion verificable: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- Sin datos de sesgo: no se ha publicado informacion sobre sesgos conocidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismVerify-Clean-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismVerify-Clean
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Modelo original de Google: https://huggingface.co/google/gemma-4-26b-a4b-it
