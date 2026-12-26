# iblislin/whisper-turbo-zhtw-preview-adapter

## Resumen

`whisper-turbo-zhtw-preview-adapter` es un par de adaptadores LoRA (unos 47 MB cada uno, en formato GGUF) desarrollados por el usuario iblislin para su modelo `whisper-turbo-zhtw-ggml`, que proporcionan transcripcion de voz a texto en chino tradicional (mandarin de Taiwan) con vista previa en tiempo real (streaming) durante la grabacion. El adaptador se activa mientras se graba y se desactiva en la pasada final, de modo que el texto final coincide caracteres con el del modelo base sin el adaptador.

No es un modelo autonomo: cada fichero solo funciona con su version concreta del modelo base (r7.1 o r6, en ggml f16 o q8_0), validado mediante huella (fingerprint) por el cargador. Requiere las modificaciones de whisper.cpp incluidas en el proyecto WhisperNib (`packaging/whisper.cpp/patches/`), ya que la operacion block-causal no existe en whisper.cpp estandar, faster-whisper ni transformers.

Su relevancia es acotada pero practica: elimina la latencia de esperar a que termine una grabacion para ver texto en aplicaciones de dictado, con una degradacion de precision (MER) que el autor cuantifica y que en la mayoria de conjuntos evaluados no es estadisticamente significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el encoder de Whisper (transformer encoder-decoder, adaptador block-causal); decoder congelado |
| Parametros totales | 23,6 M de parametros de adaptador en fp16 (cada fichero ~47 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el adaptador opera sobre ventanas block-causal del audio de entrada (tamano de bloque aleatorio durante el entrenamiento) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite ggml f16 y q8_0 |
| Idiomas soportados | zh (chino tradicional, mandarin de Taiwan, con mezcla chino-ingles) y en |
| Licencia | Apache-2.0 (se mantiene el aviso MIT de `openai/whisper-large-v3-turbo`) |
| Formato de pesos | GGUF (dos ficheros derivados: `whisper-turbo-zhtw-r7.1-blockcausal1-adapter.gguf` y `whisper-turbo-zhtw-r6-blockcausal1-adapter.gguf`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA exclusivamente en el encoder del modelo Whisper base, con rango 32 y alpha 64 sobre las proyecciones q, k, v, out, fc1 y fc2; el decoder permanece congelado. La innovacion principal es la operacion block-causal: una mascara/ventana de atencion que permite emitir texto parcial mientras la grabacion sigue en curso, sin recalcular toda la secuencia. El modelo base es `iblislin/whisper-turbo-zhtw-ggml`, derivado a su vez de `openai/whisper-large-v3-turbo`.

El entrenamiento se realizo durante aproximadamente 2 horas en una unica V100, con un solo semilla: r6 con 1.210 pasos y r7.1 con 1.232 pasos, partiendo de puntos distintos. Se usaron 72.681 filas de voz real procedente de Common Voice 17.0 zh-TW, Common Voice 25.0 zh-TW con etiquetas generadas por modelo y NTUML2021 (`ky552/ML2021_ASR_ST`), excluyendo las grabaciones del propio mantenedor. La funcion de perdida combina entropia cruzada, destilacion de conocimiento desde el mismo encoder con LoRA desactivado (salida visible de audio completo) y una distancia sobre la salida del encoder; en cada lote se muestrea un tamano de bloque aleatorio, con una de cada cinco iteraciones a rango completo.

## Capacidades

- Reconocimiento automatico del habla (ASR) con transcripcion en streaming: muestra texto mientras el usuario habla.
- Revision final exacta: al soltar la tecla, el adaptador se desactiva y el modelo base recalcula la transcripcion completa, con resultado identico bit a bit al del modelo sin adaptador.
- Soporte de chino tradicional (mandarin de Taiwan) y mezcla chino-ingles.
- Integracion con WhisperNib 0.4.0 o superior; en la rama personalizada de whisper.cpp (`whisper-server`) mediante el parametro `--stream-adapter`.
- Verificacion de huella del modelo base: el cargador rechaza el adaptador si no coincide con la version esperada (r6 o r7.1).
- No cubre otras tareas (traduccion, QA, vision, tool calling, agentes) fuera del ambito ASR del modelo base subyacente.

## Casos de uso

- **Dictado en tiempo real en escritorio**: en WhisperNib 0.4.0, el usuario ve el texto mientras habla; al terminar, el modelo base produce la transcripcion definitiva. Adecuado por la elevada coincidencia (MER 5,25–6,11 en Common Voice y entradas largas) y porque el resultado final no depende del adaptador.
- **Subtitulado en directo de sesiones en mandarin de Taiwan**: la vista previa permite alimentar sistemas de subtitulos con baja latencia y sustituir el texto por la pasada final al cerrar la sesion.
- **Transcripcion de reuniones con mezcla chino-ingles**: el modelo esta entrenado para code-switching entre mandarin y terminos en ingles, habitual en entornos profesionales taiwaneses.
- **Integracion en servidores ASR via whisper-server**: con `-m ggml-whisper-turbo-zhtw-r7.1-q8_0.bin --stream-adapter whisper-turbo-zhtw-r7.1-blockcausal1-adapter.gguf` se habilita la vista previa en despliegues self-hosted con el patch de block-causal.
- **Aplicaciones de accesibilidad**: ayuda a usuarios con movilidad reducida o que necesitan retroalimentacion visual inmediata al dictar, manteniendo la precision del modelo base en el texto final.
- **Herramientas internas de transcripcion para corpus en mandarin de Taiwan**: evaluacion de audio con validacion humana posterior, donde la vista previa acelera la revision y el texto final coincide con la salida offline.

## Benchmarks y rendimiento

Metrica: MER (tasa de error combinada) del ultimo texto transmitido en streaming, en %, sobre el conjunto indicado. Se aplico OpenCC `s2twp` y se omitio la puntuacion. Los intervalos son IC 95 % por bootstrap por pares (10.000 iteraciones) y la columna "Diferencia" expresa puntos porcentuales (preview minus offline).

| Conjunto (segmentos) | r7.1 offline | r7.1 preview | Diferencia | r6 offline | r6 preview | Diferencia |
|---|---|---|---|---|---|---|
| Dictado del mantenedor (50, privado) | 4,92 | 5,46 | +0,54 [-0,66, +2,00] | 4,88 | 5,01 | +0,13 [-1,30, +1,62] |
| Common Voice 17 zh-TW test (300) | 5,08 | 5,25 | +0,17 [-0,48, +0,79] | 5,33 | 5,33 | +0,00 [-0,59, +0,62] |
| formosaspeech (primeros 20, hasta 30 s) | 9,14 | 10,22 | +1,08 [+0,21, +2,08] | 8,40 | 10,69 | +2,28 [+0,83, +3,92] |
| Common Voice concatenado en entradas largas (43) | 6,95 | 5,88 | -1,06 [-2,25, +0,00] | 7,04 | 6,11 | -0,93 [-2,04, +0,18] |

Nota del autor: los dias hasta 2026-12-25 la tabla publicaba CER (tasa de error de caracteres) de las mismas salidas; esos valores no son comparables con los MER. No se han publicado resultados de benchmarks en la informacion disponible sobre el adaptador frente a otros sistemas ASR.

## Requisitos de hardware

- No aplicable de forma aislada: el adaptador no puede ejecutarse sin el modelo base `whisper-turbo-zhtw` (r7.1 o r6, f16 o q8_0).
- Memoria agregada de cada adaptador: ~47 MB por fichero GGUF; el modelo base (`whisper-large-v3-turbo` derivado) requiere el espacio de sus pesos en f16 o q8_0.
- GPU: no se especifican requisitos en la informacion disponible; el entrenamiento se hizo en una unica V100 con ~2 horas por adaptador.
- Opciones de despliegue: exclusivamente la rama de whisper.cpp de WhisperNib (`packaging/whisper.cpp/`), con `whisper-server --stream-adapter`. No compatible con whisper.cpp original, faster-whisper ni transformers.
- Latencia y throughput: no disponibles; la propuesta de valor es la emision en streaming durante la grabacion, y el calculo block-causal anade carga frente a la inferencia offline.

## Comparativa con modelos similares

No disponible en la informacion proporcionada; no se ofrecen comparaciones con otros adaptadores de streaming o variantes de Whisper para mandarin de Taiwan.

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| whisper-turbo-zhtw-preview-adapter (este) | LoRA sobre encoder Whisper (block-causal) | 23,6 M (adaptador) | No disponible | zh-TW, en | Apache-2.0 | Hugging Face, WhisperNib |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo se ha evaluado en chino tradicional (mandarin de Taiwan) y mezcla chino-ingles; no hay evaluaciones en otros idiomas ni en mandarin continental.
- El conjunto de dictado del mantenedor tiene 50 segmentos de un unico hablante, por lo que la cobertura multihablante es limitada.
- El texto de la vista previa se modifica a medida que avanza la grabacion: no debe considerarse resultado definitivo.
- En `formosaspeech` (20 segmentos), ambos adaptadores empeoran de forma significativa la MER del material offline: +2,28 puntos para r6 y +1,08 para r7.1 (IC 95 % sin incluir 0).
- Requiere las modificaciones de whisper.cpp presentes solo en el repositorio de WhisperNib; sin ellas los ficheros no son utilizables.
- El cargador verifica la huella del modelo base y rechaza versiones distintas a la esperada: cualquier actualizacion del modelo base implica un adaptador nuevo.
- El adaptador no es un modelo independiente: su licencia Apache-2.0 no exime de respetar los avisos del modelo base (`openai/whisper-large-v3-turbo`, MIT).
- Riesgo de alucinacion y sesgos asociados al modelo Whisper subyacente: no se han publicado analisis especificos en la documentacion disponible.
- Las etiquetas de Common Voice 25.0 zh-TW fueron generadas por el propio modelo y los terminos de esa version y de NTUML2021 no estan totalmente confirmados; el mantenedor decidio usarlos y publicar r6 y r7.1 con una nota al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iblislin/whisper-turbo-zhtw-preview-adapter
- Modelo base citado en tags (probable): https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml (no verificado desde la busqueda)
- Repositorio WhisperNib y rama de whisper.cpp: https://github.com/iblislin/whisper-nib
- Documento sobre licencias de datos de entrenamiento: https://github.com/iblislin/whisper-nib/blob/main/docs/train-data-licences.md
- Instrucciones de construccion de la rama whisper.cpp: https://github.com/iblislin/whisper-nib/blob/main/packaging/whisper.cpp/README.md
- Reporte de datos personales en el entrenamiento: https://github.com/iblislin/whisper-nib/issues
- Dataset NTUML2021 (`ky552/ML2021_ASR_ST`): https://huggingface.co/datasets/ky552/ML2021_ASR_ST (referencia citada en la model card, no verificada en la busqueda)
