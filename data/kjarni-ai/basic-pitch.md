# kjarni-ai/basic-pitch

## Resumen

Basic Pitch es un modelo de transcripcion musical automatica (audio a MIDI) desarrollado originalmente por Spotify AB y publicado en ICASSP 2022. Detecta que notas estan sonando en una grabacion para cada una de las 88 teclas de piano (MIDI 21 a 108), produciendo probabilidades de nota, de inicio de nota (onset) y contornos de tono en tercios de semitono. El modelo es muy pequeno: aproximadamente 36.000 pesos, lo que lo hace apto para inferencia en tiempo real incluso en navegador.

Esta ficha corresponde a la copia redistribuida por kjarni-ai para su ecosistema Kjarni, que la integra en la crate de Rust `kjarni-models` y en el paquete de navegador `kjarni-wasm`. Los pesos son identicos byte a byte al modelo original de Spotify (`nmp.onnx`), con una version equivalente en `model.safetensors` que contiene los mismos 102 tensores bajo los nombres de ONNX. La licencia es Apache-2.0, igual que el original.

Su relevancia actual radica en que permite transcripcion polifonica de piano offline, con latencia de 10 frames (aproximadamente 116 ms) y un peso de solo 155 KB en safetensors, lo que facilita su despliegue en dispositivos con recursos muy limitados y en aplicaciones web sin backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para transcripcion de audio (Basic Pitch, ICASSP 2022); no disponible el detalle exacto de capas en la informacion proporcionada |
| Parametros totales | 36.037 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrada de 43.844 muestras a 22.050 Hz mono, que produce 172 frames de salida |
| Tipos de cuantizacion | No disponible (el modelo es tan pequeno que no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de audio); no disponible |
| Licencia | Apache-2.0 (Copyright 2022 Spotify AB) |
| Formato de pesos | ONNX (`nmp.onnx`) y safetensors (`model.safetensors`, 102 tensores) |

## Arquitectura y entrenamiento

Basic Pitch es una red neuronal disenada para transcripcion musical polifonica, presentada por Spotify en ICASSP 2022. La informacion disponible no detalla la arquitectura interna (numero de capas, canales o bloques convolucionales) ni los datos de entrenamiento (numero de horas de audio, composicion del dataset, uso de RLHF o tecnicas equivalentes). Lo que si se documenta es la interfaz de entrada y salida: entrada de audio mono a 22.050 Hz en ventanas de 43.844 muestras, que generan 172 frames de salida con probabilidades de nota y onset para 88 teclas de piano y 264 bins de contorno de tono.

La innovacion tecnica destacable es su eficiencia: con solo 36.037 pesos, el modelo realiza transcripcion polifonica de piano en tiempo real. Cada frame representa 256 muestras (11,6 ms) y se emite 10 frames despues de ser escuchado, que es el contexto que necesita la cabeza de onset. La version de Kjarni expone una API de streaming (`PitchStream` en Rust, `WasmPitchStream` en navegador) que procesa el audio por bloques, como lo entregaria un microfono, y permite ajustar el retardo de la cabeza de onset (por ejemplo, 4 frames en lugar de 10 para respuestas mas rapidas con practicamente los mismos onsets).

## Capacidades

- Deteccion de notas activas para las 88 teclas de piano (MIDI 21 a 108).
- Deteccion de inicios de nota (onsets) con probabilidad por tecla y por frame.
- Estimacion de contorno de tono en tercios de semitono (264 bins).
- Transcripcion polifonica: varias notas pueden sonar simultaneamente.
- Procesamiento en streaming por bloques de audio, apto para microfono en tiempo real.
- Ejecucion offline, sin dependencias de red ni backend.
- Integracion en Rust (`kjarni-models`) y en navegador via WebAssembly (`kjarni-wasm`).
- No dispone de tool calling, capacidades de agentes, vision ni generacion de texto; es un modelo especifico de clasificacion de audio.

## Casos de uso

