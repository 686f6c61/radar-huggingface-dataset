# icetomoyo/kbertvits-v3-4spk

## Resumen

`kbertvits-v3-4spk` es un modelo de texto a voz (TTS) no autorregresivo, bilingue chino-ingles, desarrollado por el usuario icetomoyo y publicado en Hugging Face el 21 de diciembre de 2026. Su propuesta principal es ofrecer sintesis de voz de 24 kHz con calidad util para produccion en un paquete de solo 110,85 millones de parametros y 144,77 MiB en formato ONNX, pensado para ejecutarse con un runtime de Node.js sin dependencias de Python.

El modelo resuelve el problema del despliegue de TTS neural en entornos de escritorio y aplicaciones Electron, donde la ausencia de Python y la necesidad de baja latencia suponen restricciones fuertes. La version v3.1 incorpora un predictor de duraciones a nivel de frase completa que gestiona de forma nativa las pausas entre oraciones, la respiracion y los saltos de linea o parrafo, algo que la version v3.0 resolvia con un predictor Conv1d mas limitado.

La relevancia actual del modelo reside en su combinacion de tamano reducido, licencia MPL-2.0, soporte de code-switching zh-en y cifras de rendimiento declaradas en CPU (2,2x tiempo real), iGPU Intel (4,0x) y GPU NVIDIA RTX 5080 con DirectML (hasta 35x). Incluye cuatro voces integradas (`kbot_lin`, `kbot_mio`, `kbot_chen` y `kbot_su`) y requiere `@kbertvits/runtime >= 0.1.3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No autorregresiva: ModernBERT-CJE-tiny + transformer RoPE de 2 capas para prediccion de prosodia y duraciones + OT-CFM (flow matching) en 10 pasos + vocoder HiFTNet (Fun-CosyVoice3, Apache-2.0) |
| Parametros totales | 110,85 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la ventana se define en frames de audio; el runtime usa buckets de 320 frames en DirectML) |
| Tipos de cuantizacion | ONNX (INE / cuantizacion discreta); no se detallan variantes int8 o fp16 en la informacion disponible |
| Idiomas soportados | Chino mandarin (`zh`), ingles (`en`) y mezcla zh-en (code-switching) |
| Licencia | MPL-2.0 |
| Formato de pesos | ONNX (bundle offline de 144,77 MiB) |

## Arquitectura y entrenamiento

El pipeline es completamente no autorregresivo. El texto se procesa con un codificador ModernBERT-CJE-tiny que genera representaciones contextuales sensibles a la puntuacion. Sobre ellas actua un transformer RoPE de dos capas que predice la prosodia y las duraciones de la frase completa, lo que permite modelar pausas jerarquicas (niveles `SP` y `;`), respiracion entre oraciones y cortes por salto de linea o parrafo. A continuacion, un modulo OT-CFM de flow matching genera el espectrograma en 10 pasos, que se decodifica a audio de 24 kHz mediante el vocoder HiFTNet derivado de Fun-CosyVoice3 (licenciado Apache-2.0).

El model card indica entrenamiento con multiples oraciones por muestra y features de puntuacion contextuales de ModernBERT, pero no detalla el numero de horas de audio, la composicion del dataset, el proceso de anotacion ni si se empleo algun ajuste por preferencia o recompensa. Tampoco se especifica el hardware de entrenamiento ni el numero de tokens de texto procesados. La innovacion tecnica destacable es el predictor de duraciones Transformer por frase completa, que sustituyo al predictor Conv1d de la version v3.0 y permite detectar silencios naturales de forma implicita (en la comparativa del propio card, la misma frase de tres oraciones pasa de 5,36 s en v3.0 a 6,04 s en v3.1, con 0,68 s adicionales de respiracion).

## Capacidades

- Sintesis de voz de 24 kHz con cuatro voces comerciales integradas: `kbot_lin` (Lin), `kbot_mio` (Mio), `kbot_chen` (Chen) y `kbot_su` (Su).
- Generacion bilingue chino-ingles con soporte nativo de code-switching en una misma oracion.
- Control de prosodia multi-oracion: pausas tras puntuacion tipo `SP` y `;`, respiracion natural y pausas distintas para salto de linea simple y doble.
- Inferencia no autorregresiva que reduce la latencia y eliminaba la deriva acumulativa tipica de los modelos AR.
- Ejecucion en runtime de Node.js sin Python (`@kbertvits/runtime >= 0.1.3`) y CLI incluida (`node runtime/cli.mjs`).
- Aceleracion por proveedor con DirectML en Windows (GPU NVIDIA e iGPU Intel) y ejecucion en CPU en Windows, Linux aarch64 y macOS Apple Silicon.
- Inferencia determinista con control de semilla, lo que permite reproducir muestras identicas.
- No se declaran capacidades de clonacion de voz a partir de audio de referencia, vision, audio de entrada ni tool calling.

## Casos de uso

- Aplicaciones de escritorio Electron: el modelo se distribuye como bundle ONNX de 144,77 MiB y se ejecuta en un proceso Node.js, por lo que un cliente Electron puede incorporar TTS offline sin empaquetar Python ni requerir red.
- Asistentes locales con contenido sensible: al no enviarse texto a servicios en la nube, encaja en asistentes para entornos con requisitos de confidencialidad, con latencia de 169-176 ms por oracion en RTX 5080 con DirectML.
- Lectura de notificaciones y avisos en tiempo real: un RTF de 0,029 en GPU y de 0,25 en iGPU Intel permite hablar avisos breves dentro de un bucle de interfaz sin bloquear el hilo de render.
- Narracion de contenido en chino e ingles en un mismo texto: el soporte de code-switching evita concatenar dos motores TTS y mantiene una prosodia coherente en documentos tecnologicos o articulos con terminos en ingles.
- Lectura de documentos con jerarquia: el modelo interpreta saltos de linea (listas) y lineas vacias (parrafos), lo que resulta util para leer correos, changelogs o informes estructurados.
- Servidores Linux aarch64 o Raspberry Pi: con 2,8x tiempo real en un contenedor de 6 vCPU sobre aarch64, es viable para agentes de voz en dispositivos de bajo consumo.
- Scripts y automatizacion en Node.js: un script puede sintetizar varios clips en lote desde una CI de generacion de contenido sin instalar PyTorch ni descargar modelos de varios gigabytes.
- Educacion de idiomas: la conmutacion zh-en permite generar ejercicios con frases mixtas y comparar prosodia entre dos voces distintas (dos hablantes) manteniendo el mismo contenido.

## Benchmarks y rendimiento

El model card publica metricas de rendimiento y de calidad objetiva, pero no resultados de benchmarks de calidad subjetiva de voz (MOS) ni de evaluacion linguistica. Las cifras disponibles son:

| Metrica | Valor |
|---|---|
| Parametros | 110,85 M |
| Tamano del bundle | 144,77 MiB (ONNX offline) |
| RTF en RTX 5080 (DirectML) | 0,029 (35x tiempo real) |
| RTF en iGPU Intel (DirectML) | 0,250 (4,0x tiempo real) |
| RTF en Linux aarch64 (CPU 6T, Colima Docker) | 0,363 (2,8x tiempo real) |
| RTF en macOS Apple M2 Max (CPU 6T) | 0,386 (2,6x tiempo real) |
| RTF en Core Ultra 7 270K (CPU 6T) | 0,469 (2,1x tiempo real) |
| Latencia por oracion en RTX 5080 | 169-176 ms (bucket de 320 frames) |
| Calidad objective (Mel-L1 delta frente a v3.0) | 0,0155 |
| Diferencia de duracion (frames) | 0,0 |

Comparativa declarada en el propio card frente a MOSS-TTS-Nano-INT8 (375,93 MiB, autorregresivo), misma maquina y 4 hilos de CPU:

| Prompt | KBertViTs v3 (no AR) | MOSS-TTS-Nano-INT8 (AR) |
|---|---|---|
| Caso 1: asistente zh | 204 ms en RTX 5080 DML · 3,27 s en CPU 4 hilos · 5,74 s de audio | 5,59 s en CPU · 9,04 s de audio (57% mas lento) |
| Caso 2: tech mix zh-en | 759 ms en RTX 5080 DML (512 frames) · 4,35 s en CPU 4 hilos | 5,82 s en CPU · 8,96 s de audio |

Nota: las cifras son las publicadas por el autor; no se han localizado evaluaciones independientes ni MOS. El esquema de buckets de 320 frames en DirectML implica que el RTF mejora a medida que la frase se acerca a los 6,40 s, por lo que las frases muy cortas presentan un rendimiento relativo peor.

## Requisitos de hardware

- VRAM estimada: el bundle es de 144,77 MiB; con overhead de runtime se espera un consumo bajo, pero no se publica cifra exacta de VRAM. Consultar la documentacion del runtime para el pico en GPU.
- GPU compatibles segun resultados publicados: NVIDIA RTX 5080 via DirectML (35x tiempo real) e iGPU Intel (4,0x). Otros modelos NVIDIA no se han probado en el card.
- GPU de consumo: el modelo cabe en cualquier GPU consumer moderna gracias a su tamano; no se indica soporte de CUDA nativo, de modo que la ruta soportada es DirectML (Windows) o CPU.
- CPU: funciona en Core Ultra 7 270K (2,1x), Apple M2 Max (2,6x) y aarch64 con 6 vCPU (2,8x). Con 4 hilos en CPU se obtienen 3,27 s para el Caso 1.
- Despliegue: `@kbertvits/runtime >= 0.1.3` sobre Node.js; CLI `node runtime/cli.mjs`. No se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son relevantes para un TTS ONNX.
- Latencia y throughput: 169-176 ms por oracion en RTX 5080 y 636-2.431 ms por oracion en Apple M2 Max; el tiempo de carga varia de 662 ms (M2 Max) a 2,50 s (iGPU Intel) y el warmup de 109 ms a 7,60 s segun plataforma.
- Hardware minimo razonable: cualquier maquina con CPU de 4 o mas hilos, dado que incluso en CPU se mantiene por encima del tiempo real, aunque con menos margen que en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Idiomas | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| KBertViTs v3.1 (`icetomoyo/kbertvits-v3-4spk`) | TTS no AR (ModernBERT + OT-CFM + HiFTNet) | 110,85 M / 144,77 MiB ONNX | zh, en, zh-en | MPL-2.0 | 2,2x CPU · 4x iGPU · hasta 35x RTX 5080 |
| MOSS-TTS-Nano-INT8 | TTS autorregresivo | 375,93 MiB | No disponible en la informacion | No disponible en la informacion | 5,59-5,82 s en CPU 4 hilos (mas lento que KBertViTs) |
| KBertViTs v3.0 | TTS no AR con predictor Conv1d | Mismo marco metrico que v3.1 (no se detalla) | zh, en | MPL-2.0 | Mejor en CPU no declarado; genera 5,36 s donde v3.1 genera 6,04 s |
| Fun-CosyVoice3 (vocoder HiFTNet) | Vocoder de referencia | No disponible | No disponible | Apache-2.0 | Usado como componente de este modelo |

No se dispone de benchmarks frente a otros sistemas TTS open source como Kokoro, Piper o XTTS en la informacion proporcionada, por lo que no se puede valorar comparativamente.

## Limitaciones y advertencias

- No se han publicado evaluaciones subjetivas de calidad (MOS) ni pruebas independientes; las cifras de calidad del card (Mel-L1 y diferencia de frames) son internas y comparan solo contra versiones previas del propio modelo.
- Solo soporta chino e ingles; no hay cobertura de castellano ni de otras lenguas.
- Las cuatro voces integradas son fijas; no se anuncia clonacion zero-shot ni ajuste de timbre por referencia de audio.
- Riesgo de alucinacion acustica y de prosodia incorrecta en textos con puntuacion atipica, abreviaturas, cifras o nombres propios; no se documenta manejo de normalizacion de texto.
- El uso de DirectML implica que el rendimiento en GPU solo esta validado en Windows; en Linux no hay ruta GPU publicada.
- La licencia MPL-2.0 permite uso comercial, pero obliga a distribuir las modificaciones de los archivos cubiertos bajo la misma licencia y a conservar los avisos de copyright; el vocoder HiFTNet es Apache-2.0 y el resto de componentes tiene su propia licencia.
- El runtime mayor que hay que instalar (`@kbertvits/runtime >= 0.1.3`) es una dependencia externa en Node.js; la version del runtime debe coincidir con la del modelo o puede fallar la carga.
- No hay informacion sobre sesgos linguisticos, sesgo de genero en las voces ni el origen etico de los datos de entrenamiento de las voces.
- El numero de descargas (47) y likes (0) indica una adopcion muy temprana; no se ha contrastado la robustez del modelo en produccion.
- El modelo no cubre tareas de razonamiento, codigo ni vision, por lo que no debe emplearse fuera de la sintesis de voz.

## Enlaces

- Hugging Face: https://huggingface.co/icetomoyo/kbertvits-v3-4spk
- GitHub: https://github.com/icetomoyo/KBertViTs
- ModelScope: https://modelscope.cn/models/icetomoyo/kbertvits-v3-4spk
- Muestras de audio del card: `samples/kbot_lin_mix_pr.wav`, `samples/kbot_mio_warm.wav`, `samples/kbot_chen_en.wav`, `samples/kbot_su_lively.wav`, `samples/kbot_lin_multiline.wav`, `samples/prosody_v3_1_lin.wav`, `samples/prosody_v3_0_lin.wav`, `samples/ab_01_zh_kbertvits.wav`, `samples/ab_01_zh_moss_nano.wav`, `samples/ab_02_mix_kbertvits.wav`, `samples/ab_02_mix_moss_nano.wav`
- Paper o publicacion tecnica: no disponible
