# Lucasgitguy-co/Rumble-2.2-OpenVINO

## Resumen

Rumble-2.2-OpenVINO es la conversión a formato OpenVINO IR del modelo de reconocimiento automático del habla Rumble-2.2, desarrollado por Lucasgitguy-co. El modelo original se construye sobre Reson8/Rumble-2-Flash y emplea una arquitectura de tipo encoder-decoder para transcripción de audio, empaquetada aquí en tres grafos separados (frontend convolucional, encoder y decoder) con pesos en FP16 e INT8. Su propósito es permitir la inferencia sobre hardware Intel (CPU, GPU y NPU) y sobre cualquier CPU soportada por OpenVINO, sin necesidad de GPU dedicada.

La relevancia de esta variante es fundamentalmente de despliegue: al convertir los grafos ONNX a OpenVINO IR y aplicar compresión de pesos con NNCF, el modelo puede ejecutarse en entornos de borde y equipos sin aceleradores NVIDIA. La model card es explícita sobre el alcance: el autor indica que la validación ("gate") del modelo ha fallado y que Rumble-2.2 solo es la mejor opción medida para galés y para suajili en Common Voice, mientras que para el resto de idiomas el modelo original Rumble-2-Flash es igual o mejor.

El repositorio ocupa 1,5 GB e incluye los archivos de procesador y tokenizador junto a los pesos. La decodificación está limitada por una caché KV fija de 512 posiciones, lo que restringe el audio de entrada a locuciones de aproximadamente 25 segundos como máximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (frontend convolucional, encoder y decoder como grafos separados; base qwen3_asr) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | Caché KV fija de 512 posiciones en el decoder (equivale a audio de hasta ~25 segundos) |
| Tipos de cuantizacion | FP16 (raíz del repo) e INT8 asimétrico (carpeta `int8/`, compresión NNCF INT8_ASYM) |
| Idiomas soportados | Detección automática de idioma; evaluación publicada en galés, suajili, neerlandés, alemán, japonés e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (.xml/.bin); grafos de origen ONNX; modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder para reconocimiento del habla, con un frontend convolucional que procesa la señal de audio, un encoder que genera representaciones y un decoder autorregresivo con caché KV. La conversión a OpenVINO se realizó con `ov.convert_model` a partir de los grafos ONNX publicados en Lucasgitguy-co/Rumble-2.2-ONNX, guardando los pesos en FP16. La carpeta `int8/` aplica compresión de pesos mediante NNCF con cuantización asimétrica INT8 sobre encoder y decoder. El script `ov_transcribe.py` incluido construye el mismo prompt que el procesador de Transformers, ejecuta los tres grafos y escribe la caché KV del decoder en su sitio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card remite al modelo base Reson8/Rumble-2-Flash para esos detalles, que no se incluyen en la información proporcionada.

## Capacidades

- Transcripción de voz a texto (ASR) en formato encoder-decoder con decodificación greedy.
- Detección automática de idioma cuando no se especifica el parámetro `--language`.
- Reconocimiento multilingüe; se han publicado resultados para galés, suajili, neerlandés, alemán, japonés (evaluado con CER) e inglés.
- Ejecución sobre CPU, GPU y NPU de Intel mediante OpenVINO, y sobre cualquier CPU soportada por OpenVINO.
- Dos niveles de precisión seleccionables: FP16 para mayor fidelidad e INT8 para menor huella.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción en equipos sin GPU NVIDIA: al ejecutarse como OpenVINO IR sobre CPU, GPU o NPU Intel, permite desplegar ASR en portátiles, mini-PC y estaciones de trabajo convencionales sin acelerador dedicado.
- Procesamiento en el borde (edge): la variante INT8 reduce la huella de pesos y hace viable la transcripción local en dispositivos Intel con NPU, útil en escenarios de privacidad donde el audio no debe salir del equipo.
- Subtitulado de locuciones cortas: con la caché KV de 512 posiciones y el límite de ~25 segundos por fragmento, encaja en pipelines que segmentan audio en clips breves antes de transcribir.
- Transcripción específica en galés: según la model card, Rumble-2.2 es la mejor opción medida para galés, por lo que resulta adecuado para proyectos de transcripción en esa lengua.
- Transcripción en suajili sobre Common Voice: el autor lo señala como el mejor modelo medido para ese corpus, útil para datasets y aplicaciones de esa variedad.
- Integración en aplicaciones de escritorio o servidores Intel existentes: el script `ov_transcribe.py` y los grafos OpenVINO permiten incorporar la transcripción a herramientas ya desplegadas en infraestructura Intel sin rehacer el stack de hardware.
- Evaluación y prototipado rápido de ASR multilingüe: la detección automática de idioma y las dos precisiones disponibles facilitan comparar calidad y rendimiento antes de fijar una configuración de producción.

