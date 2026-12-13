# AEmotionStudio/magenta-realtime-3-mirror

## Resumen

Magenta RealTime 3 es un modelo de acompañamiento musical desarrollado por Google DeepMind, distribuido originalmente en el repositorio `google/magenta-realtime-3`. El modelo escucha una pista de audio de entrada y genera, fotograma a fotograma, una parte instrumental de acompañamiento (bajo, batería u otros instrumentos), guiándose por un prompt de estilo textual o de audio. Trabaja en estéreo a 48 kHz con una tasa de 25 fotogramas por segundo, lo que lo sitúa en el régimen de generación musical en tiempo real.

El repositorio que nos ocupa, `AEmotionStudio/magenta-realtime-3-mirror`, no es el lanzamiento oficial sino un espejo (mirror) creado por Æmotion Studio para uso offline dentro de MAESTRO. Reempaqueta los pesos oficiales en el formato que carga el runtime de PyTorch de MAESTRO, sin modificar los valores numericos: los ficheros son bit a bit idénticos a los del port comunitario `magenta-community/magenta-realtime-3`.

La relevancia de esta ficha radica en que documenta una alternativa de despliegue local y reproducible de un modelo de generación musical condicionada por estilo, con pesos verificables por SHA-256 y licencia CC-BY-4.0. El tamaño del repositorio es de 5,7 GB e incluye, además del modelo principal, el códec SpectroStream y el procesador de estilo MusicCoCa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depthformer (transformer autorregresivo por profundidad) con códec neural SpectroStream y codificador de estilo MusicCoCa |
| Parametros totales | no disponible (el fichero principal `mrt3_base.safetensors` ocupa 4.613.080.268 bytes en bfloat16) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en bfloat16 y float32; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de audio; los prompts de estilo textuales no declaran cobertura de idiomas) |
| Licencia | CC-BY-4.0 (pesos); codigo del port Apache-2.0 |
| Formato de pesos | safetensors (modelo y codec), PyTorch `.pt` (MusicCoCa), `.npz` y SentencePiece `.model` |
| Frecuencia y formato de audio | 48 kHz estereo, 25 fotogramas por segundo |
| Tamano del repositorio | 5,7 GB |

## Arquitectura y entrenamiento

El modelo principal (`mrt3/mrt3_base.safetensors`) es un depthformer: un transformer autorregresivo que genera tokens de audio organizados por profundidad, convertido a bfloat16 mediante el mapa de claves del port de PyTorch. La generacion se apoya en el codec neural SpectroStream (`mrt3/spectrostream.safetensors`), que incluye decodificador y cuantizador en float32 junto con el codificador extraido de `resources/spectrostream/encoder.safetensors`. El condicionamiento de estilo se realiza mediante MusicCoCa (`musiccoca/`), que combina un codificador musical, un cuantizador, un codificador de texto y un modelo SentencePiece, lo que permite guiar la generacion tanto con prompts textuales como con audio de referencia.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. El modelo opera en tiempo real (25 fps a 48 kHz estereo), lo que condiciona su diseno hacia la generacion de baja latencia fotograma a fotograma. La innovacion tecnica destacable es la combinacion de un depthformer con un codec de audio neural y un procesador de estilo multimodal (texto y audio) para acompañamiento musical interactivo.

## Capacidades

- Generacion de acompañamiento musical en tiempo real: produce bajo, bateria u otras partes sincronizadas con la pista de entrada.
- Condicionamiento por prompt de estilo textual: el estilo se controla mediante descripciones en lenguaje natural a traves de MusicCoCa.
- Condicionamiento por audio de referencia: permite transferir el estilo de una pista de audio de ejemplo.
- Procesamiento audio-a-audio (pipeline `audio-to-audio`) en estereo a 48 kHz y 25 fps.
- Generacion fotograma a fotograma, apta para escenarios interactivos y de baja latencia.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni vision.
- No se declaran capacidades multilingues en el sentido de texto; el control es musical y de estilo.

## Casos de uso

