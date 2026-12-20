# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-6.0bpw-H6

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por NVIDIA Labs, diseñado para tareas de razonamiento, programación agéntica y uso de herramientas. La versión analizada aquí es una cuantización EXL3 realizada por Honkware a 6,0 bits por peso (variante SC, con asignación selectiva de bits), que reduce el peso del modelo de los aproximadamente 30.000 millones de parámetros nominales a un repositorio de 24,9 GB y unos 23,1 GiB de VRAM.

La arquitectura combina capas de atención con capas Mamba-2, lo que la convierte en un modelo híbrido transformer-SSM. El modelo base emplea expertos enrutados (MoE) y expertos compartidos, con aproximadamente 12.415.903.808 parámetros almacenados en los pesos de esta cuantización. La cuantización EXL3 a 6,0 bpw mantiene una perplejidad de 8,37 frente a 8,36 del modelo sin cuantizar (un incremento del 0,16 %), con una KL media de 0,0119, lo que la sitúa como una opción de alta fidelidad para despliegue local.

Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamaño con capacidades de razonamiento y uso de herramientas en hardware de consumo de gama alta o en GPUs de servidor de gama media, manteniendo una degradación mínima respecto al modelo original. Está orientado a desarrolladores que necesitan inferencia local con soporte para agentes y coding asistido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + Mamba-2 con MoE (expertos enrutados y compartidos) |
| Parámetros totales | 30B nominales (12.415.903.808 parámetros en los pesos de esta cuantización) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 a 6,0 bpw (variante SC, codebook mul1, head bits 6); existen versiones hermanas de 2,0 a 5,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (hereda las condiciones del modelo base) |
| Formato de pesos | safetensors (formato EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base Nemotron-Labs-Cascade-3-30B-A3B emplea una arquitectura híbrida que combina bloques de atención con bloques Mamba-2 (state space model). Según la configuración de cuantización, el modelo contiene 24 tensores de atención (q/k/v/o_proj), 46 tensores Mamba-2 (in/out_proj), 46 tensores de expertos compartidos (up/down_proj) y 5.888 tensores de expertos MoE enrutados (up/down_proj). Esta distribución confirma la presencia de una capa MoE con múltiples expertos enrutados y al menos un experto compartido.

La cuantización EXL3 aplicada por Honkware utiliza asignación selectiva de bits (SC): las capas de atención, Mamba-2 y expertos compartidos se mantienen a 8 bits por peso, mientras que los expertos MoE enrutados se cuantizan entre 5 y 7 bits, con una media de 5,87 bpw. El calibrado se realizó con 250 filas y 2.048 columnas de una traza autogenerada, usando ExLlamaV3 1.7.4 y el codebook mul1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento (etiqueta `reasoning` en los metadatos del modelo).
- Programación agéntica (`agentic-coding`): generación y edición de código en flujos multi-paso.
- Uso de herramientas (`tool-use`): soporte de function calling y tool calling.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se indica soporte de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse en un IDE o en un pipeline de CI/CD para generar, revisar y corregir código, aprovechando su entrenamiento en `agentic-coding` y su soporte de tool calling para invocar linters, compiladores o tests.
- Agentes autónomos de múltiples pasos: gracias al soporte de tool use y razonamiento multi-paso, puede orquestar llamadas a APIs externas, consultar bases de datos y encadenar acciones en flujos de automatización.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto conversacional; la longitud exacta de contexto no está disponible, pero la arquitectura híbrida Mamba-2 suele permitir ventanas largas.
- Generación de código en producción: su compatibilidad con servidores OpenAI-compatible (TabbyAPI) permite sustituir directamente endpoints de OpenAI en herramientas existentes sin reescribir clientes.
- Razonamiento asistido en documentación técnica: puede resumir, explicar y responder preguntas sobre documentación interna o repositorios de código.
- Despliegue en estaciones de trabajo con GPU única: al ocupar unos 23,1 GiB de VRAM en esta cuantización, cabe en GPUs de consumo de gama alta (RTX 4090 de 24 GB) y en GPUs de servidor de gama media, lo que habilita inferencia local sin depender de la nube.
- Evaluación y experimentación con modelos MoE cuantizados: útil para investigadores que quieran comparar el impacto de la cuantización EXL3 en un MoE híbrido con Mamba-2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización frente al modelo sin cuantizar, evaluadas en `wiki2, 10x2048`:

| Métrica | Valor |
|---|---|
| Perplejidad (PPL) del modelo cuantizado | 8,37 |
| Perplejidad del modelo de referencia | 8,36 |
| Incremento de PPL (ΔPPL) | +0,16 % |
| KL mediana | 0,0045 |
| KL media | 0,0119 |
| KL p95 | 0,0389 |
| BPW efectivo | 5,9694 |

## Requisitos de hardware

- VRAM estimada para esta cuantización (6,0 bpw SC): 23,1 GiB.
- Tamaño del repositorio: 24,9 GB.
- GPU recomendadas: RTX 4090 (24 GB) para esta variante de 6,0 bpw; para variantes de menor bpw, GPUs de 8 a 16 GB (por ejemplo, RTX 4070 Ti, RTX 4080, A4000).
- Cabe en GPU de consumo: sí, en RTX 4090 para la variante de 6,0 bpw; en GPUs de 12-16 GB para variantes de 3,0 a 4,0 bpw.
- Opciones de despliegue: ExLlamaV3 (API Python directa), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo pertenece a la categoría de MoE de ~30B parámetros con arquitectura híbrida transformer-Mamba, comparable en tamaño a otros MoE de 30B, pero no se dispone de métricas de rendimiento para contrastar.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (esta cuantización) | 30B nominales (12,4B en pesos) | No disponible | OpenMDW 1.1 | Hugging Face (Honkware) |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; se recomienda consultar la documentación de seguridad del modelo base en NVIDIA.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo de lenguaje, presenta riesgo de generar contenido incorrecto.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: la licencia OpenMDW 1.1 hereda las condiciones del modelo base; la cuantización no añade restricciones adicionales, pero es necesario revisar los términos del repositorio de NVIDIA para uso comercial.
- Requiere ExLlamaV3 para la inferencia; no es compatible con llama.cpp, Ollama ni TGI en este formato.
- La cuantización EXL3 es específica de GPUs NVIDIA con soporte de las extensiones de ExLlamaV3; no funciona en CPU ni en hardware Apple Silicon.
- El modelo está marcado con `inference: false` en los metadatos, lo que indica que no se debe usar la librería estándar de transformers para cargarlo, sino el loader de ExLlamaV3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-6.0bpw-H6
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Colección de cuantizaciones SC: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- Colección de cuantizaciones EXL3 estándar: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant (herramienta de cuantización): https://github.com/Honkware/blockquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
