# mmmhusto/Regulus

## Resumen

Regulus es un sistema de síntesis de voz (text-to-speech) de código abierto desarrollado por el usuario mmmhusto, orientado a eslovaco e inglés y diseñado para ejecutarse íntegramente en local, sin claves de API ni tarifas por uso. Se distribuye como un modelo acústico de aproximadamente 42 millones de parámetros junto a un vocoder de unos 18 millones, exportados a ONNX, lo que permite inferencia con `onnxruntime` en CPU de servidor o portátil y con `onnxruntime-web` en el navegador (WebGPU o WebAssembly).

Su propuesta diferencial es doble: por un lado, un frontend de texto para eslovaco que resuelve números, fechas, horas, moneda, porcentajes, abreviaturas, asimilación de sonoridad entre palabras, énfasis, preguntas y pausas, con aproximadamente un 1,3 % de tasa de error de caracteres en frases no vistas; por otro, un pipeline ligero que cabe en dispositivos modestos y soporta streaming oración a oración.

El repositorio agrupa varias revisiones etiquetadas: la línea principal (`main` / `v5.2`) para eslovaco y `v2.1` para inglés, con dos voces inglesas (`en_hifi_92_clean` y `en_dt_0`). La licencia CC BY-SA 4.0 y el enfoque on-device lo hacen relevante para aplicaciones de accesibilidad, lectura en navegador y despliegues sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico con flow-matching (decodificador de 2 pasos en modo rápido) más vocoder; exportado a ONNX |
| Parametros totales | 41.829.514 (metadatos del Hub); la model card indica ~42 M en el modelo acústico y ~18 M en el vocoder |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (síntesis por oración con streaming) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Eslovaco (`sk`) e inglés (`en`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors (también PyTorch para el paquete inglés) |

## Arquitectura y entrenamiento

Regulus combina un modelo acústico basado en flow-matching con un vocoder neuronal. El paquete eslovaco (`tts_slovak`) funciona con `onnxruntime` y depende solo de `numpy`, `onnxruntime` y `soundfile`; el paquete inglés (`tts_english`) se ejecuta en PyTorch y utiliza `g2p_en` para la conversión grafema-fonema. El vocoder por defecto es «Regulus 5», que según el autor es unas 13 veces más rápido que BigVGAN en CPU con una calidad sonora medida casi equivalente, lo que aproximadamente duplica la velocidad global del sistema. Se mantiene la opción `vocoder="bigvgan"` para reproducir las muestras de la versión v5.1.

El frontend de texto eslovaco es una pieza destacada: normaliza números, fechas, horas, dinero y porcentajes con las terminaciones de caso correctas, gestiona abreviaturas, asimilación de sonoridad entre palabras, énfasis, preguntas y pausas, y lee alrededor de 360 nombres extranjeros según la pronunciación eslovaca habitual. En inglés se escriben números, moneda y unidades, y existe un modo rápido en CPU declarado como unas 9 veces más rápido que tiempo real.

Los conjuntos de datos citados en la model card son `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts` y `eustlb/dailytalk`. No se especifican el número total de horas de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz en eslovaco con una voz (`sk_a`, masculina, lectura natural) y en inglés con dos voces (`en_hifi_92_clean`, femenina de estudio, y `en_dt_0`, masculina conversacional).
- Normalización de texto eslovaco avanzada: números, fechas, horas, moneda, porcentajes, abreviaturas, unidades de frecuencia, etiquetas técnicas y nombres extranjeros.
- Normalización de texto en inglés para números, dinero y unidades.
- Streaming oración a oración: permite iniciar la reproducción mientras se genera el resto del texto.
- Ejecución on-device: `onnxruntime` en CPU de servidor o portátil y `onnxruntime-web` en navegador con WebGPU o WebAssembly.
- Modo rápido en CPU para inglés (decodificador de 2 pasos más Vocos), declarado como aproximadamente 9 veces más rápido que tiempo real.
- Salida de audio a 24 kHz, mono, en arrays NumPy float32.
- No se mencionan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de noticias y artículos en eslovaco: el frontend resuelve fechas, horas, cifras y moneda con las terminaciones de caso correctas, de modo que un titular como «Dňa 3. mája o 14:30 prišlo 250 ľudí» se locuta sin postprocesado manual.
- Accesibilidad web en el navegador: con `onnxruntime-web` (WebGPU o WebAssembly) la síntesis ocurre en el dispositivo del usuario, sin enviar texto a servidores externos ni requerir claves de API.
- Asistentes de voz y kioscos offline: el paquete eslovaco (~150 MB en la carpeta `web/`) se descarga una vez y funciona sin conectividad, adecuado para terminales de atención al público o vehículos.
- Audiolibros y contenido largo: el streaming por oraciones permite empezar a reproducir la primera frase mientras se sintetizan las siguientes, reduciendo la latencia percibida en textos extensos.
- Aplicaciones de aprendizaje de idiomas: las dos voces inglesas (una de estudio y otra conversacional) permiten exponer al estudiante a registros distintos, y el modo rápido en CPU facilita la generación de ejercicios en lote.
- Integración en pipelines de servidor: al ejecutarse con `onnxruntime` sobre CPU, puede desplegarse en contenedores sin GPU para generar avisos, notificaciones o resúmenes hablados en eslovaco e inglés.
- Locución de contenido técnico: el frontend eslovaco lee etiquetas como `3D` («tri dé») o `3D-čko` («tri déčko»), unidades de frecuencia y nombres como Zürich, lo que simplifica la locución de material divulgativo.

## Benchmarks y rendimiento

La model card solo aporta métricas declaradas por el autor, sin tabla comparativa formal:

| Metrica | Valor |
|---|---|
| Tasa de error de caracteres en eslovaco (frases no vistas) | ~1,3 % |
| Velocidad del vocoder Regulus 5 frente a BigVGAN en CPU | ~13x más rápido |
| Velocidad global del sistema con Regulus 5 | ~2x más rápido que con BigVGAN |
| Modo rápido en inglés en CPU | ~9x más rápido que tiempo real |

No se han publicado resultados de benchmarks estandarizados (MOS, MCD, WER) en la información disponible.

## Requisitos de hardware

- Modelo acústico (~42 M) más vocoder (~18 M) exportados a ONNX; el tamaño del repositorio completo es de 2,0 GB, pero el paquete eslovaco descarga solo la carpeta `web/` (~150 MB).
- Inferencia en CPU de servidor o portátil mediante `onnxruntime`, sin necesidad de GPU.
- En navegador: `onnxruntime-web` con WebGPU o WebAssembly.
- El paquete inglés usa PyTorch y `g2p_en` (requiere descargar una vez los datos NLTK).
- No se especifican VRAM ni GPU recomendadas; por el tamaño de parámetros, el modelo está pensado para ejecución en CPU.
- Opciones de despliegue: `onnxruntime` (Python), `onnxruntime-web` (navegador) y PyTorch para el paquete inglés. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el modo rápido en inglés se declara ~9x más rápido que tiempo real en CPU; no se dan cifras de latencia absoluta ni de throughput para eslovaco.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, los sistemas TTS neuronales de código abierto habituales (por ejemplo, familias tipo Piper o Coqui TTS) suelen distribuirse en ONNX o PyTorch y cubren decenas de idiomas, pero no se dispone aquí de cifras verificadas para establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Cobertura lingüística limitada a eslovaco e inglés; no hay soporte declarado para otras lenguas.
- Una sola voz en eslovaco (`sk_a`) y dos en inglés, lo que restringe la variedad de locutores.
- La tasa de error de caracteres del ~1,3 % es una métrica declarada por el autor en su model card, no verificada de forma independiente.
- No se documentan sesgos conocidos, pero cualquier modelo entrenado con corpus como FLEURS o Common Voice hereda los sesgos de locutores y dominios de esos datasets.
- Riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de pronunciación incorrecta en nombres propios, siglas o texto fuera de dominio no cubierto por el frontend.
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir bajo la misma licencia las obras derivadas y exige atribución, lo que debe revisarse antes de uso comercial propietario.
- El repositorio agrupa revisiones distintas (`main`/`v5.2` para eslovaco, `v2.1` para inglés) con dependencias diferentes (onnxruntime frente a PyTorch); es necesario fijar la revisión correcta en producción.
- El paquete inglés requiere `g2p_en` y datos NLTK, una dependencia adicional que debe aprovisionarse.
- No se especifican límites de longitud de texto por petición; el streaming es por oraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmhusto/Regulus
- Demo en el navegador (inglés y eslovaco): https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Muestras de audio en eslovaco: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_comparison.wav
- Muestras de audio en inglés (v2.1): https://huggingface.co/mmmhusto/Regulus/resolve/v2.1/samples/story_92.wav
- Datasets citados: https://huggingface.co/datasets/streams-sro/trepal, https://huggingface.co/datasets/vsisik/voice-dataset-lili, https://huggingface.co/datasets/google/fleurs, https://huggingface.co/datasets/sarulab-speech/commonvoice22_sidon, https://huggingface.co/datasets/MikhailT/hifi-tts, https://huggingface.co/datasets/eustlb/dailytalk
