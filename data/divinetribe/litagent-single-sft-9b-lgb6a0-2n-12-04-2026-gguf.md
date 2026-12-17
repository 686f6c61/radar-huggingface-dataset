# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF es la version cuantizada en formato GGUF del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, desarrollado por allenai y empaquetado para llama.cpp por el usuario divinetribe. Se trata de un modelo de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto, con una arquitectura Qwen3_5ForConditionalGeneration de aproximadamente 9.700 millones de parametros (9.197.093.888 segun los metadatos del Hub).

Su relevancia practica radica en que permite ejecutar un modelo multimodal de ~9B en hardware de consumo (NVIDIA, AMD, Apple Silicon o CPU) mediante llama.cpp, Ollama, LM Studio, Jan o koboldcpp, algo que la version original en BF16 no facilita. El repositorio incluye cuatro cuantizaciones (Q4_K_M, Q5_K_M, Q6_K y Q8_0) y un fichero proyector mmproj en F16 necesario para las capacidades de vision.

La informacion disponible sobre el entrenamiento, los datos de entrenamiento y los benchmarks del modelo base es muy limitada en la ficha proporcionada, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | 9.197.093.888 (~9,7B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); MLX-4bit en repo separado |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai) |
| Formato de pesos | GGUF (generado con llama.cpp `convert_hf_to_gguf.py` a BF16 y `llama-quantize`) |
| Proyector de vision | mmproj-LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-F16.gguf |
| Tamano del repositorio | 59,0 GB |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer condicional multimodal orientado a tareas image-text-to-text. La version publicada en este repositorio es una conversion a GGUF realizada con llama.cpp (commit `859587a`): primero se convirtio el checkpoint original a BF16 con `convert_hf_to_gguf.py` y despues se cuantizo con `llama-quantize` en cuatro niveles (Q4_K_M, Q5_K_M, Q6_K y Q8_0).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del entrenamiento. El sufijo del nombre (`Single-SFT-9B-lgb6a0-2n-12-04-2026`) sugiere un ajuste supervisado (SFT) de un modelo de 9B, pero no hay detalles publicados en la informacion disponible. La cuantizacion GGUF no altera la arquitectura, solo reduce la precision de los pesos para facilitar el despliegue en hardware modesto.

## Capacidades

- Generacion de texto conversacional (pipeline `conversational`, `image-text-to-text`).
- Comprension de imagenes: descripcion de formas, colores y texto presente en la imagen (verificado en la model card con una imagen de prueba).
- Razonamiento aritmetico basico (el test de la model card responde correctamente a "17 x 23" con el resultado 391).
- Soporte multimodal con proyector separado (`mmproj` en F16) para llama.cpp, LM Studio y Ollama.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de agente: el nombre "LitAgent" y el repositorio asociado `nicedreamzapp/claude-code-local` apuntan a un uso orientado a agentes de codigo local, aunque no se detallan capacidades concretas de tool calling o multi-step reasoning en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente de vision por computador en local: el modelo puede describir imagenes y extraer texto visible (OCR ligero) en un portatil con 16 GB de RAM/VRAM usando Q4_K_M, sin depender de APIs externas.
- Agente de codigo local: por su nombre (LitAgent) y su integracion con llama.cpp/Ollama, encaja en flujos de asistencia a la programacion en local, por ejemplo como backend de un cliente tipo Claude Code local descrito en el repositorio del autor.
- Procesamiento de documentos con imagenes: extraccion de texto y descripcion de capturas, diagramas o formularios en pipelines internos donde no se permite enviar datos a la nube.
- Chat multimodal en escritorio: despliegue en LM Studio, Jan u Ollama para conversaciones que combinan texto e imagenes, con el proyector mmproj cargado junto al modelo.
- Automatizacion de tareas de inspeccion visual: verificacion de imagenes de producto, control de calidad o clasificacion descriptiva en entornos con GPU consumer (por ejemplo, RTX 4090 o Apple M5).
- Prototipado de investigacion en multimodalidad: evaluacion rapida de un modelo de ~9B con vision en diferentes cuantizaciones (Q4 a Q8) para medir el compromiso calidad/velocidad antes de pasar a la version BF16.
- Despliegue en CPU: al ser GGUF, puede ejecutarse en servidores sin GPU usando llama-server, util para entornos de pruebas o demostraciones con baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son pruebas cualitativas y de velocidad realizadas por el autor en un MacBook Pro con chip M5 y 128 GB de memoria, con decodificacion greedy:

