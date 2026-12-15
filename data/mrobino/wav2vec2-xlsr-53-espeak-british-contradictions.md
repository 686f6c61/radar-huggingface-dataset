# MRobino/wav2vec2-xlsr-53-espeak-british-contradictions

## Resumen

`MRobino/wav2vec2-xlsr-53-espeak-british-contradictions` es un reconocedor de fonemas basado en CTC derivado de `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, afinado para ingles britanico (sur de Inglaterra) con el objetivo de puntuar la pronunciacion de aprendices de ingles. Lo desarrolla el usuario MRobino y se publica bajo licencia Apache 2.0 con pesos en safetensors y variantes ONNX cuantizadas a 4 bits.

El modelo resuelve un problema concreto: los reconocedores foneticos afinados solo con habla nativa tienden a "corregir" hacia la pronunciacion de diccionario y, por tanto, a detectar peor los errores de pronunciacion de aprendices. Para mitigarlo, el autor entrena sobre 10,9 horas de habla nativa britanica (53 hablantes de OpenSLR 83 y VCTK 0.92) etiquetada con espeak-ng en-gb, y en la mitad del audio sustituye sonidos por otros del mismo hablante tipicos de un hablante frances, con etiquetas que siguen al audio real.

Es relevante porque incluye una evaluacion con intervalos bootstrap que muestra una mejora sustancial en la tasa de error fonetico sobre nativos (de 19,6 % a 6,6 %) y en la deteccion de errores solicitados a un umbral fijo (de 0,19 a 0,45), a costa de una ligera perdida de AUC en un corpus de aprendices humanos (L2-ARCTIC). El vocabulario de salida es el conjunto de 392 simbolos IPA de espeak del modelo base, sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (Transformer encoder con cabeza CTC) |
| Parametros totales | 315.839.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz; una trama de salida cada 20 ms) |
| Tipos de cuantizacion | fp32 (safetensors y ONNX), int4 (MatMulNBits, bloques simetricos de 32), int4 mixta (22 matrices mas sensibles en 8 bits) |
| Idiomas soportados | en (ingles britanico, sur de Inglaterra) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32, q4, q4_mix8) |

## Arquitectura y entrenamiento

La arquitectura es la de `Wav2Vec2ForCTC` de Hugging Face Transformers: un encoder wav2vec2 que procesa audio mono a 16 kHz y una cabeza lineal de clasificacion CTC sobre 392 simbolos IPA de espeak. La entrada ONNX es `input_values` con forma `[1, samples]` y la salida `logits` con forma `[1, frames, 392]`, con una trama cada 20 ms. El vocabulario, tokenizer y preprocesador son los del modelo base sin modificar.

El entrenamiento parte de `facebook/wav2vec2-xlsr-53-espeak-cv-ft` y se realiza en dos fases: primero solo la capa de salida durante 816 pasos a una tasa de aprendizaje de 1e-4, y despues toda la red durante 2.720 pasos a 5e-6 en fp32, con 100 s de audio por lote y semilla 0. Los datos nativos son 10,9 horas de 53 hablantes del sur de Inglaterra procedentes de OpenSLR 83 y VCTK 0.92, etiquetados con pronunciaciones de diccionario britanico mediante espeak-ng en-gb. En la mitad del audio se introducen "contradicciones": sonidos sustituidos por otros del mismo hablante que un hablante frances suele emplear, y las etiquetas siguen al audio resultante. No se usaron voces sinteticas ni habla de aprendices en el entrenamiento.

## Capacidades

- Reconocimiento de fonemas en ingles britanico con salida en el vocabulario IPA de 392 simbolos de espeak.
- Deteccion de errores de pronunciacion a nivel de fonema, orientada a aprendices de ingles (en particular francoparlantes).
- Puntuacion de pronunciacion mediante puntuaciones por fonema derivadas de los logits CTC.
- Decodificacion CTC a IPA con el `Wav2Vec2PhonemeCTCTokenizer` del modelo base (requiere `phonemizer`) o directamente con `vocab.json`.
- Ejecucion en navegador con `onnxruntime-web` en la variante `model_q4`.
- Ejecucion en WebGPU y CUDA con la variante `model_q4_mix8`.
- No soporta tool calling, agentes, vision, audio generativo ni modo de razonamiento; es un modelo discriminativo de reconocimiento fonetico.

## Casos de uso

- Evaluacion de pronunciacion de aprendices de ingles: el modelo transcribe el audio a fonemas IPA y permite comparar contra la pronunciacion esperada para localizar sustituciones, omisiones e inserciones a nivel de fonema, con la ventaja de que fue entrenado para transcribir lo dicho y no lo esperado por el diccionario.
- Deteccion de errores tipicos de hablantes franceses: las "contradicciones" introducidas en el entrenamiento reproducen sustituciones frecuentes de un hablante frances, por lo que el modelo esta calibrado para marcar esos errores a un umbral de falsas alarmas del 5 % sobre voces britanicas.
- Aplicacion web de practica de pronunciacion: la variante `model_q4` en ONNX se ejecuta en el navegador con `onnxruntime-web`, lo que permite puntuar la pronunciacion en cliente sin enviar audio a un servidor.
- Sistema de retroalimentacion fonetica en plataformas de idiomas: la salida por tramas cada 20 ms permite alinear la transcripcion con el audio y resaltar los segmentos problematicos en una interfaz de usuario.
- Evaluacion combinada con el modelo base: promediar las puntuaciones de este reconocedor con las de `facebook/wav2vec2-xlsr-53-espeak-cv-ft` mejora la deteccion en 972 aprendices del Speech Accent Archive en +0,009 [+0,003, +0,015] sobre el base solo.
- Investigacion en deteccion de errores de pronunciacion: el checkpoint y las recetas publicadas permiten reproducir experimentos con intervalos bootstrap sobre SynthAnglish, L2-ARCTIC y Speech Accent Archive.
- Despliegue en GPU de consumo o en servidor con CUDA: la variante `model_q4_mix8` mantiene la calidad de deteccion (diferencias no medibles frente a fp32) y reduce el coste de inferencia.

## Benchmarks y rendimiento

| Test | Que se mide | Base | Este reconocedor | Diferencia |
|---|---|---|---|---|
| Nativos britanicos (hablantes de validacion) | tasa de error fonetico, menor es mejor | 19,6 % | 6,6 % | no indicada |
| SynthAnglish, 660 errores solicitados | proporcion marcada al 5 % de falsas alarmas en voces britanicas | 0,19 [0,15, 0,23] | 0,45 [0,39, 0,52] | no indicada |
| SynthAnglish, solo voces con acento frances | misma metrica | 0,18 [0,12, 0,25] | 0,33 [0,24, 0,42] | no indicada |
| L2-ARCTIC (24 aprendices, 6 lenguas maternas) | AUC de deteccion de errores, consonantes | 0,787 | 0,767 | −0,019 [−0,031, −0,006] |
| Speech Accent Archive (972 aprendices, 178 lenguas maternas) | AUC de deteccion de errores | no disponible | no disponible | −0,005 [−0,017, +0,006] |

Frente a fp32, en L2-ARCTIC y en los 972 aprendices del Speech Accent Archive (AUC de deteccion de errores, intervalos bootstrap al 95 %): `model_q4` +0,004 [−0,000, +0,007] y −0,000 [−0,003, +0,004]; `model_q4_mix8` +0,002 [−0,001, +0,006] y −0,001 [−0,003, +0,002]. Ninguna perdida es medible; la variante mixta esta un tercio mas cerca de fp32 en posteriores por trama (KL 0,0165 frente a 0,0254).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 315,8 M de parametros, los pesos fp32 ocupan aproximadamente 1,26 GB y la variante int4 alrededor de 0,16 GB, mas activaciones y buffers.
- GPU recomendadas: no disponibles en la informacion proporcionada; la variante `model_q4_mix8` requiere WebGPU o CUDA (el kernel de CPU de ONNX Runtime rechaza MatMulNBits de 8 bits).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM en fp32 y en GPU integradas o navegador con la variante int4; no se especifican modelos concretos.
- Opciones de despliegue: Hugging Face Transformers (`Wav2Vec2ForCTC`), ONNX Runtime (CPU para `model_q4`, WebGPU y CUDA para `model_q4_mix8`), `onnxruntime-web` en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MRobino/wav2vec2-xlsr-53-espeak-british-contradictions` | 315,8 M | no disponible | PER nativo 6,6 %; deteccion SynthAnglish 0,45; AUC L2-ARCTIC 0,767 | apache-2.0 | Hugging Face, ONNX fp32/int4 |
| `facebook/wav2vec2-xlsr-53-espeak-cv-ft` (base) | no disponible en la informacion | no disponible | PER nativo 19,6 %; deteccion SynthAnglish 0,19; AUC L2-ARCTIC 0,787 | apache-2.0 | Hugging Face |
| Otros reconocedores foneticos espeak | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo mejora la deteccion al umbral que usa una aplicacion, pero no mejora el ranking de errores: su AUC en L2-ARCTIC es ligeramente inferior al del base (−0,019) y en el Speech Accent Archive no es distinguible.
- El afinado con habla nativa puede empeorar la deteccion de errores de aprendices en algunos corpus respecto al modelo base; el autor lo eligio tras pruebas de escucha, no por superar al base en todas las metricas.
- Los resultados en SynthAnglish proceden de voces sinteticas a las que se pide cometer errores; cualquier afirmacion sobre aprendices humanos debe apoyarse en L2-ARCTIC y Speech Accent Archive.
- Cobertura limitada al ingles britanico del sur de Inglaterra; no hay datos sobre otros acentos ni sobre otros idiomas.
- El vocabulario de salida es el de espeak (392 simbolos IPA), no un alfabeto fonetico especifico de una aplicacion concreta; la decodificacion a IPA requiere `phonemizer` o el uso directo de `vocab.json`.
- La variante `model_q4_mix8` no funciona con el kernel de CPU de ONNX Runtime por el uso de MatMulNBits de 8 bits.
- Riesgo de alucinacion en el sentido de transcripciones foneticas plausibles pero incorrectas en audio ruidoso o fuera de dominio; no se aportan datos al respecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el modelo deriva de `facebook/wav2vec2-xlsr-53-espeak-cv-ft` (Apache 2.0) y de datos OpenSLR 83 y VCTK 0.92, cuyas condiciones deben respetarse.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MRobino/wav2vec2-xlsr-53-espeak-british-contradictions
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Dataset SynthAnglish: https://huggingface.co/datasets/MRobino/SynthAnglish
