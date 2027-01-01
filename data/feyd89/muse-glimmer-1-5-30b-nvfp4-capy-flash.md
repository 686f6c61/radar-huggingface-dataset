# Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-capy-flash es un artefacto listo para servir de Muse Glimmer 1.5 (30B), modelo de Meta Superintelligence Labs, empaquetado por el usuario Feyd89 para el motor de inferencia capy-flash v0.19.0 o superior. El paquete convierte los pesos publicados por Meta en formato NVFP4 al contenedor propietario `.ninfer`, sin recuantizar: los valores numéricos son los del release oficial `Muse-Glimmer-1.5-30B-NVFP4`, cuantizado durante el entrenamiento con quantization in the loop.

El objetivo concreto es servir el modelo completo en dos GPU de 16 GB en paralelo de tensores, con todo el cómputo en GPU, decodificación especulativa mediante el drafter DFlash2 de Meta y una ventana de contexto de hasta 1.048.576 tokens. Combina atención mayoritariamente local (tres de cada cuatro capas con ventana fija de 2.048 tokens) con 13 capas globales cuyo caché KV crece con el contexto (6.656 bytes por token en cada tarjeta).

Su relevancia ahora es práctica: ofrece un modelo de 30B en cuantización NVFP4 nativa con contexto de un millón de tokens en hardware consumer de gama reciente (`sm_120`, probado en dos RTX 5070 Ti), con endpoints compatibles con OpenAI y Anthropic y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 52 capas y atención híbrida (39 capas locales de ventana 2.048 tokens y 13 capas globales); decodificación especulativa con drafter DFlash2 de 5 capas |
| Parametros totales | 30B (según nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens; configuración por defecto del launcher: 786.432 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4 en chunks de prompt de más de 16 tokens, BF16 en decodificación) para proyecciones feed-forward, atención, embedding y head; drafter en NVFP4 W4A16 y BF16; normas en BF16; opción KV en k8v4 añadida en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (acompañada de USAGE_POLICY.md de Meta) |
| Formato de pesos | Contenedor propietario `.ninfer` (`muse-glimmer-1.5-nvfp4.ninfer`, 17.569.780.740 bytes) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 de Meta Superintelligence Labs, presentado en su release oficial en formato NVFP4 entrenado con quantization in the loop. La arquitectura consta de 52 capas transformer: 39 de ellas aplican atención local sobre una ventana fija de 2.048 tokens con caché de tamaño constante, y 13 capas globales tienen caché KV que crece con el contexto. El feed-forward usa proyecciones en NVFP4 con códigos E2M1, una escala E4M3 cada 16 elementos, divisor por tensor y escala de activación estática. Las proyecciones de atención (query, key, value, output gate y output), el embedding de tokens y la head de salida también están en NVFP4 con activaciones BF16; la head se rellena con 192 filas vacías hasta 202.240.

El artefacto incorpora el drafter DFlash2 de Meta (5 capas más selector de candidatos), que comparte el embedding y la head del modelo objetivo y se usa para decodificación especulativa. La conversión a `.ninfer` no modifica valores: se empaquetan los pesos de `Muse-Glimmer-1.5-30B-NVFP4` y `Muse-Glimmer-1.5-30B-NVFP4-assistant` en el contenedor de capy-flash. El proceso de conversión, ejecutado en CPU sobre un Ryzen 9 9900X, tardó 33 segundos, y la verificación con `tools/ref_gl/check_conversion.py` comparó los 709 parámetros del artefacto con los checkpoints con 0 diferencias. No se dispone de datos sobre volumen de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 1.048.576 tokens (786.432 por defecto en el launcher).
- Decodificación especulativa con el drafter DFlash2: rondas de 7 borradores (7 o 15 desde capy-flash v0.20.0) o pasos ordinarios según la política `--spec auto`; la salida greedy es idéntica con y sin drafter.
- Servido de endpoints compatibles con OpenAI (`/v1/chat/completions`) y Anthropic en el puerto 8080.
- Concurrencia de hasta 16 peticiones simultáneas compartiendo el caché de contexto, con hasta 4 peticiones redactando borradores a la vez.
- Plantilla de chat incluida (`chat_template.jinja`) y `generation_config.json` del release.
- Capacidades de visión: no incluidas en este artefacto; existe el artefacto `Feyd89/Muse-Glimmer-1.5-30B-NVFP4-Vision-capy-flash` o el script `add_vision.py` para añadirlas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens) gracias a las 13 capas globales y al caché compartido entre hasta 16 peticiones simultáneas, adecuado para historiales extensos de cliente.
- Análisis de documentos largos: procesamiento íntegro de contratos, informes o bases de código dentro de una única ventana de contexto de ~800k tokens, sin troceado ni recuperación externa.
- Servido local en estación de trabajo con dos GPU de 16 GB: inferencia completamente en GPU (probado en dos RTX 5070 Ti, `sm_120`) con endpoints compatibles con OpenAI/Anthropic, útil para equipos que quieren evitar costes de API y mantener los datos en local.
- Decodificación especulativa en contextos largos: a partir de capy-flash v0.22.0 una ronda de borradores cuesta 1,3-1,4 pasos ordinarios en todos los contextos hasta 786k tokens, por lo que el drafter acelera la generación incluso con prompts muy largos.
- Evaluación de cuantización NVFP4: el artefacto permite medir el comportamiento de un modelo 30B en W4A4/W4A16 con activaciones BF16 en decodificación, con la garantía de que los valores coinciden bit a bit con el release de Meta (0 diferencias en 709 parámetros).
- Procesamiento por lotes concurrente: con `--max-concurrency` hasta 16 peticiones comparten el caché de contexto, útil para tareas de resumen o clasificación en lote sobre prompts largos.
- Uso con contexto extendido y baja VRAM: la opción `--kv-dtype k8v4` (desde v0.21.0) mantiene claves en 8 bits y valores en 4 bits en las capas globales, dejando 3,6 GiB libres por tarjeta con el contexto completo y acelerando la lectura de prompts largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí hay datos de rendimiento del motor: con `--spec auto`, una ronda de borradores cuesta 1,3-1,4 pasos ordinarios en contextos de hasta 786k tokens (capy-flash v0.22.0+); el caché KV de las capas globales ocupa 6.656 bytes por token en cada tarjeta; con contexto completo en dos tarjetas quedan ~0,25 GiB libres por GPU, y con `--kv-dtype k8v4` quedan 3,6 GiB libres por GPU.

