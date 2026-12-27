# AMAImedia/NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1

## Resumen

NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1 es un artefacto de investigación publicado por AMAImedia (fundada por Ilia Bolotnikov) que empaqueta una representación compacta del modelo base inclusionAI/Ling-3.2-air en un único fichero portable de 53,47 GB (49,80 GiB) pensado para inferencia en CPU. Se distribuye como parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform, cuyo marco técnico el autor denomina DHCF-FNO (Deterministic Hybrid Control Framework for Frozen Neural Operators).

El modelo hereda la arquitectura Mixture of Experts del Ling-3.2-air de inclusionAI, con 124.000 millones de parámetros totales y unos 5.500 millones activos por token (según el propio identificador del repositorio). Es relevante porque propone una vía de despliegue local sin GPU sobre hardware x86-64 con AVX2, con un lanzador portable, motor en C propio y un adaptador HTTP compatible con la API de OpenAI.

Conviene subrayar que no es un GGUF, ni safetensors, ni un asistente conversacional terminado: `from_pretrained` no puede leerlo y no es un reemplazo directo de ningún runtime local convencional. La ficha siguiente refleja exclusivamente lo documentado en la model card y los metadatos de Hugging Face; cualquier dato ausente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (heredada de inclusionAI/Ling-3.2-air; detalles de capas y atención no disponibles) |
| Parametros totales | 124B (según el identificador del repositorio; no confirmado en la model card) |
| Parametros activos | 5,5B (según el identificador del repositorio; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Representación compacta propietaria en un fichero `.alpha4` de 53,47 GB; el autor indica explícitamente que no es GGUF ni safetensors |
| Idiomas soportados | 30 idiomas declarados en los metadatos: zh, en, ru, vi, ja, hi, es, fr, de, pt, it, ar, ko, th, id, ms, bn, tr, pl, uk, nl, cs, sv, ro, el, he, fa, ur, kk, uz |
| Licencia | MIT |
| Formato de pesos | Artefacto propietario `.alpha4` (NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1-fixed-v2.alpha4), SHA-256 d31df6ce6957b82d1ffe5658c77a63fe4581d4c6c61099d6addf7bd3969ab6f1 |

## Arquitectura y entrenamiento

El punto de partida es inclusionAI/Ling-3.2-air, un modelo textual de arquitectura Mixture of Experts con 124B parámetros totales y 5,5B activos según la nomenclatura del repositorio. La model card no documenta el número de capas, el mecanismo de atención, la longitud de contexto nativa ni el número de expertos, por lo que esos detalles deben consultarse en la ficha del modelo base.

AMAImedia no publica código de entrenamiento como entregable ni da detalles sobre el proceso de ajuste: no se indica número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo que sí se documenta es el empaquetado: un contenedor único de 53,47 GB con un decodificador AVX2 en Python portable, un motor en C compilado con `-mavx2 -mavxvnni -mf16c -mfma`, un runtime de Python 3.12 embebido (`bundled_python/bin/python3.12`), una caché nativa opcional que requiere unos 28-30 GiB de RAM más un fichero arena de 52 GiB, y un adaptador HTTP opcional compatible con la API de OpenAI. No se compilan backends MLX ni CUDA: el lanzador fuerza `CUDA_VISIBLE_DEVICES=''` y `GGML_CUDA=0`.

## Capacidades

- Generación de texto en 30 idiomas declarados, entre ellos español, inglés, chino, ruso, alemán, francés, árabe, hindi y japonés.
- Uso previsto como motor de generación dentro de una plataforma de doblaje multilingüe automatizada, según el contexto declarado por el autor.
- Adaptador HTTP opcional compatible con la API de OpenAI, lo que permite integrarlo en clientes que hablen el protocolo de chat completions.
- Interfaz de chat multiplataforma con servidor basado solo en la biblioteca estándar de Python (`chat_crossplatform_20261204/`), operativa en Linux, Windows y macOS.
- Inferencia en CPU x86-64 exclusivamente: no hay soporte GPU compilado.
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking o capacidades multimodales: no disponible en la información proporcionada.

## Casos de uso

- Doblaje y localización multilingüe automatizada: el modelo se publica precisamente dentro de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform, por lo que encaja en pipelines que generan y adaptan texto para doblaje en los 30 idiomas soportados.
- Despliegue en entornos sin GPU: al ejecutarse íntegramente en CPU x86-64 con AVX2 y no compilar backends CUDA ni MLX, es adecuado para servidores o estaciones de trabajo sin acelerador dedicado.
- Integración con clientes existentes vía API OpenAI: el adaptador HTTP opcional permite conectar herramientas que ya consumen el protocolo de chat completions sin reescribir el cliente.
- Investigación reproducible sobre empaquetado de MoE en CPU: el repositorio incluye informes JSON de verificación objetiva, tamaños y hashes, lo que facilita auditar el artefacto.
- Evaluación de técnicas de compresión y decodificación AVX2/AVX-VNNI: el motor en C se compila con instrucciones AVX-VNNI y F16C, útil como banco de pruebas de rendimiento en CPU.
- Chat local multiplataforma en escritorio: el servidor de chat con solo la biblioteca estándar permite desplegar una interfaz en Windows y macOS sin dependencias externas, aunque el motor de inferencia en sí requiera Linux x86-64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una imagen de benchmarks enlazada en el repositorio, pero no se acompaña de cifras textuales (MMLU, HumanEval, GSM8K u otros) en los datos proporcionados. El rendimiento sí tiene datos operativos: la ruta Python documentada alcanza un pico cercano a 1,9 GiB de RSS, mientras que la ruta de caché nativa necesita unos 28-30 GiB de RAM más un fichero arena de 52 GiB. No se indican tokens por segundo ni latencias.

## Requisitos de hardware

- VRAM: no aplica; el artefacto está diseñado para inferencia en CPU y el lanzador desactiva CUDA explícitamente.
- CPU: x86-64 con AVX2 obligatorio; el motor en C usa además AVX-VNNI, F16C, FMA y OpenMP (`libgomp.so.1`).
- RAM: unos 62 GiB para mantener el contenedor y las cachés; la ruta Python documentada rondó los 1,9 GiB de RSS, mientras que la caché nativa exige 28-30 GiB más un fichero arena de 52 GiB.
- Disco: aproximadamente 54 GB para el artefacto de 53,47 GB; el autor cita ~46 GB libres y advierte de unos 52 GiB adicionales solo si se reconstruye la caché nativa.
- Sistema operativo: Linux x86-64 con glibc y `/lib64/ld-linux-x86-64.so.2` es la plataforma probada. Windows y macOS solo están soportados para la interfaz de chat, no para el motor C ni para `run_model_portable.sh`.
- GPU recomendadas: no aplica; el autor indica que para trabajo de cuantización de clase 9B en adelante y búsquedas alquila H200/Blackwell, pero eso pertenece a su flujo de producción, no al despliegue de este artefacto.
- Opciones de despliegue: lanzador portable `run_model_portable.sh`, motor C propio, Python 3.12 embebido y adaptador HTTP opcional compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.alpha4` no es GGUF ni safetensors y `from_pretrained` no puede leerlo.
- Latencia y throughput: no disponibles en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1 | 124B totales / 5,5B activos (según identificador) | No disponible | No disponible en texto | MIT | Hugging Face; artefacto propietario `.alpha4`, 35 descargas, 0 likes |
| inclusionAI/Ling-3.2-air (modelo base) | 124B totales / 5,5B activos (según identificador) | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas comparables de la misma categoría MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con otros modelos de la misma categoría (MoE de ~120B con ~5B activos) no puede completarse con los datos proporcionados; no se dispone de cifras de contexto, benchmarks ni licencia de los modelos alternativos.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el artefacto es una publicación de investigación y no un asistente de chat terminado ni un reemplazo directo de cualquier runtime local convencional.
- El formato `.alpha4` no es estándar: `from_pretrained` no puede cargarlo y no existe integración con vLLM, llama.cpp, Ollama o TGI.
- El despliegue en CPU es exclusivo: no hay backends CUDA ni MLX compilados y el lanzador fuerza la ocultación de GPU.
- El soporte multiplataforma está limitado a la interfaz de chat; el motor C y el lanzador portable solo funcionan en Linux x86-64.
- Los requisitos de memoria son elevados (unos 62 GiB de RAM en el caso general), lo que restringe el despliegue a estaciones de trabajo o servidores de gama alta.
- No se documentan sesgos conocidos, riesgo de alucinación, límites de contexto, ni restricciones adicionales de licencia más allá de la MIT declarada en los metadatos.
- La model card incluye avisos y enlaces solicitando donaciones; se trata de contenido promocional del autor, no de documentación técnica del modelo.
- El repositorio tiene 35 descargas y 0 «likes», por lo que la validación comunitaria es mínima a fecha de actualización (22 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/AMAImedia/NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1
- GitHub del proyecto: https://github.com/aMAImedia/NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Web del autor: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Imagen de benchmarks: https://huggingface.co/AMAImedia/NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1/resolve/main/NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1_benchmark.png
