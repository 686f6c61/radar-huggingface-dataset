# BuilderHelm/Llama-Kanso-Fude-1.0-MLX

## Resumen

Llama Kanso Fude 1.0 MLX es la version cuantizada para Apple silicon (formato MLX) de Llama Kanso Fude 1.0, un modelo de etiquetado token a token (token-classification) desarrollado por BuilderHelm para ZenVoice. Su tarea no es generar texto, sino formatear salidas crudas de dictado por voz palabra a palabra: inserta puntuacion, restaura mayusculas, segmenta en frases y parrafos, elimina muletillas y repeticiones, y aplica autocorrecciones habladas. Su rasgo definitorio es que nunca escribe palabras nuevas: toda palabra de la salida proviene de la entrada.

El modelo deriva de Gemma 3 270M, al que se convirtio en bidireccional y se le anadieron cuatro cabezas de clasificacion por palabra. El vocabulario se podo de 262.144 a 109.792 filas, quedando en 268 millones de parametros. El repositorio MLX incluye pesos en 8 bits (182 MB, recomendado) y BF16 (342 MB), con ficheros de configuracion, tokenizador y scripts de inferencia. La ventana de contexto operativa es de 512 tokens con 64 de solapamiento, pero el procesado por ventanas permite cualquier longitud de entrada.

