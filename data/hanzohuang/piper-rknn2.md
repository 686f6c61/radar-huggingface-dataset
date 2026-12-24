# HanzoHuang/Piper-RKNN2

## Resumen
Piper-RKNN2 es un paquete de 34 voces preentrenadas de Piper, un sistema de sintesis de voz texto-a-habla ligero, convertidas y empaquetadas para ejecutarse en las NPU de los SoC Rockchip RK3576 y RK3588. Cada directorio incluye un encoder en ONNX (que se ejecuta en CPU) y un decoder compilado en formato RKNN (que se ejecuta en la NPU), junto con la configuracion y la model card original de la voz. El repositorio lo mantiene HanzoHuang como parte del proyecto RK Speech.

El modelo resuelve TTS offline en dispositivos embebidos Rockchip, sin depender de la nube: 34 voces con calidad low, medium y high repartidas entre ingles britanico y estadounidense, espanol (Espana y Mexico), frances y chino mandarin. Su relevancia radica en que permite latencia baja y privacidad total en devkits y productos industriales basados en RK3576/RK3588.

Segun la model card, las 34 voces superaron pruebas smoke de sintesis offline en RK3576 generando WAV PCM16 mono no silenciosos desde frases en el idioma nativo. Las dos voces validadas en RK3588 (Amy medium y Huayan medium) incluyen ademas un decoder especifico para RK3588 y rechazan entradas mayores de 2000 caracteres.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Piper (VITS/flow-based TTS); encoder ONNX + decoder RKNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (TTS); limite de entrada de 2000 caracteres en RK3588 |
| Tipos de cuantizacion | no disponible (pesos compilados a RKNN; ONNX en precision original) |
| Idiomas soportados | en (en_GB, en_US), es (es_ES, es_MX), fr (fr_FR), zh (zh_CN) |
| Licencia | no disponible a nivel de repo; licencias especificas por voz en cada directorio |
| Formato de pesos | ONNX (encoder) y RKNN (decoder); WAV PCM16 22050 Hz mono como salida |

## Arquitectura y entrenamiento
Piper es un sistema TTS basado en arquitectura VITS, que combina un encoder de texto, un decoder generativo de audio y un discriminador de entrenamiento adversarial. En este paquete, el encoder se distribuye en formato ONNX y se ejecuta en CPU con dos hilos, mientras que el decoder se ha compilado a RKNN 2.3.2 para ejecutarse en la NPU del SoC Rockchip. La separacion permite que la parte mas costosa (el decoder acustico) se acelere en hardware dedicado y el resto se mantenga portable.

No se proporcionan datos de entrenamiento en la informacion disponible. Las voces provienen de Piper (upstream) y se redistribuyen con sus model cards originales; el repositorio no indica si hubo reentrenamiento, fine-tuning ni procesos de RLHF/DPO. La innovacion tecnica relevante es la compilacion del decoder a RKNN para RK3576 y, en dos casos, tambien para RK3588.

## Capacidades
- Sintesis de voz (TTS) offline en cuatro idiomas: ingles, espanol, frances y chino.
- 34 voces diferentes con calidades low, medium y high.
- Nueve voces multispeaker que aceptan seleccion de hablante por ID (verificadas con speaker ID 1).
- Salida en WAV PCM16 mono a 22050 Hz.
- Ejecucion 100% local en NPU Rockchip, sin dependencia de servicios externos.
- Uso via RK Speech (API y navegador segun la documentacion del proyecto).
- Rechazo automatico de entradas mayores de 2000 caracteres en las voces RK3588 validadas.
- No se mencionan capacidades de clonacion de voz, control emocional ni SSML avanzado.

