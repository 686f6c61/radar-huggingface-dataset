# Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine

## Resumen

Inkling-2-Mini `atlas-exl3-9g` es una cuantizacion agresiva del modelo base `thinkingmachines/Inkling-2-Mini`, un Mixture-of-Experts (MoE) con atencion en bucle ("looped") de 26,07B parametros totales, publicada por Atlas3D. El checkpoint comprime los pesos de los expertos a precision sub-3-bit mediante EXL3/Escha (`exl3_2` y `exl3_3` segun la capa), mantiene los embeddings de entrada en `Q4_0` y el `lm_head` (`unembed`) en BF16, y separa en ficheros opcionales el codificador de vision y el drafter DSpark MTP para decodificacion especulativa.

Su relevancia practica es el objetivo declarado de ejecutar una ventana de contexto de 1.048.576 tokens en una unica GPU consumer de 24 GB (RTX 3090 o 4090), con un consumo de 17,70 GiB durante inferencia y 18,62 GiB con el procesador de prompt, gracias a pesos comprimidos y una cache KV global de 4 bits (`--kv-q4`). No es un modelo autonomo: requiere el motor `Atlas3DSS/atlas-ingine` en la rama `feat/kvq4-elastic-9g` (commit `61bfecd` o posterior), lo que limita su portabilidad frente a formatos estandar como GGUF.

La ficha describe un artefacto de cuantizacion, no el modelo original: el autor no publica comparativas generales de calidad frente al modelo fuente y solo reporta una prueba de recuperacion de 9 hechos plantados (9/9 aciertos en tres longitudes de prompt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts "looped" (26,07B), 24 capas: 20 de atencion local/SWA y 4 de atencion completa (capas 5, 11, 17, 23) |
| Parametros totales | 26,07B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de ejemplo); 262.144 tokens en la configuracion base |
| Tipos de cuantizacion | EXL3/Escha sub-3-bit (`exl3_2` en `w13` de capas locales, `exl3_3` en `w2` y `w13` de capas full-attention), `Q4_0` en embeddings de entrada, BF16 en `unembed`, cache KV `Q4` global, `--dense-fp8` en carga |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards + `mtp.safetensors`), 11,38 GB de descarga total |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con atencion en bucle, segun los metadatos del repositorio. La cuantizacion aplicada por Atlas3D sigue un esquema por capa: las 20 capas de atencion local/SWA usan `exl3_2` para los tensores `w13_weight` de los expertos, mientras que las 4 capas de atencion completa y todos los tensores `w2_weight` de los expertos usan `exl3_3`. El embedding de entrada (`model.llm.embed.weight`) se almacena en `Q4_0` (0,26 GB) y el `unembed` (`model.llm.unembed.weight`) permanece en BF16 (0,93 GB). El autor advierte de que los ajustes heredados de ModelOpt NVFP4 en `config.json` no describen este layout real, y que el parche mencionado en `NOTICE` no esta incluido en el repositorio.

