# kimrinking/clef-2-nvfp4-mse

## Resumen

Clef-2 NVFP4 MSE es una cuantización independiente del modelo Cloudflare/Clef-2, un modelo de decisión estructurada («decision model») que devuelve elecciones y puntuaciones sobre texto e imágenes a través de un endpoint propio, `/v1/systemone`. La ficha corresponde a un export comunitario publicado por el usuario kimrinking, no afiliado a Cloudflare, que aplica una receta NVFP4 con escalas seleccionadas por error cuadrático medio (MSE) sobre los pesos de los expertos y FP8 en las proyecciones de atención.

El modelo base es un transformer con arquitectura Mixture-of-Experts (40 capas de expertos según la model card) y una cabeza de decisión conjunta («joint decision head»). Este export no está pensado para generación de texto libre, sino para tareas de ranking y selección estructurada: dada una consulta y un conjunto de candidatos, devuelve la opción preferida y su puntuación. La model card documenta una evaluación privada de reranking sobre 260 consultas con 24 candidatos cada una.

Su relevancia radica en que demuestra una cuantización W4A4 (NVFP4) funcional sobre un modelo MoE con pesos de atención y embeddings en FP8, con un runtime adaptado para NVIDIA DGX Spark (GB10) que corrige los rechazos HTTP 400 del contenedor SGLang estándar. Es un artefacto muy experimental y de nicho: sin descargas ni valoraciones en el momento de la consulta, con código personalizado y verificación limitada a una única GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con cabeza de decisión conjunta (40 capas de expertos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la eval usa entradas de hasta 3.474 tokens; el máximo no se especifica) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos), FP8 (110 proyecciones de atención y tabla de embeddings PLE), BF16 para proyecciones fusionadas en entradas cortas |
| Idiomas soportados | no disponible (la calibración incluye coreano e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 48,4 GB; tabla PLE FP8 de 19,07 GiB) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/Clef-2 es un transformer MoE orientado a decisión estructurada, con una cabeza de decisión conjunta que produce elecciones y puntuaciones. Este export cuantiza los pesos de los 40 expertos en NVFP4 con activaciones también en 4 bits (W4A4), seleccionando las escalas mediante minimización del error cuadrático de reconstrucción de pesos (receta `NVFP4_W4A4_WEIGHT_MSE_FP8_SWEEP_CFG`, NVIDIA ModelOpt 0.48.0). Las 110 proyecciones de atención mantienen pesos FP8, y en entradas cortas pueden usarse proyecciones fusionadas en BF16 (se observaron 50 llamadas FP8 en entradas cortas y 110 en la prueba de 3.474 tokens). La tabla de embeddings PLE está en FP8 y se lee desde disco local.

La calibración se realizó con 512 ejemplos de reranking derivados de los splits de entrenamiento de KorQuAD 1.0 y SQuAD 1.1 (128 ejemplos en coreano), con una longitud total de entrada de 3.452.804 tokens. Las escalas de activación se recalibraron específicamente para los pesos MSE. La revisión base es `0fe0dd34811ce7402715d7f37ea48ae3147394df`. No se detalla en la información disponible el número de tokens de entrenamiento del modelo base, la composición completa del dataset ni si hubo RLHF o DPO; tampoco se describen innovaciones de decodificación especulativa o atención lineal.

## Capacidades

- Decisión estructurada sobre texto e imágenes: devuelve opciones y puntuaciones mediante el endpoint `/v1/systemone`.
- Ranking y reranking de candidatos: la evaluación documentada clasifica 24 candidatos por consulta.
- Preguntas de tipo «noul» (cuantitativas/numéricas) con instrucciones, según el ejemplo de la model card.
- Procesamiento de imágenes PNG: la verificación de reproducibilidad incluye dos imágenes PNG.
- Contexto largo: se probó con entradas de hasta 3.474 tokens; el máximo real no está documentado.
- Multilingüe parcial: la calibración y las pruebas cubren coreano e inglés.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), visión general, audio ni generación de texto libre.

## Casos de uso

- Reranking de resultados de búsqueda: el modelo puntúa 24 candidatos por consulta y selecciona el más relevante, tal como se evalúa en la model card; es adecuado porque su salida es directamente una elección con puntuación, no texto libre.
- Verificación de respuestas sobre documentos: dada una afirmación y un pasaje, el modelo responde a preguntas estructuradas como «¿hay exactamente doce cuadernos?», útil para validación factual en pipelines de QA.
- Filtrado de candidatos en sistemas de recuperación en coreano e inglés: la calibración incluye 128 ejemplos en coreano derivados de KorQuAD, lo que lo hace aplicable a búsqueda documental bilingüe.
- Decisión sobre capturas o imágenes: al aceptar dos imágenes PNG en las pruebas, puede usarse para selección entre opciones visuales en entornos de verificación.
- Evaluación de conformidad de contenido: con preguntas tipadas e instrucciones, puede comprobar si un texto cumple condiciones numéricas o categóricas en un flujo automatizado.
- Prototipado de inferencia de bajo coste en DGX Spark: el runtime incluido y la cuantización W4A4 permiten desplegar el modelo en una única GPU GB10 con latencia mediana de 1,260 s por consulta de 24 candidatos.
- Selección entre alternativas en asistentes: el modelo puede servir como componente de decisión («elegir la mejor opción») dentro de un pipeline mayor, siempre que se use el runtime adaptado.

