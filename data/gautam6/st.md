# Gautam6/St

## Resumen

Gautam6/St es un repositorio de pesos en formato GGUF derivados de Qwen3-VL-8B-Instruct (Gautam6, publicado en diciembre de 2026), el modelo de lenguaje y vision de Qwen de 8,19 mil millones de parametros. El propio repositorio no es un modelo entrenado desde cero: redistribuye cuantizaciones del LLM base (FP16, Q8_0 y Q4_K_M) separadas del codificador visual (`mmproj`, tambien en FP16 y Q8_0) y añade un script `server.py` con un cargador adaptativo que descarga automaticamente el par GGUF+mmproj que encaja en la RAM/VRAM disponible.

Su relevancia practica esta en el despliegue local: el desglose por niveles de memoria (F16 para 22 GB o mas, Q8_0 para 12-21 GB, Q4_K_M para 6-11 GB) permite ejecutar un modelo multimodal de 8B en portatiles y GPUs de consumo mediante llama.cpp, Ollama u otras herramientas compatibles con GGUF, con inferencia en CPU, CUDA, Metal y SYCL. Incluye ademas un modo de generacion de guiones explicativos de video en hindi pensado para emparejarse con otro repositorio de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM Qwen3 + codificador visual ViT con Interleaved-MRoPE y DeepStack) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K nativos, ampliables a 1M segun la model card de Qwen3-VL |
| Tipos de cuantizacion | LLM: FP16, Q8_0, Q4_K_M; codificador visual (mmproj): FP16, Q8_0 |
| Idiomas soportados | No disponibles en los metadatos; la model card cita OCR en 32 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LLM y mmproj separados) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-8B-Instruct, un modelo denso de vision-lenguaje que combina un LLM Qwen3 con un codificador visual ViT. De la model card se desprenden tres innovaciones arquitectonicas: Interleaved-MRoPE (asignacion de frecuencias sobre tiempo, ancho y altura para razonamiento de video de largo horizonte), DeepStack (fusion de caracteristicas ViT de varios niveles para alinear imagen y texto con mayor detalle) y alineacion texto-marca temporal para localizacion precisa de eventos en video.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF/DPO para el modelo base. El repositorio Gautam6/St no añade entrenamiento: solo empaqueta pesos cuantizados en GGUF y un script de servicio con seleccion automatica de nivel de cuantizacion segun la memoria disponible.

## Capacidades

- Generacion de texto e imagen-a-texto conversacional (pipeline `image-text-to-text`).
- Comprension de video de larga duracion con indexacion a nivel de segundo segun la model card.
- Agente visual: reconocimiento de elementos de interfaz GUIs de PC y movil, invocacion de herramientas y ejecucion de tareas.
- Codigo visual: generacion de Draw.io, HTML, CSS y JS a partir de imagenes o videos.
- Percepcion espacial avanzada: posicion de objetos, puntos de vista y oclusiones, con grounding 2D y 3D.
- OCR ampliado a 32 idiomas, con robustez frente a poca luz, desenfoque e inclinacion.
- Razonamiento multimodal en STEM y matematicas con analisis causal.
- Soporte de llama.cpp, Ollama y herramientas GGUF; el script `server.py` añade seleccion automatica de tier de cuantizacion y modo de guion de video en hindi.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos).

## Casos de uso