| Prueba | Resultado |
|---|---|
| Aritmetica ("17 x 23") | 391 (correcto) |
| Vision (imagen con circulo rojo, cuadrado azul y texto "MLX 42") | Descripcion correcta de formas, colores y texto |
| Velocidad Q4_K_M (texto) | 20,0 tok/s |
| Velocidad Q4_K_M (con imagen) | 31,6 tok/s |
| Velocidad Q5_K_M | 37,6 tok/s |
| Velocidad Q6_K | 17,4 tok/s |
| Velocidad Q8_0 | 10,5 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (datos de la model card):
  - Q4_K_M: 5,8 GB de fichero, ~16 GB de memoria recomendada.
  - Q5_K_M: 6,7 GB de fichero, ~16 GB de memoria recomendada.
  - Q6_K: 7,6 GB de fichero, ~16 GB de memoria recomendada.
  - Q8_0: 9,8 GB de fichero, ~24 GB de memoria recomendada.
- GPU recomendadas: no se especifican modelos concretos; el autor indica compatibilidad con NVIDIA (CUDA), AMD (ROCm/Vulkan) y Apple (Metal), ademas de CPU.
- Cabe en GPU consumer: si, al menos con Q4_K_M y Q5_K_M en tarjetas con 16 GB o mas de VRAM; Q8_0 requiere ~24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/divinetribe/...`), LM Studio, Jan, koboldcpp; para Apple Silicon existe una build MLX-4bit separada.
- Latencia y throughput estimados: en Apple M5 con 128 GB, entre 10,5 y 37,6 tok/s segun la cuantizacion (ver tabla de benchmarks). No hay datos para GPU NVIDIA/AMD.
- Nota: para vision es obligatorio cargar el fichero `mmproj-LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-F16.gguf` junto al modelo (LM Studio y Ollama lo detectan automaticamente; en llama.cpp se pasa con `--mmproj`).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparativa cuantitativa fiable con alternativas de la misma categoria. A nivel estructural, la comparativa cualitativa es la siguiente:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B-GGUF (este) | ~9,7B | no disponible | other | GGUF, MLX | Multimodal image-text-to-text, orientado a agentes locales |
| Modelo base allenai/LitAgent-Single-SFT-9B | ~9,7B | no disponible | other | safetensors (BF16) | Version original sin cuantizar |
| Alternativas de ~9B con vision | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los terminos de la licencia del modelo base allenai antes de cualquier uso comercial; no se detallan restricciones en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; las pruebas del autor son dos preguntas aisladas y no son representativas.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue adecuado sin evaluacion previa.
- Longitud de contexto no disponible: no se puede planificar su uso en conversaciones largas o documentos extensos sin verificar la ventana real del modelo base.
- Capacidades de agente y tool calling no verificadas: el nombre del modelo sugiere orientacion a agentes, pero no hay documentacion que confirme soporte de function calling o razonamiento multi-paso.
- La cuantizacion introduce perdida de precision, especialmente en Q4_K_M; para tareas sensibles conviene usar Q6_K o Q8_0.
- La vision requiere cargar el proyector mmproj; olvidarlo desactiva la funcionalidad multimodal.
- Los datos de velocidad proceden de un unico equipo (Apple M5); el rendimiento en otras GPU puede variar significativamente.
- El repositorio ocupa 59 GB en total, por lo que conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build MLX-4bit: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub: https://github.com/nicedreamzapp
