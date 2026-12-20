# 1bit-MONSTER/Zamba2-VL-1.2B-GGUF

## Resumen

Zamba2-VL-1.2B-GGUF es la conversion a formato GGUF del modelo multimodal Zamba2-VL-1.2B de Zyphra, publicada por el usuario 1bit-MONSTER. Combina el modelo de lenguaje Zamba2 (arquitectura hibrida Mamba2-transformer) con un torre de vision basada en Qwen2.5-VL, lo que permite procesar imagenes y texto de forma conjunta. El repositorio incluye dos ficheros: el modelo de lenguaje cuantizado en Q8_0 y la torre de vision en F16.

El modelo base tiene aproximadamente 1.727 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos pequenos aptos para ejecucion en CPU o GPUs de gama media. La relevancia de esta conversion radica en que permite ejecutar un modelo multimodal hibrido (Mamba2 + atencion) fuera de los frameworks habituales de PyTorch, usando llama.cpp o el motor 1bit, con cuantizacion Q8_0 y validacion de calidad frente a la referencia BF16.

La ficha documenta tanto las capacidades del modelo como las limitaciones conocidas del ecosistema de ejecucion asociado (errores en GPU HRX con arquitecturas Zamba2, problemas con imagenes en HRX), lo que resulta critico para evaluar su viabilidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 + transformer (Zamba2) con torre de vision Qwen2.5-VL |
| Parametros totales | 1.727.455.872 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje), F16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Zamba2-VL-1.2B de Zyphra emplea una arquitectura hibrida que combina bloques Mamba2 (modelos de espacio de estados) con capas de atencion transformer, una aproximacion disenada para reducir el coste computacional en secuencias largas manteniendo capacidad de modelado. La componente de vision es una torre Qwen2.5-VL que proyecta embeddings visuales al espacio del modelo de lenguaje.