Es relevante porque cubre una necesidad muy concreta de las aplicaciones de dictado en dispositivo: convertir transcripciones ASR sin formato en texto presentable, con garantias de fidelidad (no inventa palabras) y con un modelo lo bastante pequeno (268M) para ejecutarse en Macs con Apple silicon sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 3 270M, convertido en bidireccional, con 4 cabezas de clasificacion por palabra |
| Parametros totales | 268M (vocabulario podado a 109.792 de 262.144 filas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana con 64 tokens de solapamiento; longitud de entrada arbitraria mediante ventaneo |
| Tipos de cuantizacion | 8 bits affine con group size 64 (int8, recomendado); BF16 |
| Idiomas soportados | ingles (medido); entrenado con datos sinteticos en espanol, aleman, frances, portugues, italiano y neerlandes |
| Licencia | Gemma Terms of Use (derivado modificado de Gemma; ver NOTICE) |
| Formato de pesos | safetensors en formato MLX (int8 y BF16) |
| Libreria | mlx |
| Pipeline | token-classification |
| Tamano del repo | 0,6 GB |
| Base model | BuilderHelm/Llama-Kanso-Fude-1.0 (ONNX y PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 270M y lo transforma en un etiquetador bidireccional: en lugar de predecir el siguiente token, procesa la secuencia completa de palabras y emite, para cada palabra, una clasificacion a traves de cuatro cabezas independientes (puntuacion, mayusculas, cortes de frase/parrafo y eliminacion de disfluencias). Cada palabra se tokeniza por separado con un espacio inicial, sin tokens especiales y con un maximo de 16 subpalabras, y se envuelve en una secuencia con tokens de inicio y fin. La inferencia se hace por ventanas de 512 tokens con 64 de solapamiento, y el aplicador de etiquetas (`labels.py`) incluye comprobaciones de borrado para garantizar que no se eliminan palabras protegidas (numeros, URL, rutas de fichero, negaciones) salvo que el hablante las sustituya por otra del mismo tipo.

El entrenamiento utilizo los datasets HuggingFaceTB/smoltalk, HuggingFaceFW/fineweb-2 y facebook/voxpopuli, y parte del texto de entrenamiento fue generado con Llama 3.1 (de ahi el prefijo "Llama" en el nombre y la inclusion de la licencia de Llama 3.1); el modelo no contiene pesos ni codigo de Llama. Los pesos de esta version MLX no se reentrenan: es una conversion directa del modelo original. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Puntuacion: coloca `,` `.` `?` `!` `:` `;` tras las palabras y une palabras con guion.
- Capitalizacion (truecasing): restaura inicios de frase, nombres propios y siglas.
- Segmentacion: divide dictado continuo en frases y parrafos.
- Eliminacion de disfluencias: quita muletillas ("um", "you know") y palabras repetidas ("the the").
- Autocorrecciones habladas: aplica retractaciones del tipo "monday sorry i meant tuesday".
- Texto protegido: solo retira numeros, URL, rutas o negaciones cuando el hablante las reemplaza por otra del mismo tipo.
- Garantia de fidelidad: nunca escribe palabras nuevas; toda palabra de la salida proviene de la entrada.
- Multilingue: ingles medido; espanol, aleman, frances, portugues, italiano y neerlandes entrenados con datos sinteticos.
- No es un modelo de chat ni de reescritura: es un etiquetador de proposito unico.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Formateo de dictado en aplicaciones de voz a texto en dispositivo: tras el ASR, el modelo recibe la transcripcion cruda palabra a palabra y devuelve el texto con puntuacion, mayusculas y parrafos, ejecutandose en la GPU de un Mac con Apple silicon gracias a su tamano de 268M y pesos int8 de 182 MB.
- Limpieza de actas y notas de reunion: elimina muletillas y repeticiones y aplica autocorrecciones habladas, produciendo texto legible sin alterar el contenido sustantivo.
- Normalizacion de transcripciones para subtitulado o indexacion: al segmentar en frases y restaurar mayusculas, facilita la busqueda y el almacenamiento estructurado de transcripciones largas mediante ventaneo de 512 tokens con solapamiento.
- Proteccion de datos sensibles en dictado: las comprobaciones de borrado de `labels.py` impiden que numeros, rutas de fichero, URL o negaciones desaparezcan por error, algo critico en entornos profesionales o legales.
- Integracion en pipelines de accesibilidad: convierte dictado continuo de usuarios con movilidad reducida en texto presentable en tiempo real, con latencia baja al ejecutarse localmente en MLX.
- Procesado por lotes de transcripciones multilingues: aunque solo el ingles esta medido, el entrenamiento sintetico en seis idiomas adicionales permite experimentar con normalizacion en espanol, frances, aleman, portugues, italiano y neerlandes.
- Uso como componente en cadenas ASR + formateador: se puede insertar entre un motor de reconocimiento de voz y un editor de texto o un gestor de notas, sin depender de servicios en la nube.

## Benchmarks y rendimiento

La model card declara las metricas WER y F1 como metricas de evaluacion, pero no se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno obligatorio: Mac con Apple silicon (la libreria MLX solo funciona en macOS con chips M1 o posteriores).
- VRAM/unificada estimada: aproximadamente 182 MB para los pesos int8 y 342 MB para BF16, mas el tokenizador (35 MB) y overhead de ejecucion; cabe holgadamente en cualquier Mac con Apple silicon, incluso modelos base con 8 GB de memoria unificada.
- GPU recomendadas: cualquier chip de la familia Apple M (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no aplica a GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en todos los Mac con Apple silicon; no es ejecutable en GPU de consumo x86 con CUDA mediante MLX.
- Opciones de despliegue: MLX (`mlx`, `tokenizers`, `numpy`, `huggingface_hub`) mediante el script `format_mlx.py` incluido; el modelo original (no MLX) esta disponible en ONNX y PyTorch para otros entornos.
- Latencia y throughput: no disponible en la informacion proporcionada; el modelo es de 268M y la inferencia es por ventanas de 512 tokens, por lo que se espera baja latencia en Apple silicon, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama Kanso Fude 1.0 MLX | 268M | 512 tokens por ventana, entrada arbitraria | Etiquetado de formato de dictado | Gemma Terms of Use | MLX (safetensors) |
| Llama Kanso Fude 1.0 | 268M | 512 tokens por ventana, entrada arbitraria | Etiquetado de formato de dictado | Gemma Terms of Use | ONNX y PyTorch |
| Llama Kanso Sumi 1.0 MLX | no disponible | no disponible | no disponible (modelo hermano) | no disponible | MLX |
| Gemma 3 270M | 270M | no disponible | Modelo de lenguaje generativo | Gemma Terms of Use | safetensors, GGUF y otros |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo el ingles esta medido; los demas idiomas (espanol, aleman, frances, portugues, italiano y neerlandes) se entrenaron con datos sinteticos y su calidad real no esta verificada.
- Es un etiquetador de proposito unico: no sirve para generacion de texto, chat, reescritura ni razonamiento.
- La ventana de 512 tokens con solapamiento de 64 implica que entradas muy largas se procesan por fragmentos, con posible inconsistencia en los bordes de ventana.
- Requiere Mac con Apple silicon: no es ejecutable en Linux ni en GPU NVIDIA mediante MLX (habria que usar la version original ONNX/PyTorch).
- Los pesos BF16 desbordan en activaciones FP16; hay que usar BF16 si se elige esa variante.
- Licencia Gemma Terms of Use: existen restricciones de uso comercial y una politica de usos prohibidos que deben revisarse antes de produccion; ademas se incluye la licencia de Llama 3.1 por el texto generado con Llama 3.1 durante el entrenamiento.
- Riesgo de alucinacion bajo por diseno (no escribe palabras nuevas), pero puede cometer errores de clasificacion en puntuacion, mayusculas o borrado de disfluencias.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay validacion comunitaria ni informes independientes de calidad.
- No se han publicado benchmarks numericos (WER, F1) en la informacion disponible.

## Enlaces

- Hugging Face (MLX): https://huggingface.co/BuilderHelm/Llama-Kanso-Fude-1.0-MLX
- Modelo original (ONNX/PyTorch): https://huggingface.co/BuilderHelm/Llama-Kanso-Fude-1.0
- Modelo hermano: https://huggingface.co/BuilderHelm/Llama-Kanso-Sumi-1.0-MLX
- Perfil del autor: https://huggingface.co/BuilderHelm
- Gemma 3 270M: https://huggingface.co/google/gemma-3-270m
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- ZenVoice (homepage): https://getzenvoice.com
- ZenVoice (descarga para Mac): https://getzenvoice.com/download
- MLX (repositorio): https://github.com/ml-explore/mlx
