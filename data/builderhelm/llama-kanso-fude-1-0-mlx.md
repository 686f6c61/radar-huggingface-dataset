# BuilderHelm/Llama-Kanso-Fude-1.0-MLX

## Resumen

Llama Kanso Fude 1.0 MLX es la version convertida a MLX de Llama Kanso Fude 1.0, un modelo de etiquetado token a token (token-classification) desarrollado por BuilderHelm para ZenVoice. Su proposito es formatear salida bruta de reconocimiento automatico del habla (ASR) palabra a palabra: inserta puntuacion, restaura mayusculas, divide en frases y parrafos, elimina muletillas y repeticiones, y aplica autocorrecciones habladas. No genera texto nuevo: cada palabra de la salida proviene de la entrada, lo que lo convierte en un componente determinista de postprocesado para dictado en local.

El modelo parte de Gemma 3 270M, al que se hizo bidireccional y se le anadieron cuatro cabezas de clasificacion por palabra. Tiene 268 millones de parametros, con un vocabulario podado que conserva 109.792 de las 262.144 filas originales. Procesa ventanas de 512 tokens con 64 tokens de solapamiento, lo que permite cualquier longitud de entrada. La version MLX ofrece pesos de 6, 8 y 16 bits para ejecucion en GPU de Apple silicon, y es relevante ahora porque permite dictado y formateo de texto completamente en dispositivo, sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 3 270M, bidireccional, con cuatro cabezas de clasificacion por palabra |
| Parametros totales | 268M (vocabulario podado a 109.792 de 262.144 filas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 512 tokens con 64 tokens de solapamiento; entrada de cualquier longitud |
| Tipos de cuantizacion | 6 bits afin (grupo 64), 8 bits afin (grupo 64), BF16 |
| Idiomas soportados | Ingles (medido); entrenado con espanol, aleman, frances, portugues, italiano y neerlandes sinteticos |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (MLX); el original en ONNX y PyTorch |
| Tamano del repositorio | 0,7 GB |
| Libreria | mlx |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo es un transformer basado en Gemma 3 270M modificado para clasificacion bidireccional por palabra. Se anadieron cuatro cabezas de clasificacion por token que deciden puntuacion, mayusculas, cortes de frase y parrafo, y eliminacion de disfluencias. El vocabulario se podo de 262.144 a 109.792 filas para reducir el tamano del modelo. La inferencia trabaja sobre ventanas de 512 tokens con 64 de solapamiento, de modo que la longitud de entrada no esta limitada.

Los datasets declarados son HuggingFaceTB/smoltalk, HuggingFaceFW/fineweb-2 y facebook/voxpopuli. Parte del texto de entrenamiento fue generado por Llama 3.1, de ahi el prefijo "Llama" en el nombre, aunque el modelo no contiene pesos ni codigo de Llama. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO. La conversion a MLX no reentrena los pesos: solo cambia el formato y la cuantizacion.

## Capacidades

- Formateo de texto dictado palabra a palabra, sin generar palabras nuevas.
- Puntuacion: inserta `,` `.` `?` `!` `:` `;` tras las palabras y une palabras con guion.
- Restauracion de mayusculas en inicios de frase, nombres propios y siglas (truecasing).
- Division de dictado continuo en frases y parrafos.
- Eliminacion de muletillas ("um", "you know") y palabras repetidas ("the the").
- Aplicacion de autocorrecciones habladas, como "monday sorry i meant tuesday".
- Texto protegido: solo retira un numero, URL, ruta de archivo o negacion cuando el hablante lo reemplaza por otro del mismo tipo.
- Clasificacion token a token con umbrales de decision configurables (`thresholds.json`).
- Multilingue: ingles medido; espanol, aleman, frances, portugues, italiano y neerlandes entrenados con datos sinteticos.
- No es un modelo de chat ni de reescritura; no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Dictado en dispositivo en Mac con Apple silicon: el modelo formatea en local la salida cruda de ASR, insertando puntuacion y mayusculas sin enviar audio ni texto a la nube.
- Correccion de transcripciones de reuniones: elimina muletillas y repeticiones de la transcripcion bruta, dividiendo el texto en frases y parrafos legibles.
- Postprocesado de notas de voz: convierte un dictado continuo en texto estructurado con puntuacion y cortes de parrafo antes de guardarlo o compartirlo.
- Limpieza de subtitulos generados por ASR: restaura mayusculas y puntuacion en subtitulos en ingles, mejorando su legibilidad.
- Aplicacion de autocorrecciones en dictado: interpreta expresiones como "monday sorry i meant tuesday" y sustituye el termino corregido por el nuevo.
- Proteccion de datos sensibles en dictado: mantiene rutas de archivo, URLs, cifras y negaciones intactas salvo que el hablante las reemplace explicitamente.
- Integracion en pipelines de accesibilidad: formatea la salida de sistemas de voz a texto en tiempo real con pesos de 8 bits (182 MB), aptos para ejecucion local.

## Benchmarks y rendimiento

La model card declara las metricas WER y F1 como metricas evaluadas, pero no publica valores numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere un Mac con Apple silicon (GPU via MLX).
- VRAM/memoria estimada: pesos de 6 bits de 139,8 MB, 8 bits de 182 MB y BF16 de 342 MB; el repositorio completo ocupa 0,7 GB.
- Recomendado: pesos de 8 bits (grupo 64), con normas, sesgos y las cuatro cabezas en BF16.
- En BF16, las activaciones desbordan FP16, por lo que debe usarse BF16.
- Cabe en cualquier Mac con Apple silicon; no se indican modelos de GPU concretos (A100, H100, RTX 4090) porque la libreria es MLX.
- Despliegue: MLX con `format_mlx.py`, `kanso_mlx.py` y `tokenizers`; el original esta en ONNX y PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama Kanso Fude 1.0 MLX | 268M | Ventanas de 512 tokens con solapamiento | Etiquetado de formato para dictado | Gemma | MLX (safetensors) |
| Llama Kanso Fude 1.0 | 268M | Ventanas de 512 tokens con solapamiento | Etiquetado de formato para dictado | Gemma | ONNX y PyTorch |
| Llama Kanso Sumi 1.0 MLX | no disponible | no disponible | Modelo hermano de la misma familia | Gemma | MLX |
| Gemma 3 270M | 270M | no disponible en la informacion | Modelo base de proposito general | Gemma | Pesos originales de Google |

## Limitaciones y advertencias

- Solo formatea palabras existentes: no reescribe ni genera contenido nuevo, por lo que no sirve como modelo de chat.
- El rendimiento solo esta medido en ingles; los demas idiomas se entrenaron con datos sinteticos y su calidad no esta verificada.
- Riesgo de alucinacion bajo por diseno (cada palabra proviene de la entrada), pero pueden producirse errores de clasificacion en puntuacion, mayusculas o eliminacion de disfluencias.
- Requiere Mac con Apple silicon; no funciona en GPU NVIDIA ni en CPU convencional con esta libreria.
- Licencia Gemma con Gemma Terms of Use y Gemma Prohibited Use Policy: hay que revisar las restricciones antes de uso comercial.
- Es un derivado modificado de Gemma; incluye avisos obligatorios (`NOTICE`, `ATTRIBUTION.md`) y la licencia de Llama 3.1 por el texto de entrenamiento generado.
- En BF16 las activaciones desbordan FP16; usar BF16 o las cuantizaciones int8/int6.
- Los pesos de la version MLX no estan reentrenados respecto al original.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Llama-Kanso-Fude-1.0-MLX
- Modelo original: https://huggingface.co/BuilderHelm/Llama-Kanso-Fude-1.0
- Modelo hermano: https://huggingface.co/BuilderHelm/Llama-Kanso-Sumi-1.0-MLX
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Perfil del autor: https://huggingface.co/BuilderHelm
- ZenVoice: https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
- MLX: https://github.com/ml-explore/mlx
- Terminos de Gemma: https://ai.google.dev/gemma/terms
