# J2006/write2math-texteller-finetuned-v5

## Resumen

Write2Math TexTeller v5 es un checkpoint de reconocimiento de expresiones matematicas manuscritas a LaTeX, desarrollado por el usuario J2006 mediante fine-tuning sobre el modelo base Ji-Ha/TexTeller3. Resuelve un problema concreto de OCR especializado: convertir imagenes de formulas manuscritas en codigo LaTeX, una tarea que los OCR de texto convencionales no cubren bien.

La relevancia de este checkpoint frente a su version previa (v4) es medible: sobre una muestra de 240 ecuaciones del conjunto de test MathWriting-human logra 226 aciertos exactos (94,17 %) frente a los 223 de v4 (92,9 %), una mejora de aproximadamente 1,25 puntos porcentuales en precision exacta. El repositorio no contiene pesos en formato safetensors ni GGUF, sino artefactos ONNX Runtime cuantizados a int8, pensados para ejecucion en CPU desde un backend Vercel.

El modelo se distribuye bajo licencia MIT, soporta unicamente ingles como idioma declarado y ocupa 0,3 GB en el repositorio. No es un modelo generativo de proposito general, sino un componente especializado de pipeline OCR matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para OCR matemático: encoder de imagen ViT y decodificador autoregresivo con atencion cruzada |
| Parametros totales | no disponible (el repositorio solo publica artefactos ONNX, sin número de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX quantized); el decoder usa cuantizacion per-channel con rango de 7 bits |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX Runtime cuantizado int8, fragmentado en partes `.part` de 8 MiB como maximo |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de TexTeller3, un sistema de reconocimiento de imagenes a texto compuesto por un encoder visual ViT y un decodificador autoregresivo que se apoya en claves y valores de atencion cruzada precalculados. En los artefactos publicados se distinguen tres componentes: `encoder.int8.onnx` (11 fragmentos, 88.781.046 bytes), `cross_kv.int8.onnx` (3 fragmentos, 19.129.955 bytes, que almacena los K/V de atencion cruzada precomputados) y `pcr/decoder_step_pcr.int8.onnx` (26 fragmentos, 209.749.568 bytes, correspondiente al paso del decodificador). El backend descarga todos los fragmentos y los une en orden; los ajustes de cuantizacion se documentan en `manifest.json`.

El entrenamiento consistio en un fine-tuning del checkpoint base Ji-Ha/TexTeller3 sobre datos de reconocimiento de matematicas manuscritas de Write2Math. La model card no especifica el numero de tokens ni la composicion del dataset de fine-tuning, ni si se emplearon tecnicas de RLHF o DPO. El preprocesado es fijo: imagenes en escala de grises de 448x448 normalizadas con media 0,9545467 y desviacion tipica 0,15394445, con el decodificador iniciando en el token 0 y deteniendose en el token 2.

## Capacidades

- Reconocimiento de expresiones matematicas manuscritas y conversion a codigo LaTeX.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Ejecucion en entornos serverless o edge gracias a la fragmentacion de artefactos en piezas de 8 MiB o menos.
- Decodificacion autoregresiva controlada con token de inicio (0) y token de parada (2) explicitos.
- No dispone de tool calling, soporte de agentes, modo thinking, vision general ni capacidades de audio.
- No es un modelo multilingue: la unica lengua declarada es el ingles; el efecto del idioma se limita al vocabulario del tokenizador y a las anotaciones de entrenamiento.

## Casos de uso

