# 0utsideness/pocket-tts-onnx-q4

## Resumen

`0utsideness/pocket-tts-onnx-q4` es una conversion de formato del modelo de sintesis de voz Pocket TTS en ingles de Kyutai, no un modelo nuevo. El autor, 0utsideness, ha exportado los pesos originales a ONNX y los ha cuantizado a 4 bits mediante MatMulNBits (bloque 64, simetrico, escalas fp16) para su ejecucion en navegador con WebGPU, con un peso aproximado de 54 MB. El repositorio incluye tambien una variante int8 de unos 109 MB pensada para CPU mediante WASM.

El modelo base es un TTS de 6 capas orientado a inferencia ligera, con soporte de una voz predefinida (Alba) almacenada como cache key/value del flow LM. Su relevancia radica en que permite sintesis de voz en el cliente (navegador) sin servidor, con un tamano de descarga reducido y bajo una licencia permisiva (CC BY 4.0). No incluye clonacion de voz: los pesos no pueden codificar voces nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en flow LM de 6 capas (modelo base kyutai/pocket-tts) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MatMulNBits (bloque 64, simetrico, escalas fp16, conv int8) e int8 dinamico |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (q4 y int8), text_embeddings.f16, tokenizer.json, voces en .f16 |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base mas alla de indicar que se trata de un flow LM de 6 capas perteneciente a la familia Pocket TTS de Kyutai. Los pesos originales provienen de `kyutai/pocket-tts-without-voice-cloning/languages/english/model.safetensors` (revision `e7205b6ee50e654a5ea19f0e9df2b0813b05e921`). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es la conversion a ONNX y la cuantizacion: los ficheros `*_q4.onnx` emplean MatMulNBits de 4 bits con bloque 64 y escalas fp16, mientras que los `*_int8.onnx` usan int8 dinamico y proceden de `Vincweb/pocket-tts-english-onnx`. Ambos conjuntos comparten entradas y salidas identicas, de modo que un cliente puede descargar uno u otro junto con `text_embeddings.f16`, `tokenizer.json` y una voz. La variante q4 esta orientada a WebGPU; en WASM sus kernels MatMulNBits son varias veces mas lentos que int8, por lo que se recomienda int8 en CPU.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a partir de texto.
- Ejecucion en navegador mediante onnxruntime-web, con backend WebGPU (q4) o WASM CPU (int8).
- Voz predefinida `voices/alba.f16`, almacenada como cache key/value del flow LM.
- No incluye clonacion de voz: los pesos no pueden codificar voces nuevas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingue mas alla del ingles.
- No se documentan modos especiales (thinking, vision, audio de entrada).

## Casos de uso

- Sintesis de voz en el navegador sin servidor: el cliente descarga el fichero q4 (~54 MB) o int8 (~109 MB) junto con `text_embeddings.f16`, `tokenizer.json` y la voz `alba.f16`, y genera audio localmente via onnxruntime-web con WebGPU o WASM.
- Lectura de contenido web o articulos: integracion como lector por voz en una aplicacion web que convierta texto a audio en el cliente, evitando costes de inferencia en servidor y problemas de privacidad.
- Accesibilidad en aplicaciones front-end: asistencia por voz para usuarios con discapacidad visual en interfaces web, aprovechando que el modelo cabe en una descarga pequena y no requiere backend.
- Prototipado rapido de interfaces conversacionales: generacion de respuestas habladas en demos y pruebas de concepto con un unico fichero ONNX y sin infraestructura GPU.
- Sistemas embebidos o edge con CPU: la variante int8 (~109 MB) permite inferencia en CPU mediante WASM en entornos donde no hay GPU disponible.
- Aplicaciones offline o de bajo ancho de banda: al ser un modelo de decenas de MB, es viable en escenarios con conectividad limitada o requisitos de funcionamiento sin red tras la carga inicial.
- Generacion de audio para contenido educativo o narracion: sintesis de locuciones en ingles con la voz Alba para materiales de formacion, respetando la atribucion CC BY 4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso del fichero q4 es de ~54 MB y el int8 de ~109 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican modelos concretos; la variante q4 esta pensada para WebGPU en navegador.
- Cabe en GPU consumer: si, al tratarse de un modelo de decenas de MB; no se detallan GPUs concretas.
- Opciones de despliegue: onnxruntime-web (WebGPU para q4, WASM CPU para int8); el autor indica que q4 tambien funciona en WASM pero con kernels MatMulNBits varias veces mas lentos que int8.
- Latencia y throughput: no disponibles; el autor solo senala la diferencia relativa de rendimiento entre q4 en WASM e int8 en WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0utsideness/pocket-tts-onnx-q4 | no disponible (6 capas, ~54 MB q4) | no disponible | no disponible | CC BY 4.0 | Hugging Face (ONNX) |
| kyutai/pocket-tts (base) | no disponible (6 capas) | no disponible | no disponible | CC BY 4.0 | Hugging Face |
| Vincweb/pocket-tts-english-onnx | no disponible (~109 MB int8) | no disponible | no disponible | no disponible en la informacion | Hugging Face (ONNX) |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue documentado.
- No incluye clonacion de voz: los pesos no pueden codificar voces nuevas, solo la voz predefinida Alba.
- En WASM, la variante q4 es varias veces mas lenta que int8; se recomienda int8 para CPU.
- Licencia CC BY 4.0: permite uso comercial con atribucion obligatoria a Kyutai (pesos) y a Alba McKenna (voz).
- Restricciones de Kyutai: prohibido suplantar o clonar voces sin consentimiento, generar contenido enganoso o presentar el audio como grabacion real de una persona.
- Riesgo de alucinacion o artefactos de sintesis: no se documenta en la informacion disponible.
- El modelo es una conversion de formato y cuantizacion, no un modelo nuevo; su calidad depende del modelo base kyutai/pocket-tts.
- No se documentan datos de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/0utsideness/pocket-tts-onnx-q4
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio Pocket TTS de Kyutai: https://github.com/kyutai-labs/pocket-tts
- Web de Kyutai: https://kyutai.org/
- Conversion int8 de referencia: https://huggingface.co/Vincweb/pocket-tts-english-onnx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
