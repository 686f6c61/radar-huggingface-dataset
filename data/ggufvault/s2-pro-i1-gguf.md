# ggufvault/s2-pro-i1-GGUF

## Resumen

`ggufvault/s2-pro-i1-GGUF` es una cuantización GGUF creada por ggufvault a partir del modelo base `fishaudio/s2-pro`, un modelo de la familia `fish_qwen3_omni` con 4.032.298.496 parámetros según los metadatos del Hub (la model card indica 4,56B). El paquete ofrece ficheros cuantizados de tipo no lineal (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) generados con llama.cpp e imatrix, pensados para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite desplegar un modelo multilingüe (zh, en, ja, ko, es, pt, ar, ru) con plantilla ChatML preparada para razonamiento y tool calling en hardware de consumo, sin depender de infraestructura en la nube. El modelo base está etiquetado como `text-to-speech` y `instruction-following`, lo que sugiere capacidades conversacionales y posible síntesis de voz, aunque la información proporcionada no detalla el pipeline de audio.

El repositorio ocupa 7,0 GB y acumula 1.261 descargas, con licencia `other` (no estándar), lo que obliga a revisar los términos del modelo base antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `fish_qwen3_omni` (transformer, según la etiqueta de arquitectura del repo) |
| Parámetros totales | 4.032.298.496 (metadatos del Hub); la model card indica 4,56B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (cuantización no lineal con imatrix); los K-quants estándar Q8_0, Q6_K, Q5_K_M y Q4_K_M están en un repositorio separado |
| Idiomas soportados | zh, en, ja, ko, es, pt, ar, ru |
| Licencia | other |
| Formato de pesos | GGUF (también etiquetado como transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada es `fish_qwen3_omni`, una variante de la familia Qwen3 orientada a modalidades ómnicas según la nomenclatura, aunque la información disponible no especifica si se trata de un transformer denso, MoE o híbrido, ni detalla la composición exacta de capas, atención o cabezales. El número de parámetros totales ronda los 4.000 millones, lo que sitúa al modelo en la categoría de modelos pequeños-medianos aptos para inferencia local.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo fases de RLHF, DPO o ajuste por preferencias. Lo que sí documenta la model card es el proceso de cuantización: se empleó el corpus de calibración `bartowski_v6` (mezcla híbrida de chat, tool calling, código y chain-of-thought) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). La cuantización aplica protección de tensores de salida y embeddings en Q8_0 (`sota_protect`), lo que reduce la degradación típica de las cuantizaciones agresivas IQ.

La plantilla de chat es ChatML estilo Qwen, con etiquetas think para el modo de razonamiento y soporte de tool calling mediante bloques `<tool_call>`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generación de texto conversacional e instruccional en ocho idiomas (chino, inglés, japonés, coreano, español, portugués, árabe y ruso).
- Modo de razonamiento con etiquetas think, gestionado por la plantilla ChatML incluida en el GGUF.
- Tool calling / function calling mediante JSON dentro de etiquetas `<tool_call>`, con soporte de multi-step tool use según la plantilla Jinja2.
- Razonamiento matemático y resolución de problemas, respaldado por la inclusión de GSM8K en el corpus de calibración.
- Generación de código, con Python presente en el dataset de calibración (`python_code_instructions_18k_alpaca`).
- Capacidades de text-to-speech según las etiquetas del repositorio, aunque la información disponible no detalla el pipeline de audio ni los formatos soportados.
- Compatibilidad con endpoints y runtimes estándar (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente conversacional local multilingüe: el modelo cubre ocho idiomas y puede gestionar diálogos multi-turno con plantilla ChatML, adecuado para despliegues en escritorio o entornos sin conexión.
- Agentes con tool calling en flujos de automatización: la plantilla Jinja2 soporta múltiples llamadas a herramientas con respuestas `<tool_response>`, lo que permite orquestar APIs y funciones desde un runtime local.
- Generación y revisión de código en estaciones de trabajo: la inclusión de instrucciones de Python en la calibración y el soporte de tool calling lo hacen útil como asistente de programación en IDE o pipelines de CI/CD.
- Resolución de problemas matemáticos y razonamiento paso a paso: el modo think y la presencia de GSM8K en la calibración permiten tareas de cálculo y explicación estructurada.
- Atención al cliente automatizada en varios idiomas: con 4B parámetros y cuantización IQ, puede ejecutarse en hardware modesto para respuestas en español, portugués, árabe o ruso sin depender de servicios externos.
- Prototipado de aplicaciones de voz: la etiqueta `text-to-speech` sugiere integración en pipelines de síntesis, aunque habría que validar el soporte real de audio en el runtime elegido.
- Evaluación comparativa de cuantizaciones: al existir versiones IQ y K-quants del mismo modelo, sirve para medir el impacto de la cuantización en calidad y velocidad en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3 GB para IQ3_M, 3,5-4 GB para IQ4_XS e IQ4_NL, considerando el tamaño del repositorio (7,0 GB con todos los ficheros) y un contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para ejecución cómoda; A100, H100 o L40S para despliegues con mayor concurrencia o contexto extendido.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM usando IQ3_M o IQ4_XS; con 8-12 GB se puede usar IQ4_NL con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es compatible con transformers al estar etiquetado como tal.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/s2-pro-i1-GGUF | ~4,03B (4,56B según model card) | no disponible | zh, en, ja, ko, es, pt, ar, ru | other | GGUF en Hugging Face |
| ggufvault/s2-pro-GGUF (K-quants) | ~4,03B | no disponible | zh, en, ja, ko, es, pt, ar, ru | other | GGUF en Hugging Face |
| fishaudio/s2-pro (base) | ~4,03B | no disponible | zh, en, ja, ko, es, pt, ar, ru | other | Pesos originales en Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other`: no es una licencia estándar abierta; es imprescindible revisar los términos del modelo base `fishaudio/s2-pro` antes de cualquier uso comercial o redistribución.
- La cuantización IQ3_M introduce pérdida de precisión notable frente a los pesos originales; para tareas sensibles conviene usar IQ4_NL o los K-quants del repositorio separado.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar aplicaciones con ventanas largas.
- El modelo puede alucinar, especialmente en cuantizaciones agresivas y en idiomas con menos presencia en el corpus de calibración (árabe, ruso, coreano).
- La capacidad de text-to-speech está etiquetada pero no se detalla su funcionamiento en el GGUF; podría no estar operativa en todos los runtimes.
- El corpus de calibración está orientado a chat, tool calling, código y matemáticas; el rendimiento en dominios especializados (jurídico, médico, científico) no está validado.
- Los parámetros declarados difieren entre los metadatos del Hub (4.032.298.496) y la model card (4,56B); conviene verificar el conteo real antes de dimensionar hardware.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/s2-pro-i1-GGUF
- Repositorio de K-quants: https://huggingface.co/ggufvault/s2-pro-GGUF
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
