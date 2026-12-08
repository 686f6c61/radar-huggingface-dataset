# loom-ai-org/marblenet-vad-v2-loom

## Resumen

MarbleNet VAD v2 Loom es la exportación al formato GGUF del detector de actividad de voz (VAD) a nivel de trama `nvidia/frame_vad_multilingual_marblenet_v2.0`, desarrollado originalmente por NVIDIA dentro de la familia NeMo. El modelo resuelve un problema muy concreto: dada una señal de audio mono a 16 kHz, devuelve una probabilidad de habla para cada trama de 20 ms, lo que permite segmentar audio en zonas con y sin voz. Su tamaño es extremadamente reducido (111.501 parámetros según safetensors; la model card original cita 91,5K), lo que lo hace apto para ejecución en tiempo real y en entornos con recursos limitados.

La relevancia de esta ficha no está en el modelo en sí, sino en el empaquetado: loom.cpp exporta el modelo como un único GGUF autodescriptivo que incluye las topologías del grafo, el tokenizador (si lo hubiera) y el script controlador, de modo que la inferencia no depende del framework original de NeMo. La librería `loom-py-rt` expone tanto una API de alto nivel (`speech2class.infer` y `speech2class.stream`) como acceso directo al driver embebido.

Es un modelo multilingüe (inglés, español, francés, alemán, ruso y chino) distribuido bajo la NVIDIA Open Model License Agreement. No es un modelo generativo: no produce texto ni razonamiento, sino una curva de probabilidad por trama que el consumidor debe umbralizar y suavizar según su caso de uso (front-end de ASR, grabadora, diarización).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal frame-level para clasificación de audio (MarbleNet, familia NeMo); topología concreta no detallada en la información disponible |
| Parametros totales | 111.501 (safetensors); la model card original cita 91,5K |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa audio en tramas de 20 ms, sin ventana de contexto declarada |
| Tipos de cuantizacion | No disponible (el repo distribuye un único GGUF sin variantes declaradas) |
| Idiomas soportados | en, es, fr, de, ru, zh |
| Licencia | Other (NVIDIA Open Model License Agreement) |
| Formato de pesos | GGUF (`marblenet-vad-v2.gguf`) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/frame_vad_multilingual_marblenet_v2.0`, un detector de actividad de voz a nivel de trama de la familia MarbleNet de NVIDIA NeMo. La salida es una probabilidad de habla por cada trama de 20 ms, empezando en el instante 0 s; `result.times` proporciona el inicio de cada fila. La entrada debe ser audio mono a 16 kHz. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO.

La innovación relevante de esta distribución es el empaquetado: `loom-exporter` genera un GGUF autodescriptivo que transporta el grafo, el tokenizador y el driver de inferencia, y `loom.cpp` ejecuta ese grafo sin depender de NeMo. Los pesos son los originales sin modificar; solo cambia el contenedor. La API de alto nivel aplica el windowing, el muestreo y el ensamblado necesarios, mientras que `model.infer(...)` pasa los argumentos directamente al driver embebido, cuya cabecera documenta cada parámetro aceptado.

## Capacidades

- Detección de actividad de voz a nivel de trama: una probabilidad de habla por cada 20 ms de audio.
- Clasificación binaria por trama con etiquetas `non_speech` y `speech`.
- Inferencia sobre un clip completo en una sola llamada (`speech2class.infer`).
- Inferencia en streaming (`speech2class.stream`), con `push` por fragmentos y `finish` para cerrar; las filas de todos los `push` concatenados equivalen al resultado de una llamada única.
- Soporte multilingüe declarado para seis idiomas: inglés, español, francés, alemán, ruso y chino.
- Acceso al driver embebido para ajustar parámetros no expuestos por la API de alto nivel.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Front-end de ASR: el modelo entrega la curva de probabilidad de habla que un sistema de reconocimiento de voz usa para recortar silencios antes de la transcripción, reduciendo coste computacional y falsos positivos en audio con ruido de fondo.
- Grabación activada por voz: integrado en una aplicación de captura, permite iniciar y detener la grabación cuando la probabilidad de habla supera un umbral configurado, con el suavizado de onset y offset que defina el producto.
- Diarización y segmentación de reuniones: al producir marcas temporales por trama, alimenta pipelines que separan turnos de habla y asignan segmentos a hablantes en grabaciones multilingües.
- Filtrado de audio en llamadas y VoIP: en streaming, con `push` por fragmentos de audio, permite silenciar tramos sin voz en tiempo real con latencia de una trama.
- Transcripción por lotes de archivos largos: la llamada única sobre el clip completo devuelve todas las filas de 20 ms, adecuada para procesar archivos de horas en un job por lotes.
- Preprocesado en dispositivos con recursos limitados: con unos 111K parámetros, el modelo cabe en memoria muy reducida y puede ejecutarse en el borde o en contenedores pequeños sin GPU dedicada.
- Detección multilingüe en centros de contacto: al cubrir seis idiomas, un mismo componente de VAD sirve para grabaciones en inglés, español, francés, alemán, ruso y chino sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras oficiales; con 111.501 parámetros, el peso en precisión completa ronda los 0,4 MB, por lo que la huella de memoria es despreciable frente a la del audio de entrada.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU moderna es sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, con margen amplio en cualquier GPU de consumo actual; también es viable en CPU.
- Opciones de despliegue: `loom-py-rt` (PyPI, extra `[hub]`, versión >= 1.0.0) sobre el motor `loom.cpp`; el GGUF se carga con `loom.Model.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo procesa tramas de 20 ms y el modo streaming devuelve cada fila en cuanto su audio está disponible, pero no se publican cifras de latencia ni de tramas por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| marblenet-vad-v2-loom | 111.501 | No aplica (tramas de 20 ms) | 6 | NVIDIA Open Model License | GGUF |
| nvidia/frame_vad_multilingual_marblenet_v2.0 | 91,5K (según model card) | No aplica | 6 | NVIDIA Open Model License | Pesos NeMo |
| Otros VAD de la familia MarbleNet | No disponible | No aplica | No disponible | No disponible | No disponible |