La conversion a GGUF fue realizada por el proyecto 1bit-MONSTER mediante un conversor propio (llama.cpp PRs #16 y #17), que incluye una plantilla de chat que coloca las imagenes de la misma forma que el modelo original de Zyphra. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La validacion de la conversion reporta una similitud coseno por token de 0.99989 en CPU y 0.99944 en Vulkan frente a transformers, y una divergencia KL media de 0.001006 ± 0.000019 respecto a la referencia BF16 en 16 ventanas de 512 tokens de wikitext-2.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Procesamiento multimodal: entrada de imagenes junto con texto mediante la torre de vision Qwen2.5-VL.
- Comprension de formas, colores, disposicion espacial y lectura de texto en imagenes (validado en imagen sintetica con formas y texto "HELLO 42", leido como "HElo 42").
- Razonamiento visual basico y descripcion de imagenes.
- Soporte de plantilla de chat integrada (requiere `--jinja` en llama.cpp).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se dispone de informacion sobre tool calling, function calling, agentes, modo thinking ni capacidades de audio.

## Casos de uso

- Descripcion automatica de imagenes en entornos con recursos limitados: el modelo, con 1.727 millones de parametros y cuantizacion Q8_0, puede ejecutarse en CPU (27.5 tok/s en decode) para generar descripciones de imagenes en aplicaciones donde no hay GPU disponible.
- Clasificacion y extraccion de informacion visual en documentos: la torre Qwen2.5-VL permite leer texto y reconocer formas, util para tareas de OCR ligero o verificacion de contenido visual en pipelines automatizados.
- Prototipado de asistentes multimodales en local: ideal para desarrolladores que quieren experimentar con modelos vision-lenguaje sin depender de APIs en la nube, gracias a la licencia Apache 2.0 y al formato GGUF.
- Analisis de imagenes en dispositivos edge: el tamano reducido y la ejecucion en CPU lo hacen viable en Raspberry Pi o mini-PCs para tareas de inspeccion visual sencilla.
- Educacion e investigacion: modelo de referencia para estudiar arquitecturas hibridas Mamba2-transformer y su comportamiento multimodal en entornos academicos con presupuesto computacional limitado.
- Integracion en pipelines de CI/CD para validacion de imagenes generadas: el modelo puede comprobar propiedades basicas (colores, formas, texto) en imagenes sinteticas de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son metricas de calidad de cuantizacion y velocidad de inferencia en CPU:

| Metrica | Valor |
|---|---|
| Mean KLD (Q8_0 vs BF16) | 0.001006 ± 0.000019 |
| Same top-1 | 97.990 ± 0.220 % |
| Max KLD | 0.030306 |
| Prefill (pp512, CPU, Q8_0) | 113.1 ± 15.4 tok/s |
| Decode (tg128, CPU, Q8_0) | 27.5 ± 0.2 tok/s |

Instrumentos: `llama-perplexity --kl-divergence` y `llama-bench` sobre fork de llama.cpp `f539ade26`, CPU con `-ngl 0 -t 4`, 16 ventanas de 512 tokens de wikitext-2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3.2 GB en total (Q8_0 del modelo de lenguaje + F16 de la torre de vision). En CPU se ejecuta sin VRAM dedicada.
- GPU recomendadas: no disponible. El modelo cabe en GPUs consumer de gama media por su tamano (1.727 millones de parametros), pero no hay datos de rendimiento en GPU en la informacion proporcionada.
- Cabe en consumer GPU: si, por tamano (menos de 4 GB de pesos), aunque no se documentan pruebas en GPU especificas.
- Opciones de despliegue: motor 1bit (`1bit serve -m ... --mmproj ...`), llama.cpp (fork de 1bit-MONSTER, con `--jinja`), y presumiblemente cualquier runtime compatible con GGUF (no confirmado en la informacion).
- Latencia y throughput estimados: en CPU, 113.1 tok/s en prefill y 27.5 tok/s en decode (Q8_0, 4 hilos). En GPU no disponible.
- Advertencia de hardware: en 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura (error "Compute error" por nodo de copia de estado no soportado, engine#3491); las peticiones de imagen abortan en la torre de vision en HRX (engine#3549). Las imagenes funcionan en ruta CPU (`--device cpu`).

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como referencia estructural, el modelo base Zyphra/Zamba2-VL-1.2B es la unica alternativa directa documentada (mismos pesos en safetensors, sin cuantizar). No se han identificado en la informacion otros modelos multimodales de ~1.7B en formato GGUF para comparar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- La GPU HRX del motor 1bit no puede servir esta arquitectura en la version v2026.49-rc1 (error de computo por nodo de copia de estado no soportado); solo funciona en CPU o en runtimes alternativos.
- Las peticiones con imagenes abortan en la GPU HRX (fallo en la torre de vision); las imagenes solo funcionan en ruta CPU.
- La lectura de texto en imagenes presenta errores: en la validacion, "HELLO 42" se leyo como "HElo 42", lo que indica precision limitada en OCR.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; no hay restricciones adicionales documentadas.
- Solo se publica un nivel de cuantizacion (Q8_0) y no se registra la receta de conversion (comando del cuantizador y sha256 de origen) en la model card, lo que dificulta la reproducibilidad.
- No existe ruta Loom para el bloque hibrido Zamba2 en el pin actual del motor (seguimiento en engine#3741).
- El modelo tiene 1.727 millones de parametros, por lo que su capacidad de razonamiento complejo y conocimiento factual es limitada en comparacion con modelos de mayor tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-VL-1.2B-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-VL-1.2B
- Familia de modelos 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Issue engine#3491 (error HRX en Zamba2): https://github.com/1bit-MONSTER/engine/issues/3491
- Issue engine#3549 (fallo de imagenes en HRX): https://github.com/1bit-MONSTER/engine/issues/3549
- Issue engine#3723 (auditoria de publicacion): https://github.com/1bit-MONSTER/engine/issues/3723
- Issue engine#3741 (port de Loom para Zamba2): https://github.com/1bit-MONSTER/engine/issues/3741
- PR llama.cpp#510 (fix de nodo de copia de estado): https://github.com/1bit-MONSTER/llama.cpp/pull/510
- PR llama.cpp#16 (conversor GGUF): https://github.com/1bit-MONSTER/llama.cpp/pull/16
- PR llama.cpp#17 (conversor GGUF): https://github.com/1bit-MONSTER/llama.cpp/pull/17
