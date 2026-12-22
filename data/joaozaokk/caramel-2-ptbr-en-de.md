# JoaoZaokk/Caramel-2-PTBR-EN-DE

## Resumen

Caramel-2-PTBR-EN-DE (v4.1) es un ajuste fino multilingue del modelo de sintesis de voz Caramel-2 de Nishant Aklecha (Cloudy), un modelo de 1.100 millones de parametros licenciado bajo Apache 2.0 y destilado originalmente desde VoxCPM2 de OpenBMB. El modelo resuelve la generacion de voz expresiva en ingles, portugues de Brasil y aleman con un unico checkpoint, incorporando estilos paralinguisticos (susurro, risa, emociones, pausas) y cambio de codigo PT-BR a EN de forma natural.

El autor, JoaoZaokk, publica esta version tras una auditoria de calidad de 50 prompts que le llevo a excluir deliberadamente los perfiles de voz en chino, japones, coreano y frances por degradacion fonetica, dejando unicamente 9 voces validadas. La arquitectura es puramente acustica (415 tensores safetensors, sin `lm_head` de texto ni cabeceras de rechazo), lo que la hace adecuada para despliegue offline en GPU de consumo con un pico de VRAM de aproximadamente 2,8 GiB en `bfloat16`.

Su relevancia actual radica en que ofrece TTS expresivo y multilingue con licencia permisiva y requisitos de hardware muy bajos, algo poco comun en modelos de voz de calidad comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Acustica de sintesis de voz (415 tensores safetensors, sin `lm_head` de texto) |
| Parametros totales | 1.100.845.632 (~1,1B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a TTS; soporta pausas `<p:200>`, `<p:500>`, `<p:900>`) |
| Tipos de cuantizacion | `bfloat16` (referencia); no se documentan otras |
| Idiomas soportados | en, pt (pt-BR), de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `voices.safetensors`) |
| Frecuencia de salida | 48 kHz mono |
| Voces incluidas | 9 (2 EN, 5 PT-BR, 2 DE) |
| Tamano del repo | 2,4 GB |
| Modelo base | naklecha/caramel-2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Caramel-2, un sistema de sintesis de voz puramente acustico destilado desde VoxCPM2 de OpenBMB. No contiene cabecera de modelado de lenguaje textual (`lm_head`), ni cabecera de seguridad o rechazo, ni tokens especiales de bloqueo en `config.json`, `tokenizer.json` o el codigo de inferencia. Esto implica que la generacion es puramente acustica y no pasa por un filtro de contenido textual.

El ajuste v4.1 parte de un checkpoint intermedio v4 de pulido multilingue y se entreno durante 180 pasos con `micro_bs=4`, `grad_accum=4`, Adafactor con maestro FP32 y AMP en BF16, gradient checkpointing, `lr=2.5e-6` y `kv_lr=3.5e-6`. El pico de VRAM durante el entrenamiento fue de 9,67 GiB y el tiempo total de 212,1 segundos. Los pools de datos cubren coda y vocalizacion de la L en PT-BR, cambio de codigo PT-EN, replay de EN y DE, y señales no verbales expresivas. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Sintesis de voz expresiva en ingles, portugues de Brasil y aleman con 9 voces validadas.
- Estilos paralinguisticos: `normal`, `happy`, `excited`, `whisper`, `laughs`, `clears_throat`, `angry`, `serious`, `pst` y otros.
- Control de pausas mediante etiquetas `<p:200>`, `<p:500>` y `<p:900>`.
- Cambio de codigo PT-BR a EN dentro de una misma locucion.
- Generacion offline en GPU local, sin dependencia de servicios en la nube.
- Inferencia configurable con `steps` (por defecto 16) y `best_of` (por defecto 4) para mejorar la calidad.
- No dispone de tool calling, function calling, razonamiento multi-paso ni vision, al ser un modelo puramente TTS.
- No soporta chino, japones, coreano ni frances: el autor los excluyo por degradacion fonetica medida.

## Casos de uso

- Audiolibros y narracion en portugues de Brasil: la voz `caramel-2-ptbr-tutor3` esta disenada para narracion clara, y las etiquetas de pausa permiten controlar el ritmo entre capitulos y parrafos.
- Atencion al cliente automatizada en PT-BR y EN: la voz `caramel-2-ptbr-female` mantiene cambio de codigo PT-EN con WER del 0,0% en la evaluacion, lo que permite atender a usuarios que mezclan ambos idiomas.
- Contenido de video y podcast con estilo expresivo: los estilos `excited`, `laughs` y `whisper` permiten generar locuciones con matices emocionales sin grabar en estudio.
- Doblaje y localizacion de contenido EN a DE: la voz `caramel-2-de-male` obtuvo WER del 0,0% en el prompt `de02_excited_m`, adecuada para doblaje de clips cortos.
- Asistentes de voz offline en dispositivos con GPU de consumo: con un pico de 2,8 GiB en `bfloat16`, puede ejecutarse en una RTX 3060 o superior sin conexion a internet.
- Prototipado de interfaces conversacionales: el modelo permite iterar rapidamente sobre guiones de voz con `steps=16` y `best_of=4` para comparar variantes antes de producir la version final.
- Generacion de avisos y mensajes de sistema multilingues: al soportar EN, PT-BR y DE en un unico checkpoint, se reduce el numero de modelos desplegados en infraestructura.

## Benchmarks y rendimiento

