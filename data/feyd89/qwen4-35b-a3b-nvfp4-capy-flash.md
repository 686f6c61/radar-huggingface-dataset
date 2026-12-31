# Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash

## Resumen

Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash es un artefacto listo para servir del modelo Qwen4-35B-A3B de Qwen, cuantizado en NVFP4 y empaquetado específicamente para el motor de inferencia capy-flash (v0.17.0 o superior). El modelo base es un MoE de 35.000 millones de parámetros totales y 3.000 millones activos (de ahí el sufijo A3B), con torre de visión que permite entrada image-text-to-text, y una longitud de contexto que, con la caché KV en RAM, alcanza hasta 1.048.576 tokens.

La relevancia de esta ficha reside en la optimización de despliegue: el artefacto permite ejecutar el modelo completo —con todos los expertos enrutados residentes en VRAM— en dos tarjetas de 16 GB en paralelo tensorial, con decodificación especulativa MTP y soporte de imágenes. La versión v0.22.1 de capy-flash amplía esto a una sola tarjeta de 16 GB manteniendo los expertos de algunas capas en RAM. El repo ocupa 85,6 GB y acumula 17.951 descargas y 9 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) transformer con Gated DeltaNet, hyper-connections, indexer y torre de visión (profundidad 27, anchura 1152, merger a 2048) |
| Parametros totales | 35.000 millones (etiqueta 35B-A3B) |
| Parametros activos | 3.000 millones (etiqueta A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens con la caché KV en RAM; 449.280 tokens en dos tarjetas de 16 GB con `--kv-capacity auto` (755.648 con `--kv-dtype nvfp4`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, W4A16; MTP con activaciones de 4 bits), Q8 (atención, Gated DeltaNet, shared-expert, proyecciones, embeddings y torre de visión), Q6 (cabeza de salida), FP8 E4M3 (tabla de embedding n-gram), BF16 (routers, gates, normas, convoluciones) |
| Idiomas soportados | No disponible (la model card menciona inglés, italiano y texto en formato chat Qwen4) |
| Licencia | Apache-2.0 |
| Formato de pesos | Artifact propio de capy-flash / librería ninfer (no safetensors ni GGUF estándar); incluye fichero de shortlist del draft `qwen4_35b_a3b_nvfp4_a16_vision.draft_shortlist.txt` |

## Arquitectura y entrenamiento

El modelo base, Qwen4-35B-A3B de Qwen, es una arquitectura de mezcla de expertos: las 40 capas de texto disponen de 256 expertos enrutados cada una, de los que solo se activan 3.000 millones de parámetros por token. Además de los expertos enrutados, integra bloques de atención con Gated DeltaNet, hyper-connections, un indexer y una torre de visión de 27 capas de profundidad y 1152 de anchura con fusión a 2048, lo que habilita la entrada multimodal. El modelo base no incluye datos públicos de entrenamiento en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible).

La cuantización se realizó desde la versión BF16 del base con la receta `qwen3_8_flash_next_nvfp4_a16`, aplicada por el autor Feyd89, no por Qwen. Los expertos enrutados usan NVFP4 con activaciones BF16 (W4A16) sin datos de calibración; la capa MTP usa NVFP4 con activaciones de 4 bits y escalas derivadas solo de los pesos. La tabla de embedding n-gram tiene 160.003.584 filas por 128 de dimensión en FP8 E4M3, con una escala BF16 por fila, y ocupa 20,8 GB. El 7 de diciembre de 2026 Qwen reentrenó la capa MTP del release (commit `e45bb952`), y el artefacto incorporó la nueva capa.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas (el autor reporta subconjuntos propios de GSM8K y MMLU-Pro con razonamiento activado).
- Entrada image-text-to-text mediante la torre de visión integrada (pipeline tag `image-text-to-text`).
- Modo de razonamiento (thinking) con reserva de respuesta configurable mediante `--answer-reserve` (8.000 tokens antes de `max_tokens`).
- Decodificación especulativa MTP con shortlist de 117.053 tokens sobre un vocabulario de 248.320.
- Contexto largo de hasta 1.048.576 tokens con la caché KV en RAM.
- Multilingüismo documentado de forma parcial: inglés, italiano y chats en formato Qwen4; no hay lista oficial de idiomas.
- Mantenimiento de todos los expertos enrutados en VRAM en dos tarjetas de 16 GB, o con expertos parciales en RAM en una sola tarjeta.