- Transcripcion de grabaciones de piano a MIDI: el modelo recibe audio mono a 22.050 Hz y devuelve probabilidades de nota y onset por tecla, que pueden convertirse a eventos MIDI para editar en un DAW o partitura. Es adecuado por su precision en piano y su tamano minimo.
- Afinador y monitor de notas en tiempo real: usando `PitchStream` o `WasmPitchStream` con bloques de 2.048 muestras, la aplicacion puede mostrar que teclas estan sonando y cuando empiezan, con un retardo de unos 116 ms (10 frames).
- Aplicacion web de practica musical: el paquete `kjarni-wasm` permite cargar los 155 KB de pesos desde un CDN y procesar audio del microfono en el navegador mediante `AudioWorklet`, sin servidor.
- Analisis de interpretaciones y evaluacion de alumnos: comparar los onsets detectados con una partitura de referencia para medir precision ritmica y notas omitidas o anadidas.
- Extraccion de caracteristicas para sistemas de recomendacion o busqueda musical: las probabilidades de nota y contorno de tono por frame sirven como representacion compacta del contenido armonico de un fragmento.
- Sincronizacion de partituras o letras con audio: los onsets detectados marcan los instantes de ataque de cada nota y permiten alinear una partitura con la grabacion.
- Prototipado en dispositivos embebidos o moviles: al pesar 36.037 parametros y ejecutarse en ONNX o WASM, cabe en entornos con memoria y computo muy reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (155 KB en safetensors); el consumo real dependera del runtime y del tamano de los buffers de audio.
- GPU recomendadas: no se requiere GPU; el modelo esta pensado para CPU, microcontroladores y navegador. Cualquier GPU moderna (A100, H100, RTX 4090) lo ejecutaria con holgura, pero no aporta ventaja significativa.
- Cabe en cualquier GPU consumer y en CPUs sin aceleracion, dado su tamano de 36.037 parametros.
- Opciones de despliegue: ONNX Runtime (archivo `nmp.onnx`), safetensors con la crate `kjarni-models` (Rust), `kjarni-wasm` en navegador, y el paquete original `spotify/basic-pitch` en Python. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: cada frame de 256 muestras (11,6 ms) se emite 10 frames despues de ser escuchado, es decir, unos 116 ms de retardo con la configuracion por defecto; con 4 frames de contexto el retardo baja a unos 46 ms con practicamente los mismos onsets. No se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basic Pitch (kjarni-ai) | 36.037 | 43.844 muestras a 22.050 Hz (172 frames) | Audio a MIDI, piano | Apache-2.0 | Hugging Face, Rust, WASM |
| Basic Pitch (spotify/basic-pitch) | 36.037 | Identico | Audio a MIDI, piano | Apache-2.0 | GitHub, Python, ONNX |
| Otros modelos de transcripcion polifonica (p. ej. MT3, Onsets and Frames) | No disponible | No disponible | Audio a MIDI, multi-instrumento | No disponible | No disponible |

La copia de kjarni-ai es funcionalmente identica al Basic Pitch original de Spotify; la diferencia esta en el empaquetado (safetensors con nombres de ONNX) y en las integraciones Rust y WASM. No se dispone de datos comparativos de rendimiento frente a otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo esta entrenado para piano y puede tener menor precision en otros instrumentos.
- Riesgo de alucinacion: los armonicos de un instrumento real pueden superar el umbral de 0,5 y generar falsos positivos; el seguimiento de notas propio de Basic Pitch filtra parte de estos casos, pero los ejemplos de la model card imprimen los onsets en bruto.
- Limitaciones de contexto o idioma: la entrada debe ser audio mono a 22.050 Hz en ventanas de 43.844 muestras; no se especifican limitaciones de idioma porque el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de copyright (Copyright 2022 Spotify AB).
- Caveats para produccion: la integracion solo existe en la crate Rust `kjarni-models` y en el paquete de navegador `kjarni-wasm`; la linea de comandos y los paquetes de Python, C#, Go y C++ de Kjarni no lo incluyen todavia. Los ejemplos se probaron con Kjarni 0.9.5. El modelo no realiza generacion de texto ni tool calling, por lo que no debe evaluarse con criterios de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/basic-pitch
- Repositorio original de Spotify: https://github.com/spotify/basic-pitch
- Sitio de Kjarni: https://kjarni.ai
- Paquete WASM en CDN: https://cdn.jsdelivr.net/npm/kjarni-wasm@0.9.5/pkg/kjarni_wasm.js
- Paper de referencia: Basic Pitch, ICASSP 2022 (no se proporciona URL en la informacion disponible)
