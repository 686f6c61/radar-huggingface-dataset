# Drednauts/rapidtt-qwen4-35b-a3b

## Resumen

rapidtt-qwen4-35b-a3b es una conversión de los pesos de Qwen/Qwen4-35B-A3B al formato propietario del motor de inferencia RapidTT, desarrollado por Drednauts Engineering para aceleradores Tenstorrent Blackhole. No es un modelo entrenado desde cero: se trata de una versión cuantizada y reorganizada del modelo MoE de Alibaba, publicada el 25 de diciembre de 2026 con licencia Apache 2.0.

El paquete incluye dos niveles de calidad (`standard` de 45,1 GB y `high` de 61,6 GB) y una tabla de n-gramas de 21,8 GB correspondiente a los valores oficiales reordenados. Con `standard` sobre una tarjeta Blackhole P150A se miden 259 tok/s para un usuario y 698 tok/s agregados para ocho usuarios concurrentes, lo que lo convierte en una alternativa de despliegue en hardware no GPU.

La relevancia de esta ficha es acotada: los archivos solo pueden leerse con RapidTT (versión `v0.1.0-alpha.1` en el momento de publicación) y el formato puede cambiar sin aviso, obligando a redescargar los pesos. Es útil para quienes ya operan tarjetas Blackhole y quieren ejecutar Qwen4-35B-A3B localmente sin GPU NVIDIA.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base Qwen/Qwen4-35B-A3B; transformador sin detalles adicionales en la información disponible |
| Parametros totales | 35B (según el nombre del modelo base); el reparto exacto y el número de expertos no están detallados en la información proporcionada |
| Parametros activos | 3B aproximados (sufijo "A3B" del nombre del modelo base); no confirmado en la model card |
| Longitud de contexto | no disponible (se menciona lectura de entradas de 16k tokens en las pruebas de rendimiento) |
| Tipos de cuantizacion | Expertos y copia del head del draft: block floating point de 4 bits, redondeo por experto ajustado a los inputs de las filas que lo seleccionan. Otras matrices: 8 bits (round-to-nearest). Embeddings y router: BF16. Normas: FP32. Encoder de imagen (`vision-5/`): 8 bits, con algunas matrices redondeadas a 5 bits efectivos. Dos niveles: `standard` (45,1 GB) y `high` (61,6 GB) |
| Idiomas soportados | No disponibles en la model card; los textos de calibración cubren 9 idiomas |
| Licencia | Apache 2.0 (Copyright 2026 Alibaba Cloud, heredada del modelo base) |
| Formato de pesos | Formato propio de RapidTT para Tenstorrent Blackhole (no es safetensors ni GGUF estándar); solo legible por RapidTT |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un modelo de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos, según indica su denominación. La model card de esta conversión no aporta datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO), por lo que esos apartados quedan como no disponibles.

La innovación de esta publicación está en la cuantización orientada al hardware. El 94 % de los pesos (los expertos) está en block floating point de 4 bits, con redondeo por experto ajustado a las filas que efectivamente lo seleccionan y propagación del error a otras entradas; las matrices restantes son de 8 bits y el router, embeddings y normas se conservan en BF16/FP32. La calibración se realizó con aproximadamente 315 000 tokens divididos en tres grupos: (1) conversaciones, agentes, herramientas, matemáticas y código; (2) manuales, documentos, código y JSON en 9 idiomas; (3) novelas y enciclopedias en 9 idiomas. El encoder de visión se ajustó además con 10 imágenes (muestras de OpenCV, documentos dibujados y un gráfico) cuyos nombres y SHA-256 están en `index.json`. Se incluye además una tabla de n-gramas de 21,8 GB (valores oficiales reordenados), probablemente destinada a decodificación especulativa, aunque la model card no lo explicita.

## Capacidades

- Generación de texto general y conversación multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Capacidad de razonamiento y matemáticas, apoyada por la calibración en matemáticas, código y agentes.
- Generación y comprensión de código, incluyendo JSON y documentos estructurados (presentes en la calibración).
- Capacidades de visión a través del encoder de imagen incluido (`vision-5/`), con cuantización de 8 bits y algunas matrices a 5 bits efectivos.
- Soporte de agentes y uso de herramientas: la calibración del primer grupo incluye conversaciones, agentes y herramientas.
- Capacidad multilingüe: la calibración cubre 9 idiomas (no se enumeran en la model card).
- N-gram table de 21,8 GB incluida, orientada presumiblemente a acelerar la decodificación.
- No se indica si soporta etiquetas think, modo de razonamiento explícito o niveles de pensamiento en la información disponible.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: despliegue de Qwen4-35B-A3B en tarjetas Blackhole P150A sin GPU NVIDIA, con las cargas de trabajo típicas del modelo base (chat, código, visión) ejecutándose sobre RapidTT.
- Servidores de chat concurrente de baja latencia: en configuración `1 × 2` con nivel `standard` el motor mide 415 tok/s para un usuario y 1 149 tok/s agregados con ocho usuarios simultáneos, adecuado para asistentes internos de equipo.
- Procesamiento de documentos largos: la configuración `1 × 2` lee entradas de 16 000 tokens a 26 755 tok/s, por lo que el `prefill` de documentos extensos no domina la latencia en flujos de extracción y resumen.
- RAG y búsqueda aumentada: el modelo base combina contexto moderado con capacidades de agente; la tabla n-grama puede mejorar la velocidad de generación en consultas repetitivas dentro de corpus fijos.
- Despliegue multilingüe interno: la calibración en 9 idiomas sugiere cobertura razonable para asistentes en organizaciones con soporte en varios idiomas (aunque la model card no enumera cuáles).
- Evaluación e investigación en hardware Tenstorrent: como banco de pruebas para medir cuantización de MoE en 4 bits y su impacto en KL (0,0614 en `standard`, 0,0221 en `high`) frente a los pesos oficiales.
- Prototipado de pipelines de agentes en entornos sin CUDA: los comandos `rapidtt get` y `rapidtt serve` permiten montar un servidor con API HTTP sin conversión previa de pesas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí aporta métricas de fidelidad frente a los pesos oficiales y de velocidad medidas en Blackhole P150A:

| Nivel | KL vs. oficial | Coincidencia primera opción | GB (1 host) | GB (2 hosts, cada uno) |
|---|---:|---:|---:|---:|
| standard | 0,0614 | 90,1 % | 45,1 | 45,1 |
| high | 0,0221 | 94,5 % | 61,6 | 61,6 |

| Configuración | Nivel | tok/s (1 usuario) | tok/s (8 usuarios) | Prefill 16k (tok/s) |
|---|---|---:|---:|---:|
| 1 host × 1 tarjeta | standard | 259 | 698 | 17 266 |
| 1 host × 2 tarjetas | standard | 415 | 1 149 | 26 755 |
| 1 host × 2 tarjetas | high | 326 | 815 | 23 910 |
| 2 hosts × 2 tarjetas | standard | 540 | 1 706 | 50 560 |
| 2 hosts × 2 tarjetas | high | 500 | 1 241 | 30 717 |

Medido el 26 de diciembre de 2026 sobre dos PC con Ryzen 5 7600X y 128 GB de RAM, dos tarjetas por PC (PCIe Gen5 ×16 y Gen4 ×4), enlazados por 800 Gb/s. No se han medido otras máquinas.

## Requisitos de hardware

- VRAM: no aplica en sentido estricto al ser hardware Tenstorrent Blackhole; la memoria consumida depende de la configuración (`standard` en 1, 2 o 4 tarjetas; `high` en 2 o 4).
- Tarjetas recomendadas: Blackhole P150A. El formato solo está pensado para Tenstorrent; no hay soporte de GPU NVIDIA en la información disponible.
- GPU de consumo: no cabe en consumer GPU NVIDIA; no se indica compatibilidad con otras GPUs.
- Opciones de despliegue: RapidTT (`v0.1.0-alpha.1` o posterior). Comandos: `bin/rapidtt setup`, `bin/rapidtt get qwen4-35b-a3b:standard --cards N`, `bin/rapidtt serve qwen4-35b-a3b`. Para dos hosts, usar `--host 0` y `--host 1` con `--cards 4`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: los medidos en el apartado de benchmarks (por ejemplo, 259 tok/s de generación en `1 × 1 standard` y 540 tok/s en `2 × 2 standard`).
- Almacenamiento: 45,1 GB en `standard`, 61,6 GB en `high`; el repo ocupa 80,2 GB por incluir ambos niveles y la tabla n-grama de 21,8 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| rapidtt-qwen4-35b-a3b | 35B totales / ~3B activos | no disponible | Apache 2.0 | Tenstorrent Blackhole (RapidTT) | HF, 25-12-2026 |
| Qwen/Qwen4-35B-A3B (oficial) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GPUs convencionales (requiere motor compatible con safetensors/BF16) | HF, revision `c93e56b8...` |
| Otras cuantizaciones del mismo modelo base | 35B totales / ~3B activos | heredado | Apache 2.0 | GPUs con vLLM, llama.cpp, etc. | no disponible en la búsqueda |

El único modelo directamente comparable es el Qwen4-35B-A3B oficial: esta conversión pierde fidelidad (KL 0,0614 en `standard`, 0,0221 en `high`) pero gana en velocidad de despliegue sobre Blackhole. Cualquier cuantización alternativa (GGUF, AWQ, etc.) del mismo modelo base es técnicamente comparable en calidad, pero no se ejecuta en RapidTT ni en Blackhole sin conversión adicional.

## Limitaciones y advertencias

- Formato propietario: los archivos solo pueden leerse con RapidTT. No son safetensors ni GGUF; no se pueden cargar en vLLM, llama.cpp, Ollama, TGI ni transformers de forma directa.
- Estado alfa: RapidTT está en `v0.1.0-alpha.1`. El formato de los archivos puede cambiar sin aviso y obligar a redescargar los pesos.
- Despliegue limitado a hardware Tenstorrent Blackhole P150A; probado solo en un tipo de máquina (Ryzen 5 7600X, 128 GB RAM).
- Pérdida de fidelidad frente al modelo base medible en KL (0,0614 en `standard`; 0,0221 en `high`) y coincidencia de primera opción del 90,1 % y 94,5 % respectivamente. No hay benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- Calibración no publicada: el grupo (1) contenía registros de conversaciones, por lo que los textos de calibración no se distribuyen; esto dificulta auditar el ajuste de la cuantización.
- Limitaciones heredadas del modelo base (sesgos, riesgo de alucinación) no documentadas en esta model card; deben consultarse en la del modelo Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el formato de archivos y el motor RapidTT condicionan la portabilidad; no se indican garantías de soporte ni compromisos de compatibilidad futura.
- Idiomas no enumerados explícitamente; la calibración cubre 9 idiomas pero no se especifica cuáles.
- El paquete incluye la tabla n-grama de 21,8 GB dentro del repo; el tamaño total de 80,2 GB es significativamente mayor que el de los pesos activos, relevante para almacenamiento y descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drednauts/rapidtt-qwen4-35b-a3b
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio RapidTT: https://github.com/Drednauts-Engineering/RapidTT
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
