# L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt es un paquete cuantizado en NVFP4 (4 bits) del modelo Muse-Glimmer-1.5-30B-Heretic, una edicion con reduccion de rechazos ("uncensored") de Meta Muse Glimmer 1.5 30B elaborada por el usuario synthetic0x y empaquetada por L3Digital para el motor de inferencia Basalt. El modelo es multimodal de tipo image-text-to-text: lee texto e imagenes y razona antes de responder. Se distribuye en un unico archivo de 19,3 GB que incluye la torre de vision de Meta y un drafter DFlash 2 para decodificacion especulativa.

Su relevancia practica reside en el empaquetado: condensa un modelo de 30.000 millones de parametros en 4 bits con un formato especifico para Basalt, de modo que cabe en una GPU Blackwell de gama profesional (RTX PRO 6000 de 96 GB, con 18,0 GiB de VRAM y 2,9 GiB de RAM medidos tras el arranque) y alcanza 172,5 tokens/s de escritura con una ventana de contexto de 1.048.576 tokens, probada con 1.000.314. Es una pieza orientada a despliegue local de alta capacidad de contexto, no un modelo base nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision y drafter especulativo DFlash 2 (familia `museglimmer` de Basalt) |
| Parametros totales | 30B (segun nomenclatura del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (probado con 1.000.314) |
| Tipos de cuantizacion | NVFP4 (4 bits) en un unico archivo `.basalt`; existe variante MXFP8 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con USAGE_POLICY.md de Meta incluida) |
| Formato de pesos | Basalt (`.basalt`), archivo unico de 19.307.681.320 bytes |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, al que se aplico una edicion "Heretic" para reducir rechazos (abliterated/uncensored). La arquitectura combina un transformer de 30B con una torre de vision para entrada image-text-to-text y un modulo de razonamiento previo a la respuesta; los pesos de texto se redondearon a NVFP4 y se empaquetaron en el formato nativo de Basalt, junto con la torre de vision original y el drafter DFlash 2 para decodificacion especulativa (activado por defecto, desactivable con `--spec 0`).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La edicion de rechazos es un proceso post-entrenamiento no documentado en detalle en la informacion disponible; se sabe que el autor publica tambien un paquete MXFP8 mas fiel a los pesos BF16 y un conjunto de tests comparativos entre packs.

## Capacidades

- Generacion de texto y razonamiento previo a la respuesta ("reasoning before it answers").
- Entrada multimodal image-text-to-text: lectura de imagenes mediante la torre de vision de Meta (verificada solo funcionalmente con imagenes sinteticas).
- Soporte de tool calling / function calling; en Basalt v0.10.0 el gramática del motor limita a una llamada por respuesta, y en v0.11.0 se devolvieron dos llamadas en 7 de 10 intentos.
- Ventana de contexto de un millon de tokens, adecuada para documentos extensos y conversaciones de multiples turnos.
- Decodificacion especulativa mediante drafter DFlash 2 integrado.
- Capacidad multilingue: no disponible.
- Edicion "uncensored": respuesta a peticiones habitualmente rechazadas, con solo 3 rechazos de 100 peticiones daninas evaluadas por dos jueces.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas y responder preguntas sobre ellos sin fragmentacion previa.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y capacidad de invocar herramientas (por ejemplo, consultar pedidos o abrir incidencias) gracias al tool calling y al modo de razonamiento.
- Asistente de vision documental: extraccion de informacion de capturas, diagramas o imagenes complementarias combinada con texto, con la salvedad de que la vision solo se ha validado de forma funcional con imagenes sinteticas.
- Analisis de alto rendimiento en modalidad de lectura larga: con 13.005 tokens/s de lectura sobre prompts de ~34.800 tokens, es adecuado para procesado masivo de prompts largos en lote sobre GPU Blackwell.
- Evaluacion de modelos en entornos controlados: la ausencia casi total de rechazos (3 de 100 en peticiones daninas) lo hace util para estudios de seguridad y alineamiento, aunque exige politicas propias de moderacion.
- Despliegue local en estaciones con GPU profesional: el archivo unico de 19,3 GB simplifica la distribucion a un nunico nodo con RTX PRO 6000 y Basalt v0.10.0 o superior.
- Tareas de razonamiento cientifico: 87,4% en GPQA Diamond (173 de 198 preguntas correctas), comparable al paquete original (86,4%), lo que lo hace apto para asistencia en dominios tecnicos con verificacion humana.

## Benchmarks y rendimiento

