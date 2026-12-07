# KazumaNaka/sumire-glide-v1

## Resumen

Sumire Glide v1 (`sumire-glide-v1`) es un codificador neuronal de escritura por deslizamiento (glide/swipe) para teclados QWERTY, desarrollado por KazumaNaka dentro del proyecto Sumire (JapaneseKeyboard). Resuelve un problema muy concreto: reconocer trayectorias de deslizamiento en japones romanizado y en ingles con un coste computacional minimo, de forma 100% offline y sin dependencias externas de machine learning. El modelo esta pensado para ejecutarse en C++17 sobre ARM NEON en las builds Lite y F-Droid de la aplicacion Sumire.

La arquitectura es una TCN (red convolucional temporal) bidireccional de 8 capas con convoluciones dilatadas depthwise-separable, puertas GLU y una cabeza espacial espectral basada en DCT 2D que desacopla el modelo de la geometria concreta del teclado. El modelo tiene solo 416.052 parametros de inferencia y se distribuye como binario INT8 por canal de 445 KiB (`sumire_glide_v1.sgm`), con paridad numerica frente a PyTorch de `max_abs_diff = 0.000006` en log-probabilidades.

Es relevante por su eficiencia extrema: 5,70 ms por deslizamiento en japones romanizado (con busqueda beam sobre un modelo de lenguaje de 4-gramas) y 2,49 ms en ingles (con un trie de 190K palabras). Todo el pipeline cabe en movil, sin GPU ni runtime de ML, lo que lo convierte en una pieza interesante para quienes trabajan en IME de bajo consumo y modelos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN 1D bidireccional de 8 capas, dilataciones [1,2,4,8,1,2,4,8], depthwise-separable, C=128, K=5, GLU + cabeza espacial DCT 2D (48 modos, 8x6) |
| Parametros totales | 416.052 de inferencia (427.146 con cabeza auxiliar Kana solo de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo por deslizamiento, sin ventana de contexto de texto) |
| Tipos de cuantizacion | INT8 por canal (binario de produccion); pesos FP32 en safetensors; QAT en la etapa 3 |
| Idiomas soportados | japones (romanizado) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32), binario propietario `SGM1` (INT8), JSON de configuracion |

## Arquitectura y entrenamiento

El codificador procesa 12 caracteristicas cinematicas por fotograma: posicion (x, y), velocidad (vx, vy), aceleracion (ax, ay), modulo de velocidad, coseno y seno del angulo, curvatura, logaritmo del delta de tiempo y progreso. Estas entradas pasan por una TCN de 8 capas con convoluciones dilatadas depthwise-separable y activaciones GLU, que captura dependencias temporales largas con un coste muy reducido. La innovacion principal es la cabeza espacial: en lugar de una clasificacion fija atada a una geometria de teclado, proyecta cada fotograma en 48 modos de frecuencia espacial (DCT-II 2D de 8x6) y calcula el producto escalar con los centros normalizados `[0,1]^2` de las teclas del teclado activo. Esto permite adaptacion zero-shot en menos de 0,05 ms a teclados de 9 teclas, la fila central de 10 teclas de Sumire, modo a una mano y cambios de orientacion o altura.

La salida es un vocabulario CTC de 28 clases (`<blank>`, `a`-`z`, `-`/choonpu `ー`). El entrenamiento consta de tres etapas: una etapa 1 con sintesis de trayectorias, una etapa 2 FP32 y una etapa 3 con Quantization-Aware Training (QAT) que produce el checkpoint final. Los datos combinan deslizamientos humanos reales del dataset `futo-org/swipe.futo.org` (split estricto 80/20 por sesion) y un dataset sintetico japones (`KazumaNaka/sumire-glide-ja-synth`). El sintetizador es un CVAE condicional de Transformer con 673K parametros (`cvae_synthesizer.safetensors`). El modelo de lenguaje de 4-gramas Kana (`.slm`) se aloja por separado por motivos de licencia.

