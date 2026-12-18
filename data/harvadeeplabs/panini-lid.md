# harvadeeplabs/Panini-LID

## Resumen

Panini-LID es un modelo de identificación de idioma hablado (spoken language identification) desarrollado por harvadeeplabs (bajo la marca Asimov Super Intelligence). Su función es determinar en qué idioma se habla en un clip de audio antes de pasarlo a un sistema de reconocimiento automático del habla (ASR), resolviendo el cuello de botella de enrutamiento que supone ejecutar un decodificador multilingüe grande sobre cada audio entrante o elegir mal un modelo monolingüe.

El modelo cubre 99 idiomas de producción (desde `af` hasta `zu`, incluyendo cantonés `yue`) y se distribuye en formatos muy compactos: pesos safetensors de 14,0 MB (fp16 con normas en fp32), un kernel propietario `.asiker` de 13,99 MB y un ONNX autocontenido de 25,6 MB (opset 17). Está diseñado para inferencia en dispositivo (on-device / edge), con tamaño de repositorio de 0,1 GB.

Su relevancia actual radica en que combina una huella mínima con mecanismos de fiabilidad explícitos: enfoque por tasa de sílabas (energía de modulación de amplitud de 3-6 Hz) para descartar música, silencio y tonos de espera, y abstención con umbral de margen (`is_reliable = False` cuando la diferencia entre top-1 y top-2 es inferior a 0,25 o cuando el idioma principal es nórdico). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de audio; no se detalla en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de analisis de 30 s por clip (clips de 5 a 30 s en los benchmarks) |
| Tipos de cuantizacion | fp16 (pesos) / fp32 (normas); ONNX opset 17; kernel `.asiker` |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, be, bg, bn, bs, ca, ceb, ckb, cs, cy, da, de, el, en, es, et, eu, fa, ff, fi, fil, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, ig, is, it, ja, jv, ka, kam, kk, km, kn, ko, ky, lb, lg, ln, lo, lt, luo, lv, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, no, nso, ny, om, or, pa, pl, ps, pt, ro, ru, sd, sk, sl, sn, so, sr, sv, sw, ta, te, tg, th, tr, uk, ur, uz, vi, wo, xh, yo, yue, zh, zu) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (14,0 MB), ONNX (25,6 MB, opset 17), ASIKER v4 `.asiker` (13,99 MB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de extracción de características). Lo que sí se documenta es el pipeline de inferencia: el modelo analiza ventanas candidatas de hasta 30 segundos y las puntúa según la energía de modulación de amplitud en la banda de 3-6 Hz, que corresponde a la tasa de sílabas humanas. Este filtrado previo evita que música, silencio o tonos de espera sesguen la predicción.

El entrenamiento se realizó sobre datos de voz multilingües, aunque no se especifica el número de tokens, horas de audio ni la composición exacta del dataset. Tampoco se menciona el uso de RLHF o DPO, algo esperable en un clasificador. Como innovación destacable, el modelo incorpora abstención con umbral de margen: marca `is_reliable = False` cuando la diferencia entre la probabilidad top-1 y top-2 es inferior a 0,25, o cuando el idioma principal pertenece al grupo nórdico (`no`, `sv`, `da`), permitiendo que el enrutador recurra a un modelo ASR multilingüe como respaldo. La cabeza de clasificación se podó a 99 clases tras eliminar cuatro clases ultra-raras (`ast`, `kea`, `oc`, `umb`).

## Capacidades

- Identificación de idioma hablado en 99 idiomas, incluyendo cantonés (`yue`) y una cobertura amplia de lenguas africanas, sudasiáticas, europeas, CJK y de Oriente Medio.
- Clasificación de audio (`audio-classification`) con salida de idioma, confianza y flag de fiabilidad.
- Enfoque por tasa de sílabas: puntúa ventanas de 30 s por energía de modulación de amplitud de 3-6 Hz para ignorar música, silencio y tonos.
- Abstención con umbral de margen (`is_reliable = False` si `top1_prob - top2_prob < 0,25` o si el idioma principal es nórdico).
- Salida de metadatos de inferencia: `language`, `confidence`, `is_reliable`, `windows_analyzed`.
- Ejecución en dispositivo (on-device / edge) con formatos ligeros: safetensors, ONNX y kernel `.asiker`.
- No se documentan capacidades de generación de texto, visión, tool calling ni razonamiento multi-paso; es un clasificador, no un modelo generativo.

## Casos de uso

