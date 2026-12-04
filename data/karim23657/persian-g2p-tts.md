# karim23657/persian-g2p-tts

## Resumen

Persian context-aware G2P + Tiny TTS es un pipeline completo de sintesis de voz para persa (farsi) desarrollado por el usuario karim23657. Su particularidad es que resuelve la pronunciacion de homografos y otros fenomenos del persa escrito (ezafe, numeros, fechas, unidades, abreviaturas) usando el contexto de la frase completa antes de generar el audio. El sistema combina un normalizador de forma hablada, un modelo G2P (grafema a fonema) basado en ByT5 de apenas 8,6 millones de parametros y un vocoder ONNX de 24 kHz con una unica voz (`mana`).

El diseno prioriza ligereza, privacidad y funcionamiento totalmente offline: el pipeline rapido no requiere descargas externas ni conexion, y esta pensado para ejecutarse en CPU. Esto lo hace relevante para aplicaciones de accesibilidad, lectura de textos o asistentes embebidos en persa, donde los modelos TTS comerciales suelen ser pesados o dependientes de la nube. El repositorio incluye codigo, tests, manifiestos de evaluacion y un demo Gradio autocontenido.

La licencia del codigo es Apache-2.0, el modelo G2P es MIT y el vocoder CC-BY-4.0, lo que permite uso comercial con atribucion. El modelo esta etiquetado como text-to-speech y solo soporta el idioma persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline: normalizador + G2P ByT5/T5 encoder-decoder + vocoder ONNX |
| Parametros totales | ~8,6 M (modelo G2P); vocoder no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (vocoder en ONNX; G2P en safetensors/PyTorch) |
| Idiomas soportados | persa (fa) |
| Licencia | Apache-2.0 (codigo); G2P MIT; vocoder CC-BY-4.0 |
| Formato de pesos | safetensors (G2P), ONNX (vocoder) |

## Arquitectura y entrenamiento

El componente central es `persian-g2p-tiny`, un modelo ByT5/T5 encoder-decoder de aproximadamente 8,6 millones de parametros que realiza decodificacion por beam search con 4 beams. ByT5 opera a nivel de bytes, lo que evita problemas de tokenizacion con caracteres persa y permite manejar texto sin normalizar. El modelo recibe la frase completa como contexto para desambiguar homografos como `سرم` (saram vs serom) y resolver ezafe y otras lecturas dependientes del contexto.

El pipeline rapido aplica primero un normalizador de forma hablada que convierte numeros, horas, fechas, unidades y abreviaturas a persa hablado (por ejemplo, `۱۴:۰۰` a «چهارده و صفر دقیقه»). Despues del G2P se aplican dos limpiezas deterministas: la `r` se renderiza como tap persa `ɾ` en lugar de trill (que bajaba la `/e/` precedente a `[æ]` y hacia que `serom` sonara como `saram`), y un postprocesador pliega digrafos de transliteracion (`kh`→`x`, `sh`→`S`, `ch`→`C`, `gh`→`q`, `zh`→`Z`) y corrige un conjunto corto de cliticos coloquiales. El vocoder `tiny-ava-v2` es un modelo ONNX a 24 kHz con una unica voz (`mana`) que acepta entradas de tokens, stress, voice, speed, pitch_shift y pitch_range.

Existe ademas un tier offline opcional de mayor recall (`src/pipeline.py`) que usa candidatos Homo-GE2PE, ediciones locales preservando sufijos y un router de beneficio de edicion, pero no forma parte del camino rapido. Los datos de entrenamiento no se detallan en la informacion disponible; el modelo referencia los datasets HomoRich-G2P-Persian, SentenceBench y ManaTTS-Persian-Speech-Dataset.

## Capacidades

- Conversion de texto persa a fonemas con desambiguacion de homografos dependiente del contexto de la frase.
- Normalizacion de forma hablada: numeros, horas, fechas, unidades y abreviaturas a persa hablado.
- Resolucion de ezafe y de lecturas ambiguas de palabras.
- Sintesis de voz a 24 kHz con una unica voz (`mana`), con control de velocidad, pitch_shift y pitch_range.
- Funcionamiento totalmente offline y en CPU, sin dependencias de red.
- Ejecucion en GPU opcional (CUDA) con fallback seguro a CPU mediante el parametro `hardware`.
- Tier offline opcional de mayor recall para homografos (requiere assets adicionales).
- No soporta tool calling, function calling, agentes ni vision; no es un modelo de lenguaje generativo.

