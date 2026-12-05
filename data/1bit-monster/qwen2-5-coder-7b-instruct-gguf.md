# 1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF

## Resumen

Qwen2.5-Coder-7B-Instruct es un modelo de lenguaje especializado en generación de código desarrollado por el equipo Qwen de Alibaba Cloud. Forma parte de la familia Qwen2.5-Coder, una línea de modelos densos de tipo transformer decoder-only entrenados específicamente para tareas de programación, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El repositorio aquí descrito no es una nueva versión del modelo ni un reempaquetado propio: se trata de un espejo (mirror) del GGUF oficial de Qwen en cuantización Q4_K_M, re-alojado sin modificaciones por el usuario 1bit-MONSTER junto con mediciones de rendimiento sobre hardware AMD Strix Halo. El autor declara explícitamente que no ha cuantizado, convertido ni reescrito la model card original, y que los bytes del archivo son los de Qwen en la revisión indicada.

Con aproximadamente 7.615 millones de parámetros y una ventana de contexto de 32.768 tokens (según la especificación de la familia Qwen2.5-Coder), el modelo es relevante para desarrolladores que necesitan un asistente de código local, ligero y desplegable en hardware de consumo o en GPUs de gama media, con soporte para tool calling y conversación multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (especificación de la familia Qwen2.5-Coder; no verificada en esta ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M (único archivo incluido en este repo) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (qwen2.5-coder-7b-instruct-q4_k_m.gguf) |

## Arquitectura y entrenamiento

La información proporcionada no incluye detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. Por la nomenclatura y el tamaño de parámetros, corresponde a un transformer decoder-only denso de la familia Qwen2.5, pero no se dispone en esta ficha de datos verificados sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas.

Lo único documentado en este repositorio es el proceso de cuantización: el archivo Q4_K_M es el GGUF oficial de Qwen, re-alojado sin cambios. El autor reporta una medición de fidelidad frente al BF16 del modelo base: 93,3 % de coincidencia en top-1 y KLD media de 0,0199 sobre 16 ventanas de 512 tokens de wikitext-2 en CPU (fecha 2026-11-29). El propio autor señala que ese valor queda por debajo de su umbral de calidad del 95 % para una cuantización anunciada, y recomienda usar Q8_0 o superior si se prioriza la calidad.

## Capacidades

- Generación de código en múltiples lenguajes de programación (la familia Qwen2.5-Coder está entrenada específicamente para ello).
- Razonamiento y generación de texto general, heredado del modelo base instruct.
- Conversación multi-turno en formato chat (tag `conversational`).
- Soporte de tool calling / function calling (capacidad documentada de la familia Qwen2.5-Coder; no verificada en este repo).
- Razonamiento multi-paso y uso como agente de código (capacidad de la familia; no verificada aquí).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Autocompletado y generación de código en el editor: el modelo puede integrarse en extensiones de IDE vía llama.cpp u Ollama para sugerir funciones y completar bloques, con un tamaño de 7B que cabe en GPUs de consumo.
- Asistente de revisión de código en local: al ejecutarse íntegramente en hardware propio, permite analizar repositorios privados sin enviar código a servicios externos.
- Generación de tests unitarios: el modelo puede producir casos de prueba a partir de firmas de funciones y documentación, integrándose en pipelines de CI.
- Explicación y refactorización de código legacy: con 32.768 tokens de contexto (según especificación de la familia), puede procesar archivos y módulos de tamaño medio en una sola pasada.
- Chatbot de soporte para desarrolladores: su formato conversacional y el soporte de tool calling permiten construir asistentes que consultan documentación o APIs internas.
- Prototipado en hardware AMD Strix Halo: el autor reporta 2.084 tok/s de prefill y 47 tok/s de generación en un Ryzen AI Max+ 395, lo que lo hace viable para uso interactivo en equipos compactos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento medido es de inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| pp512 (prefill) | 2.084 ± 15 tok/s | AMD Ryzen AI Max+ 395, Radeon 8060S, llama.cpp build 5776842df, `-ngl 99` |
| tg128 (generacion) | 47 ± 0,2 tok/s | mismo entorno |
| pp512 (backend Vulkan, retirado) | 1.224 tok/s | medición de 2026-09 |
| tg128 (backend Vulkan, retirado) | 41,7 tok/s | medición de 2026-09 |
| Fidelidad Q4_K_M vs BF16 | 93,3 % top-1, KLD 0,0199 | CPU, 16 × 512 tokens wikitext-2 |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 4,7 GB (tamaño del repo), por lo que la inferencia completa requiere en torno a 5-6 GB de memoria considerando overhead de contexto.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, así como en APUs con memoria unificada como el Ryzen AI Max+ 395 usado en las mediciones.
- GPUs de datacenter: A100, H100 y L40S pueden ejecutarlo con holgura, aunque para 7B suelen ser sobredimensionadas.
- Despliegue: llama.cpp (ruta usada por el autor vía el motor 1bit), Ollama, y servidores compatibles con GGUF. Para mayor throughput en servidor, vLLM o TGI requerirían pesos en safetensors, no incluidos en este repo.
- Rendimiento medido: 2.084 tok/s de prefill y 47 tok/s de generación en Strix Halo con `-ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato en este repo |
|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct (este repo, Q4_K_M) | 7,6B | 32.768 (familia) | Apache 2.0 | GGUF Q4_K_M |
| Qwen/Qwen2.5-Coder-7B-Instruct (original) | 7,6B | 32.768 (familia) | Apache 2.0 | safetensors / GGUF oficial |
| Alternativas de 7B para código (p. ej. CodeLlama-7B-Instruct, DeepSeek-Coder-6.7B) | ~7B | no disponible en esta ficha | licencias propias | no disponible |

No se dispone en la información proporcionada de datos de rendimiento comparativos entre estos modelos, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El propio autor advierte que la cuantización Q4_K_M queda por debajo de su umbral de calidad (93,3 % frente al 95 % exigido); recomienda Q8_0 o superior para uso sensible a la calidad.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en APIs y librerías poco comunes; el código generado debe revisarse y ejecutarse en tests.
- No hay información verificada en este repo sobre sesgos, cobertura idiomática ni limitaciones de contexto del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribución a Qwen y respetar los términos de la licencia del modelo base.
- Este repositorio es un espejo no oficial de un tercero; para producción conviene usar el GGUF oficial de Qwen como fuente de verdad.
- El rendimiento medido corresponde a un único entorno (Strix Halo, una ventana en máquina compartida) y no debe extrapolarse sin validación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
