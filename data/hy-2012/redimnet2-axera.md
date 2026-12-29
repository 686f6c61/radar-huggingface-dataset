# HY-2012/redimnet2.AXERA

## Resumen

redimnet2.AXERA es una conversión del modelo de verificación de hablante ReDimNet2 (variante B0) al formato nativo de NPU AX650 de AXERA, publicada por el usuario HY-2012. No es un modelo de generación de texto, sino un extractor de embeddings de hablante: recibe una ventana de audio de 3,0 s a 16 kHz y devuelve un vector de 192 dimensiones normalizado en L2 con el que se compara la identidad de dos voces mediante similitud coseno.

El modelo resuelve el problema de ejecutar verificación de hablante en hardware embebido de bajo consumo. Para ello se separa el pipeline en dos partes: el frontend log-mel se calcula en la CPU del host en FP32 (por los rangos dinámicos internos, que rompen la cuantización), y el backbone convolucional con atención y pooling ASTP se ejecuta en la NPU AX650 en modo triple core con cuantización U16/S8.

Su relevancia práctica reside en la latencia: el backbone tarda 4,3 ms en Python y 3,9 ms en C++ sobre la placa, con una fidelidad de embedding respecto a PyTorch FP32 del orden de 0,9977 de coseno medio. El modelo ocupa 3,3 MB y tiene 1,1 M de parámetros, lo que permite desplegar biometría de voz en dispositivos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet (red convolucional con attention, ASTP pooling y capa lineal); backbone en AXMODEL para NPU AX650 |
| Parametros totales | 1,1 M (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de audio de 3,0 s (48 000 muestras a 16 kHz) |
| Tipos de cuantizacion | U16 activaciones / S8 pesos en NPU; log-mel en FP32 en host; ONNX de referencia disponible para conversión |
| Idiomas soportados | zh, en (el modelo aprende probabilidades acústicas de hablante, no texto; los tags indican zh/en) |
| Licencia | MIT |
| Formato de pesos | AXMODEL (NPU AX650), apuntado también como ONNX para conversión; kernels log-mel en binarios propios |

## Arquitectura y entrenamiento

El backbone sigue la familia ReDimNet2 de PalabraAI, en concreto la variante B0, entrenada sobre VoxCeleb2 con ajuste fino de margen grande (*large-margin fine-tuning*). La arquitectura combina capas convolucionales 2D sobre espectrogramas, mecanismos de atención y un pooling ASTP que produce la representación de dimensión fija. La salida es un embedding de 192 dimensiones normalizado en L2.

Sobre esa base, el modelo publicado aplica tres cambios de portabilidad para AX650: `PreEmphasis` con reflect pad convertido en `cat`, `Upsample(nearest)` reemplazado por `repeat_interleave` (el Resize de la NPU solo admite `round_prefer_ceil`) y eliminación de segmentos de silencio puro del conjunto de calibración. Todo se hace preservando la equivalencia bit a bit con el modelo original mediante el toolchain Pulsar2 y las libs `axengine`/`pyaxengine`. No se reportan detalles de composición de dataset más allá de VoxCeleb2 ni el uso de RLHF/DPO, lo que tendría poco sentido en una tarea de clasificación.

## Capacidades

- Extracción de embeddings de hablante (192 dimensiones, L2 normalizados) a partir de audio de 16 kHz mono en float32.
- Verificación de hablante y reconocimiento de hablante mediante similitud coseno.
- Entrada de duración variable: ventana efectiva de 3,0 s, usando las primeras 3 s o replicando audio corto para completar.
- Ejecución en NPU AX650 triple core con cuantización U16/S8.
- SDK en Python (`redimnet2_ax.py`) y C++ (`redimnet2_ax.cpp`) sobre `ax_engine_api`.
- No dispone de tool calling, agentes, visión ni generación de texto; es exclusivamente un extractor de embeddings.

## Casos de uso

- Control de acceso por voz: comparar el embedding extraído del micrófono con el embedding registrado por el usuario y aceptar la coincidencia si la similitud coseno supera un umbral. La latencia de 4,3 ms en NPU hace viable la decisión en tiempo real.
- Desbloqueo de dispositivo embebido (cumplimiento de biometría local): el modelo ocupa 3,3 MB y corre sobre AX650 sin GPU, lo que encaja en dispositivos de borde con restricción de memoria y consumo.
- Deduplicación de audio en repositorios o pipelines de transcripción: agrupar segmentos de audio por hablante y evitar procesar dos veces la misma voz. La comparación coseno es directa y barata.
- Segmentación por hablante en grabaciones de reuniones: calcular embeddings por ventana de 3 s y agrupar por umbral, usando la clase "real diferente" con coseno medio 0,058 como referencia de separación.
- Autenticación en telefonía y centros de atención: verificar la voz del cliente contra una plantilla previamente registrada para reducir fraude. El soporte zh/en en los tags cubre los casos de idioma más frecuentes del modelo original.
- Detección de suplantación en auditoría de medios: comparar la voz de un clip con la de una referencia declarada para advertir de discrepancias antes de publicar.
- Integración en un pipeline de identificación de hablante con base de datos vectorial: almacenar los 192 floats del embedding y buscar el vecino más cercano con un índice ANN (FAISS o similar) para resolver identidad en milisegundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni otros benchmarks de texto; el modelo no hace generación). Los datos de rendimiento publicados son de fidelidad y latencia:

| Metrica | Valor |
|---|---|
| Similitud coseno embedding NPU vs host PyTorch FP32 (15 audios) | min 0,9953 / media 0,9977 / max 0,9989 |
| Coseno medio mismo hablante (sintetico, 6 pares) | 0,945 |
| Coseno medio hablante distinto (sintetico, 9 pares) | 0,680 |
| Coseno medio mismo hablante (real, 3 pares) | 0,789 |
| Coseno medio hablante distinto (real, 33 pares) | 0,058 |
| Latencia backbone NPU (Python axengine, 50 ejec., media) | 4,3 ms |
| Latencia backbone NPU (C++, 100 ejec., media) | 3,9 ms |
| Latencia log-mel host (Python numpy) | 79 ms |
| Latencia log-mel host (C++ -O3) | 144 ms |

## Requisitos de hardware

- NPU: AX650 en modo triple core (NPU3) con runtime `axengine`. No se requiere GPU.
- Memoria: el backbone AXMODEL pesa 3,3 MB; el host necesita además los kernels log-mel (`mel_kernels/`).
- CPU del host: el frontend log-mel en FP32 es la parte dominante del tiempo (79 ms en Python, 144 ms en C++ `-O3`), por lo que conviene optimizarlo con FFT si se busca latencia total menor.
- Despliegue: no aplica vLLM, llama.cpp ni TGI (no es un LLM). El despliegue se realiza con `axengine` en Python y `ax_engine_api` en C++, con scripts `setup.sh` y `run.sh` incluidos.
- Latencia total estimada: aproximadamente 83 ms en Python (log-mel + backbone) o 148 ms en C++, según las cifras publicadas.
- Conversión: requiere un host con torch, onnx, onnxruntime, torchaudio y scipy, más Pulsar2 de AXERA. No se ha descrito un ejecutable sobre CUDA ni en GPU de consumo; no hay opción "solo host" publicada, aunque el ONNX de referencia existe para la conversión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redimnet2.AXERA (este) | 1,1 M | 3,0 s de audio | Embedding de hablante en NPU AX650 | MIT | Hugging Face + GitHub |
| PalabraAI/redimnet2 (B0 upstream) | no disponible | 3,0 s de audio | Mismo backbone en PyTorch | MIT | GitHub upstream |
| WeSpeaker / ECAPA-TDNN (referencia de la documentación) | no disponible | típicamente 1,5–3 s | Embedding de hablante en CPU/GPU | Apache-2.0 (componentes citados) | Librería WeSpeaker |
| Modelos de verificación de hablante basados en transformers (uso de attention) | no disponible | variable | Embedding de hablante con attention | Apache-2.0 (componentes citados) | Librería transformers |

No se dispone de valores de EER/DCF comparativos publicados en la información disponible para completar esta tabla con métricas de verificación.

## Limitaciones y advertencias

- Limitación de interfaz: solo acepta 16 kHz mono en float32; el modelo recorta o duplica audio para ajustarse a la ventana de 3,0 s, con el riesgo de perder información en locuciones más largas.
- Riesgo de huella acústica y biometría: es un modelo de identificación de personas; su uso en producción implica cumplimiento de normativa de protección de datos y consentimiento (RGPD en la UE).
- Sesgo de dominio: el fine-tuning se hizo sobre VoxCeleb2; el comportamiento en dominio distinto (microfonía de telefonía, ruido industrial, acentos no representados) no está documentado y debería validarse antes de usar como verificador con umbral fijo.
- Calibración de umbral: los valores de coseno reportados son de un conjunto pequeño (15 audios de fidelidad, 51 pares de discriminación); los umbrales deben calibrarse con datos propios en lugar de asumir los publicados.
- Sensibilidad a re-muestreo y a silencios: el propio autor reporta que el log-mel pierde precisión si se cuantiza (rango dinámico `clip(1e-8, 1e8)`), y que se han de excluir silencios en la calibración; en producción habrá que replicar ese preprocesado.
- Portabilidad: los pesos están empaquetados como AXMODEL para AX650; para otra plataforma hay que reconvertir desde el upstream o reutilizar el ONNX, sin garantía de que los parches de portabilidad (Concat en lugar de reflect pad, `repeat_interleave` en lugar de nearest) sean equivalentes numéricamente en el nuevo destino.
- Licencia: MIT para el modelo y el código, pero algunos componentes de terceros son Apache-2.0 y ReDimNet tiene MIT/ID R&D según `THIRD_PARTY_LICENSES.md`; conviene revisar ese archivo antes de publicar un binario comercial.
- Ausencia de telemetría de uso: el repositorio figura con 0 descargas y 0 likes al momento de redactar, y no hay población de usuarios que haya validado el port sobre datos reales distintos de los del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HY-2012/redimnet2.AXERA
- Repositorio con código y scripts de conversión: https://github.com/ZY-2012/redimnet2.AXERA
- Upstream de PalabraAI ReDimNet2: https://github.com/PalabraAI/redimnet2 (tag v1.0.0, commit 5294667e806ac3b0f27abc301a114ef132b64b42)
- Paper: https://arxiv.org/abs/2603.11841
- Pulsar2 (herramienta de compilación de AXERA): https://github.com/AXERA-TECH/Pulsar2
- Documentación de Pulsar2: https://pulsar2-docs.readthedocs.io/en/latest/pulsar2/introduction.html
- pyaxengine: https://github.com/AXERA-TECH/pyaxengine