- Digitalizacion de apuntes y cuadernos de matematicas: el modelo convierte recortes de formulas manuscritas en LaTeX editable, adecuado porque el pipeline de entrada (448x448 en grises) coincide con la captura fotografica de libretas.
- Correccion y evaluacion automatica de examenes: al generar LaTeX estandar, la salida puede compararse simbolicamente frente a la solucion esperada mediante parsers como SymPy o comparadores de LaTeX normalizado.
- Aplicaciones moviles o web de escaneo de ecuaciones: los artefactos ONNX int8 con fragmentos de 8 MiB permiten desplegar reconocimiento en backends ligeros o serverless (el uso declarado es un backend Vercel en CPU).
- Generacion de bancos de ejercicios a partir de textos academicos impresos y manuscritos: se extraen expresiones para construir repositorios LaTeX de problemas.
- Indexacion y busqueda de contenido matematico: la salida LaTeX estandarizada permite almacenar y buscar formulas por estructura en bases documentales.
- Preprocesado para sistemas CAS (computer algebra systems): las formulas convertidas a LaTeX pueden transformarse a formatos intermedios digeribles por motores algebraicos.
- Linea base de investigacion en OCR matematico: el checkpoint ofrece un punto de comparacion reproducible con metricas declaradas (94,17 % exacto) sobre MathWriting-human.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | v5 | v4 |
|---|---|---|---|
| MathWriting-human (muestra de 240 ecuaciones) | Precision exacta | 226/240 (94,17 %) | 223/240 (92,9 %) |
| Mejora v5 sobre v4 | Puntos porcentuales de precision exacta | +1,25 pp | — |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y dichos benchmarks no son aplicables a un modelo de OCR especializado.

## Requisitos de hardware

- Inferencia en CPU: los artefactos publicados son ONNX Runtime int8 y estan disenados para ejecucion en CPU (el caso de uso declarado es un backend Vercel).
- VRAM estimada: no disponible; al ejecutarse en CPU no requiere VRAM dedicada. El tamano total de los artefactos cuantizados es de aproximadamente 318 MB (88,8 MB de encoder, 19,1 MB de cross K/V y 209,7 MB de decoder).
- GPU recomendadas: no disponible; el modelo puede ejecutarse en GPU con ONNX Runtime (CUDA/TensorRT) si el backend lo soporta, pero el autor no publica configuraciones probadas.
- Compatibilidad con GPU de consumo: cabe en cualquier GPU de consumo si se ejecuta via ONNX Runtime CUDA, aunque no hay datos de rendimiento publicados.
- Despliegue: ONNX Runtime (CPU), con backend de servidor sin estado que descarga y une los fragmentos `.part` en orden.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Write2Math TexTeller v5 (este) | Fine-tune OCR matematico ONNX | 0,3 GB en repo; parametros no disponibles | en | MIT | Hugging Face (0 descargas, 0 likes) |
| Ji-Ha/TexTeller3 (modelo base) | OCR de formulas impresas a LaTeX | no disponible | no disponible | no disponible | Hugging Face |
| Write2Math TexTeller v4 (checkpoint previo) | OCR matematico manuscrito | no disponible | en | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto o rendimiento frente a otras alternativas de OCR matematico como Pix2Tex o Nougat; no disponible.

## Limitaciones y advertencias

- Especializacion estrecha: solo reconoce expresiones matematicas manuscritas; no genera texto general ni razona.
- Resultados sensibles a la calidad de entrada: la model card advierte de que el rendimiento puede variar con escritura ambigua, notacion inusual o imagenes no recortadas ajustadamente alrededor de la expresion.
- Preprocesado obligatorio: escala de grises, 448x448 y normalizacion con media 0,9545467 y desviacion 0,15394445; desviarse de esto degrada la salida.
- Idioma declarado unicamente ingles; el rendimiento en notacion con convenciones no anglosajonas no esta documentado.
- Riesgo de alucinacion de simbolos: como modelo autoregresivo, puede generar LaTeX sintacticamente valido pero semanticamente incorrecto en formulas ambiguas.
- Sin datos de sesgo ni evaluaciones de robustez publicadas.
- Licencia MIT: permite uso comercial con atribucion, pero el modelo base Ji-Ha/TexTeller3 puede tener condiciones propias que no se detallan en la informacion disponible; conviene verificarlas antes de produccion.
- Adopcion nula (0 descargas, 0 likes): no hay evidencia comunitaria de uso en produccion ni issues publicos.
- No se publican pesos en safetensors ni GGUF, lo que limita el uso con llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/J2006/write2math-texteller-finetuned-v5
- Modelo base: https://huggingface.co/Ji-Ha/TexTeller3
- Papers, blogs, repositorios y demos adicionales: no disponible en la informacion proporcionada.
