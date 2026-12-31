# gtmpsky/supertonic-3

## Resumen

Supertonic 3 es un modelo de conversion de texto a voz (TTS) multilingue desarrollado por Supertone Inc. y publicado bajo licencia BigScience Open RAIL-M. Esta ficha corresponde a un mirror en formato ONNX gestionado por el usuario gtmpsky, fijado a un commit concreto del repositorio original `supertone-oss-archive/supertonic-3` para su uso en TTS on-device dentro del proyecto Vessia.

El modelo cubre 31 idiomas (entre ellos castellano, ingles, arabe, chino/japones/coreano, hindi y la mayoria de lenguas europeas) y ofrece 10 estilos de voz predefinidos (F1-F5 y M1-M5). Los pesos se distribuyen en ONNX FP32 con opset 19, lo que facilita su ejecucion en entornos sin GPU y en dispositivos con recursos limitados.

Su relevancia radica en la combinacion de cobertura linguistica amplia, formato ONNX portable y licencia abierta con restricciones de uso, lo que lo hace adecuado para sintesis de voz local en aplicaciones de escritorio, moviles o sistemas embebidos sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS en formato ONNX, opset 19) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo texto-a-voz) |
| Tipos de cuantizacion | FP32 (unico formato publicado en este mirror) |
| Idiomas soportados | 31: ar, bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | BigScience Open RAIL-M |
| Formato de pesos | ONNX (opset 19), audio de salida a 44.1 kHz mono |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de red, encoder/decoder, vocoder, mecanismo de atencion ni datos de entrenamiento). La unica informacion tecnica disponible es que los pesos se exportan a ONNX con opset 19 en precision FP32 y que la salida es audio mono a 44.1 kHz. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o ajuste fino preferencial, por lo que estos datos deben considerarse no disponibles.

Se conoce que el modelo ofrece 10 estilos de voz predefinidos (F1-F5 para voces femeninas y M1-M5 para masculinas) y soporte para 31 idiomas, lo que sugiere un entrenamiento multilingue con representaciones de hablante o estilo condicionadas, aunque el mecanismo concreto no esta documentado en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) en 31 idiomas, incluido castellano.
- 10 estilos de voz predefinidos: F1-F5 (femeninos) y M1-M5 (masculinos).
- Salida de audio mono a 44.1 kHz.
- Ejecucion via runtime ONNX (opset 19), compatible con inference on-device.
- No se documenta soporte de clonacion de voz, control de emociones, tool calling ni otras capacidades avanzadas en la informacion disponible.

## Casos de uso

- Lectura de articulos en aplicaciones de accesibilidad: el modelo puede convertir texto a voz en castellano y otros 30 idiomas con 10 voces distintas, integrandose en lectores de pantalla o apps de lectura sin conexion.
- Asistentes de voz on-device: al distribuirse en ONNX, puede ejecutarse localmente en dispositivos con CPU, evitando enviar texto del usuario a servicios en la nube y reduciendo la latencia de respuesta.
- Generacion de locuciones para prototipos y demos: los 10 estilos de voz permiten generar narraciones rapidas para videos internos, pruebas de UX o presentaciones sin contratar un servicio TTS comercial.
- Sistemas de navegacion o avisos en vehiculos y dispositivos embebidos: el formato ONNX y la salida a 44.1 kHz facilitan la integracion en sistemas con recursos limitados que requieren anuncios hablados multilingues.
- Aplicaciones educativas de idiomas: la cobertura de 31 idiomas permite practicar pronunciacion o generar ejercicios de escucha en distintos idiomas desde una unica instalacion.
- Automatizacion de contenidos multilingues: generacion de audiolibros o resumenes hablados en varios idiomas a partir de un mismo pipeline, seleccionando el estilo de voz segun el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0.4 GB en FP32, por lo que cabe con holgura en GPUs consumer (por ejemplo, RTX 3060 o superiores) y probablemente en CPU.
- GPU recomendadas: no disponibles en la documentacion; al ser ONNX, puede ejecutarse en CPU, GPU consumer (RTX 4090, 3090, etc.) o aceleradores con soporte ONNX Runtime.
- Cabe en GPU consumer: si, segun el tamano del repositorio (0.4 GB en FP32) cualquier GPU con al menos 2 GB de memoria disponible deberia ser suficiente, aunque no se ha verificado oficialmente.
- Opciones de despliegue: ONNX Runtime (unico runtime documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Supertonic 3 (esta ficha) | no disponible | 31 | ONNX FP32 | Open RAIL-M | 10 voces predefinidas, 44.1 kHz mono |
| Coqui XTTS v2 | no disponible | 17 | PyTorch/safetensors | Coqui Public Model License | Clonacion de voz, licencia no comercial |
| Piper TTS | no disponible | ~40 | ONNX | MIT | Modelos por idioma/voz, sin voces unificadas |
| Kokoro-82M | 82M | ~8 | PyTorch/ONNX | Apache 2.0 | Modelo pequeno, licencia permisiva |

Nota: los datos de los modelos comparables se basan en conocimiento general previo y no en benchmarks presentes en la informacion proporcionada; no se dispone de comparativas oficiales de Supertonic 3 frente a estas alternativas.

## Limitaciones y advertencias

- Arquitectura y parametros no documentados en la model card; no se puede evaluar su calidad tecnica frente a alternativas con datos publicos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de sintesis (MOS, WER, latencia).
- Licencia Open RAIL-M: incluye restricciones de uso basadas en casos de uso (Seccion III, parrafo 5); es necesario revisar dichas restricciones antes de un despliegue comercial.
- Modelo redistribuido (mirror) por un tercero (gtmpsky) y no por el autor original; conviene verificar la integridad del commit `aafc6e32416a594460b32413efc49d7fe4ce6d46` y preferir el repositorio original `supertone-oss-archive/supertonic-3` cuando sea posible.
- Sin datos sobre sesgos linguisticos, rendimiento por idioma o calidad relativa entre las 10 voces.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existen validaciones comunitarias publicas.

## Enlaces

- Repositorio en Hugging Face (mirror): https://huggingface.co/gtmpsky/supertonic-3
- Repositorio original: https://huggingface.co/supertone-oss-archive/supertonic-3
- Commit fijado: `aafc6e32416a594460b32413efc49d7fe4ce6d46`