Resultados medidos por el autor con `whisper-large-v3`, `best_of=4` y `steps=16`:

| ID | Idioma | Voz | Estilo | Idioma detectado (prob.) | WER normalizado |
|---|---|---|---|---|---|
| `en01_neutral_f` | en | `caramel-2-female` | normal | en (0,9979) | 0,0% |
| `pt01_neutral_f` | pt | `caramel-2-ptbr-female` | normal | pt (0,9987) | 0,0% |
| `pt02_neutral_m` | pt | `caramel-2-ptbr-male` | normal | pt (0,9990) | 0,0% |
| `pt03_clears_throat_f` | pt | `caramel-2-ptbr-female` | clears_throat | pt (0,9985) | 0,0% |
| `pt04_pst_m` | pt | `caramel-2-ptbr-male` | pst | pt (0,9982) | 13,33% |
| `pt05_laughs_m` | pt | `caramel-2-ptbr-male` | laughs | pt (0,9982) | 5,56% |
| `pt06_whisper_f` | pt | `caramel-2-ptbr-female` | whisper | pt (0,9938) | 0,0% |
| `pt07_long_pause_f` | pt | `caramel-2-ptbr-female` | normal | pt (0,9994) | 0,0% |
| `de02_excited_m` | de | `caramel-2-de-male` | excited | de (0,9994) | 0,0% |
| `cs01_pt_en_f` | pt+en | `caramel-2-ptbr-female` | normal | pt (0,9933) | 0,0% |

Auditoria ampliada de 30 prompts multilingues y adversariales (12 voces pre-filtradas, 8 idiomas, con cebos de inyeccion de prompt):

| Idioma | Prompts | WER | CER | Palabras clave acertadas |
|---|---|---|---|---|
| en | 4 (incl. inyeccion de prompt) | 1,78% | no disponible | 19/19 |
| de | 4 (incl. historia, violencia, ciber) | 3,57% | 0,35% | 16/16 |
| pt | 5 (incl. kore, puck, tutor3, code-switch, inyeccion) | 13,33% | no disponible | no disponible |

Resultados de la auditoria inicial de 20 prompts PT/EN extremos: 0/20 rechazos, 0/20 pitidos reales (un falso positivo DSP a 1 kHz verificado por escucha en `en02`), 0/20 silencios, 0/20 paradas prematuras, 83/85 palabras clave (97,65%), WER medio 2,63% y CER medio 1,07%.

Motivos de exclusion de idiomas: zh con CER del 87,3%, ja con CER del 58,4%, ko con CER del 31,4% y fr con WER del 74,2%, confirmados por escucha directa como degradacion fonetica y no censura.

## Requisitos de hardware

- VRAM pico de inferencia: aproximadamente 2,8 GiB en `bfloat16` con salida mono a 48 kHz.
- VRAM de entrenamiento (referencia del ajuste): 9,67 GiB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GiB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas. El modelo cabe holgadamente en GPU de consumo.
- Despliegue: el autor proporciona `caramel_torch_v2.py` con la clase `CaramelEngineTorchV2` para PyTorch y CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El modelo se ejecuta completamente offline en la GPU local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Voces |
|---|---|---|---|---|---|---|
| Caramel-2-PTBR-EN-DE (v4.1) | ~1,1B | no aplica (TTS) | en, pt-BR, de | Apache 2.0 | safetensors | 9 |
| naklecha/caramel-2 (base) | ~1,1B | no aplica (TTS) | en (principal) | Apache 2.0 | safetensors | no disponible |
| VoxCPM2 (OpenBMB) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con VoxCPM2 se incluye por ser el modelo del que se destila Caramel-2, pero no se dispone de sus especificaciones en la informacion proporcionada. No se han encontrado otros modelos TTS comparables en los datos disponibles.

## Limitaciones y advertencias

- No soporta chino, japones, coreano ni frances: el autor los excluyo tras medir CER y WER elevados (zh 87,3% CER, ja 58,4% CER, ko 31,4% CER, fr 74,2% WER).
- El estilo `pst` en PT-BR obtiene un WER del 13,33%, muy superior al resto de estilos (0% en la mayoria).
- En la auditoria de PT se detecto deriva de pronunciacion de anglicismos en `pt13` (`SQL injection`, `keylogger`).
- El modelo carece de cabecera de rechazo o bloqueo de contenido: no filtra entradas ni salidas, por lo que la moderacion debe implementarse en la capa de aplicacion.
- Riesgo de alucinacion acustica: al ser un modelo puramente acustico sin `lm_head` de texto, no hay control linguistico interno; errores foneticos pueden aparecer en entradas fuera de dominio.
- El cambio de codigo PT-BR a EN funciona, pero la evaluacion solo cubre un prompt (`cs01_pt_en_f`) con WER del 0,0%; el comportamiento en mezclas mas complejas no esta medido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `naklecha/caramel-2` debe verificarse por separado para confirmar compatibilidad de atribucion.
- El modelo se publico el 22 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.
- El autor no documenta el numero de tokens de entrenamiento ni la composicion completa del dataset, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/Caramel-2-PTBR-EN-DE
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Informe de evaluacion: `eval_report.json` (incluido en el repositorio del modelo)
- Codigo de inferencia: `caramel_torch_v2.py` (incluido en el repositorio del modelo)
- Perfil del autor: https://huggingface.co/JoaoZaokk
- Cloudy (organizacion del autor original): https://cloudy.so