## Capacidades

- Reconocimiento de deslizamiento (swipe) sobre teclado QWERTY para ingles y japones romanizado.
- Decodificacion CTC con busqueda greedy o beam search asistida por modelo de lenguaje.
- Adaptacion zero-shot a distintas geometrias de teclado mediante la cabeza DCT 2D (9 teclas, 10 teclas, una mano, redimensionado).
- Soporte de la fila central de 10 teclas de Sumire, incluyendo la emision de choonpu `ー`.
- Manejo de palabras hibridas romaji/ingles (`make`, `take`, `home`, `code`, `note`) manteniendo la hipotesis japonesa en primer lugar e inyectando candidatos ingleses en Top-3/4.
- Ejecucion 100% offline sin dependencias externas de ML en C++17 / ARM NEON.
- Cuantizacion INT8 por canal con paridad numerica frente a FP32.
- No soporta tool calling, agentes, vision, audio ni generacion de texto libre: es un codificador especializado de trayectorias.

## Casos de uso

- Teclados moviles offline: integrar el binario `.sgm` en un IME Android para reconocer deslizamientos en ingles y japones romanizado sin conexion y sin runtime de ML, gracias a sus 445 KiB y 2,49-5,70 ms por gesto.
- Builds F-Droid y Lite: desplegar en variantes de aplicacion con restricciones estrictas de tamano y dependencias, ya que el modelo no requiere librerias externas de inferencia.
- Dispositivos de gama baja: ofrecer entrada por deslizamiento en telefonos con poca RAM y CPU limitada, donde un modelo de 416K parametros en INT8 es viable en tiempo real.
- Adaptacion a teclados personalizados: usar la cabeza DCT para soportar layouts de 9 o 10 teclas, modo a una mano y cambios de orientacion sin reentrenar, con adaptacion en menos de 0,05 ms.
- Entrada hibrida japones/ingles: gestionar palabras que mezclan romaji e ingles en un mismo flujo de escritura, manteniendo candidatos japoneses y ofreciendo alternativas inglesas.
- Investigacion en modelos de borde: usar el checkpoint FP32 y el sintetizador CVAE como base para experimentos de reconocimiento de gestos con presupuestos de computo minimos.
- Prototipado de IME en otras plataformas: reutilizar los pesos safetensors en PyTorch para validar el pipeline antes de portar el runtime C++17/NEON.

## Benchmarks y rendimiento

Verificacion de sesgo cero hacia el ingles (holdout humano real del 20%, CTC greedy sin LM):

| Pista de evaluacion | Muestras | CER CTC bruto |
|---|---|---|
| Holdout humano real en ingles | 1.500 | 18,73% |
| Holdout invertido en el tiempo (control de idioma desconocido) | 1.500 | 18,51% |
| Prestamos japoneses de Wikipedia real (`tokyo`, `anime`, `ramen`, ...) | 143 | 18,21% |

Benchmark diagnostico de romaji japones (C++17 NEON, `.sgm` + `sumire_kana_v1.slm`):

| Rebanada diagnostica | Muestras | Top-1 | Top-3 |
|---|---|---|---|
| `hatsuon` (`にほん`, `かんたん`, `ぜんぜん`, ...) | 24 | 100,0% | 100,0% |
| `short_particle` (`は`, `が`, `です`, `ます`, ...) | 33 | 97,0% | 100,0% |
| `general_bunsetsu` (`ありがとう`, `きょうは`, `とうきょう`, ...) | 45 | 93,3% | 93,3% |
| `hepburn_kunrei_pairs` (`しごと`/`sigoto`, `つかう`/`tukau`, ...) | 24 | 91,7% | 91,7% |
| `uio_cluster` (`きょう`, `こう`, `きゅう`, `こい`, ...) | 30 | 83,3% | 90,0% |
| `sokuon` (`きって`, `まって`, `ちょっと`, incl. straight-through) | 24 | 79,2% | 100,0% |
| Global (media 5,70 ms/gesto) | 180 | 90,00% | 96,11% |