## Benchmarks y rendimiento

Evaluación privada del autor sobre 260 consultas de recuperación retenidas, cinco ejecuciones por consulta, 24 candidatos por solicitud, puntuación de un juez de IA de 0 a 2 al documento top. El autor indica que es descriptiva y no reproducible con los archivos públicos.

| Variante | Puntuación media | Coincidencia con BF16 (top choice) | Misma elección en 5 ejecuciones | Latencia mediana |
|---|---:|---:|---:|---:|
| BF16 | 0,6608 | Referencia | 199/260 | 1,849 s |
| MSE | 0,6454 | 228/260 | 170/260 | 1,260 s |
| Local Hessian | 0,6454 | 237/260 | 179/260 | 1,249 s |

La diferencia de relevancia media entre las dos variantes cuantizadas fue 0,0000, con intervalo de confianza al 95 % de −0,0131 a +0,0131. La concordancia se calcula sobre la elección top tras promediar puntuaciones de cinco ejecuciones. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 48,4 GB y la tabla PLE FP8 sola son 19,07 GiB, lo que sugiere un requisito de memoria del orden de decenas de GB para cargar pesos completos.
- GPU recomendadas: NVIDIA DGX Spark GB10 con una única GPU es el único entorno probado. Otras GPU, otras versiones de SGLang y la carga con Transformers genérico están sin verificar.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras tarjetas de consumo; la naturaleza NVFP4 y el código personalizado apuntan a GPUs Blackwell o superiores.
- Despliegue: runtime SGLang incluido en el repo, con un adaptador que modifica SGLang dentro de un contenedor temporal y requiere una ruta NVMe local. El ejemplo se enlaza a localhost.
- Latencia: mediana de 1,260 s por consulta (24 candidatos) en la variante MSE sobre DGX Spark GB10; throughput no disponible.
- Descarga: el autor indica permitir aproximadamente 49 GB para la descarga completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 NVFP4 MSE (este export) | no disponible (MoE, 40 capas de expertos) | no disponible | 0,6454 de relevancia media en eval privada; 1,260 s de latencia mediana | Apache 2.0 | Hugging Face, 0 descargas |
| Cloudflare/Clef-2 BF16 | no disponible | no disponible | 0,6608 de relevancia media en la misma eval; 1,849 s de latencia mediana | Apache 2.0 | Hugging Face |
| Clef-2 NVFP4 Local Hessian | no disponible | no disponible | 0,6454 de relevancia media; 1,249 s de latencia mediana | Apache 2.0 | Export comunitario del mismo autor |

No se dispone de otros modelos comparables de decisión estructurada en la información proporcionada.

## Limitaciones y advertencias

- Verificación muy limitada: solo se probó en una NVIDIA DGX Spark GB10 con una GPU; otras GPU, versiones de SGLang y Transformers genérico están sin verificar.
- El runtime incluido modifica SGLang dentro de un contenedor temporal y requiere revisar los archivos Python antes de ejecutarlo; el ejemplo se enlaza a localhost.
- El contenedor SGLang estándar rechazaba peticiones de decisión con HTTP 400 en las pruebas del autor, por lo que el adaptador es imprescindible.
- La evaluación es privada y no reproducible con los archivos públicos; no hay benchmarks estándar.
- La cuantización reduce la consistencia: 170/260 elecciones idénticas en cinco ejecuciones frente a 199/260 en BF16, y 228/260 de coincidencia con BF16 en la elección top.
- TileLang informó de una posible escritura concurrente en atención dispersa; la advertencia sigue sin resolver.
- El export incluye código personalizado (`custom-code`) y no está afiliado a Cloudflare.
- Sesgos conocidos y riesgo de alucinación: no documentados; al no generar texto libre, el riesgo se traslada a puntuaciones y elecciones sesgadas por los datos de calibración (KorQuAD y SQuAD).
- Idiomas: solo se documenta coreano e inglés en calibración y pruebas; el resto no disponible.
- Licencia Apache 2.0: permite uso comercial, pero los archivos modificados y el adaptador de runtime son responsabilidad de quien los ejecuta.

## Enlaces

- Hugging Face del export: https://huggingface.co/kimrinking/clef-2-nvfp4-mse
- Modelo base Cloudflare/Clef-2: https://huggingface.co/Cloudflare/clef-2
- KorQuAD 1.0: https://korquad.github.io/
- SQuAD 1.1: https://rajpurkar.github.io/SQuAD-explorer/
- Paper, blog o demo adicionales: no disponible
