# BuilderHelm/Llama-Kanso-Sumi-1.0-MLX

## Resumen

Llama Kanso Sumi 1.0 MLX es un modelo especializado en etiquetado token a token (token-classification) para la formateo de transcripciones de voz a texto, desarrollado por BuilderHelm para su producto ZenVoice. No es un modelo generativo: nunca escribe palabras nuevas, sino que anota cada palabra del texto de entrada con etiquetas que indican puntuacion, mayusculas, saltos de frase y parrafo, eliminacion de muletillas y aplicacion de autocorrecciones habladas. Su salida conserva siempre las palabras originales, lo que evita alucinaciones en el sentido estricto de insercion de texto.

Se construye sobre mmBERT-small (141 millones de parametros) con cuatro cabezas de clasificacion por palabra, y esta convertido a MLX para ejecutarse en la GPU de Macs con Apple silicon. Esta version MLX ofrece pesos en 6, 8 y 16 bits, con el modelo base BuilderHelm/Llama-Kanso-Sumi-1.0 como origen. Su relevancia actual radica en que resuelve un problema muy concreto de los dictados en dispositivo (on-device): convertir texto crudo de ASR, sin puntuacion ni mayusculas y con disfluencias, en texto limpio y publicable sin salir del Mac.

El contexto se procesa en ventanas de 512 tokens con 64 tokens de solapamiento, de modo que admite entradas de cualquier longitud. Lleva el prefijo "Llama" porque parte del texto de entrenamiento fue generado con Llama 3.1, pero no contiene pesos ni codigo de Llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-small con cuatro cabezas de clasificacion por palabra (token-classification) |
| Parametros totales | 141M (vocabulario podado: 129.061 de 256.000 filas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de 512 tokens con 64 tokens de solapamiento; entrada de longitud arbitraria |
| Tipos de cuantizacion | 6-bit affine (grupo 64), 8-bit affine (grupo 64), FP16 |
| Idiomas soportados | Ingles (medido); entrenado con espanol, aleman, frances, portugues, italiano y neerlandes sinteticos |
| Licencia | MIT (con avisos adicionales de Llama 3.1) |
| Formato de pesos | safetensors (MLX); el modelo original ofrece ONNX y PyTorch |

## Arquitectura y entrenamiento

El modelo parte de mmBERT-small, un encoder de la familia BERT, al que se anaden cuatro cabezas de clasificacion por palabra. Cada palabra se tokeniza de forma independiente (sin tokens especiales, hasta 16 subpalabras) y se procesa en ventanas de 512 tokens con 64 de solapamiento; cuando una palabra cae en dos ventanas, se resuelve con la ventana que corresponde segun la configuracion de inferencia. El vocabulario se poda a 129.061 filas de las 256.000 originales, lo que reduce el tamano del modelo.

Los datos de entrenamiento incluyen los conjuntos HuggingFaceTB/smoltalk, HuggingFaceFW/fineweb-2 y facebook/voxpopuli. Parte del texto de entrenamiento fue generado con Llama 3.1, lo que exige incluir la licencia de Llama 3.1 segun sus terminos. El modelo se evalua con metricas WER y F1. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal es el diseno de etiquetado restringido: el modelo solo puede anotar palabras existentes, nunca insertar texto nuevo, lo que garantiza que la salida sea fiel a la entrada. Ademas, incorpora comprobaciones de eliminacion (deletion checks) para aplicar autocorrecciones y eliminar muletillas solo cuando la sustitucion es del mismo tipo (numero por numero, URL por URL, ruta por ruta).

## Capacidades

- Puntuacion: coloca `,` `.` `?` `!` `:` `;` despues de las palabras y une palabras con guion.
- Capitalizacion: restaura inicios de frase, nombres propios y siglas.
- Segmentacion en frases y parrafos: divide dictados largos sin puntuacion en unidades legibles.
- Eliminacion de disfluencias: quita muletillas ("um", "you know") y palabras repetidas ("the the").
- Autocorrecciones habladas: aplica retractaciones como "monday sorry i meant tuesday".
- Texto protegido: solo retracta numeros, URL, rutas de archivo o negaciones cuando el hablante los reemplaza por otro del mismo tipo.
- No es un modelo de chat ni de reescritura: no genera texto nuevo ni parafrasea.
- Capacidades multilingues: ingles medido; otros seis idiomas entrenados con datos sinteticos.
- No soporta tool calling, agentes, vision ni audio de forma nativa.

## Casos de uso

- Dictado en dispositivo en Mac: integrado en ZenVoice, el modelo limpia la salida cruda del ASR (puntuacion, mayusculas, muletillas) antes de mostrarla al usuario, sin enviar datos a la nube gracias a la ejecucion local con MLX.
- Aplicaciones de notas por voz: transcribir reuniones o apuntes y obtener texto con frases y parrafos separados, listo para pegar en un editor, gracias a la segmentacion automatica y a la ventana de 512 tokens con solapamiento.
- Correos y mensajes dictados: aplicar autocorrecciones habladas ("monday sorry i meant tuesday") y restaurar nombres propios y siglas para producir texto profesional sin revision manual.
- Transcripcion de entrevistas o podcasts: eliminar muletillas y repeticiones manteniendo el texto protegido (cifras, URL, rutas) para generar transcripciones legibles.
- Pipeline de ASR en produccion: como etapa de postprocesado determinista tras un modelo de reconocimiento de voz, con salida fiel a la entrada que evita insertar contenido no dicho.
- Accesibilidad: dictado para usuarios con movilidad reducida en macOS, con latencia baja al ejecutarse en la GPU de Apple silicon y pesos de 75,6 MB (6-bit) o 99 MB (8-bit).
- Formateo de datos de entrenamiento: generar transcripciones limpias y etiquetadas a partir de corpus de voz para entrenar otros modelos de ASR o de puntuacion.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona las metricas WER y F1 como criterios de evaluacion, pero no incluye tablas con valores concretos ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: 75,6 MB en 6-bit, 99 MB en 8-bit (recomendado) y 185 MB en FP16 para los pesos; el tokenizador ocupa 34 MB adicionales.
- GPU recomendadas: GPU de Apple silicon (MLX); no se indica soporte para GPU NVIDIA.
- Cabe en cualquier Mac con Apple silicon, incluidos modelos base con memoria unificada de 8 GB.
- Opciones de despliegue: MLX (libreria `mlx`), con los scripts `format_mlx.py` y `kanso_mlx.py` incluidos en el repositorio; el modelo original ofrece ONNX y PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama Kanso Sumi 1.0 MLX | 141M | 512 tokens por ventana, entrada arbitraria | Etiquetado de formato de dictado | MIT | Hugging Face (MLX) |
| Llama Kanso Sumi 1.0 | 141M | 512 tokens por ventana | Etiquetado de formato de dictado | MIT | Hugging Face (ONNX, PyTorch) |
| Llama Kanso Fude 1.0 MLX | no disponible | no disponible | Modelo hermano de la misma familia | no disponible | Hugging Face (MLX) |
| mmBERT-small | 141M (base) | no disponible | Encoder multilingue general | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo etiqueta palabras existentes: no puede reescribir, resumir ni generar texto nuevo; su utilidad se limita al formateo de transcripciones.
- El ingles es el unico idioma medido; el resto (espanol, aleman, frances, portugues, italiano, neerlandes) se entreno con datos sinteticos, por lo que su calidad real no esta verificada.
- Requiere un Mac con Apple silicon; no funciona en GPU NVIDIA ni en CPU de forma directa con esta version MLX.
- La licencia MIT convive con avisos de Llama 3.1 por el uso de texto generado con Llama 3.1; es necesario revisar `NOTICE`, `LICENSE` y `LICENSE-LLAMA-3.1.txt` antes de uso comercial.
- Riesgo de errores en la aplicacion de autocorrecciones y eliminacion de muletillas: las comprobaciones de eliminacion reducen sustituciones incorrectas, pero no las eliminan por completo.
- El procesamiento por ventanas de 512 tokens con solapamiento puede introducir inconsistencias en los limites entre ventanas.
- No soporta tool calling, agentes, vision ni audio; no es adecuado para tareas conversacionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Llama-Kanso-Sumi-1.0-MLX
- Modelo base: https://huggingface.co/BuilderHelm/Llama-Kanso-Sumi-1.0
- Modelo hermano: https://huggingface.co/BuilderHelm/Llama-Kanso-Fude-1.0-MLX
- Perfil del autor: https://huggingface.co/BuilderHelm
- mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- ZenVoice (homepage): https://getzenvoice.com
- ZenVoice (descarga para Mac): https://getzenvoice.com/download
- MLX: https://github.com/ml-explore/mlx