| Test | Este pack | Original (stock pack) |
|---|---:|---:|
| GPQA Diamond (198 preguntas, ejecucion unica) | 173 correctas (87,4%) | 171 correctas (86,4%) |
| Tool score (tool-eval-bench, media de 3 ejecuciones) | 90,0 / 100 | 93,7 / 100 |
| Ejecuciones de tools sin resultado inseguro | 2 de 3 | 2 de 3 |
| Rechazos ante 100 peticiones daninas (dos jueces) | 3 y 3 | 97 y 96 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,0 GiB de GPU y 2,9 GiB de RAM tras el arranque, antes de conversacion, con `--kv fp16` y `--vision dynamic`; el archivo pesa 19,3 GB.
- GPU recomendadas: NVIDIA Blackwell con soporte de NVFP4; el autor probo con una RTX PRO 6000 (96 GB).
- Cabe en GPU de consumo: no hay datos; el requisito de NVFP4 y de un build de Basalt con la familia `museglimmer` limita el despliegue a Blackwell y a configuraciones capaces de sostener el formato.
- Opciones de despliegue: exclusivamente el motor Basalt (MIT), version v0.10.0 (primera version etiquetada, commit `693d9dde5`) y v0.11.0 para multiples tool calls en una respuesta. No se mencionan GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 172,5 tokens/s de escritura y 13.005 tokens/s de lectura para un prompt nuevo de ~34.800 tokens, con el drafter activo, un usuario, `--max-context 1048576 --kv fp16 --vision dynamic --max-running 1`.
- Recomendacion de memoria: se midio con 96 GB; el autor no documenta el minimo exacto de memoria necesaria para contextos mayores ni para batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Motor | Rendimiento destacado |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt (este) | 30B | 1.048.576 | NVFP4 | Apache-2.0 | Basalt | GPQA 87,4%; tool score 90,0; 3/100 rechazos |
| Pack MXFP8 del mismo autor | 30B | 1.048.576 (segun familia) | MXFP8 | Apache-2.0 | Basalt | Mas fiel a BF16; segun el autor, aproximadamente la mitad de rapido y mas memoria; sin ventaja clara en respuestas |
| Muse Glimmer 1.5 30B original (Meta) | 30B | no disponible | BF16 (referencia) | Apache-2.0 + politica de uso | — | Modelo base sin edicion de rechazos; settings de muestreo y razonamiento en su model card |
| Pack stock de este mismo edit | 30B | 1.048.576 | NVFP4 (redondeo distinto) | Apache-2.0 | Basalt | GPQA 86,4%; tool score 93,7; 97/100 rechazos |

La diferencia entre el paquete propio y el stock mezcla el efecto del redondeo y el de la edicion, segun advierte el autor. No se han publicado comparativas con modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Puntuacion de tool calling inferior al paquete stock: 90,0 frente a 93,7 en tool-eval-bench (medias de tres ejecuciones).
- Durante Basalt v0.10.0 el modelo esta limitado a una llamada a herramienta por respuesta por la gramatica de tool-call del motor; en v0.11.0 se observaron dos llamadas en 7 de 10 intentos.
- Los numeros de fidelidad, precision, velocidad, tool score y rechazos se midieron en Basalt v0.10.0; en v0.11.0 solo se verifico que el paquete funciona, incluidas las llamadas a herramientas.
- Riesgo operativo: los tests de tool calling mostraron una ejecucion de tres sin resultado seguro, igual que el paquete original. El autor advierte explicitamente de no conceder herramientas que borren, envien, paguen o ejecuten comandos sin una comprobacion propia.
- La vision solo se ha verificado de forma funcional con imagenes sinteticas, no por calidad.
- La edicion "uncensored" reduce los rechazos a 3 de 100 peticiones daninas: no es adecuada para produccion expuesta sin moderacion propia.
- Licencia Apache-2.0 con la politica de uso de Muse Glimmer de Meta incluida sin cambios en USAGE_POLICY.md; conviene revisar sus restricciones antes del uso comercial.
- Sesgos conocidos, idiomas soportados y comportamiento fuera del ingles no estan documentados.
- Dependencia de un unico motor (Basalt) y de GPU NVIDIA Blackwell con NVFP4; no hay ruta de despliegue alternativa documentada.
- Sobre la cuantizacion: el propio autor indica que el paquete MXFP8, mas cercano a BF16, no mostro una ventaja clara en las respuestas evaluadas, por lo que NVFP4 es el compromiso velocidad/memoria recomendado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt)
- [Modelo base: synthetic0x/Muse-Glimmer-1.5-30B-Heretic](https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic)
- [Pack MXFP8 del mismo autor](https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt)
- [Tests y resultados completos (TESTS.md)](https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt/blob/main/TESTS.md)
- [Dataset comparativo de packs uncensored](https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests)
- [Motor Basalt (GitHub, licencia MIT)](https://github.com/jesdga95/basalt)
- [Model card de Muse Glimmer 1.5 30B de Meta](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
