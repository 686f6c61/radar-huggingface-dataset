# m1rkocasu/Apertus-v1.5-8B-text-MLX-4bit-DWQ

## Resumen

Apertus v1.5 8B text — MLX 4-bit DWQ es una conversión cuantizada del modelo base `swiss-ai/Apertus-v1.5-8B`, el modelo abierto multilingüe de la Swiss AI Initiative (EPFL, ETH Zurich y CSCS). La conversión la mantiene el usuario independiente `m1rkocasu` y está pensada para ejecución local en Apple silicon mediante MLX, usando cuantización de 4 bits con la técnica DWQ (distilled weight quantization). El repositorio contiene únicamente la rama de texto del modelo: no incluye torres de visión ni audio.

El modelo tiene 8.053.338.240 parámetros (8,05B) en formato original, con arquitectura `ApertusForCausalLM` de 32 capas, tamaño oculto de 4096, 32 cabezas de atención y 8 cabezas clave-valor, función de activación xIELU y vocabulario de 131.072 tokens. En esta versión cuantizada, los pesos ocupan aproximadamente 4,2 GiB en memoria unificada y el repositorio pesa 4,6 GB, lo que permite ejecutarlo con comodidad en Macs de 16 GB y, con contextos cortos, en equipos de 8 GB.

Su relevancia radica en que ofrece una alternativa abierta (licencia Apache 2.0) y ejecutable en hardware de consumo para tareas de generación de texto multilingüe, con un modo de deliberación ("thinking") habilitado por defecto y una ventana de contexto declarada de hasta 262.144 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `ApertusForCausalLM` (transformer decoder-only), 32 capas, hidden size 4096, 32 cabezas de atención, 8 cabezas KV, activación xIELU |
| Parámetros totales | 8.053.338.240 (8,05B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (se recomienda usar 16K–32K en LM Studio para reducir la memoria de la caché KV) |
| Tipos de cuantización | 4-bit DWQ (distilled weight quantization) |
| Idiomas soportados | Multilingüe (el repositorio no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de tipo `ApertusForCausalLM` con 32 capas, dimensión oculta de 4096, 32 cabezas de atención y 8 cabezas clave-valor (atención con GQA). La función de activación es xIELU, una variante paramétrica de ELU utilizada en lugar de las activaciones habituales. El vocabulario comprende 131.072 tokens de texto, lo que facilita la cobertura multilingüe.

Esta ficha corresponde a una conversión cuantizada en 4 bits mediante DWQ (distilled weight quantization) a formato MLX, realizada de forma independiente a la publicación oficial de Apertus. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo incorpora un modo de deliberación con etiquetas think (`enable_thinking`), habilitado por defecto en la plantilla de chat (`chat_template.jinja`) y que se desactiva automáticamente cuando se pasan herramientas (tools), siguiendo la recomendación del modelo original.

## Capacidades

- Generación de texto conversacional y de propósito general en modo chat.
- Razonamiento con modo de deliberación (etiquetas think), activado por defecto y desactivable mediante `enable_thinking=False` o modificando la plantilla Jinja.
- Soporte multilingüe (el modelo base está etiquetado como multilingüe; la lista concreta de idiomas no está disponible).
- Soporte de herramientas (tool calling): la deliberación se desactiva automáticamente cuando se pasan herramientas, según la recomendación del modelo original.
- Capacidad de contexto largo, con soporte declarado de hasta 262.144 tokens.
- Esta versión es solo texto: no procesa imágenes ni audio (existe una build multimodal separada).
- Integración con LM Studio, `mlx-lm` (incluido `mlx_lm.server` con API compatible con OpenAI) y oMLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto de 16K–32K tokens en LM Studio sobre Apple silicon, con un consumo de memoria de unos 4,2 GiB, lo que lo hace viable en equipos de 16 GB sin GPU dedicada.
- Procesamiento de documentos largos: gracias a la ventana declarada de hasta 262.144 tokens, puede emplearse para resumir o responder preguntas sobre contratos, informes o expedientes extensos, siempre que la memoria unificada disponible permita sostener la caché KV.
- Generación de código y asistencia técnica en local: puede integrarse en editores o flujos de trabajo mediante `mlx_lm.server`, que expone un endpoint compatible con OpenAI, permitiendo sustituir llamadas a la nube por inferencia local en tareas de autocompletado y explicación de código.
- Atención al cliente automatizada en escenarios con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, es adecuado para entornos donde los datos no pueden salir del equipo, gestionando diálogos multi-turno con plantilla de chat.
- Prototipado de agentes y flujos con herramientas: el soporte de tool calling y la desactivación automática del modo de deliberación al pasar herramientas permiten construir agentes sencillos que encadenen llamadas a funciones en local.
- Traducción y redacción multilingüe en equipos de desarrollo: su vocabulario de 131.072 tokens y su etiquetado multilingüe lo hacen útil para tareas de traducción y generación de textos en varios idiomas, aunque la lista exacta de idiomas no está documentada.
- Evaluación e investigación en Apple silicon: sirve como banco de pruebas para estudiar el efecto de la cuantización DWQ de 4 bits frente al modelo base en tareas de razonamiento con y sin deliberación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 4,2 GiB para los pesos en 4 bits DWQ (repositorio de 4,6 GB), más la memoria de la caché KV según la longitud de contexto.
- Compatibilidad: funciona con comodidad en Macs Apple silicon de 16 GB; cabe en Macs de 8 GB con contextos cortos.
- GPU recomendadas: hardware Apple silicon (unified memory); no está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Despliegue: LM Studio (runtime MLX), `mlx-lm` (CLI, Python y `mlx_lm.server` con API compatible con OpenAI) y oMLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Recomendación de contexto: fijar 16K–32K tokens en LM Studio para mantener baja la memoria de la caché KV en uso diario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus v1.5 8B text MLX 4-bit DWQ (este) | 8,05B | Hasta 262.144 tokens | 4-bit DWQ (MLX) | Apache 2.0 | Hugging Face, LM Studio, mlx-lm, oMLX |
| swiss-ai/Apertus-v1.5-8B (base) | 8,05B | Hasta 262.144 tokens | Pesos originales (no cuantizado) | Apache 2.0 | Hugging Face |
| m1rkocasu/Apertus-v1.5-8B-MLX-4bit-DWQ (multimodal) | No disponible | No disponible | 4-bit DWQ (MLX) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial, realizada de forma independiente a la publicación de Apertus; no está respaldada por la Swiss AI Initiative.
- Solo texto: no incluye visión ni audio; para esas modalidades existe una build multimodal separada.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de esta cuantización.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo base; no hay benchmarks publicados que cuantifiquen la pérdida.
- El modo de deliberación está activado por defecto y aumenta la latencia y el consumo de tokens; LM Studio no expone un interruptor nativo para la arquitectura `apertus`, por lo que hay que editar la plantilla Jinja para desactivarlo.
- La lista concreta de idiomas soportados no está documentada en el repositorio.
- El formato MLX limita su uso a Apple silicon; no es directamente desplegable en GPUs NVIDIA con vLLM o TGI.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-4bit-DWQ
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Informe técnico (arXiv): https://arxiv.org/abs/2610.15542
- Sitio de Apertus: https://apertus-ai.org/
- Guía de LM Studio para Apertus: https://apertus-ai.org/docs/user/lmstudio/#installation
- mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- LM Studio: https://lmstudio.ai/
- Build multimodal MLX 4-bit DWQ: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-4bit-DWQ
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