QWERTY ingles y layout hibrido de 10 teclas de Sumire:

| Benchmark | Resultado |
|---|---|
| Beam search CTC con trie QGIX de 190K palabras en ingles (34 palabras en vocabulario) | 94,1% Top-1 / 100,0% Top-3 (2,49 ms/gesto) |
| Fila central de 10 teclas de Sumire (`a..k, l, ー`), palabras inglesas con `'l'` | 10/10 (100%) |
| Fila central de 10 teclas de Sumire, choonpu `ー` en palabras japonesas | 10/10 emiten `ー` (7/10 Top-1, 9/10 Top-2) |
| Palabras hibridas con solapamiento romaji (`make`, `take`, `home`, `code`, `note`) | 10/10 mantienen japones en #1 e inyectan ingles en Top-3/4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el runtime de produccion (ejecucion en CPU ARM NEON); el binario INT8 ocupa 445 KiB y los pesos FP32 en PyTorch, 1,6 MB.
- GPU recomendadas: no disponible; el modelo esta disenado para CPU movil, no para GPU.
- Cabe en GPU de consumo: si, cualquier GPU puede cargar los pesos FP32 en PyTorch, pero no es el objetivo de despliegue.
- Opciones de despliegue: runtime propio C++17 / ARM NEON (`sumire_glide_v1.sgm`); PyTorch con safetensors para validacion o fine-tuning. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,70 ms por gesto en japones romanizado con beam search sobre el SLM de 4-gramas; 2,49 ms por gesto en ingles con trie de 190K palabras; adaptacion de layout en menos de 0,05 ms.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Las alternativas habituales de reconocimiento de deslizamiento en teclados moviles (por ejemplo, decodificadores estadisticos o modelos neuronales integrados en IME comerciales) no cuentan con especificaciones publicas verificables en esta ficha, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- El modelo solo emite caracteres del vocabulario CTC de 28 clases (`a`-`z`, `-`/`ー`); no genera texto libre ni maneja otros alfabetos.
- Los idiomas soportados son japones romanizado e ingles; no hay soporte declarado para otras lenguas.
- El CER bruto en holdout humano real (18,73%) indica que sin modelo de lenguaje la precision es limitada; el rendimiento reportado en romaji depende del SLM de 4-gramas alojado aparte.
- El modelo de lenguaje `sumire_kana_v1.slm` esta bajo CC BY-SA 4.0 y licencias OSS mixtas, no bajo Apache-2.0; su uso comercial debe revisarse por separado.
- El dataset sintetico japones esta bajo CC BY-SA 4.0, lo que puede afectar a la redistribucion de derivados.
- El binario `.sgm` es un formato propietario (`SGM1`) que requiere el runtime C++17/NEON del proyecto; no es directamente interoperable con otros motores.
- Existe riesgo de confusion en palabras hibridas romaji/ingles y en grupos vocales (`uio_cluster`, 83,3% Top-1) y sokuon (79,2% Top-1).
- No se han publicado datos sobre sesgos demograficos o linguisticos mas alla de los benchmarks citados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KazumaNaka/sumire-glide-v1
- Codigo fuente y runtime C++17/NEON: https://github.com/KazumaProject/sumire-glide
- Dataset sintetico japones y SLM de 4-gramas: https://huggingface.co/datasets/KazumaNaka/sumire-glide-ja-synth
- Repositorio Sumire (JapaneseKeyboard): https://github.com/KazumaProject/JapaneseKeyboard
- PR de integracion en Sumire #1454: https://github.com/KazumaProject/JapaneseKeyboard/pull/1454
- PR de integracion en Sumire #1455: https://github.com/KazumaProject/JapaneseKeyboard/pull/1455
- Dataset de deslizamientos humanos: dataset `futo-org/swipe.futo.org` (referenciado en la model card; no se proporciona URL directa)
