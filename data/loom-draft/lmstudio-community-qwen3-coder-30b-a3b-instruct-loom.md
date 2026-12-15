# loom-draft/lmstudio-community-Qwen3-Coder-30B-A3B-Instruct-loom

## Resumen

Este repositorio publica un paquete Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF no modificado `lmstudio-community/Qwen3-Coder-30B-A3B-Instruct-GGUF`, concretamente del archivo `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf`. El modelo subyacente es Qwen3-Coder-30B-A3B-Instruct, un modelo de código de la familia Qwen3 en configuración MoE (30.000 millones de parámetros totales, 3.000 millones activos). El paquete está orientado a ejecutar ese checkpoint en GPUs AMD mediante el runtime `loom-serve` del proyecto ROCm/hrx-system, con soporte específico para Strix Halo (gfx1151).

El interés de esta publicación no reside en un modelo nuevo, sino en la portabilidad del runtime: demuestra cómo un GGUF estándar puede empaquetarse como programas Loom generados automáticamente por `loom-port`, una herramienta que traduce el grafo de inferencia sin intervención de un LLM en el bucle. Es una instantánea de desarrollo (estado "draft runtime") y no un artefacto de producción listo para usar.

La licencia declarada es MIT y el paquete expone una API compatible con OpenAI (`/v1/chat/completions`). No obstante, la propia model card advierte de que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servir estos programas, y que las mediciones de rendimiento y las puertas de corrección aún no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer; modelo base Qwen3-Coder-30B-A3B-Instruct |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por petición (configurado en el preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom usa los pesos del checkpoint Q4_K_M |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas Loom (`program/*.loom`, `weights.loom`) |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Versión de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Coder-30B-A3B-Instruct, un modelo de la familia Qwen3 con arquitectura MoE: 30B parámetros totales con 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al modelo original y no están incluidos en esta ficha.

La innovación relevante de esta publicación es de infraestructura, no de modelado: el paquete se genera con `loom-port` (commit `40c6eb6cf9`), que compila el grafo de inferencia del GGUF a programas Loom ejecutables sobre el runtime ROCm/hrx-system (commit `4804a0259e`). El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodología de medición. Se trata de un runtime en borrador: las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.

## Capacidades

- Generación de texto y código mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, adecuado para documentos y repositorios de tamaño medio.
- Tool calling / function calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / thinking mode: no aplicable en este paquete (el modelo base es la variante Instruct, sin modo thinking).
- Decodificación especulativa: no aplicable.
- Entrada de imagen y audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre GPU AMD: el paquete permite servir el modelo con `loom-serve` en GPUs AMD (Strix Halo/gfx1151) sin depender de CUDA, útil para entornos donde el hardware es APU AMD y se quiere un modelo de código de 30B con solo 3B activos.
- Autocompletado y generación de código en IDE: la ventana de 40.960 tokens permite incluir varios archivos de contexto; la API OpenAI-style facilita la integración con clientes existentes.
- Revisión de código y explicación de repositorios: con 40k tokens de contexto se pueden analizar módulos completos y generar resúmenes o sugerencias de refactorización.
- Evaluación de runtimes alternativos: este paquete sirve como banco de pruebas para comparar `loom-serve` frente a llama.cpp en el mismo GGUF, usando las puertas `golden`, `compare` y `kl` descritas en la model card.
- Prototipado de agentes de código: aunque el tool calling figura como "not determined", la API chat permite construir bucles multi-turno manuales; conviene validar antes el renderizado de herramientas.
- Despliegue en estaciones de trabajo con APU Strix Halo: el preset `--pool_backing=fixed` y `completion_spin_ns=4294967295` están pensados para reducir latencia en este hardware concreto.
- Integración con Lemonade: el comando `lemonade pull` permite descargar el paquete, aunque la model card advierte de que la versión publicada de Lemonade aún no puede servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados para Strix Halo "are not yet re-measured" y que todas las puertas de corrección figuran sin medición registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 30B parámetros, lo que sitúa el peso de los pesos en torno a 17-18 GB, aunque la cifra exacta no se proporciona en la información.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la model card.
- Compatibilidad con GPU consumer: no confirmada; el paquete está orientado a AMD vía ROCm/hrx-system, no a NVIDIA.
- Opciones de despliegue: `loom-serve` (con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull`), con la advertencia de que las versiones publicadas aún no sirven estos programas y hay que compilar `loom-serve` desde el commit de `loom-port`.
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.
- Ajustes de ejecución: `completion_spin_ns=4294967295` (espera activa de completions GPU) y `--pool_backing=fixed` (pool de memoria preasignado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Qwen3-Coder-30B-A3B-Instruct en Loom) | 30B totales / 3B activos | 40.960 tokens | MIT | Hugging Face (loom-draft) |
| Qwen3-Coder-30B-A3B-Instruct (GGUF original, lmstudio-community) | 30B totales / 3B activos | no disponible en la información | MIT (según este paquete) | Hugging Face |
| Qwen3-Coder-30B-A3B-Instruct (pesos originales Qwen) | 30B totales / 3B activos | no disponible en la información | no disponible en la información | Hugging Face |

La diferencia principal frente al GGUF original es el runtime: este paquete añade programas Loom y una tarjeta `model.json` para `loom-serve`, mientras que el GGUF se ejecuta con llama.cpp o LM Studio. El modelo subyacente es el mismo.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.
- Sin mediciones de rendimiento ni de corrección: todas las puertas figuran como "not yet re-measured" en Strix Halo.
- Tool calling y muestreo sin determinar: no hay evidencia registrada de que funcionen correctamente.
- Concurrencia limitada a 1 petición simultánea.
- Contexto efectivo limitado a 40.960 tokens por petición y salida máxima de 4.096 tokens.
- Sin soporte de visión, audio, decodificación especulativa ni modo thinking.
- Riesgo de alucinación: no se han publicado evaluaciones específicas para este paquete; aplican las limitaciones generales del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones de la licencia del modelo base Qwen3-Coder antes de uso comercial.
- El paquete está orientado a hardware AMD (gfx1151); no hay evidencia de funcionamiento en otras GPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3-Coder-30B-A3B-Instruct-loom
- Checkpoint base (GGUF): https://huggingface.co/lmstudio-community/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Proyecto ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
