# AuWhale/AuWhale-Translator-GGUF

## Resumen
AuWhale-Translator-GGUF es una distribucion cuantizada en formato GGUF del modelo zhiyi-ime-translator-0.5B, desarrollado originalmente por zhiyi-ime y empaquetado por AuWhale. Se trata de un modelo de traduccion especializado, derivado de la arquitectura Qwen3 (identificador interno `zhiyi-mt-v5-1209`), con aproximadamente 381,7 millones de parametros en pesos completos y una unica cuantizacion Q4_K_M de 234 MB publicada en el repositorio.

El modelo esta disenado para una tarea muy concreta: traducir candidatos de metodos de entrada (IME, input method editor) entre ingles y ruso, usando el contexto unicamente para desambiguar el significado y devolviendo solo la traduccion. Su relevancia practica radica en que cabe en cualquier equipo, se ejecuta con llama.cpp u Ollama sin GPU dedicada y permite integrar traduccion de baja latencia en utilidades de escritorio o pipelines de teclado.

Al ser una cuantizacion de un modelo de 0,5B, no compite con modelos generalistas de traduccion: su valor esta en el reducido coste computacional, la licencia Apache 2.0 y el formato de prompt especifico que fuerza salidas concisas sin explicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (base `zhiyi-mt-v5-1209`) |
| Parametros totales | 381.728.768 (0,38B; la model card indica ~470M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento
El modelo base `zhiyi-ime/zhiyi-ime-translator-0.5B` emplea la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar y normalizacion RMSNorm. El identificador interno `zhiyi-mt-v5-1209` sugiere una quinta iteracion del pipeline de entrenamiento de traduccion de zhiyi-ime, pero la informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

AuWhale no ha realizado entrenamiento adicional: su aportacion es la conversion a GGUF con cuantizacion Q4_K_M, que reduce el tamano del repositorio a 0,2 GB. La model card define un formato de prompt basado en etiquetas especiales de chat (`im_start`/`im_end`) con un mensaje de sistema que instruye a traducir candidatos IME al idioma destino usando el contexto solo para desambiguar y sin anadir texto extra.

## Capacidades
- Traduccion de texto entre ingles y ruso, orientada a candidatos de metodos de entrada (IME).
- Traduccion condicionada por contexto: el prompt permite pasar contexto adicional para resolver ambiguedades lexicas, pero la salida debe ser unicamente la traduccion.
- Formato conversacional compatible con la plantilla de chat de Qwen3 (etiquetas `im_start`/`im_end`).
- Ejecucion en CPU y GPU mediante llama.cpp y runtimes compatibles con GGUF.
- No dispone de capacidades de razonamiento multi-paso, tool calling, agentes, vision ni audio segun la informacion disponible.
- Multilingue limitado a los pares en-ru documentados; no se declaran otros idiomas.

## Casos de uso
- Traduccion de candidatos IME en escritorios: el modelo recibe el texto candidato y el contexto de la frase previa y devuelve la traduccion en una sola linea, adecuado para integrarse en utilidades de teclado o barras de entrada con latencia de milisegundos.
- Correccion y desambiguacion de traducciones en chats en tiempo real: al usar el contexto solo para elegir el significado, puede aplicarse a mensajeria donde el usuario escribe en ingles o ruso y necesita traduccion inmediata sin explicaciones.
- Subtitulado o transcripcion de bajo coste: al caber en CPU, puede procesar lotes de frases cortas en servidores sin GPU para generar subtitulos en ingles o ruso.
- Preprocesado en pipelines de datos: traduccion masiva de pares de frases cortas (titulos, etiquetas, descripciones) en entornos con recursos limitados, aprovechando el formato GGUF y la licencia Apache 2.0.
- Integracion en aplicaciones de escritorio offline: el peso de 234 MB permite distribuir el modelo junto a una aplicacion de escritorio (Linux, Windows, macOS) para traduccion local sin conexion.
- Prototipado de sistemas de traduccion asistida por contexto: util para validar arquitecturas de prompts que pasan contexto y esperan salida concisa antes de escalar a modelos mayores.
- Evaluacion de cuantizacion Q4_K_M: como referencia para medir la perdida de calidad de la cuantizacion Q4_K_M frente al modelo base en tareas de traduccion en-ru.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,5-1 GB con Q4_K_M (234 MB de pesos mas cache KV y overhead del runtime).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en CPU con 1-2 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, servidores compatibles con GGUF (por ejemplo, text-generation-webui); no se documenta soporte para vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera inferencia en decenas de milisegundos por frase corta en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AuWhale-Translator-GGUF (este modelo) | 0,38B | no disponible | en, ru | Apache 2.0 | GGUF Q4_K_M |
| zhiyi-ime/zhiyi-ime-translator-0.5B (base) | ~0,5B | no disponible | en, ru | Apache 2.0 | safetensors |
| Helsinki-NLP/opus-mt-en-ru | ~0,07B | no disponible | en, ru | Apache 2.0 | safetensors / convertibles a GGUF |
| Qwen3-0.6B | 0,6B | no disponible | multilingue | Apache 2.0 | safetensors / GGUF |

La comparativa se limita a modelos de la misma escala; no se dispone de datos de benchmarks para establecer diferencias de calidad entre ellos.

## Limitaciones y advertencias
- Modelo especializado en traduccion de candidatos IME: fuera de ese dominio su calidad y formato de salida pueden degradarse.
- Solo cubre los pares ingles-ruso documentados; no se garantiza traduccion a otros idiomas.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base; no se han publicado evaluaciones comparativas.
- Riesgo de alucinacion en entradas ambiguas o muy largas: el prompt pide salida concisa, pero no hay garantia de que el modelo no anada texto.
- La longitud de contexto no esta documentada, lo que limita el diseno de prompts con contexto extenso.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones adicionales no detalladas en la model card.
- El numero de descargas (334) y likes (0) indica un uso muy limitado; no hay evidencia de validacion en produccion.
- La model card menciona ~470M parametros mientras los metadatos del Hub indican 381.728.768; existe una discrepancia no resuelta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AuWhale/AuWhale-Translator-GGUF
- Modelo base: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-0.5B
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
