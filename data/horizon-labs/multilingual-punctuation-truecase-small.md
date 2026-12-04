# Horizon-Labs/multilingual-punctuation-truecase-small

## Resumen

Multilingual Punctuation + Truecasing (small) es un modelo de clasificación de tokens desarrollado por Horizon-Labs que restaura de forma conjunta la puntuación y las mayúsculas en texto que carece de ambas, típicamente la salida de sistemas de reconocimiento automático del habla (ASR), subtítulos o mensajes de chat. Para cada palabra predice el signo que la sigue (punto, coma, interrogación, dos puntos, guion o ninguno) y su capitalización (minúscula, inicial mayúscula o todo mayúsculas), en una sola pasada y sin necesidad de segmentación de palabras.

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT con 140.648.466 parámetros, y cubre 88 idiomas de entrenamiento. Se distribuye bajo licencia Apache-2.0 con pesos en safetensors y ONNX, incluyendo una versión cuantizada int8 de 268 MB pensada para CPU y para ejecución en navegador mediante transformers.js. Su relevancia práctica está en que resuelve un paso de postprocesado habitual en pipelines de transcripción y accesibilidad, con un coste computacional bajo y una única inferencia por token.

La variante small prioriza eficiencia frente a la versión base de 307M del mismo autor, con una pérdida de calidad acotada en las métricas publicadas. El repositorio incluye un script auxiliar (`truecase.py`) que convierte las etiquetas en texto final y gestiona textos largos mediante fragmentos solapados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small), token-classification con 18 etiquetas `<mark>|<case>` |
| Parametros totales | 140.648.466 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa textos largos en fragmentos solapados mediante el helper) |
| Tipos de cuantizacion | ONNX int8 (embeddings cuantizados, 268 MB); fp32 en safetensors |
| Idiomas soportados | 88 idiomas de entrenamiento (af, am, ar, az, be, bg, bn, bs, ca, ckb, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fo, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, kn, ko, ky, lb, lt, lv, mk, ml, mn, mr, ms, mt, ne, nl, no, or, pa, pl, ps, pt, ro, ru, rw, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, tg, tl, tr, tt, ug, uk, ur, uz, vi, xh, yo, zh, zu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT en su variante mmBERT-small, adaptado a clasificación de tokens con una cabeza que emite 18 etiquetas combinando el signo de puntuación posterior a cada palabra (`0`, `.`, `,`, `?`, `:`, `-`) y su clase de capitalización (`lower`, `Cap`, `UPPER`). La etiqueta de cada palabra se toma del último token de la misma, lo que simplifica la decodificación sin requerir un tokenizador de palabras independiente. El texto de entrada se pasa primero a minúsculas, ya que el modelo fue entrenado sobre texto en minúsculas y no aprovecha la capitalización preexistente.

El entrenamiento emplea los datasets HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb, con cobertura de 88 idiomas. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de ajuste fino adicionales más allá del entrenamiento supervisado de etiquetado. Como innovación destacable, el modelo maneja signos específicos por escritura: `，。？：` en chino y japonés sin segmentación de palabras, `।` en hindi y bengalí, `، ؟` en escritura árabe, `;` para preguntas en griego y `። ፣` en amárico. La versión int8 mantiene la misma predicción que fp32 en el 99,91 % de los tokens sobre texto de validación en minúsculas.

## Capacidades

- Restauración de puntuación: predice punto, coma, interrogación, dos puntos, guion o ausencia de signo tras cada palabra.
- Truecasing: asigna minúscula, inicial mayúscula o todo mayúsculas a cada palabra, incluyendo nombres propios y siglas.
- Procesamiento conjunto de puntuación y capitalización en una sola pasada de inferencia.
- Cobertura multilingüe de 88 idiomas, con signos adaptados a escrituras no latinas (chino, japonés, hindi, bengalí, árabe, griego, amárico).
- Ejecución en CPU y en navegador mediante ONNX y transformers.js con cuantización q8.
- Integración con el pipeline `token-classification` de transformers y con la API de transformers.js.
- Gestión de textos largos mediante fragmentos solapados a través del helper `truecase.py`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un sistema de reconocimiento del habla que emite texto en minúsculas y sin puntuar, el modelo añade puntuación y mayúsculas para producir subtítulos legibles, con una sola inferencia por token y coste bajo en CPU.
- Subtitulado y accesibilidad: generación de subtítulos para vídeo o audio en directo donde se requiere puntuación correcta y nombres propios capitalizados para cumplir estándares de accesibilidad.
- Normalización de mensajes de chat y foros: conversión de texto informal en minúsculas a texto presentable antes de almacenarlo o mostrarlo en interfaces de usuario.
- Preprocesado para pipelines de traducción automática: al restaurar puntuación y mayúsculas se mejora la segmentación de frases que consumen los sistemas de traducción, especialmente en textos procedentes de ASR.
- Procesamiento en el navegador: aplicaciones web que necesitan puntuar texto localmente sin enviar datos a un servidor, usando la versión ONNX q8 con transformers.js.
- Enriquecimiento de corpus y datasets: normalización de grandes volúmenes de texto en minúsculas procedentes de web scraping o de fineweb antes de usarlos en tareas de análisis o entrenamiento.
- Herramientas de dictado y productividad: corrección automática de notas de voz transcritas, restaurando la estructura de frases y los nombres propios en 88 idiomas.

## Benchmarks y rendimiento

La model card publica métricas de Casing F1 sobre tres conjuntos de evaluación (Europarl, TED talks y FLORES-200). La tabla siguiente recoge los valores disponibles para este modelo y la variante base:

| Modelo | Europarl, 12 idiomas | TED talks, 25 idiomas | FLORES, 88 idiomas | FLORES, 199 idiomas |
|---|---|---|---|---|
| Este modelo (140M) | 0,887 | 0,805 | 0,883 | 0,784 |
| multilingual-punctuation-truecase-base (307M) | 0,897 | 0,800 | no disponible en la información proporcionada | no disponible en la información proporcionada |

La información proporcionada no incluye resultados de Punctuation F1 ni de Casing accuracy desglosados, ni comparaciones con sistemas de terceros. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (140M parámetros, aproximadamente 560 MB de pesos) y alrededor de 270 MB en la versión ONNX int8.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; A100, H100, RTX 4090 o RTX 3090 son sobredimensionadas para este modelo y solo se justifican por volumen de peticiones.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 o superiores; también funciona en CPU sin GPU.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime, transformers.js en navegador, y servidores de inferencia compatibles con el pipeline `token-classification` (por ejemplo, TGI o endpoints compatibles). No se documenta soporte específico para vLLM o llama.cpp, orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que la versión int8 coincide con fp32 en el 99,91 % de los tokens, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Multilingual Punctuation + Truecasing small (este modelo) | 140M | 88 | Puntuación y truecasing conjuntos | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| multilingual-punctuation-truecase-base | 307M | 88 (según la model card) | Puntuación y truecasing conjuntos | no disponible en la información proporcionada | Hugging Face |
| punctuation-restoration-small | no disponible en la información proporcionada | no disponible en la información proporcionada | Solo puntuación (texto ya capitalizado) | no disponible en la información proporcionada | Hugging Face |

La variante base del mismo autor obtiene un Casing F1 ligeramente superior en Europarl (0,897 frente a 0,887) y ligeramente inferior en TED talks (0,800 frente a 0,805), con el doble de parámetros. El modelo punctuation-restoration-small está orientado a texto que ya tiene mayúsculas y solo carece de puntuación, por lo que no es directamente comparable en la tarea conjunta. No se dispone de datos de benchmarks de terceros para una comparación más amplia.

## Limitaciones y advertencias

- El modelo asume texto de entrada en minúsculas: si el texto ya está capitalizado y solo falta puntuación, la model card recomienda usar punctuation-restoration-small en su lugar.
- No aprovecha la capitalización preexistente, por lo que puede alterar mayúsculas correctas si se le pasa texto ya capitalizado.
- Riesgo de errores en nombres propios poco frecuentes, siglas y palabras ambiguas entre minúscula y mayúscula, especialmente en dominios especializados.
- La cobertura de 88 idiomas no garantiza calidad homogénea; las métricas publicadas son promedios por idioma y pueden ocultar diferencias notables entre lenguas.
- En escrituras sin distinción de mayúsculas (chino, japonés, árabe), la métrica de casing solo evalúa las pocas palabras en escritura latina presentes.
- No es un modelo generativo: no corrige gramática, no reformula texto ni mantiene conversaciones.
- La longitud de contexto no está documentada; los textos largos requieren el helper con fragmentos solapados, lo que puede introducir inconsistencias en las fronteras.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan garantías ni auditorías de sesgo; conviene validar el comportamiento en el dominio concreto antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-small
- Demo en el navegador (Space): https://huggingface.co/spaces/Horizon-Labs/multilingual-punctuation-truecase
- Variante base: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-base
- Modelo solo de puntuación: https://huggingface.co/Horizon-Labs/punctuation-restoration-small
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