## Casos de uso

- Lectura de textos en voz alta para accesibilidad: el pipeline convierte articulos o documentos persa en audio natural, resolviendo numeros y fechas mediante el normalizador, y funciona offline en un portatil.
- Asistentes de voz embebidos en dispositivos: al ejecutarse en CPU a 42-46x tiempo real con un solo hilo, puede integrarse en hardware modesto sin conexion a internet.
- Aplicaciones de privacidad: al no requerir la nube, el texto del usuario nunca sale del dispositivo, adecuado para lectura de documentos sensibles.
- Prototipado de TTS en persa: el demo Gradio autocontenido y la funcion `synthesize()` permiten validar rapidamente la calidad de sintesis sin montar infraestructura.
- Educacion y aprendizaje de pronunciacion: la salida G2P con fonemas permite mostrar la lectura correcta de homografos y palabras ambiguas a estudiantes.
- Investigacion en G2P persa: los manifiestos versionados, tests y reportes congelados permiten reproducir experimentos y comparar variantes de desambiguacion.
- Generacion de audiolibros o contenido narrado: el control de velocidad y pitch permite ajustar el habla a distintos estilos y ritmos de lectura.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER del normalizador de forma hablada | 0,64 → 0,235 (+40 pp, ~control ideal) |
| PER justo del G2P (dev) | 0,0196 |
| WER end-to-end TTS→ASR (200 clips) | 22,7% |
| Tier offline de homografos (devB) | +3,5 pp (30 correcciones / 3 roturas) |
| Velocidad TTS | 42-46x tiempo real (1 hilo de CPU) |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el G2P de 8,6 M de parametros ocupa una fraccion minima de memoria; el vocoder ONNX es ligero. Cifra exacta no disponible.
- GPU recomendadas: cualquier GPU con CUDA; el modelo esta pensado para CPU y no requiere GPU.
- Cabe en cualquier GPU consumer e incluso en CPU; el pipeline rapido esta disenado explicitamente para CPU.
- Opciones de despliegue: PyTorch/Transformers para el G2P, ONNX Runtime para el vocoder, demo Gradio incluida; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 42-46x tiempo real con un solo hilo de CPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos TTS o G2P persa en la informacion disponible. Como referencia de categoria, este modelo se distingue por su tamano reducido (8,6 M de parametros en el G2P) y su enfoque offline en CPU, frente a sistemas TTS neuronales de mayor tamano que suelen requerir GPU o servicios en la nube. No se dispone de datos objetivos de alternativas concretas para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo soporta persa (fa); no es multilingue.
- El vocoder ofrece una unica voz (`mana`), sin variedad de hablantes.
- El WER end-to-end TTS→ASR es del 22,7%, lo que indica errores de pronunciacion o sintesis en una parte de los clips.
- El tier offline de homografos requiere descargar assets pesados adicionales (faster-whisper-large-v3, Homo-GE2PE, Qwen 0.6B) que no estan incluidos en el repo.
- La model card reporta honestamente que una ganancia previa de homografos (0,8579) resulto ser un artefacto metrico, lo que sugiere cautela con metricas no auditadas.
- Licencias mixtas: el codigo es Apache-2.0, el G2P MIT y el vocoder CC-BY-4.0, lo que exige atribucion al usar el vocoder en productos comerciales.
- El dataset SentenceBench es GPL y solo para evaluacion, no para entrenamiento comercial.
- No es un modelo de lenguaje: no realiza razonamiento, codigo, tool calling ni agentes.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si puede producir lecturas incorrectas de homografos o normalizaciones erroneas de numeros y fechas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karim23657/persian-g2p-tts
- Demo interactivo en vivo: https://huggingface.co/spaces/karim23657/persian-g2p-tts-live
- Dataset HomoRich-G2P-Persian: https://huggingface.co/datasets/MahtaFetrat/HomoRich-G2P-Persian
- Dataset SentenceBench: https://huggingface.co/datasets/MahtaFetrat/SentenceBench
- Dataset ManaTTS-Persian-Speech-Dataset: https://huggingface.co/datasets/MahtaFetrat/ManaTTS-Persian-Speech-Dataset