## Casos de uso
- Asistentes de voz en dispositivos industriales con RK3576/RK3588: el modelo permite emitir respuestas habladas localmente, sin conectividad, con latencia baja al ejecutar el decoder en NPU.
- Sistemas de megafonia y avisos en espacios publicos: las voces en es_ES y es_MX permiten generar anuncios pregrabados o dinamicos en castellano y variante mexicana desde texto.
- Domotica y altavoces inteligentes domesticos: integracion en un devkit Rockchip para notificaciones en ingles, espanol, frances o chino segun el idioma configurado.
- Terminales de atencion al usuario en comercios: voces high (cori, lessac, ljspeech) para respuestas claras en kioscos basados en RK3588.
- Automocion y senaletica: sintesis de mensajes dentro de productos empotrados que requieren ejecucion offline y cumplimiento de privacidad.
- Robots educativos y de acompanamiento: las nueve voces multispeaker permiten alternar timbres en interacciones con diferentes perfiles de usuario.
- Generacion de audio para aplicaciones de accesibilidad: lectura en voz alta de avisos, menus y textos para usuarios con discapacidad visual en dispositivos sin conexion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas reportadas son pruebas smoke: las 34 voces pasaron en RK3576 generando WAV PCM16 mono no silencioso, y Amy y Huayan pasaron en RK3588 con validaciones de arranque, navegador y API, y rechazo de entradas mayores de 2000 caracteres. No se reportan latencias, MOS ni throughput medidos.

## Requisitos de hardware
- SoC destino: Rockchip RK3576 (todas las voces) y RK3588 (voces Amy medium y Huayan medium con decoder especifico).
- NPU Rockchip con runtime RKNN 2.3.2.
- CPU para el encoder ONNX, ejecutado con dos hilos.
- No cabe en GPU convencional: el formato RKNN es especifico de NPU Rockchip; los activos ONNX si podrian usarse fuera, pero el paquete esta orientado a RK.
- Memoria: el repo pesa 1,8 GB con 34 voces; el consumo individual por voz no esta detallado.
- Despliegue recomendado: RK Speech (guia Docker en el repositorio del proyecto), con API y acceso desde navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Idiomas | Hardware destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piper-RKNN2 | TTS ligero (Piper + RKNN) | en, es, fr, zh | RK3576, RK3588 | no disponible (por voz) | Hugging Face, RK Speech |
| Piper (upstream) | TTS ligero (VITS) | multiples | CPU, GPU | MIT (segun el proyecto Piper) | ONNX en repositorios de voces Piper |
| Coqui TTS | TTS generativo | multiples | CPU/GPU | MPL 2.0 y licencias por modelo | Repositorios Coqui |
| VITS original | TTS end-to-end | por dataset | GPU | MIT | GitHub |

Nota: los datos de Piper upstream, Coqui TTS y VITS original no provienen del material proporcionado y deben verificarse en sus respectivas fuentes.

## Limitaciones y advertencias
- La licencia del repositorio no esta declarada; cada voz incluye su propia licencia en su directorio y debe revisarse antes de redistribuir.
- Algunas voces tienen condiciones especificas (por ejemplo, Jenny/Dioco exige referirse a la voz como "Jenny" o "Jenny (Dioco)" en interfaces que generan audio ante acciones del usuario).
- Las pruebas realizadas son smoke tests sin evaluacion perceptiva completa: no hay garantia de calidad subjetiva en produccion.
- Solo dos voces (Amy y Huayan) estan validadas en RK3588; el resto esta validado unicamente en RK3576.
- Limite de entrada de 2000 caracteres aplicado en las voces RK3588 validadas; el comportamiento en otras voces no se especifica.
- Dependencia fuerte de hardware Rockchip; no es un paquete portable a otras plataformas sin reconvertir los decoders.
- No se dispone de informacion sobre sesgos de los datasets de voz originales; deben consultarse las model cards upstream incluidas en cada directorio.
- No se documentan procesos de seguridad, moderacion ni garantia frente a usos indebidos de sintesis de voz.

## Enlaces
- Hugging Face: https://huggingface.co/HanzoHuang/Piper-RKNN2
- Guia Docker de RK Speech: https://github.com/Hanzo-Huang/rk-speech#build-and-publish
- Licencia de la voz Jenny (Dioco): https://huggingface.co/HanzoHuang/Piper-RKNN2/blob/main/en/en_GB/jenny_dioco/medium/LICENSE
- Repositorio del proyecto RK Speech: https://github.com/Hanzo-Huang/rk-speech
