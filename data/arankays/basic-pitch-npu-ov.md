# arankays/basic-pitch-npu-ov

## Resumen

Basic Pitch NPU OV es una conversión a OpenVINO IR del modelo Basic Pitch 0.4.0 de Spotify, presentado originalmente en ICASSP 2022. Basic Pitch es un sistema de transcripción musical automática (audio-to-MIDI) que detecta notas polifónicas a partir de audio en bruto, incluyendo tono, inicio y final de cada nota, y lo hace con un modelo ligero y entrenado de forma instrumental-agnóstica. Este repositorio concreto no es un modelo nuevo, sino un artefacto de despliegue: el autor (arankays) ha convertido el grafo ONNX original (`nmp.onnx`) a formato OpenVINO y lo ha dividido en dos subgrafos para que la parte pesada pueda ejecutarse en la NPU integrada de Intel.

La división es técnica y necesaria: el frontend (transformada CQT y normalización logarítmica) debe correr en CPU porque en fp16, ya sea en NPU o en GPU con precisión por defecto, el logaritmo sufre underflow y produce salidas incorrectas o NaN. El backbone, en cambio, se ejecuta en NPU, GPU o CPU indistintamente. La forma es estática, batch 1 y ventanas de 2 segundos (43.844 muestras a 22.050 Hz) por llamada, con pesos en fp32.

Es relevante para quien quiera integrar transcripción musical en pipelines de audio de baja latencia sobre hardware Intel con NPU (por ejemplo, portátiles Core Ultra), sin depender de GPU dedicada. El modelo base está bajo licencia Apache-2.0 y el repositorio conserva la licencia y copyright originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (Basic Pitch, modelo ICASSP 2022); convertida a OpenVINO IR y dividida en frontend (CQT + log normalizado) y backbone |
| Parametros totales | no disponible (el repositorio solo publica tamanos de fichero: frontend ~39,6 KB bin + 334 KB xml; backbone ~33,9 KB bin + 101 KB xml) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 2 s (43.844 muestras a 22.050 Hz) por llamada, batch 1 |
| Tipos de cuantizacion | fp32 (pesos); el frontend no debe ejecutarse en fp16 por underflow del log |
| Idiomas soportados | no aplica (audio-to-MIDI, independiente del idioma) |
| Licencia | Apache-2.0 (licencia y copyright del proyecto upstream) |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), dos pares: `basic_pitch_frontend` y `basic_pitch_backbone` |

## Arquitectura y entrenamiento

Basic Pitch es una red convolucional que opera sobre una representación CQT del audio. El pipeline original consta de un frontend que calcula la transformada CQT y aplica una normalización logarítmica, y un backbone que produce tres salidas por frame: contorno de tono (`[1,172,264]`), nota (`[1,172,88]`) y onset (`[1,172,88]`). El modelo es instrumental-agnóstico y está pensado para polifonía, con detección simultánea de múltiples notas.

En este repositorio el entrenamiento no se ha modificado: se parte del modelo `nmp.onnx` de Basic Pitch 0.4.0 (Apache-2.0) y se realiza únicamente la conversión a OpenVINO IR y la partición en dos subgrafos. La innovación técnica del artefacto es de despliegue: separar el frontend (sensible a precisión, ejecutado en CPU en fp32) del backbone (ejecutable en NPU en fp16/fp32 según el runtime), manteniendo formas estáticas y batch 1 para maximizar el rendimiento en NPU. No se documentan detalles de dataset, número de tokens ni etapas de RLHF/DPO en la información disponible.

## Capacidades

- Transcripción de audio a MIDI: detección de notas polifónicas con tono, onset y offset.
- Salidas por frame: contorno (`[1,172,264]`), nota (`[1,172,88]`) y onset (`[1,172,88]`), compatibles con `basic_pitch.note_creation` del paquete original.
- Ejecución en NPU de Intel para el backbone, con fallback a GPU o CPU.
- Frontend determinista en CPU en fp32 (obligatorio para evitar underflow).
- Ventana fija de 2 s por llamada; el procesamiento de audio más largo requiere segmentación externa.
- No soporta tool calling, agentes, visión, audio general ni razonamiento multi-paso; es un modelo especializado de transcripción musical.
- Idiomas: no aplica (procesa señal de audio, no texto).

## Casos de uso

