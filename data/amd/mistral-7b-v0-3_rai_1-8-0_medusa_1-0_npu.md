# amd/Mistral-7B-v0.3_rai_1.8.0_medusa_1.0_npu

## Resumen

El modelo `amd/Mistral-7B-v0.3_rai_1.8.0_medusa_1.0_npu` es una distribución optimizada de Mistral-7B-v0.3 preparada por AMD para su plataforma Ryzen AI, orientada a la ejecución en la NPU integrada de los procesadores AMD Ryzen AI (arquitectura XDNA/XDNA2). No se trata de un modelo entrenado desde cero por AMD, sino de un artefacto de despliegue: los pesos originales de Mistral-7B-v0.3 se convierten a formato ONNX y se combinan con cabezales Medusa de decodificación especulativa, empaquetados bajo el runtime Ryzen AI 1.8.0.

La propuesta de valor es permitir inferencia local de un transformer de 7.000 millones de parámetros sobre la NPU de un PC con Ryzen AI, sin depender de una GPU dedicada. La inclusión de Medusa añade decodificación especulativa con múltiples cabezales para acelerar la generación token a token, una técnica especialmente útil cuando el hardware objetivo tiene poca capacidad de cómputo paralelo en comparación con una GPU de datacenter.

El repositorio está restringido (gated) y, en el momento de redactar esta ficha, no registra descargas ni interacciones en Hugging Face. La información pública disponible se limita a los metadatos del repositorio: etiquetas `onnx`, `ryzenai`, `m1.0_npu`, licencia Apache 2.0, idioma inglés declarado y un tamaño de 8,9 GB, coherente con pesos en precisión reducida (aproximadamente 4 bits) más los artefactos de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) con cabezales Medusa de decodificación especulativa, exportado a ONNX para NPU Ryzen AI |
| Parametros totales | 7.000 millones (modelo base); parámetros adicionales de los cabezales Medusa no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Mistral-7B-v0.3 soporta 32.768 tokens, pero la ventana efectiva de este artefacto no se especifica) |
| Tipos de cuantizacion | no disponible; el tamaño del repo (8,9 GB) sugiere pesos cuantizados, probablemente en torno a 4 bits |
| Idiomas soportados | inglés (declarado en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime Ryzen AI 1.8.0, target `m1.0_npu`) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-v0.3, un transformer decoder-only con atención de ventana deslizante, RoPE, GQA (grouped-query attention) y activación SwiGLU, entrenado por Mistral AI sobre datos mayoritariamente en inglés y publicado bajo Apache 2.0. La versión v0.3 amplía el vocabulario y el contexto respecto a versiones anteriores. AMD no ha reentrenado este modelo: el artefacto consiste en la conversión de los pesos a ONNX y su empaquetado para el runtime Ryzen AI, junto con los cabezales Medusa.

Medusa es una técnica de decodificación especulativa que añade varios cabezales lineales sobre las representaciones ocultas del modelo para predecir varios tokens futuros en paralelo, verificados después contra el modelo base. Esto reduce el número de pasos secuenciales de decodificación y mejora el throughput en hardware con latencia por paso relativamente alta, como una NPU. No se dispone de información sobre el proceso de entrenamiento de los cabezales Medusa incluidos (datos, número de cabezales, longitud de la cadena especulativa) ni sobre calibración de cuantización.

## Capacidades