## Casos de uso

- **Atención al cliente multi-turno con contexto extenso**: con hasta 449.280 tokens en dos tarjetas de 16 GB (o 1.048.576 con la KV en RAM), el modelo puede mantener historiales completos de conversación sin truncado, gestionando varias interacciones por debajo del límite de contexto.
- **Análisis de documentos e imágenes en entornos con VRAM limitada**: la torre de visión y la ventana de contexto permiten extraer información de capturas de pantalla, diagramas y páginas escaneadas en estaciones de trabajo con dos GPUs de 16 GB en paralelo tensorial.
- **Asistente de código integrado en el flujo de desarrollo**: los 3.000 millones de parámetros activos reducen el coste por token, y la decodificación especulativa MTP aporta 447 tok/s en la configuración de referencia, adecuado para autocompletado y generación asistida en pipelines locales.
- **Razonamiento matemático con subconjuntos de validación**: el autor reporta 0,932 sobre 161 preguntas de GSM8K y 0,697 sobre 228 de MMLU-Pro en las muestras donde difieren las builds; útil para experimentar con mejoras de cuantización antes de desplegar.
- **Despliegue en una sola tarjeta de 16 GB**: con capy-flash v0.22.1 los expertos de algunas capas permanecen en RAM y se cargan bajo demanda, lo que permite servir el modelo en hardware consumer como una RTX 4090 o RTX 5080 de 16 GB.
- **Servicio con múltiples solicitudes concurrentes**: el prefill en bloques de hasta 8192 tokens y la caché KV en RAM (con `--kv-ram-active`) permiten manejar ocho solicitudes simultáneas y prompts más rápidos (30-39 % con KV en RAM).
- **Evaluación de calidad de cuantización NVFP4**: el autor documenta su propia comparativa de divergencia KL frente a BF16 y FP32, útil para equipos que quieren replicar la validación con su receta.
- **Filtrado de idioma en respuestas**: el parámetro `--mask-scripts cjk` evita caracteres chinos, kana japonesa y coreana en respuestas en italiano o inglés, aunque inhabilita la escritura de esos idiomas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (mediciones propias, no benchmarks oficiales completos):

| Metrica | Valor | Referencia |
|---|---|---|
| KL media vs BF16 (36 conversaciones, 12.153 posiciones, thinking off) | 0,0245 ± 0,0021 | BF16 |
| Mismo token top | 95,3 % | BF16 |
| Perplejidad relativa | ×0,999 | BF16 |
| KL vs FP32 (16 textos de 1.024 tokens) | 0,095 (mediana 0,010) | FP32 |
| Mismo token top (segundo conjunto) | 91,6 % | FP32 |
| Perplejidad relativa | ×1,011 | FP32 |
| GSM8K (subconjunto de 161 preguntas, reasoning on) | 0,932 | — |
| MMLU-Pro (subconjunto de 228 preguntas, reasoning on) | 0,697 | — |
| Decode throughput | 362 → 421 tok/s (con nueva capa MTP) → 447 tok/s con shortlist | capy-flash |

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K completos) en la información disponible. El autor advierte que los subconjuntos de GSM8K y MMLU-Pro no representan los benchmarks completos.

## Requisitos de hardware