La distribucion en disco es: `model-00001-of-00002.safetensors` (10,08 GB, 9,38 GiB) con el LLM de texto (8,89 GB de backbone + 1,19 GB de embeddings y `lm_head`), `model-00002-of-00002.safetensors` (0,64 GB) con el codificador de vision (`model.visual.*`) y `mtp.safetensors` (0,64 GB) con el drafter DSpark MTP. En carga, el motor empaqueta los pesos densos con `--dense-fp8` y aplica `--kv-q4` para la cache. No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`).
- Procesamiento de imagenes mediante el codificador de vision incluido en el segundo shard (se activa omitiendo `--no-vision`).
- Contexto largo de hasta 1.048.576 tokens con cache KV de 4 bits, orientado a documentos extensos.
- Decodificacion especulativa mediante el drafter DSpark MTP (`--spec --spec-threshold 0.8`), con una aceleracion reportada de ~3,5-4x en contextos de hasta 65.536 tokens.
- Recuperacion de informacion en documentos largos: el autor reporta 9/9 aciertos en una prueba con nueve hechos plantados en tres longitudes de prompt.
- Capacidades de razonamiento, codigo, matematicas y tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: el modelo permite cargar prompts de hasta 1M tokens en una RTX 3090 o 4090 de 24 GB, adecuado para revisar contratos, expedientes o bases de codigo completas sin fragmentar el contexto.
- Recuperacion de informacion en corpus largos: con 9/9 aciertos en la prueba de hechos plantados, puede emplearse para localizar datos concretos dentro de documentos que no caben en modelos de contexto reducido.
- Procesamiento de documentos escaneados con OCR implicito: al soportar entrada de imagen y texto, puede extraer y resumir contenido de capturas, formularios o paginas renderizadas.
- Asistente conversacional local con privacidad: al ejecutarse integramente en GPU consumer mediante `atlas-ingine`, los datos no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Evaluacion de cuantizacion extrema: util como banco de pruebas para investigar el impacto de pesos sub-3-bit y cache KV de 4 bits en calidad y latencia frente al modelo fuente.
- Despliegue con decodificacion especulativa en aplicaciones interactivas: el drafter MTP acelera la generacion en contextos de hasta 65.536 tokens, adecuado para chat o generacion de texto con baja latencia percibida.
- Prototipado de pipelines multimodales de investigacion: la separacion de vision y drafter en ficheros opcionales permite activar o desactivar componentes segun el presupuesto de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de memoria y una prueba de recuperacion:

| Metrica | Valor reportado |
|---|---|
| VRAM a 262.144 tokens (solo texto, sin drafting) | 11,64 GiB en RTX 3090 |
| VRAM a 1.048.576 tokens (inferencia) | 17,70 GiB |
| VRAM a 1.048.576 tokens (con procesador de prompt) | 18,62 GiB en RTX 3090 |
| Aceleracion con decodificacion especulativa | ~3,5-4x en contexto <= 65.536 tokens |
| Prueba de recuperacion de hechos plantados | 9/9 aciertos en tres longitudes de prompt |

## Requisitos de hardware

- VRAM estimada: 11,64 GiB a 262.144 tokens (solo texto, sin drafting); 17,70 GiB durante inferencia y 18,62 GiB con procesador de prompt a 1.048.576 tokens.
- GPU recomendadas: RTX 3090 (24 GB) y RTX 4090 (24 GB) segun las cifras del autor; el build de ejemplo compila para arquitecturas CUDA `86`, `89` y `120a`.
- Cabe en GPU consumer: si, en tarjetas de 24 GB como RTX 3090 o RTX 4090.
- Opciones de despliegue: exclusivamente `atlas-ingine` (rama `feat/kvq4-elastic-9g`, commit `61bfecd` o posterior), con los binarios `ingine-serve` e `ingine-bench`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se reporta la aceleracion relativa de ~3,5-4x con decodificacion especulativa.
- Almacenamiento: 11,38 GB de descarga total; 15 ficheros verificables con `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini `atlas-exl3-9g` (este) | 26,07B MoE | Hasta 1.048.576 tokens | Apache 2.0 | Hugging Face, requiere `atlas-ingine` |
| `thinkingmachines/Inkling-2-Mini` (base) | 26,07B MoE | no disponible | no disponible | Hugging Face |
| Otros checkpoints de la coleccion Atlas 3D Inkling-2-Mini (6 GB a 96 GB) | 26,07B MoE | Variable segun checkpoint | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento del modelo base ni de los demas checkpoints de la coleccion en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El autor indica explicitamente que el razonamiento sobre un documento completo permanece sin probar; la unica evaluacion publicada es una recuperacion de nueve hechos plantados.
- No se incluyen las ejecuciones en bruto de esa prueba ni una comparativa general de calidad frente al modelo fuente.
- Los ajustes NVFP4 heredados en `config.json` no describen el layout real de cuantizacion, lo que puede confundir a herramientas que lean esa configuracion.
- El parche mencionado en `NOTICE` no esta presente en el repositorio.
- `SHA256SUMS` registra un `README.md` antiguo; la verificacion debe excluir esa entrada para obtener los 15 ficheros `OK`.
- Dependencia estricta de `atlas-ingine` en una rama concreta (`feat/kvq4-elastic-9g`), con compilacion manual via CMake, Ninja y CUDA; no hay integracion con runtimes estandar.
- Las entradas de imagen y la decodificacion especulativa deben probarse por separado segun el autor.
- La cuantizacion sub-3-bit en los expertos puede degradar la calidad frente al modelo base; no hay datos publicados que cuantifiquen esa perdida.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor `atlas-ingine`: https://github.com/Atlas3DSS/atlas-ingine
- Coleccion Atlas 3D Inkling-2-Mini (6 GB a 96 GB): https://huggingface.co/collections/Atlas3D/inkling-2-mini-atlas-3d-6-gb-to-96-gb-6b054702b9c8001bb2b06675