La comparación se limita al modelo base del que se exporta, ya que la información proporcionada no identifica alternativas de otros autores con datos verificables. No se dispone de cifras de rendimiento comparadas.

## Limitaciones y advertencias

- La salida es una probabilidad por trama, no una decisión: el umbral (0,5 es solo el ejemplo de la model card) y el suavizado quedan a cargo del consumidor, y cada aplicación (ASR, grabadora, diarizador) requiere un comportamiento de onset y offset distinto.
- Una fila por cada 20 ms de entrada; el audio debe ser mono a 16 kHz. Otras frecuencias de muestreo o canales múltiples requieren remuestreo y mezcla previos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de habla, especialmente con ruido, música o habla solapada; no se documentan tasas de error.
- Sesgos conocidos: no se documentan en la información disponible; al ser multilingüe, el rendimiento puede variar entre los seis idiomas declarados.
- Licencia: NVIDIA Open Model License Agreement, heredada del modelo base. Es una licencia "other" que debe leerse antes de distribuir el modelo en un producto; no se detallan aquí sus restricciones de uso comercial.
- El repo tiene un tamaño de 0,0 GB y 45 descargas, con nula tracción comunitaria; no hay evidencia de validación externa del export.
- La topología exacta de la red y las variantes de cuantización no están documentadas; el GGUF distribuido es único.
- Dependencia del ecosistema loom (`loom-py-rt` >= 1.0.0 y `loom.cpp`); no hay soporte declarado en otros runtimes.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/loom-ai-org/marblenet-vad-v2-loom)
- [Modelo base: nvidia/frame_vad_multilingual_marblenet_v2.0](https://huggingface.co/nvidia/frame_vad_multilingual_marblenet_v2.0)
- [Repositorio loom.cpp](https://github.com/loom-ai-org/loom.cpp)
- [Repositorio loom-exporter](https://github.com/loom-ai-org/loom-exporter)
- [Repositorio loom-py](https://github.com/loom-ai-org/loom-py)
- [NVIDIA Open Model License Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license)