- Generación de texto en inglés con la calidad del modelo base Mistral-7B-v0.3: redacción, resumen, extracción de información y respuesta a preguntas.
- Razonamiento de propósito general y tareas de conocimiento enciclopédico propias de un modelo de 7B.
- Generación de código y asistencia de programación básica, heredada del modelo base.
- Decodificación especulativa mediante cabezales Medusa, orientada a reducir la latencia de generación en NPU.
- Ejecución local en NPU Ryzen AI, sin GPU dedicada, a través del runtime Ryzen AI 1.8.0.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Asistentes locales en portátiles y equipos de sobremesa con Ryzen AI: el modelo se ejecuta sobre la NPU y libera la GPU y la CPU para otras tareas, lo que permite un asistente de texto siempre disponible sin conexión a la nube.
- Procesamiento de documentos confidenciales en local: resumen y extracción de información de contratos, informes o correos sin enviar datos a un servicio externo, aprovechando que toda la inferencia ocurre en el dispositivo.
- Generación de borradores de texto en herramientas de productividad ofimática: integración en editores o clientes de correo mediante el runtime Ryzen AI para autocompletado y reescritura de párrafos.
- Prototipado de aplicaciones de IA en el borde (edge): validación de pipelines de generación de texto en hardware de PC con NPU antes de trasladarlos a servidores, usando el mismo modelo base que en producción.
- Chatbot de soporte interno en entornos con requisitos de soberanía de datos: despliegue en estaciones de trabajo corporativas con Ryzen AI, sin dependencia de APIs externas.
- Evaluación comparativa de decodificación especulativa: uso del artefacto Medusa para medir la ganancia de throughput frente a la decodificación autoregresiva estándar en NPU, útil para equipos que investigan aceleración de inferencia.
- Generación de código asistida en entornos de desarrollo aislados: autocompletado y explicación de fragmentos de código en máquinas sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en procesadores AMD Ryzen AI (target `m1.0_npu` del runtime Ryzen AI 1.8.0). No está pensado para GPU ni para CPU genérica.
- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en la NPU y en memoria del sistema. El tamaño del repositorio es de 8,9 GB, por lo que se recomienda al menos 16 GB de RAM del sistema para cargar los artefactos y trabajar con holgura.
- GPU recomendadas: no aplica; el artefacto está empaquetado para NPU. Para ejecutar Mistral-7B-v0.3 en GPU se debería usar el repositorio original de Mistral AI.
- Compatibilidad con GPU de consumo: no disponible para este artefacto concreto; el formato ONNX y el runtime específico de Ryzen AI limitan su portabilidad.
- Opciones de despliegue: runtime Ryzen AI 1.8.0 (ONNX Runtime con proveedor de ejecución para NPU). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / target | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amd/Mistral-7B-v0.3_rai_1.8.0_medusa_1.0_npu | 7B | no disponible | ONNX para NPU Ryzen AI | Apache 2.0 | Gated en Hugging Face |
| mistralai/Mistral-7B-v0.3 | 7B | 32.768 tokens | safetensors, GPU/CPU | Apache 2.0 | Público |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 tokens | safetensors, GPU/CPU | Apache 2.0 | Público |
| Versiones GGUF de Mistral-7B (p. ej. TheBloke) | 7B | según variante | GGUF, CPU/GPU | Apache 2.0 | Público |

La diferencia clave frente a estas alternativas no es de calidad del modelo, sino de plataforma: el artefacto de AMD es el único de la tabla diseñado para ejecutarse en la NPU de Ryzen AI, a costa de menor portabilidad y de un acceso restringido.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Portabilidad muy limitada: los artefactos ONNX y el runtime Ryzen AI 1.8.0 están atados a la NPU de procesadores Ryzen AI; no se espera que funcionen en GPU NVIDIA, AMD u otras NPU sin reconversión.
- Idioma: los metadatos solo declaran inglés; el rendimiento en castellano no está garantizado ni documentado.
- Ventana de contexto efectiva: no documentada para este artefacto; no se debe asumir el contexto de 32.768 tokens del modelo base sin verificación.
- Riesgo de alucinación: inherente a un modelo de 7B; inadecuado para tareas que exijan veracidad factual estricta sin verificación posterior.
- Sesgos: no se ha publicado información sobre evaluación de sesgos para este artefacto; hereda los del modelo base y de sus datos de entrenamiento.
- Decodificación Medusa: la salida de los cabezales especulativos se verifica contra el modelo base, por lo que la calidad final debería mantenerse, pero no se han publicado métricas de aceptación ni de latencia para esta combinación concreta.
- Sin datos de producción: cero descargas y cero interacciones registradas; no hay evidencia pública de uso en producción ni informes de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del runtime Ryzen AI y de los artefactos de AMD, que pueden tener condiciones propias distintas de la licencia del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amd/Mistral-7B-v0.3_rai_1.8.0_medusa_1.0_npu
- Modelo base Mistral-7B-v0.3: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Ryzen AI (documentación de AMD): https://www.amd.com/en/products/software/ryzen-ai.html
- Paper de Medusa (decodificación especulativa): https://arxiv.org/abs/2401.10774