## Benchmarks y rendimiento

Tasa de error en porcentaje sobre las mismas 20 muestras de test de FLEURS por idioma (semilla 2101), decodificación greedy y idioma indicado. El autor advierte que 20 muestras es una muestra pequeña y que diferencias de uno o dos puntos entre filas son en su mayoría ruido.

| Runtime y archivos | Galés | Suajili | Neerlandés | Alemán | Japonés (CER) | Inglés |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 37,90 | 26,86 | 4,63 | 4,10 | 6,23 | 3,55 |
| OpenVINO FP16 (ov_transcribe.py) | 38,91 | 26,86 | 4,63 | 4,10 | 6,67 | 3,55 |
| OpenVINO INT8 (ov_transcribe.py) | 39,31 | 28,30 | 4,63 | 4,30 | 6,56 | 3,55 |

Según la model card, FP16 se mantiene dentro de aproximadamente un punto del modelo en Transformers sobre estas muestras, e INT8 dentro de 1,5 puntos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Huella del repositorio: 1,5 GB en total, con pesos FP16 en la raíz e INT8 en `int8/`; la variante INT8 reduce el espacio ocupado por los pesos de encoder y decoder.
- VRAM estimada para inferencia: no disponible de forma explícita; al ejecutarse sobre OpenVINO, el consumo depende del dispositivo (CPU con memoria del sistema, GPU o NPU Intel).
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte para GPU y NPU Intel y para cualquier CPU soportada por OpenVINO.
- GPU de consumo: el modelo está pensado para CPU, GPU integrada y NPU Intel, no para GPUs NVIDIA; no se documenta compatibilidad con RTX 4090, A100 o H100.
- Opciones de despliegue: OpenVINO 2026.5 (probado), con el script `ov_transcribe.py` incluido; dependencias `openvino`, `transformers`, `torch` y `librosa`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato / runtime | Idiomas evaluados | Licencia | Notas |
|---|---|---|---|---|
| Rumble-2.2-OpenVINO | OpenVINO IR (FP16/INT8) | Galés, suajili, neerlandés, alemán, japonés, inglés | Apache 2.0 | Variante optimizada para hardware Intel; gate fallido según el autor |
| Rumble-2.2 (Transformers, safetensors) | safetensors / Transformers | Mismos idiomas | Apache 2.0 | Referencia de calidad; mejor opción medida para galés y suajili en Common Voice |
| Rumble-2.1 | no disponible | Suajili (FLEURS) | no disponible | Recomendado por el autor para suajili en FLEURS |
| Rumble-2-Flash (Reson8) | no disponible | no disponible | Apache 2.0 (heredada) | Modelo base; igual o mejor que Rumble-2.2 para idiomas distintos del galés y el suajili |

No se dispone de datos de benchmarks comparativos con modelos de ASR de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que la validación ("gate") del modelo ha fallado: Rumble-2.2 solo es la mejor opción medida para galés y para suajili en Common Voice; para el resto de idiomas, Rumble-2-Flash es igual o mejor.
- Para suajili en FLEURS el autor recomienda usar Rumble-2.1 en lugar de Rumble-2.2.
- El decoder tiene una caché KV fija de 512 posiciones, por lo que solo admite audio de hasta aproximadamente 25 segundos; audios más largos requieren segmentación previa.
- Los resultados publicados se basan en 20 muestras por idioma, una muestra pequeña; el propio autor advierte que diferencias de uno o dos puntos son mayoritariamente ruido.
- La tasa de error en galés es alta (en torno al 38-39 %), lo que limita su uso en producción para ese idioma pese a ser su mejor caso relativo.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma más allá de los evaluados.
- Licencia Apache 2.0, que permite uso comercial; se hereda del modelo Rumble-2.2 y de Reson8/Rumble-2-Flash.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.
- Dependencia de OpenVINO 2026.5 como versión probada; no se garantiza compatibilidad con versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-OpenVINO
- Modelo base Rumble-2.2: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Grafos ONNX de origen: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-ONNX
- Modelo base original Reson8/Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
