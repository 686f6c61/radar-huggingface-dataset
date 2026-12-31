# kingjones777/Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF

## Resumen

Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF es una cuantización de 4 bits del modelo apodex/Apodex-1.1-mini, publicada por el usuario kingjones777. El modelo base es un MoE híbrido derivado de Qwen3.5, con 40 capas que alternan atención lineal y atención completa cada cuarta capa, 256 expertos enrutados con 8 activos por token más un experto compartido, y una ventana de contexto de 262.144 tokens. El repositorio ocupa 19,8 GB y los metadatos del Hub reportan 34.660.610.688 parámetros de pesos completos.

La cuantización está diseñada específicamente para GPUs AMD, en concreto para el chip Strix Halo (Ryzen AI Max+ 395, gfx1151), y se ejecuta con el motor de inferencia Super Roc (versión 0.20.0), un fork de llama.cpp orientado a ROCm. El formato ROCmFP4 emplea 4,5 bits por peso con dos escalas por cada 32 pesos, y protege la tabla de embeddings y la cabeza de salida manteniéndolas en Q6_K para preservar la coherencia de los logits. El autor reporta 1.881 tok/s de procesamiento de prompt y 70,55 tok/s de generación en un equipo con 128 GB de memoria.

Es relevante porque ofrece una vía práctica de ejecutar un MoE de ~35.000 millones de parámetros en hardware de consumo AMD con memoria unificada, algo que hasta ahora dependía de GPUs NVIDIA de gama alta o de servidores. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE híbrido: atención lineal + atención completa cada 4 capas) |
| Parámetros totales | 34.660.610.688 (metadatos del Hub) |
| Parámetros activos | 8 expertos enrutados de 256 + 1 experto compartido por token (valor numérico no disponible) |
| Longitud de contexto | 262.144 tokens (cargados 131.072 en la medición del autor) |
| Tipos de cuantización | ROCmFP4 (4,5 bpw), Q6_K (6,56 bpw) y FP32 (32 bpw); 4,58 bpw de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ftype 102, Q4_0_ROCMFP4_COHERENT), 733 tensores |

Detalles adicionales del archivo: tamaño de 19.846.167.808 bytes (18,48 GiB), sha256 `f41f9ff7d61eebd345538bd6fbeb406e6405561538e7bf8c8dbba396cde97d5e`. Distribución de tipos: Q4_0_ROCMFP4 x430, F32 x301, Q6_K x2. El tensor `output.weight` está desacoplado (`tie_word_embeddings: false`) y se mantiene en Q6_K.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido de 40 capas en el que la atención lineal se intercala con atención completa cada cuarta capa, lo que reduce el coste de memoria de la caché KV a contextos largos. El bloque MoE dispone de 256 expertos enrutados con 8 activos por token y un experto compartido adicional. La arquitectura declarada en el GGUF es `qwen3_5_moe`, lo que indica una derivación de la familia Qwen3.5.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta el uso de decodificación especulativa: el autor indica explícitamente que la cabeza MTP no está incluida porque el convertidor falló al fusionar los tensores `mtp.layers.0.mlp.experts.*` desacoplados del checkpoint (`KeyError` en el bucle de fusión de Qwen2Moe), por lo que convirtió con `--no-mtp`. El tronco de 40 capas está completo (733 tensores).

La innovación técnica destacable es el formato ROCmFP4, un esquema de 4 bits con escalas UE4M3 y dos escalas por cada 32 pesos, diseñado para GPUs AMD. La variante COHERENT protege la tabla de embeddings y la cabeza LM en Q6_K, ya que al estar desacoplada una cuantización a 4 bits de `output.weight` degradaría los logits de todos los tokens. El autor verificó los tipos de estos tensores leyendo el archivo final por nombre exacto (`token_embd.weight` y `output.weight`).

## Capacidades

- Generación de texto conversacional en modo chat, con soporte de plantilla de chat y modo de razonamiento opcional activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Tool calling y function calling: el autor reporta 7/8 en llamadas obligatorias y 7/8 en modo automático.
- Razonamiento multi-paso y uso como agente, con contexto de hasta 262.144 tokens.
- Generación de código: se midió una velocidad de 70,5 tok/s de media en dos prompts de código.
- Caché de prompt: en el segundo turno se reutilizaron 6.962 de 6.986 tokens del prompt.
- Capacidades multilingües: no disponible.
- Visión: no incluida. El repositorio upstream es multimodal, pero este GGUF solo contiene el modelo de lenguaje y no incluye mmproj.
- Decodificación especulativa MTP: no disponible en este archivo.

## Casos de uso

