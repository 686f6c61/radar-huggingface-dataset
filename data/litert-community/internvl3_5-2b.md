# litert-community/InternVL3_5-2B

## Resumen

InternVL3.5-2B en formato LiteRT-LM es una conversión del modelo visión-lenguaje OpenGVLab/InternVL3_5-2B, publicada por la comunidad litert-community para ejecución completamente local en dispositivos (on-device). Combina un codificador visual InternViT con un decodificador de lenguaje Qwen3-1.7B mediante un proyector MLP con pixel-shuffle, y se distribuye como un único archivo `model.litertlm` de aproximadamente 1,62 GB cuantizado en int8 (visión) e int4 (decodificador).

El modelo resuelve la necesidad de inferencia multimodal imagen-texto en hardware de consumo y móvil sin depender de la nube: acepta una imagen de 448x448 y una pregunta, y devuelve una respuesta fundamentada en la imagen. Es relevante porque el runtime LiteRT-LM de Google permite desplegarlo en GPUs de móviles como Galaxy S26 o Pixel 11 Pro, con una ventana de contexto de 2048 tokens.

La versión publicada el 15 de noviembre de 2026 reescribe el grafo de prefill/decode para GPU sin modificar los pesos. En una GPU Galaxy S26 alcanza 40,2 tokens/s en decodificación y 537 tokens/s al prellenar 1024 tokens con LiteRT-LM v0.19.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador InternViT + pixel-shuffle + proyector MLP + decodificador Qwen3-1.7B |
| Parametros totales | no disponible (repo de 9,7 GB; archivo `model.litertlm` de ~1,62 GB cuantizado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 (KV cache) |
| Tipos de cuantizacion | Visión: int8; decodificador: int4 simétrico con blockwise-32 + OCTAV optimal-clipping; input embedding INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de visión-lenguaje en dos etapas: un codificador visual InternViT procesa la imagen redimensionada a 448x448 (con normalización ImageNet integrada en el codificador), que pasa por pixel-shuffle y un proyector MLP para generar 256 tokens de imagen. Estos tokens se alimentan al decodificador Qwen3-1.7B, que sustituye al backbone Qwen2.5-1.5B del InternVL3-2B anterior.

La versión LiteRT-LM ejecuta el modelo por la ruta multimodal `fast_vlm` del runtime, con cómputo entero. Los pesos del decodificador están cuantizados a int4 con cuantización simétrica blockwise-32 y clipping óptimo OCTAV, mientras que el codificador visual usa int8. No se dispone de información sobre el corpus de entrenamiento, número de tokens, ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto e inferencia imagen-texto: responde a preguntas fundamentadas en una imagen de entrada.
- Descripción de escenas e interpretación visual (el ejemplo de la model card describe una foto de dos gatos).
- Razonamiento y conversación multimodal en modo interactivo (chat) mediante el runtime LiteRT-LM.
- Multilingüe: no disponible en la información proporcionada.
- Ejecución totalmente on-device, sin conexión a la nube.
- Exposición como API local compatible con OpenAI mediante `litert-lm serve`.
- Soporte de múltiples imágenes por consulta con `--attachment` (aunque la model card advierte de una limitación conocida no detallada).
- Tool calling y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en móvil sin conexión: desplegado con LiteRT-LM en un Galaxy S26 o Pixel 11 Pro, el modelo describe o responde preguntas sobre fotos tomadas por el usuario sin enviar imágenes a un servidor, gracias a su tamaño de ~1,62 GB y a la ventana de 2048 tokens.
- Accesibilidad para personas con discapacidad visual: la aplicación captura una imagen de la cámara y el modelo genera una descripción textual en el dispositivo, con una latencia de prefill de 537 tokens/s en GPU móvil.
- Moderación y etiquetado de imágenes en borde: en dispositivos IoT o cámaras inteligentes, el modelo puede clasificar contenido visual localmente sin coste de ancho de banda.
- Prototipado de aplicaciones VLM: los desarrolladores pueden evaluar la capacidad de InternVL3.5-2B en un portátil macOS (backend CPU o GPU) mediante un único comando `litert-lm run`, acelerando la validación antes de integrar el modelo base.
- Asistente de atención al cliente con soporte de imagen: mediante `litert-lm serve`, se expone una API local compatible con OpenAI para integrar respuestas sobre capturas o fotos enviadas por usuarios en flujos multi-turno.
- Investigación en modelos de borde: sirve como referencia para comparar estrategias de cuantización int4/int8 y de delegación GPU vs CPU en el runtime LiteRT-LM.
- Documentación e inventario visual: en un terminal de almacén, el modelo puede describir o verificar productos a partir de una foto de inventario, aunque con imágenes de 448x448 y 2048 tokens de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de inferencia:

| Métrica | Valor | Entorno |
|---|---|---|
| Decode | 40,2 tokens/s | Galaxy S26 GPU, LiteRT-LM v0.19.0 |
| Prefill | 537 tokens/s (1024 tokens) | Galaxy S26 GPU, LiteRT-LM v0.19.0 |
| Prefill / Decode / TTFT | no disponible | Apple M4 Max (el dato aparece truncado en la model card; corresponde a un archivo anterior) |

## Requisitos de hardware

- Tamaño del archivo: ~1,62 GB en formato `.litertlm` cuantizado, apto para almacenamiento en dispositivos móviles y portátiles.
- GPU móvil: verificado en Galaxy S26 (40,2 tokens/s decode) y Pixel 11 Pro (el vision encoder en GPU con `litert_lm_advanced_main` detiene la ejecución, según la model card).
- Portátil: probado en macOS con Apple M4 Max; también funciona con backend CPU (`--backend cpu --vision-backend cpu`).
- GPU de escritorio (A100, H100, RTX 4090): no disponible en la información proporcionada; la model card indica que en escritorio solo se probó macOS.
- Despliegue: runtime LiteRT-LM (`pip install litert-lm`), comandos `litert-lm run` y `litert-lm serve` (API compatible con OpenAI). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de rendimiento; TTFT no disponible.
- Nota de compatibilidad: con `--backend gpu --vision-backend gpu` falla en macOS por operadores BROADCAST_TO y GATHER_ND no soportados por el delegado GPU; se recomienda dejar `--vision-backend` sin definir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3.5-2B (LiteRT-LM) | Base 2B (visión + Qwen3-1.7B); archivo ~1,62 GB cuantizado | 2048 | LiteRT-LM, on-device | Apache-2.0 | Hugging Face, 501 descargas |
| FastVLM-0.5B (LiteRT-LM) | 0,5B | no disponible | LiteRT-LM, on-device | no disponible | litert-community (mencionado en la model card) |
| InternVL3-2B | 2B (Qwen2.5-1.5B como decodificador) | no disponible | Transformers pesos completos | no disponible | Hugging Face (modelo predecesor) |
| OpenGVLab/InternVL3_5-2B | 2B | no disponible | Pesos completos | Apache-2.0 | Hugging Face (modelo base) |

No hay datos de benchmarks comparativos disponibles para establecer diferencias de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Resolución de entrada fija: las imágenes se redimensionan a 448x448, lo que limita la lectura de texto pequeño o detalles finos.
- Contexto limitado a 2048 tokens de KV cache, insuficiente para conversaciones largas o múltiples imágenes extensas.
- No se especifican los idiomas soportados; el comportamiento fuera del inglés no está documentado.
- Riesgo de alucinación inherente a modelos generativos de 2B parámetros; no hay evaluaciones de fidelidad publicadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; hereda las condiciones del modelo base OpenGVLab/InternVL3_5-2B.
- Caveats de producción: el CLI de litert-lm puede conservar descargas incompletas en caché sin verificar el tamaño (error de bus, exit 138, o `too large for file size`); si se descargó el archivo antes del 15 de noviembre de 2026, debe borrarse la caché `~/.litert-lm/cache/huggingface/litert-community/InternVL3_5-2B/model.litertlm`.
- El vision encoder en GPU no funciona en macOS con litert-lm 0.19.0-0.19.2; debe ejecutarse en CPU.
- Existe una limitación conocida no detallada en la model card respecto al uso de múltiples `--attachment`.
- En escritorio solo se probó en macOS; no hay verificación en Linux ni Windows.
- Sesgos conocidos: no se documentan en la información disponible.

## Enlaces

- Hugging Face (conversión LiteRT-LM): https://huggingface.co/litert-community/InternVL3_5-2B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-2B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Mencionado en la model card: litert-community/FastVLM-0.5B
- Imagen de ejemplo COCO: http://images.cocodataset.org/val2017/000000039769.jpg
- Demo descrita en la model card: aplicación de accesibilidad visual en dispositivo móvil (clasificación/etiquetado de imágenes en borde)