- Transcripción musical en tiempo casi real en portátiles con NPU Intel: el backbone tarda 3,8 ms por ventana de 2 s en NPU, lo que permite procesar audio en streaming segmentando en ventanas de 2 s y alimentando `basic_pitch.note_creation` para generar MIDI al vuelo.
- Digitalización de grabaciones monofónicas o polifónicas para edición en DAW: se ejecuta el pipeline por lotes sobre ficheros de audio y se exportan las notas detectadas a MIDI para su posterior edición.
- Anotación automática de datasets musicales: uso como etiquetador preliminar de notas y onsets en corpus de audio, con revisión humana posterior, aprovechando la licencia Apache-2.0.
- Herramientas educativas de teoría musical: detección de notas tocadas por un instrumento para feedback en tiempo real sobre afinación y ritmo, con latencia baja gracias a la NPU.
- Integración en aplicaciones de escritorio con OpenVINO: despliegue en equipos sin GPU dedicada usando la NPU integrada, con el frontend en CPU y el backbone en NPU para repartir carga.
- Preprocesado en pipelines de MIR (music information retrieval): generación de representaciones de notas y onsets que alimenten modelos posteriores de estructura musical o separación de fuentes.
- Prototipado y benchmarking de despliegue en NPU: comparación de latencia NPU vs GPU vs CPU (3,8 / 5,0 / 6,2 ms por ventana) para decidir la asignación de recursos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de latencia y una comprobación de equivalencia funcional:

| Metrica | Valor |
|---|---|
| Latencia backbone en NPU | 3,8 ms por ventana de 2 s |
| Latencia backbone en GPU | 5,0 ms por ventana de 2 s |
| Latencia backbone en CPU | 6,2 ms por ventana de 2 s |
| Equivalencia funcional | Mismo resultado (41 notas) que el modelo completo en CPU sobre un clip de prueba |
| Version de OpenVINO | 2026.5 |

## Requisitos de hardware

- NPU Intel integrada (por ejemplo, familia Core Ultra) para el backbone; el frontend debe ejecutarse en CPU en fp32.
- GPU opcional para el backbone; el frontend sigue requiriendo CPU en fp32 por el underflow del log en fp16.
- CPU sola como opción completa: backbone en 6,2 ms por ventana.
- VRAM/RAM: no disponible; los ficheros del repositorio son de decenas de KB, por lo que la huella es mínima.
- Cabe en cualquier equipo consumer con OpenVINO 2026.5 o superior; no requiere GPU dedicada.
- Despliegue mediante OpenVINO Runtime (Python/C++); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Throughput estimado: con 3,8 ms por ventana de 2 s en NPU, el backbone puede procesar aproximadamente 500 ventanas por segundo en teoría, limitado en la práctica por el frontend en CPU y la segmentación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basic Pitch NPU OV (este repo) | CNN audio-to-MIDI, OpenVINO IR | no disponible | 2 s fijos, batch 1 | Apache-2.0 | Hugging Face (0 descargas, 1 like) |
| Basic Pitch 0.4.0 (Spotify, upstream) | CNN audio-to-MIDI, ONNX | no disponible | ventana configurable | Apache-2.0 | GitHub spotify/basic-pitch |
| Modelos de transcripción musical genéricos (p. ej. MT3, Omnizart) | varios | no disponible | variable | variable | repositorios académicos |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la diferencia principal de este repositorio frente al upstream es el formato OpenVINO y la partición para NPU, no la calidad de transcripción.

## Limitaciones y advertencias

- El frontend no debe ejecutarse en fp16 (NPU o GPU con precisión por defecto): el logaritmo sufre underflow y las salidas son incorrectas o NaN.
- Forma estática y batch 1: no admite audio de duración distinta a 2 s sin segmentación externa.
- Es un artefacto de conversión, no un modelo entrenado desde cero; hereda sesgos y limitaciones del Basic Pitch original (por ejemplo, rendimiento variable según instrumento y polifonía densa).
- Riesgo de errores en la detección de notas en grabaciones ruidosas o con instrumentos fuera de la distribución de entrenamiento; se recomienda validación sobre el dominio concreto.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright y licencia del proyecto upstream.
- Repositorio con 0 descargas y 1 like: poca validación comunitaria; conviene verificar los hashes sha256 publicados antes de desplegar.
- Dependencia de OpenVINO 2026.5 para las latencias reportadas; versiones distintas pueden cambiar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/arankays/basic-pitch-npu-ov
- Repositorio upstream Basic Pitch: https://github.com/spotify/basic-pitch
- Paper Basic Pitch (ICASSP 2022): no disponible en la información proporcionada
- Documentación OpenVINO: no disponible en la información proporcionada