- Enrutamiento previo a ASR en pipelines de transcripción: el modelo identifica el idioma de un clip de 5 a 30 s y selecciona el reconocedor monolingüe o multilingüe adecuado, evitando ejecutar un decodificador grande sobre cada audio.
- Atención al cliente multilingüe: en un centro de contacto con llamadas en varios idiomas, Panini-LID clasifica el audio entrante antes de derivarlo al agente o al modelo ASR correspondiente, con abstención automática cuando la confianza es baja.
- Subtitulado y transcripción de archivos multimedia: al procesar grabaciones de entrevistas o podcasts con hablantes de distintos idiomas, el modelo segmenta y etiqueta cada ventana de 30 s para dirigirla al transcriptor correcto.
- Filtrado de audio no vocal: gracias al enfoque por tasa de sílabas (3-6 Hz), el modelo descarta música, silencio y tonos de espera antes de la transcripción, reduciendo falsos positivos en pipelines de producción.
- Aplicaciones de voz en el borde (edge AI): con 14,0 MB en safetensors o 25,6 MB en ONNX, el modelo cabe en dispositivos con recursos limitados (móviles, Raspberry Pi, altavoces inteligentes) para decidir el idioma localmente sin enviar audio a la nube.
- Moderación y análisis de contenido: en plataformas que reciben audio de usuarios, el modelo permite auditar la distribución lingüística y detectar clips en idiomas no soportados por el sistema de transcripción.
- Integración con kernels propietarios: el formato `.asiker` (13,99 MB) permite desplegar el modelo en el runtime ASIKER v4 para entornos con requisitos específicos de rendimiento o portabilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Idiomas | Clips (5-30 s) | Precision LID | Precision de enrutamiento |
|---|---|---|---|---|
| Common Voice | 15 | 7.500 | 0,980 | 0,990 |
| VoxPopuli | 16 | 3.221 | 0,993 | 0,998 |
| Multilingual LibriSpeech | 7 | 2.660 | 0,992 | 0,997 |
| NST (noruego y sueco) | 2 | 1.000 | 0,996 | 1,000 |
| Ingles en cuatro condiciones (LibriSpeech, AMI, CHiME-6, NOTSOFAR-1) | 1 | 1.660 | 0,977 | 0,980 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos de 14,0 MB en fp16 y 25,6 MB en ONNX, la huella de memoria es mínima (del orden de decenas de MB, incluyendo buffers de audio).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer es sobrada y el modelo está pensado para CPU y dispositivos edge.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 4090, RTX 3060, etc.) y también en CPU.
- Opciones de despliegue: Python API (`panini_lid`), PyTorch + Safetensors, ONNX Runtime (>= 1.16, opset 17) y runtime ASIKER v4 con el kernel `.asiker`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, los clasificadores de idioma hablado habituales (por ejemplo, los basados en Whisper o en modelos de la familia SpeechBrain) suelen tener huellas de cientos de MB a varios GB, frente a los 14,0 MB en safetensors de Panini-LID, pero no se dispone de cifras comparativas verificadas para esta ficha.

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| Panini-LID | No disponible (14,0 MB en fp16) | Clips de 5 a 30 s | Apache-2.0 | Hugging Face (harvadeeplabs/Panini-LID) |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el `model-index`).
- No se documenta la arquitectura interna ni el conjunto de entrenamiento, lo que dificulta evaluar sesgos y generalización.
- Abstención explícita en idiomas nórdicos (`no`, `sv`, `da`): el modelo marca `is_reliable = False` cuando el idioma principal pertenece a este grupo, por lo que el enrutador debe prever un respaldo multilingüe.
- Umbral de margen de 0,25: en clips con confianza baja o idiomas cercanos, el modelo se abstiene en lugar de forzar una predicción; esto puede aumentar la tasa de clips sin clasificar.
- Cobertura limitada a 99 idiomas; se eliminaron cuatro clases ultra-raras (`ast`, `kea`, `oc`, `umb`) y no se cubren idiomas fuera de la lista.
- Diseñado para clips de 5 a 30 s; el comportamiento con audios más cortos o más largos no está documentado.
- Es un clasificador de audio, no un modelo generativo: no produce transcripciones ni texto.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los términos del kernel `.asiker` y del runtime ASIKER v4, cuya licencia específica no se detalla en la información disponible.
- Riesgo de confusión entre idiomas cercanos (por ejemplo, variedades nórdicas o lenguas con fonética similar), mitigado parcialmente por la abstención.

## Enlaces

- Hugging Face: https://huggingface.co/harvadeeplabs/Panini-LID
- Repositorio de pesos y documentación: incluido en la model card del enlace anterior (carpetas `weights/`, `assets/`, `languages.json`)
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repos, demos) para este modelo.
