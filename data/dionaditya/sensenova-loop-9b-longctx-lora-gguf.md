# dionaditya/sensenova-loop-9b-longctx-lora-gguf

## Resumen

SenseNova-Loop-9B long-context LoRA GGUF es una build cuantizada en formato GGUF de un adaptador LoRA de contexto largo (r=32, alpha=64) fusionado sobre el modelo base SenseNova-Loop-9B, publicado por el usuario dionaditya. El modelo base pertenece a la familia SenseNova-Loop de 9B parámetros, orientada a generación de texto conversacional y tareas de contexto extendido en inglés y chino.

La relevancia de esta ficha radica en que permite ejecutar el modelo en hardware de consumo mediante cuantización Q4_K_M (5,82 GB), con soporte de contexto de hasta 8K tokens en equipos Apple Silicon de 24 GB. El adaptador LoRA fue entrenado durante 180 pasos con ventana de 16K tokens sin truncado de muestras, sobre 6,45 millones de tokens, con una pérdida de evaluación que bajó de 0,3211 a 0,2930.

La licencia es Apache 2.0 y el formato de pesos es GGUF, pensado para su uso con llama.cpp (requiere una build con soporte para la arquitectura `sensenova_loop`, aún no fusionada en master).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SenseNova-Loop (transformer con MTP y enrutamiento mHC, según la model card) |
| Parámetros totales | 9B (según el nombre del modelo base; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | 16K durante entrenamiento; 8K recomendado en inferencia con 24 GB (configurable hasta el límite del modelo base) |
| Tipos de cuantización | Q4_K_M (5,82 GB); mHC routing, conv y norms mantenidos en F32 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tokenizer y chat template embebidos) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura denominada `sensenova_loop` en llama.cpp, con soporte de MTP (multi-token prediction) y enrutamiento mHC. Sobre este base se aplicó un adaptador LoRA con rango r=32 y alpha=64, fusionado en los pesos mediante `scripts/merge_lora.py` del repositorio `github.com/dionaditya/snl-loop-lora`.

El entrenamiento del adaptador consistió en 180 pasos de 32.768 tokens por paso, con una ventana de 16K tokens sin truncado de muestras, sumando 6,45 millones de tokens. La pérdida de evaluación pasó de 0,3211 a 0,2930. Durante el entrenamiento se cuantizó el modelo base a 4-bit NF4 sobre una RTX 4090 de 24 GB, alcanzando aproximadamente 600 tokens por segundo con un pico de 20 GiB de memoria. La conversión a GGUF se realizó con la PR #32588 de llama.cpp (commit `0c2287f9c`) y la cuantización con `llama-quantize` estándar, sin imatrix.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y generación de código (el ejemplo de la model card muestra la generación de una animación SVG de 120 líneas).
- Contexto extendido: entrenado con ventana de 16K tokens, útil para documentos largos y conversaciones multi-turno.
- Soporte de chat template embebido (compatible con `--jinja` en llama.cpp).
- Compatibilidad con servidor OpenAI-compatible vía `llama-server`.
- Capacidades de agente y tool calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Generación de código en local: el modelo puede producir código como animaciones SVG o scripts completos usando llama.cpp en un equipo Apple Silicon de 24 GB, aprovechando la cuantización Q4_K_M y el contexto de 8K.
- Asistente conversacional bilingüe inglés-chino: el soporte nativo de ambos idiomas permite desplegar un chatbot local para usuarios que trabajan en entornos mixtos.
- Procesamiento de documentos largos: la ventana de entrenamiento de 16K tokens permite resumir o analizar contratos, informes o artículos extensos sin dividirlos en fragmentos.
- Servidor OpenAI-compatible en local: mediante `llama-server` se puede exponer una API compatible con OpenAI para integrar el modelo en aplicaciones existentes sin cambios de código.
- Prototipado de aplicaciones de contexto largo: el adaptador LoRA específico para long-context permite experimentar con tareas que requieren mantener información durante miles de tokens en un entorno de desarrollo con recursos limitados.
- Inferencia en portátiles Apple Silicon: la configuración recomendada (`-ngl 99 -fa on`, 8K de contexto, ~7 GB con KV cache) permite ejecutar el modelo en Macs de 24 GB sin GPU dedicada.
- Evaluación de arquitecturas experimentales: el soporte de MTP y enrutamiento mHC lo hace útil para investigar técnicas de predicción multi-token y enrutamiento dinámico en modelos de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB con contexto de 8K en cuantización Q4_K_M, incluyendo KV cache.
- GPU recomendadas: Apple Silicon de 24 GB (M-series) es el hardware objetivo declarado; también puede ejecutarse en GPUs con al menos 8 GB de VRAM.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y en Macs de 24 GB; el tamaño del archivo cuantizado es de 5,82 GB.
- Opciones de despliegue: llama.cpp (requiere build con la PR #32588), `llama-cli` y `llama-server` (OpenAI-compatible). No se menciona soporte para vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible para inferencia; durante el entrenamiento se alcanzaron ~600 tok/s en una RTX 4090 con el modelo base en 4-bit NF4.
- Script de conveniencia: `run_mac.sh` en `github.com/dionaditya/snl-loop-lora` automatiza la compilación, descarga y ejecución en Mac.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B long-context LoRA GGUF | 9B | 16K (entrenamiento) / 8K (recomendado en 24 GB) | Apache 2.0 | Hugging Face (GGUF) | Adaptador LoRA fusionado, requiere llama.cpp con PR #32588 |
| SenseNova-Loop-9B (base) | 9B | no disponible | no disponible en la información | Hugging Face | Modelo base sin adaptador long-context |
| dionaditya/sensenova-loop-9b-longctx-lora | 9B | 16K (entrenamiento) | Apache 2.0 | Hugging Face | Adaptador LoRA en formato original (no GGUF) |

No se dispone de datos de benchmarks para comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El soporte de `sensenova_loop` en llama.cpp aún no está fusionado en master; es necesario compilar desde la rama de la PR #32588, lo que complica el despliegue en producción.
- Solo se ha publicado una cuantización (Q4_K_M); no hay variantes Q8, Q5 o Q6 disponibles en el repositorio.
- Idiomas limitados a inglés y chino; no hay soporte declarado para español ni otros idiomas.
- El recuento de parámetros no está verificado; el tamaño de 9B proviene del nombre del modelo base.
- Riesgo de alucinación: no se ha documentado evaluación específica de fidelidad; como modelo de 9B cuantizado a 4-bit, puede degradarse en tareas de razonamiento complejo.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base SenseNova-Loop-9B debe verificarse por separado para confirmar compatibilidad de licencias.
- La cuantización Q4_K_M sin imatrix puede introducir pérdida de calidad frente al BF16 original, especialmente en tareas sensibles a precisión numérica.
- El adaptador LoRA fue entrenado con solo 6,45 millones de tokens y 180 pasos, lo que sugiere un ajuste limitado que podría no generalizar a dominios muy distintos del conjunto de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del rendimiento real.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/dionaditya/sensenova-loop-9b-longctx-lora-gguf
- Adaptador LoRA original: https://huggingface.co/dionaditya/sensenova-loop-9b-longctx-lora
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Repositorio de scripts: https://github.com/dionaditya/snl-loop-lora
- PR de llama.cpp con soporte `sensenova_loop`: https://github.com/ggml-org/llama.cpp/pull/32588