- **VRAM para dos tarjetas**: los expertos enrutados de las 40 capas de texto y de la capa MTP residen íntegramente en GPU en el perfil `35b-a3b`; el repo ocupa 85,6 GB y la configuración de referencia son dos tarjetas de 16 GB en paralelo tensorial.
- **VRAM para una tarjeta**: capy-flash v0.22.1 permite mantener los expertos de algunas capas en RAM, ejecutándose en una sola tarjeta de 16 GB.
- **GPU recomendadas**: dos tarjetas de 16 GB (RTX 4090, RTX 5080 o similares); en una sola tarjeta de 16 GB rinde con expertos en RAM.
- **Cabe en GPU consumer**: sí, una o dos tarjetas de 16 GB, según la configuración.
- **Librería de inferencia**: exclusivamente capy-flash v0.17.0 o superior (librería ninfer); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- **Caché KV y contexto**: la caché KV puede residir en RAM; con `--kv-capacity auto` dos tarjetas de 16 GB admiten 449.280 tokens, y 755.648 con `--kv-dtype nvfp4`. El lanzador por defecto fija 262.144 tokens en 748 MiB menos por tarjeta.
- **Throughput**: decodificación de 421 tok/s (con nueva capa MTP) y 447 tok/s con shortlist; prefill en bloques de hasta 8192 tokens, un 30 % más rápido que configuraciones previas (31-39 % con `--kv-ram-active`), a costa de aproximadamente 0,8 GiB adicionales por tarjeta.
- **Requisito de actualización MTP**: si el artefacto se descargó antes del 7 de diciembre de 2026 hay que aplicar `update_mtp.py` (0,48 GB) o descargar la nueva capa; el resto de objetos son idénticos byte a byte.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash | 35B / 3B | Hasta 1.048.576 (KV en RAM); 449.280 en dos 16 GB | Apache-2.0 | capy-flash (ninfer) |
| Qwen/Qwen4-35B-A3B (BF16 base) | 35B / 3B | No disponible | Apache-2.0 | transformers y otros |
| Basalt NVFP4 build de Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | No disponible |
| Qwen3.8-Flash-Next (referencia citada) | No disponible | No disponible | No disponible | No disponible |

La información disponible solo documenta la versión BF16 del base, la build NVFP4 de Basalt (con KL 0,0230 ± 0,0028 sobre 28 conversaciones propias) y menciones a Qwen3.8-Flash-Next como referencia de comparación interna en capy-flash. No hay más modelos comparables publicados.

## Limitaciones y advertencias

- **No es el modelo BF16 oficial**: los pesos están cuantizados con la receta `qwen3_8_flash_next_nvfp4_a16`; la divergencia KL medida frente a BF16 es de 0,0245 ± 0,0021.
- **Exclusivo de capy-flash**: el formato de artefacto y los ficheros auxiliares (shortlist MTP, configuración de perfil) solo se consumen con capy-flash v0.17.0 o superior; no hay convertidores a GGUF ni safetensors publicados.
- **Fuga de caracteres CJK**: el modelo ocasionalmente inserta palabras en chino en respuestas en italiano o inglés; existe `--mask-scripts cjk` para filtrarlas, pero inhabilita la escritura de esos idiomas.
- **Subconjuntos de benchmark no representativos**: las puntuaciones de GSM8K (0,932 sobre 161) y MMLU-Pro (0,697 sobre 228) son sobre preguntas donde difieren las builds, no sobre los benchmarks completos.
- **Idiomas no documentados oficialmente**: la model card menciona inglés e italiano; no hay lista oficial de cobertura multilingüe.
- **Riesgo de alucinación**: no se han publicado tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- **Licencia Apache-2.0**: permite uso comercial, pero impone llevar aviso de licencia y atribución al distribuir; verificar la cadena de cuantización (autor Feyd89 sobre base Qwen) por si el uso requiere atribución adicional.
- **Requisitos de actualización**: si se descarga el artefacto actualizado conviene comprobar que la capa MTP coincide con el commit `e45bb952`; usar una versión antigua reduce el decode de 421 a 362 tok/s.
- **Contexto y VRAM acoplados**: la longitud de contexto alcanzable depende de la configuración de KV (en RAM o en GPU) y del dtype (`nvfp4` duplica el rango respecto al bf16); configurar mal `--kv-capacity` puede causar OOM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de la nueva capa MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Notas de versión v0.22.1: https://github.com/ValerioDolci/capy-flash/releases/tag/v0.22.1
- Notas de versión v0.21.0: https://github.com/ValerioDolci/capy-flash/releases/tag/v0.21.0
- Notas de versión v0.17.8: https://github.com/ValerioDolci/capy-flash/releases/tag/v0.17.8
- Notas de versión v0.17.3: https://github.com/ValerioDolci/capy-flash/releases/tag/v0.17.3
- Script de actualización MTP: https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/tools/capy_flash/update_mtp.py
- Suite de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