## Requisitos de hardware

- VRAM: dos GPU de 16 GB cada una como mínimo; el modelo ocupa el artefacto de 17,6 GB más el caché KV (6.656 bytes/token por tarjeta en capas globales). Con contexto completo quedan ~0,25 GiB libres por GPU; con KV k8v4, 3,6 GiB libres por GPU.
- GPU recomendadas: dos tarjetas `sm_120` de 16 GB; probado en dos RTX 5070 Ti. No se necesita peer-to-peer. No se indica compatibilidad con A100, H100 u otras arquitecturas.
- Consumer GPU: sí, en dos RTX 5070 Ti (16 GB cada una) con tensor parallel `--tp 2`.
- Otros requisitos: Linux x86_64, driver NVIDIA con soporte CUDA 13.1 (R580 o superior), 21 GB de disco, capy-flash v0.19.0 o superior (v0.19.1+ para concurrencia, v0.20.0+ para 15 borradores, v0.21.0+ para k8v4, v0.22.0+ para el coste de ronda optimizado). No se ejecuta nada en CPU; el embedding de tokens reside en RAM del host.
- Despliegue: exclusivamente capy-flash (contenedor `.ninfer`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo la relación de coste de las rondas especulativas (1,3-1,4 pasos ordinarios por ronda hasta 786k tokens) y que las rondas de borradores se aceptan según las mediciones internas del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash | 30B | Hasta 1.048.576 | NVFP4 nativa (W4A4/W4A16) | Apache 2.0 | capy-flash |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | BF16 (release base) | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 (release oficial) | no disponible | no disponible |
| Feyd89/Muse-Glimmer-1.5-30B-NVFP4-Vision-capy-flash | 30B | no disponible | NVFP4 | no disponible | capy-flash |

No se dispone de datos de benchmarks ni de contexto de los releases oficiales de Meta en la información proporcionada; la comparativa se limita a las variantes conocidas del mismo modelo.

## Limitaciones y advertencias

- Hardware muy específico: requiere dos GPU `sm_120` de 16 GB, driver R580 o superior con CUDA 13.1 y Linux x86_64; solo funciona con capy-flash v0.19.0+ y el formato propietario `.ninfer`.
- Caché KV de las capas globales crece linealmente con el contexto (6.656 bytes/token por tarjeta); sin `--kv-dtype k8v4` el contexto completo deja solo ~0,25 GiB libres por GPU.
- La opción `--kv-dtype k8v4` reduce precisión (claves 8 bits, valores 4 bits) y está desactivada por defecto.
- La cuantización NVFP4 implica W4A4 en prompts de más de 16 tokens, con pérdida de precisión inherente frente a BF16.
- Este artefacto no incluye la torre de visión; las tareas de imagen requieren el artefacto Vision o `add_vision.py`.
- Licencia Apache 2.0, pero el paquete incluye una copia de `USAGE_POLICY.md` de Meta cuya aceptación debe verificarse antes de uso comercial.
- `.ninfer` es un formato propietario de capy-flash; no hay GGUF ni safetensors, lo que impide exportar a otros motores.
- No se dispone de datos sobre idiomas soportados, sesgos, tasas de alucinación ni benchmarks; cualquier evaluación de calidad debe realizarse por el usuario.
- La verificada es la conversión (0 diferencias en 709 parámetros), no el comportamiento del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash2 NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Variante con visión: https://huggingface.co/Feyd89/Muse-Glimmer-1.5-30B-NVFP4-Vision-capy-flash
- Motor capy-flash: https://github.com/ValerioDolci/capy-flash
