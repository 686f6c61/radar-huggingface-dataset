# Lucasgitguy-co/LvW-Ming-TTS-0.5B-MLX-4bit

## Resumen

LvW-Ming-TTS-0.5B-MLX-4bit es una conversion al framework MLX (Apple Silicon) del modelo de sintesis de voz LvW-Ming-TTS-0.5B, un fine-tune de un modelo TTS con capacidad de clonacion de voz. Lo publica el usuario Lucasgitguy-co y esta pensado para ejecutarse en hardware Apple mediante la libreria mlx-audio. El repositorio aplica cuantizacion afina de 4 bits a los pesos originales y convierte tambien el codificador de hablante CAM++ a formato MLX.

El dato mas relevante de esta ficha es que el propio autor documenta en la model card que la puerta de publicacion (release gate) ha **fallado**: el fine-tune no supera al modelo base en el conjunto de test reservado. El error medio de este modelo es del 7,11% frente al 6,99% del base, con 3 fallos de parada sobre 420 frente a 2 del base, y un empeoramiento especifico en espanol. Ademas, la comprobacion de formato tambien falla: sobre 30 frases reservadas en ingles y chino el error medio es del 9,38% frente al 6,91% del modelo PyTorch de referencia.

Por tanto, se trata de un artefacto experimental publicado para inspeccion, no de un modelo recomendado para produccion. La model card recomienda explicitamente usar el modelo base para uso real. Aun asi, resulta util como referencia tecnica de como se comporta la cuantizacion 4-bit MLX sobre un TTS de ~1.479 millones de parametros con soporte para siete idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS denso (no disponible el detalle exacto de la red generadora); incluye codificador de hablante CAM++ para clonacion |
| Parametros totales | 1.479.454.868 (~1,48 mil millones, segun safetensors) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afina (affine), conversion con mlx_audio.convert (mlx-audio 0.6.6) |
| Idiomas soportados | zh, en, de, es, fr, ko, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con `campplus.safetensors` para el codificador de hablante |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo de texto a voz de tipo denso con un codificador de hablante basado en CAM++ para la clonacion de voz. El repositorio es una conversion de pesos, no un entrenamiento nuevo: se ha aplicado cuantizacion afina de 4 bits a los pesos del modelo base LvW-Ming-TTS-0.5B y se ha convertido el codificador CAM++ con el conversor propio de mlx-audio. El modelo base es, a su vez, un fine-tune del que no se detalla en la informacion proporcionada la composicion del dataset ni el numero de tokens de entrenamiento.

Los detalles de entrenamiento y de fine-tuning se remiten a la carpeta `training/` del repositorio, y la calibracion aplicable se describe en `calibration/README.md`, con la herramienta `lvw-calibrate`. No se confirma en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion practica del repositorio es la portabilidad a MLX con cuantizacion 4-bit para ejecucion en Apple Silicon.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en siete idiomas: chino, ingles, aleman, espanol, frances, coreano y japones.
- Clonacion de voz mediante audio de referencia y su transcripcion exacta (`--ref_audio` y `--ref_text`).
- Voces integradas predefinidas (por ejemplo, `US_Emma`).
- Seleccion de idioma de salida mediante `--lang_code` (de, es, fr, ko, ja, entre otros).
- Generacion por linea de comandos con `mlx_audio.tts.generate`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio de entrada distinto al de referencia para clonacion.

## Casos de uso

- Prototipado de TTS en Apple Silicon: permite probar rapidamente un pipeline de sintesis de voz local en un Mac con MLX, sin GPU dedicada, gracias a la cuantizacion 4-bit y al tamano de repositorio de 0,9 GB.
- Evaluacion de cuantizacion: util como caso de estudio de como afecta la cuantizacion 4-bit MLX a la calidad de un TTS, comparando el error medio documentado (9,38% frente al 6,91% del PyTorch de referencia).
- Investigacion sobre clonacion de voz: el codificador CAM++ permite experimentar con voces de referencia en entornos de investigacion, siempre con consentimiento.
- Generacion de audio multilingue para pruebas internas: cubre siete idiomas, util para validar localizaciones antes de comprometerse con un modelo en produccion.
- Docencia y demostraciones: el bajo peso del repositorio facilita su uso en talleres sobre TTS y MLX.
- No se recomienda para atencion al cliente, doblaje comercial ni produccion, dado que la propia model card indica que el modelo base es la opcion mas segura.

## Benchmarks y rendimiento

La model card incluye una evaluacion de la puerta de publicacion y una comprobacion de formato, no benchmarks academicos estandar (MMLU, HumanEval, etc.).

| Metrica | Base | Este modelo | Resultado |
|---|---|---|---|
| Error medio (test reservado) | 6,99% | 7,11% | FAIL (no inferior al base) |
| Fallos de parada | 2/420 | 3/420 | FAIL (mas fallos) |
| Idiomas con empeoramiento > 10% (+0,5 pt) | — | es peor | FAIL |
| Error medio de formato (30 frases en/zh) | 6,91% (PyTorch) | 9,38% | FAIL |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 0,9 GB en 4-bit, por lo que la inferencia cabe holgadamente en memoria unificada de equipos Apple; no se dispone de cifra exacta de pico de memoria.
- Hardware objetivo: Apple Silicon (MLX). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos de consumo Apple (Mac con chip M-series); no se especifican modelos minimos.
- Despliegue: mediante `mlx-audio` (version 0.6.1 o superior; las versiones 0.6.0 y anteriores cargan el modelo pero pronuncian palabras incorrectas) y la CLI `mlx_audio.tts.generate`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LvW-Ming-TTS-0.5B-MLX-4bit (este) | ~1,48 mil millones | no disponible | 7 | MIT | Cuantizado 4-bit MLX; release gate fallido |
| LvW-Ming-TTS-0.5B (base) | no disponible | no disponible | 7 | MIT | Modelo base; recomendado por el autor para uso real |
| Alternativas TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El autor declara que la puerta de publicacion ha fallado: el modelo no supera al base en error medio ni en fallos de parada.
- El espanol empeora mas de un 10% (+0,5 pt) respecto al base, segun la regla de la model card.
- La comprobacion de formato falla: error medio del 9,38% frente al 6,91% del modelo PyTorch en las mismas frases.
- Requiere mlx-audio 0.6.1 o superior; versiones anteriores generan palabras incorrectas.
- Limitaciones de la herramienta: los embeddings de hablante CAM++ no se extraen automaticamente y la normalizacion de texto no esta portada (hay que escribir los numeros como palabras).
- Riesgo de alucinacion y errores de pronunciacion inherentes a un TTS; no se documentan sesgos especificos.
- Uso responsable: la clonacion de voz y las voces integradas son para investigacion y creacion legitima; no suplantar personas sin consentimiento, no enganar y etiquetar el audio sintetico como tal.
- Licencia MIT, que permite uso comercial, pero el autor desaconseja su uso en produccion por los fallos documentados.
- Solo ejecutable en el ecosistema MLX/Apple; no hay soporte CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B-MLX-4bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-Ming-TTS-0.5B
- Libreria mlx-audio: https://github.com/Blaizzy/mlx-audio
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
