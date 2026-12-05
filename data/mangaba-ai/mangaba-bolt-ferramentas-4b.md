# mangaba-ai/Mangaba-Bolt-Ferramentas-4B

## Resumen

Mangaba-Bolt-Ferramentas-4B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16. Su propósito es especializar al modelo en la llamada de herramientas (tool calling o function calling): seleccionar la función correcta, rellenar los argumentos de forma exacta y abstenerse de invocar ninguna herramienta cuando la petición del usuario no la requiere. El adaptador se distribuye como pesos PEFT en formato safetensors, con un tamaño de repositorio de 0,2 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo completo.

El ajuste se realizó mediante SFT con LoRA de rango 16 y alpha 32, con una tasa de aprendizaje de 1e-4 durante una única época, empleando 2 GPU L40S. Los datos de entrenamiento provienen de conjuntos abiertos: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0), sin datos de clientes. El modelo declara soporte para portugués e inglés y una licencia OpenMDW 1.1, aunque el autor indica que el acceso está restringido y requiere aprobación.

La relevancia de esta ficha radica en que documenta un adaptador de nicho orientado a agentes y pipelines de function calling, con métricas declaradas por el autor sobre un conjunto de evaluación propio. Es importante señalar que no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que la evaluación se limita a las cifras internas reportadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 4B según su denominación) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | portugués (pt), inglés (en) |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, un transformer de aproximadamente 4B parámetros según la nomenclatura del autor. El ajuste emplea LoRA con rango 16 y alpha 32, con una tasa de aprendizaje de 1e-4, durante una sola época, sobre 2 GPU L40S. La librería declarada es PEFT y el repositorio contiene únicamente los pesos del adaptador en safetensors (0,2 GB), no el modelo completo.

Los datos de entrenamiento son conjuntos abiertos de function calling: Hermes function-calling v1 (licencia Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). El autor declara explícitamente que no se emplearon datos de clientes. La innovación principal del ajuste no es arquitectónica, sino de comportamiento: se entrena al modelo para abstenerse de llamar herramientas cuando la petición no lo requiere, un aspecto habitualmente problemático en pipelines de agentes. No se documentan técnicas adicionales como decodificación especulativa, atención lineal o RLHF/DPO.

## Capacidades

- Llamada de herramientas (tool calling / function calling): selección de la función correcta entre un conjunto de herramientas disponibles.
- Relleno de argumentos: generación de los parámetros de la función con el formato esperado.
- Abstención de llamada: capacidad de no invocar ninguna herramienta cuando la petición no la necesita, entrenada explícitamente con el conjunto xLAM irrelevance.
- Soporte de agentes: adecuado para flujos de razonamiento multi-paso que encadenan llamadas a herramientas.
- Multilingüe limitado: portugués e inglés declarados.
- Generación de texto y razonamiento general: heredados del modelo base Nemotron 3.5 Bolt E4B.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Agentes de atención al cliente: el adaptador permite decidir cuándo consultar una herramienta (por ejemplo, estado de un pedido) y cuándo responder directamente, reduciendo llamadas innecesarias gracias a su entrenamiento en abstención.
- Orquestación de APIs en backend: integración en un pipeline que recibe la intención del usuario y genera la llamada JSON exacta a un endpoint interno, con validación de argumentos.
- Asistentes de operaciones internas: selección de funciones entre un catálogo de herramientas corporativas (consulta de inventario, creación de tickets) con rellenado de parámetros a partir de lenguaje natural en portugués o inglés.
- Automatización de flujos RPA: el modelo decide qué acción ejecutar y con qué argumentos, y se abstiene cuando la tarea requiere intervención humana.
- Enrutamiento de consultas: clasificación de peticiones entrantes para decidir si deben resolverse con una herramienta o derivarse a un humano, usando la capacidad de irrelevancia aprendida.
- Prototipado de agentes multi-paso: encadenamiento de varias llamadas a herramientas en un bucle de razonamiento, aprovechando el ajuste sobre function calling para mantener formatos consistentes.
- Evaluación de pipelines de function calling: útil como componente de referencia para comparar tasas de acierto en selección de función y abstención frente a otros modelos.

## Benchmarks y rendimiento

El autor reporta métricas sobre un conjunto de evaluación propio de 100 casos de llamada y 50 casos sin herramienta adecuada, fuera del conjunto de entrenamiento:

| Metrica | Original | Ajustado |
|---|---|---|
| Ferramenta certa (función correcta) | 99% | 100% |
| Chamada exata (argumentos exactos) | 87% | 87% |
| Não chamou quando não devia (abstención correcta) | 94% | 100% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son declaradas por el autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base de 4B. Como referencia orientativa, un modelo de 4B en FP16 requiere aproximadamente 8 GB de VRAM, y en cuantización de 4 bits alrededor de 2,5-3 GB, aunque estas cifras no están confirmadas en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en 2 GPU L40S; para inferencia del modelo base de 4B son suficientes GPU consumer de gama media-alta, aunque no se documentan requisitos oficiales.
- Cabe en GPU consumer: probablemente sí para el modelo base cuantizado, pero no confirmado en la información disponible.
- Opciones de despliegue: el adaptador es PEFT, por lo que requiere cargar el modelo base con la librería PEFT (transformers + peft). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. El adaptador se especializa en function calling sobre un modelo base concreto, y no se han publicado métricas comparables frente a otros adaptadores o modelos de tool calling en la información disponible.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Mangaba-Bolt-Ferramentas-4B | Adaptador LoRA sobre base 4B | no disponible | Function calling y abstención | OpenMDW 1.1 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido: el autor indica que el uso requiere aprobación de Mangaba AI, lo que limita su disponibilidad pública pese a estar alojado en Hugging Face.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial; el autor no aclara restricciones adicionales más allá de la licencia del modelo base.
- Propiedad intelectual: el ajuste y los pesos resultantes se declaran propiedad de Mangaba AI; la titularidad está registrada a nombre del fundador hasta la constitución de la empresa, lo que puede afectar a la claridad legal para terceros.
- Evaluación limitada: las métricas reportadas provienen de un conjunto propio de 150 casos y no han sido verificadas de forma independiente; no hay benchmarks estándar publicados.
- Idiomas limitados: solo portugués e inglés declarados; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: heredado del modelo base; en function calling puede traducirse en argumentos inventados o funciones inexistentes, aunque el ajuste busca reducirlo.
- Contexto: no se documenta la longitud de contexto soportada, lo que impide evaluar su idoneidad para conversaciones o catálogos de herramientas extensos.
- Dependencia del modelo base: el adaptador no es autónomo; requiere cargar nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 y respetar su licencia.
- Sin datos de clientes en entrenamiento, según el autor, pero sin auditoría externa disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mangaba-ai/Mangaba-Bolt-Ferramentas-4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Sitio del autor: https://mangaba.ia.br
- Hermes function-calling v1: no disponible (enlace no proporcionado en la información)
- xLAM function-calling 60k y xLAM irrelevance: no disponible (enlace no proporcionado en la información)
