# d1nz/indic-conformer-600m-web

## Resumen

IndicConformer 600M web es una conversión a ONNX cuantizada a 8 bits del modelo de reconocimiento automático del habla (ASR) IndicConformer 600M multilingual de AI4Bharat, preparada por el desarrollador independiente d1nz para ejecutarse íntegramente en el navegador mediante onnxruntime-web y WebGPU. El modelo original cubre 22 lenguas de la India; esta versión mantiene esa cobertura y añade una cabecera de salida independiente por idioma, con vocabularios separados en el directorio `lang/`.

El problema que resuelve es la imposibilidad práctica de desplegar un ASR multilingüe de 2,4 GB en un cliente web: la conversión reescribe las 48 convoluciones pointwise del encoder como multiplicaciones de matrices exactas y las cuantiza con `MatMulNBits` (bloque 32, simétrico), reduciendo el peso de 2,4 GB a 730 MB. Según el autor, en una llamada de prueba en telugu e inglés produce las mismas palabras que el modelo completo.

Es relevante porque demuestra una vía realista para ASR privado y sin servidor: el audio no sale del dispositivo del visitante. El modelo base es un Conformer con decoder RNNT greedy; esta ficha describe la conversión web, no el modelo original, cuyos detalles de entrenamiento no se incluyen en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con decoder RNNT, exportado a ONNX |
| Parametros totales | 600M (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ASR por ventanas; el preprocesador original define las features) |
| Tipos de cuantizacion | 8 bits, `MatMulNBits`, bloque 32, simétrico (solo el encoder) |
| Idiomas soportados | 22 lenguas de la India (el modelo base); tags citan telugu, hindi y tamil |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.q8.onnx` + `.data`, `rnnt_decoder`, `joint_*`, cabeceras por idioma) |

## Arquitectura y entrenamiento

El modelo base es IndicConformer 600M multilingual de AI4Bharat, un encoder Conformer acoplado a un decoder RNNT. La conversión web no reentrena nada: reescribe las 48 convoluciones pointwise del encoder como multiplicaciones de matrices exactas y las cuantiza a 8 bits con `MatMulNBits` (bloque 32, simétrico). El repositorio se divide en piezas para onnxruntime-web: `encoder.q8.onnx` con su fichero `.data`, `rnnt_decoder`, los módulos `joint_enc`, `joint_pred` y `joint_pre_net`, y una cabecera de salida por idioma en `heads/` con su vocabulario en `lang/`.

El preprocesador original se reproduce mediante constantes: `window.bin` y `mel.bin` contienen las ventanas y los filtros mel, y `config.json` guarda el resto de la configuración. La decodificación es RNNT greedy con blank = SOS = 256 y hasta 10 símbolos por frame, igual que en el `model_onnx.py` original. Los ficheros `check.in.f32` y `check.out.f32` permiten validar en tiempo de ejecución que la GPU devuelve los números esperados y, si no, caer a CPU. No se dispone de información sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Reconocimiento automático del habla multilingüe para 22 lenguas de la India, con cabecera y vocabulario independientes por idioma.
- Ejecución íntegra en el navegador con onnxruntime-web y WebGPU, sin servidor ni envío de audio.
- Decodificación RNNT greedy con hasta 10 símbolos por frame.
- Conmutación automática a CPU si la comprobación numérica (`check.in.f32` / `check.out.f32`) detecta una GPU que devuelve resultados incorrectos.
- Cuantización a 8 bits que reduce el peso de 2,4 GB a 730 MB manteniendo, según el autor, las mismas palabras que el modelo completo en una prueba con telugu e inglés.
- No soporta tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento: es un modelo ASR puro.

## Casos de uso

- Notas de reuniones y llamadas en el navegador: la página "Call notes" del autor usa este modelo para transcribir audio localmente; el audio nunca abandona el dispositivo, lo que simplifica el cumplimiento de privacidad.
- Transcripción de entrevistas o grabaciones de campo en lenguas indias: la cobertura de 22 idiomas con cabeceras separadas permite elegir el idioma sin cargar varios modelos.
- Subtitulado de vídeo en el cliente: al ejecutarse en WebGPU, puede integrarse en un reproductor web que genere subtítulos sin backend.
- Aplicaciones educativas o de accesibilidad offline: funciona tras la primera carga de 730 MB, útil en entornos con conectividad limitada.
- Prototipado de ASR multilingüe sin infraestructura: un equipo puede validar la calidad en telugu, hindi o tamil antes de invertir en un despliegue servidor con el modelo original.
- Verificación de pipelines: los ficheros de comprobación permiten testear GPUs y navegadores concretos antes de desplegar la aplicación a usuarios reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de calidad es cualitativo: el autor afirma que en una llamada de prueba en telugu e inglés la versión cuantizada produce las mismas palabras que el modelo completo.

## Requisitos de hardware

- Peso del encoder cuantizado: 730 MB (frente a 2,4 GB del original); el repositorio completo ocupa 0,8 GB.
- Ejecución en navegador con WebGPU; requiere un navegador con soporte de WebGPU y suficiente memoria de GPU para cargar el encoder de 8 bits.
- Fallback a CPU mediante onnxruntime-web si la comprobación numérica falla en la GPU.
- No se especifican GPU de escritorio concretas (A100, H100, RTX 4090) ni cifras de latencia o throughput.
- Despliegue previsto: onnxruntime-web; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| d1nz/indic-conformer-600m-web | 600M | no disponible | 22 lenguas de la India | MIT | ONNX 8 bits para navegador |
| ai4bharat/indic-conformer-600m-multilingual | 600M | no disponible | 22 lenguas de la India | MIT | pesos originales (2,4 GB) |
| Alternativas ASR en navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa es con el modelo base: misma arquitectura y mismos idiomas, pero 3,3 veces menos peso y ejecución en cliente. No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha validado cualitativamente en una llamada de prueba en telugu e inglés; no hay evaluación sistemática de la cuantización en las 22 lenguas.
- La cuantización se aplica solo al encoder; el resto de componentes mantiene su precisión original, pero no se detalla el impacto numérico exacto.
- Depende de WebGPU: navegadores o GPUs sin soporte caen a CPU, con latencia presumiblemente mayor (no cuantificada).
- La carga inicial de 730 MB es elevada para usuarios móviles o conexiones lentas.
- Es un modelo ASR: no genera texto libre, no razona y no soporta tool calling ni agentes.
- Riesgo de errores en nombres propios, acentos no representados en el entrenamiento y audio con ruido; no se documentan sesgos específicos.
- Licencia MIT, que permite uso comercial, pero el crédito del modelo corresponde a AI4Bharat y el autor lo reconoce explícitamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d1nz/indic-conformer-600m-web
- Modelo base: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Página "Call notes" del autor: https://dinesh-bypilla.vercel.app/listen/