- Asistente de código local en estación de trabajo AMD: con 70,5 tok/s de generación en código y 1.881 tok/s de procesamiento de prompt, el modelo permite completar y revisar código en un equipo Strix Halo sin depender de la nube. La ventana de 262.144 tokens permite cargar repositorios completos o varios archivos de contexto.
- Atención al cliente multi-turno: la caché de prompt reutiliza casi todo el contexto entre turnos (6.962 de 6.986 tokens en la medición), lo que abarata las conversaciones largas con historial extenso.
- Agentes con tool calling: la tasa de 7/8 en llamadas a herramientas lo hace viable para pipelines de automatización que consultan APIs o bases de datos, siempre que se validen las llamadas fallidas.
- Procesamiento de documentos extensos: la ventana de 262.144 tokens admite resumir, extraer información o responder preguntas sobre contratos, informes o expedientes de cientos de páginas en una sola pasada.
- Razonamiento con modo thinking: activando `enable_thinking` por petición, el modelo puede emplearse en tareas de análisis que requieren cadenas de razonamiento explícitas, desactivándolo cuando se prioriza latencia.
- Inferencia privada y on-premise: al ejecutarse íntegramente en local con Super Roc o Lemonade y licencia Apache 2.0, encaja en entornos con requisitos de soberanía de datos o sin conexión a internet.
- Prototipado de aplicaciones sobre hardware AMD: sirve como banco de pruebas para desarrolladores que quieran evaluar el rendimiento de MoE grandes en RDNA 3.5 antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de rendimiento de inferencia medidas en un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0, una petición a la vez, el 23 de noviembre de 2026:

| Métrica | Valor |
|---|---|
| Tiempo de carga (s) | 22 |
| Prompt tok/s (p1k) | 1.881,0 |
| Prompt tok/s (p8k) | 1.950,4 |
| Generación tok/s (p1k) | 70,55 |
| Generación tok/s (p8k) | 64,5 |
| Generación de código tok/s | 70,5 (media de 2 prompts) |
| Tool calls (obligatorio / automático) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cacheados / total) | 6.962 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 18,48 GiB para el archivo de pesos, más la caché KV del contexto cargado; el autor ejecutó con 131.072 tokens de contexto en un equipo con 128 GB de memoria unificada.
- GPU recomendada: Ryzen AI Max+ 395 (Strix Halo, gfx1151), el chip para el que está optimizado Super Roc.
- Otras GPUs AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante la compilación AMD Preview 1. No hay velocidades publicadas para estos chips.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.
- GPUs NVIDIA o Apple: no disponible; el formato ROCmFP4 está pensado para AMD y el motor Super Roc es específico de ROCm.
- Opciones de despliegue: Super Roc (`superroc serve`), Lemonade (configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`), y en general llama.cpp/ggml como base.
- Latencia y throughput: ver la tabla de la sección anterior (70,55 tok/s de generación, 1.881 tok/s de prompt en Strix Halo).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de comparativas publicadas por el autor, por lo que la comparación se limita a parámetros y formato:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apodex-1.1-mini-ROCmFP4-COHERENT (esta ficha) | 34.660.610.688 | 262.144 | GGUF ROCmFP4 4,58 bpw | Apache 2.0 | Hugging Face, 283 descargas |
| apodex/Apodex-1.1-mini (base) | no disponible | 262.144 | safetensors (15 shards, 71,9 GB) | no disponible en la información | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Sin torre de visión: el modelo upstream es multimodal, pero este GGUF solo incluye el modelo de lenguaje; no hay mmproj.
- Sin cabeza MTP: la decodificación especulativa no está disponible en este archivo por un fallo del convertidor al fusionar los tensores de expertos de la capa MTP.
- Específico de AMD: el formato ROCmFP4 no es reconocido por Hugging Face y el motor Super Roc está orientado a ROCm; en GPUs NVIDIA o Apple no hay soporte documentado.
- Rendimiento medido en un solo chip: las cifras de 70,55 tok/s corresponden exclusivamente a Strix Halo; en RDNA 3 y RDNA 4 no hay mediciones publicadas.
- Riesgo de alucinación: no hay evaluación publicada de fiabilidad ni de benchmarks de razonamiento; las tasas de tool calling de 7/8 indican que una de cada ocho llamadas puede fallar y conviene validarlas.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Contexto: aunque la ventana es de 262.144 tokens, el autor solo cargó 131.072 en sus mediciones; el comportamiento más allá de ese punto no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base no tiene licencia documentada en la información disponible, por lo que conviene verificar la cadena de licencias antes de un despliegue comercial.
- Repositorio de terceros: la cuantización la publica un usuario individual (kingjones777), no el equipo de apodex; conviene auditar el archivo (sha256 publicado) antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/apodex/Apodex-1.1-mini
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Compilación AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
