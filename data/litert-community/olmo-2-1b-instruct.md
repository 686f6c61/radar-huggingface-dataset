# litert-community/OLMo-2-1B-Instruct

## Resumen

OLMo-2-1B-Instruct en formato LiteRT-LM es una conversión del modelo allenai/OLMo-2-0425-1B-Instruct de AllenAI al formato `.litertlm` de Google, realizada por la comunidad litert-community con la herramienta oficial `litert-torch`. El objetivo es la inferencia de texto en dispositivo (on-device), es decir, ejecutar el modelo localmente en móviles, portátiles y equipos de escritorio sin depender de la nube. El modelo base pertenece a la familia OLMo-2 de AllenAI, caracterizada por ser completamente abierta: pesos, datos de entrenamiento, código y licencia Apache-2.0.

El paquete distribuido ocupa 0,93 GB y emplea cuantización int4 por bloques (bloque 32) con recorte óptimo OCTAV y embeddings en int8, con una ventana de contexto de 4096 tokens gestionada mediante caché KV. Al estar pensado para ejecución en el borde, su relevancia actual radica en que permite desplegar un modelo de lenguaje instructivo de 1B parámetros en un teléfono de 8 GB con aceleración por GPU (Metal en macOS, GPU en Android, WebGPU en navegador) y con velocidades de decodificación de decenas a centenares de tokens por segundo.

La ficha cubre la conversión LiteRT-LM; los datos de arquitectura y entrenamiento del modelo base provienen de la información disponible en la model card y de la ficha del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base OLMo-2 de AllenAI; detalles de capas no disponibles en la model card) |
| Parametros totales | 1B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (caché KV `ekv4096`) |
| Tipos de cuantizacion | int4 por bloques (bloque 32) con recorte óptimo OCTAV, simétrico; embeddings en int8; cómputo entero |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero `OLMo-2-1B-Instruct_q4_block32_ekv4096.litertlm` (0,93 GB) |
| Libreria | litert-lm |
| Modelo base | allenai/OLMo-2-0425-1B-Instruct |
| Plantilla de prompt | Tülu nativa (`<|user|>` / `<|assistant|>`, token de parada `<|endoftext|>`) |
| Tamano del repositorio | 4,7 GB |

## Arquitectura y entrenamiento

La model card de esta conversión no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Se sabe que OLMo-2 es la familia de modelos abiertos de AllenAI, con pesos, datos y código de entrenamiento abiertos bajo Apache-2.0, y que este repositorio es una cuantización del checkpoint instructivo `allenai/OLMo-2-0425-1B-Instruct`. La conversión se realizó con `litert-torch` (el conversor de PyTorch de LiteRT, anteriormente `ai-edge-torch`) sin parches propios del fork, según indica la model card.

La innovación técnica destacable de esta ficha es el propio proceso de cuantización y empaquetado: pesos int4 con bloques de 32 elementos, recorte óptimo OCTAV y embeddings int8, todo con cómputo entero para maximizar la eficiencia en aceleradores de dispositivo. El bundle incluye el tokenizador y la plantilla de prompt Tülu, por lo que no se necesitan ficheros de tokenizador separados. La model card cita una medición de fidelidad de la conversión de `litert_torch.convert` frente al modelo original de 4e-7 (en un Galaxy S26, LiteRT 2.2.0, Android 16), aunque esa cifra corresponde a una prueba de conversión general y no necesariamente a este modelo concreto.

## Capacidades

- Generación de texto instructiva en inglés y otros idiomas (idiomas concretos no disponibles).
- Conversación multi-turno mediante la plantilla Tülu (`<|user|>` / `<|assistant|>`).
- Ejecución local en dispositivo con el runtime LiteRT-LM en macOS, Linux, Windows y Android.
- Inferencia acelerada por GPU: Metal en Apple Silicon, GPU en Android y WebGPU en navegador.
- Servidor local con API compatible con OpenAI (`litert-lm serve`).
- Integración en aplicaciones Android mediante la API Kotlin de LiteRT-LM (`com.google.ai.edge.litertlm:litertlm-android`).
- Carga directa desde Hugging Face en Google AI Edge Gallery (1.0.16+).
- No se mencionan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en móvil sin conexión: el modelo se ejecuta íntegramente en el teléfono (0,93 GB, cabe en un dispositivo de 8 GB) mediante Google AI Edge Gallery o la API Kotlin, lo que permite respuestas privadas y sin coste de red.
- Chat web en el navegador: la demo de LiteRT-LM carga el fichero desde la rama `web` del repositorio (931 MB) y lo ejecuta con WebGPU, útil para prototipos y demos sin instalación.
- Servidor local compatible con OpenAI: `litert-lm serve` expone una API local que permite integrar el modelo en scripts, herramientas de desarrollo o aplicaciones de escritorio que ya hablan el protocolo de OpenAI.
- Automatización de tareas de texto en el borde: resúmenes, reescritura y clasificación de texto en portátiles o equipos de escritorio con macOS, Linux o Windows, aprovechando la aceleración Metal en Apple Silicon (150,1 tok/s de decodificación en un M4 Max).
- Aplicaciones Android embebidas: integración del modelo en una app propia mediante la API Kotlin de LiteRT-LM para funciones de generación de texto sin depender de servidores externos.
- Evaluación y benchmarking de runtimes on-device: el repositorio y la herramienta `litert-lm benchmark` permiten comparar rendimiento entre CPU, GPU y WebGPU en distintos dispositivos, útil para equipos que evalúan despliegues en el borde.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento del runtime (no benchmarks de calidad del modelo como MMLU o HumanEval). Se tomaron con `litert-lm benchmark` (litert-lm 0.15.0) en un Apple M4 Max, con `-p 256 -d 256 --runs 3`, máximo de 4096 tokens y ejecución en máquina ociosa:

| Dispositivo | Backend | Prefill (256) | Decode | TTFT |
|---|---|---|---|---|
| Apple M4 Max (macOS) | CPU | 347 tok/s | 33,3 tok/s | 0,87 s |
| Apple M4 Max (macOS) | GPU (Metal) | 3223 tok/s | 150,1 tok/s | 0,10 s |

La model card indica que las cifras de GPU se repiten con una variación de aproximadamente el 1 %, mientras que las de CPU varían entre 29,0 y 33,3 tok/s (precisión aproximada de ±7 %). También se cita una medición en un Galaxy S26 con GPU: 48,8 tok/s de decodificación y prefill de 1024 tokens a 690 tok/s (LiteRT-LM v0.19.0, 2026-11-14), correspondiente a un fichero anterior al 2026-12-14.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero cuantizado ocupa 0,93 GB; la model card indica que cabe cómodamente en un teléfono de 8 GB.
- GPU recomendadas: Apple Silicon con Metal (medido en M4 Max), GPU de Android (medido en Galaxy S26) y WebGPU en navegador; no se especifican modelos de GPU de escritorio concretos.
- Cabe en GPU de consumo: sí, por tamaño (0,93 GB) y por el soporte de Metal/WebGPU; no se detallan modelos concretos de RTX.
- Opciones de despliegue: runtime LiteRT-LM (`pip install litert-lm`, requiere Python 3.10 o superior), CLI `litert-lm run`/`import`/`serve`, Google AI Edge Gallery en Android, API Kotlin para apps Android y demo web con WebGPU.
- Latencia y throughput: en Apple M4 Max con GPU Metal, TTFT de 0,10 s, prefill de 3223 tok/s y decodificación de 150,1 tok/s; en CPU, TTFT de 0,87 s y decodificación de 33,3 tok/s. En Galaxy S26 con GPU, 48,8 tok/s de decodificación.
- Advertencia operativa: si `run` falla con un bus error (código 138 en Mac) o con un error `too large for file size`, el fichero descargado puede estar incompleto; hay que borrar la caché en `~/.litert-lm/cache/huggingface/litert-community/OLMo-2-1B-Instruct/` y repetir la descarga o el `import`.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la información proporcionada. Como referencia estructural, el modelo base `allenai/OLMo-2-0425-1B-Instruct` es la alternativa directa en formato PyTorch/safetensors, mientras que esta ficha es la conversión cuantizada para LiteRT-LM; no se han encontrado en la información disponible comparativas con otros modelos de 1B parámetros en formato on-device.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| litert-community/OLMo-2-1B-Instruct | 1B | 4096 | `.litertlm` (int4) | Apache-2.0 |
| allenai/OLMo-2-0425-1B-Instruct | 1B | no disponible | safetensors (formato original) | Apache-2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al tratarse de un modelo de 1B parámetros, es esperable una capacidad limitada en tareas complejas de razonamiento y conocimiento factual.
- Riesgo de alucinación: no se cuantifica en la model card; los modelos de 1B parámetros tienen mayor propensión a errores factuales que modelos de mayor tamaño.
- Limitaciones de contexto: la ventana está fijada en 4096 tokens mediante la caché KV `ekv4096`; no se soportan contextos más largos en este bundle.
- Idiomas: no se especifican los idiomas soportados; la plantilla de prompt es la Tülu nativa de OLMo-2.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; conviene revisar los términos del modelo base de AllenAI.
- Caveats de producción: la cuantización int4 puede degradar la calidad respecto al modelo original; la model card advierte de posibles descargas incompletas que el CLI puede reutilizar sin verificar el tamaño, y de que el fichero se reemplazó el 2026-12-14, por lo que copias en caché anteriores deben eliminarse.
- Compatibilidad: el paquete `litert-lm` requiere Python 3.10 o superior; en macOS con Python 3.9.6 del sistema no se pudo instalar la versión 0.20.0.
- El backend `--backend gpu` en macOS usa el acelerador WebGPU de LiteRT (litert-lm 0.20.0); las cifras de Metal de la model card se tomaron con litert-lm 0.15.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/OLMo-2-1B-Instruct
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/OLMo-2-1B-Instruct
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Medición de fidelidad de litert-torch citada en la model card: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
