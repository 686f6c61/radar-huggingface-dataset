# mradermacher/Clairvoyance-2b-GGUF

## Resumen

Clairvoyance-2b es un modelo multimodal de pequeno tamano (1.728.801.600 parametros segun los pesos en safetensors) desarrollado por el usuario sumergoconicio y publicado originalmente en Hugging Face. La version aqui descrita es una cuantizacion estatica en formato GGUF realizada por mradermacher, un conocido mantenedor de cuantizaciones para llama.cpp. El modelo pertenece a la familia Liquid (etiquetas lfm3 y liquid) y esta disenado para tareas multimodales de texto, imagen, audio y video, con enfasis en reconocimiento automatico del habla y razonamiento.

El modelo resuelve el problema de disponer de un sistema multimodal ligero capaz de ejecutarse en entornos de borde (edge) o en hardware de consumo, gracias a su reducido tamano y a las cuantizaciones que van desde 0,9 GB (Q2_K) hasta 3,6 GB (f16). Su pipeline declarado es automatic-speech-recognition, aunque las etiquetas indican soporte para audio-text-to-text, image-text-to-text y video-text-to-text, lo que lo convierte en una opcion versatil para prototipos multimodales.

Es relevante ahora porque combina un tamano contenido con soporte para 17 idiomas y multiples modalidades, y porque su licencia lfm1.0 (Liquid Foundation Model) permite ciertos usos comerciales bajo condiciones. La disponibilidad de cuantizaciones GGUF, ONNX, MLX y mlx-vlm facilita su despliegue en CPU, GPU de consumo y dispositivos Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas liquid, lfm3; transformer multimodal con codificadores de audio, imagen y video) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 para el componente multimodal |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (Liquid Foundation Model License, license: other) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors; tambien se mencionan ONNX, onnxruntime, MLX y mlx-vlm |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. Las etiquetas indican que pertenece a la familia Liquid (lfm3) y que incorpora componentes multimodales para audio, imagen y video, con un modulo mmproj separado en las cuantizaciones GGUF. El modelo base es sumergoconicio/Clairvoyance-2b, del que esta version es una cuantizacion estatica. El dataset de referencia citado es facebook/voxpopuli, orientado a reconocimiento de voz multilingue, lo que sugiere que el entrenamiento o ajuste incluyo datos de habla en varios idiomas.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. La presencia de etiquetas como reasoning y conversational indica que el modelo esta orientado a tareas de razonamiento y dialogo, pero no se aportan mas detalles tecnicos.

## Capacidades

- Generacion de texto y razonamiento conversacional en 17 idiomas.
- Reconocimiento automatico del habla (ASR) multilingue, con base en datos de VoxPopuli.
- Procesamiento de imagen a texto (image-text-to-text) mediante el modulo mmproj.
- Procesamiento de video a texto (video-text-to-text).
- Procesamiento de audio a texto (audio-text-to-text), incluyendo posiblemente tareas de comprension auditiva.
- Capacidades de razonamiento (etiqueta reasoning) y modo conversacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: 17 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Capacidades especiales: multimodalidad (audio, imagen, video), orientado a edge, compatible con llama.cpp, ONNX Runtime y MLX.

## Casos de uso

- Transcripcion de audio multilingue en dispositivos de borde: el modelo puede ejecutarse en formato GGUF Q4_K_M (1,2 GB) en CPU o GPU de consumo para transcribir reuniones o notas de voz en cualquiera de los 17 idiomas soportados, sin depender de la nube.
- Asistentes de accesibilidad para personas con discapacidad visual: combinando image-text-to-text con el modulo mmproj, el modelo puede describir imagenes o videos en tiempo real en un dispositivo movil o Raspberry Pi, gracias a su reducido tamano.
- Analisis de contenido audiovisual en local: transcripcion y resumen de videos cortos (video-text-to-text) para catalogacion de archivos multimedia, con inferencia en Apple Silicon via MLX o mlx-vlm.
- Prototipado rapido de pipelines multimodales: al estar disponible en GGUF, ONNX y MLX, sirve para validar arquitecturas de agentes multimodales antes de escalar a modelos mayores, con un coste de hardware minimo.
- Subtitulado automatico en directo para plataformas de streaming: el modelo ASR multilingue puede generar subtitulos en varios idiomas con latencia baja en GPU de consumo (por ejemplo, RTX 3060 o superior), integrado mediante llama.cpp.
- Educacion y aprendizaje de idiomas: el modelo puede transcribir y responder en 17 idiomas, lo que permite construir tutores conversacionales que procesen audio del estudiante y respondan por texto, todo en local.
- Investigacion en modelos multimodales ligeros: su licencia lfm1.0 y su disponibilidad en multiples formatos lo hacen util para experimentos academicos sobre razonamiento multimodal en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1 GB (Q2_K) y 2 GB (Q8_0) para el modelo de texto; el modulo mmproj anade 0,3 GB (Q8_0) o 0,5 GB (f16). La cuantizacion f16 requiere unos 3,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4_K_M o superiores; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; incluso en iGPU y dispositivos Apple Silicon.
- Opciones de despliegue: llama.cpp, Ollama (a traves de GGUF), ONNX Runtime, MLX / mlx-vlm (Apple Silicon), y el ecosistema transformers para el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Se puede senalar que, por tamano (1,7 B parametros) y enfoque multimodal ligero, se situaria en la categoria de modelos como Qwen2-Audio pequenos o variantes ligeras de LLaVA, pero no se aportan datos concretos para una comparacion rigurosa.

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairvoyance-2b (este) | 1,73 B | No disponible | Audio, imagen, video | lfm1.0 | GGUF, ONNX, MLX, transformers |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con VoxPopuli y datos multimodales, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en tareas ASR y de descripcion de imagenes puede inventar contenido no presente en la entrada.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada; aunque soporta 17 idiomas, el rendimiento puede variar y no se garantiza calidad uniforme en todos ellos.
- Restricciones de licencia: la licencia lfm1.0 (Liquid Foundation Model License) establece condiciones para uso comercial; es necesario revisar el archivo LICENSE del modelo base antes de desplegarlo en produccion.
- Caveats para produccion: las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la precision; se recomienda Q4_K_M o superior para tareas sensibles. El modulo mmproj debe descargarse por separado para las capacidades multimodales. No se dispone de informacion sobre tool calling ni agentes, por lo que no debe asumirse su soporte.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Clairvoyance-2b-GGUF
- Modelo base: https://huggingface.co/sumergoconicio/Clairvoyance-2b
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Clairvoyance-2b-GGUF
- Repositorio GitHub del cuantizador: https://github.com/mradermacher
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset de referencia: https://huggingface.co/datasets/facebook/voxpopuli
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