- Asistentes de video de larga duracion: el modelo procesa horas de video con contexto de 256K y marcas temporales, adecuado para resumenes de clases, reuniones o archivos audiovisuales indexados por segundo.
- Automatizacion de agentes GUI: reconocimiento de elementos de interfaz y ejecucion de pasos en escritorio o movil para pruebas E2E y tareas repetitivas.
- Generacion de prototipos front-end: conversion de capturas o videos en HTML/CSS/JS o diagramas Draw.io para acelerar el diseño de interfaces.
- Digitalizacion de documentos: OCR en 32 idiomas con manejo de luz baja, inclinacion y caracteres poco frecuentes, aplicable a archivos escaneados y documentos historicos.
- Atencion al cliente multimodal: conversaciones multi-turno con imagenes adjuntas mediante llama-server y la API compatible con OpenAI.
- Guiones de explicacion de video en hindi: el flujo `--video input.mp4 --lang hi --out script_hi.txt` genera el texto que se empareja con la voz del repositorio Gautam6/Ts.
- Despliegue en portatiles y equipos de consumo: el tier Q4_K_M (5,38 GB) permite inferencia local en 6-11 GB de VRAM/RAM sin GPU de datacenter.

## Benchmarks y rendimiento

La model card enlaza graficas de rendimiento multimodal y de texto puro alojadas en los servidores de Qwen (imagenes `qwen3vl_4b_8b_vl_instruct.jpg` y `qwen3vl_4b_8b_text_instruct.jpg`), pero no se incluyen valores numericos en la informacion textual disponible. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM segun el tier definido en el repositorio:
  - F16 (LLM+mmproj 16,34 GB): requiere 22 GB o mas.
  - Q8_0 (8,81 GB): requiere 12-21 GB.
  - Q4_K_M (5,38 GB): requiere 6-11 GB.
- GPU recomendadas: el modelo cabe en RTX 4090 (24 GB, tier F16), RTX 3080/4080 (12-16 GB, tier Q8_0) y GPUs con 8 GB como RTX 3060/4060 para Q4_K_M; para servidores, A100 o H100 sin problema.
- Compatible con Apple Silicon via Metal, CPUs y GPU Intel via SYCL, ademas de CUDA.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` y `llama-server` con interfaz web y endpoint `/v1/chat/completions`), Ollama y otras herramientas GGUF; el script `server.py` automatiza la descarga del tier adecuado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gautam6/St (Qwen3-VL-8B-Instruct GGUF) | 8,19B densos | 256K (hasta 1M) | Apache-2.0 | GGUF, llama.cpp, Ollama |
| Qwen/Qwen3-VL-8B-Instruct (original) | 8,19B densos | 256K | Apache-2.0 | Safetensors, transformers |
| Qwen3-VL-235B-A22B-Instruct | 235B (A22B MoE) | 256K | Apache-2.0 | Safetensors y GGUF |
| Gautam6/Ts | No disponible | No disponible | No disponible | Repositorio complementario de voz en hindi |

Rendimiento comparado: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos especificos del modelo en la informacion disponible; al ser una redistribucion hereda los del modelo base.
- Como en todo VLM, el riesgo de alucinacion existe especialmente en OCR en condiciones adversas, grounding espacial y descripcion de imagenes ambiguas; la cuantizacion Q4_K_M puede degradar la precision frente a FP16.
- El repositorio no declara idiomas soportados en los metadatos; el soporte multilingue del LLM base y el OCR en 32 idiomas provienen de la model card de Qwen3-VL, no estan verificados en estas cuantizaciones.
- Licencia Apache-2.0: permite uso comercial con atribucion, sin restricciones documentadas adicionales; conviene revisar los terminos del modelo base Qwen3-VL.
- El script `server.py` descarga automaticamente archivos desde el Hub segun la memoria detectada; en entornos de produccion conviene fijar los tiers y verificar la fuente de los binarios.
- El modo de guion en hindi esta acoplado al repositorio Gautam6/Ts y orientado a esa lengua, no es una capacidad general.
- Repositorio con 0 likes y 1445 descargas en el momento de la consulta; el soporte de la comunidad es escaso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gautam6/St
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio complementario de voz: https://huggingface.co/Gautam6/Ts
- Chat de Qwen: https://chat.qwenlm.ai/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Guia de compilacion de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
- Documentacion de llama-server: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
- Release de llama.cpp b6907: https://github.com/ggml-org/llama.cpp/releases/tag/b6907
- Papers referenciados en los tags: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