- Produccion musical asistida en estudio: el modelo escucha una pista base y genera una linea de bajo o bateria sincronizada, permitiendo al compositor iterar sobre el acompañamiento sin grabar instrumentos adicionales.
- Jam sessions interactivas en tiempo real: gracias a sus 25 fps y 48 kHz, puede integrarse en un entorno de ejecucion musical en directo donde el interprete toca y el modelo responde con acompañamiento inmediato.
- Herramientas de practica para musicos: un estudiante puede tocar una pieza y obtener un acompañamiento generado con el estilo deseado mediante un prompt textual, sirviendo como base de practica.
- Prototipado rapido de arreglos: el condicionamiento por audio de referencia permite generar variaciones de acompañamiento en el estilo de una grabacion existente para evaluar arreglos antes de producirlos.
- Investigacion en generacion musical condicionada: el espejo con pesos verificables por SHA-256 y el codigo del port Apache-2.0 facilitan la reproducibilidad de experimentos en entornos offline.
- Integracion en DAWs y pipelines de audio: el formato safetensors y el runtime de PyTorch de MAESTRO permiten cargar los pesos en flujos de postproduccion o en herramientas de generacion asistida por ordenador.
- Educacion y demos de IA musical: al ser un espejo offline, puede desplegarse en entornos sin acceso a red para talleres y demostraciones de acompañamiento automatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los pesos principales suman aproximadamente 4,6 GB en bfloat16 y el conjunto del repositorio 5,7 GB, por lo que se requiere margen adicional para activaciones y buffers de audio.
- GPU recomendadas: no disponible. No se documentan modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el volumen de pesos sugiere que podria caber en GPUs de consumo con suficiente VRAM, pero no se aportan datos verificados.
- Opciones de despliegue: runtime de PyTorch de MAESTRO (formato de pesos de este espejo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente a este modelo de audio).
- Latencia y throughput: el modelo opera a 25 fotogramas por segundo en tiempo real, pero no se publican cifras de latencia ni throughput por hardware.

## Comparativa con modelos similares

| Modelo | Desarrollador | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Magenta RealTime 3 (este espejo) | Google DeepMind / espejo Æmotion Studio | Acompañamiento musical audio-a-audio | no disponible | no disponible | CC-BY-4.0 | Hugging Face (espejo) |
| Magenta RealTime 2 | Google DeepMind | Acompañamiento musical | no disponible | no disponible | no disponible | Hugging Face (`AEmotionStudio/magenta-realtime-2-mirror`) |
| MusicCoCa (componente) | Google | Codificador de estilo musical | no disponible | no disponible | no disponible | Incluido en este repositorio |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial de Æmotion Studio y no esta afiliado a Google; la fuente de referencia es `google/magenta-realtime-3`.
- No se documentan sesgos conocidos del modelo en la informacion disponible.
- Riesgo de alucinacion musical: al ser un modelo generativo, puede producir acompañamientos incoherentes o desincronizados con la pista de entrada; no se aportan metricas de fidelidad.
- No se declaran idiomas soportados ni cobertura de prompts textuales en distintos idiomas.
- Restricciones de licencia: los pesos son CC-BY-4.0 y exigen atribucion a Google DeepMind; el codigo del port es Apache-2.0. Google especifica terminos de uso que prohiben generar contenido que infrinja derechos de terceros, incluidos derechos de autor.
- Google no reclama derechos sobre las salidas generadas, pero el usuario es el unico responsable de su uso posterior.
- El modelo se distribuye "AS IS", sin garantias de ningun tipo.
- No se documentan cuantizaciones ni formatos alternativos de despliegue, lo que limita opciones de optimizacion en produccion.
- El espejo esta pensado para uso offline en MAESTRO; su integracion en otros runtimes no esta documentada.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AEmotionStudio/magenta-realtime-3-mirror
- Modelo oficial: https://huggingface.co/google/magenta-realtime-3
- Port comunitario de PyTorch: https://huggingface.co/magenta-community/magenta-realtime-3
- Espejo de la version anterior: https://huggingface.co/AEmotionStudio/magenta-realtime-2-mirror
- Codigo oficial (licencia Apache-2.0): https://github.com/magenta/magenta-realtime/blob/main/LICENSE
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode
