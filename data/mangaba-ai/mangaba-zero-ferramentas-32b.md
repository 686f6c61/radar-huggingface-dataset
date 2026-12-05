# mangaba-ai/Mangaba-Zero-Ferramentas-32B

## Resumen

Mangaba-Zero-Ferramentas-32B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen/Qwen3-32B, orientado especificamente a la llamada de herramientas (tool calling / function calling) en entornos de agentes. El adaptador no es un modelo completo: se distribuye como pesos PEFT (formato safetensors, 0,1 GB) que deben combinarse con el modelo base de 32 mil millones de parametros para su uso. Su proposito es mejorar la seleccion de la funcion correcta, el rellenado exacto de argumentos y la abstencion de llamadas cuando la peticion no requiere herramienta.

El ajuste se realizo mediante SFT con LoRA (rango 16, alpha 32, learning rate 1e-4, una epoca) sobre dos GPU L40S, empleando exclusivamente datos abiertos: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). Segun la model card, el adaptador eleva la precision en la eleccion de herramienta del 90% al 100% y en la llamada exacta del 80% al 90% sobre un conjunto de evaluacion de 30 casos con herramienta y 15 sin herramienta adecuada, fuera del conjunto de entrenamiento.

Es relevante ahora porque aborda uno de los puntos criticos en pipelines de agentes: la fiabilidad en la invocacion de funciones y la capacidad de no invocar ninguna cuando no procede, algo que reduce errores en cascada. No obstante, el acceso es restringido y requiere aprobacion de Mangaba AI, y el modelo esta declarado como propiedad intelectual de dicha empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-32B |
| Parametros totales | no disponible (adaptador; el modelo base Qwen3-32B tiene 32B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-32B, un transformer denso de 32 mil millones de parametros, mediante Low-Rank Adaptation (LoRA) con rango 16 y alpha 32. El entrenamiento fue SFT (supervised fine-tuning) durante una epoca con learning rate 1e-4, ejecutado en 2 GPU NVIDIA L40S. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

Los datos de entrenamiento son exclusivamente abiertos: Hermes function-calling v1 (licencia Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (ambos CC-BY-4.0). La inclusion del conjunto de irrelevancia apunta a una innovacion concreta: entrenar al modelo para abstenerse de llamar herramientas cuando la peticion no lo justifica, un comportamiento critico en agentes que de otro modo invocan funciones innecesarias. La model card declara que no se emplearon datos de clientes.

## Capacidades

- Llamada de funciones (function calling) con seleccion de la herramienta correcta y rellenado de argumentos.
- Abtencion controlada: no invoca ninguna herramienta cuando la peticion no lo requiere.
- Integracion en flujos de agentes y razonamiento multi-paso (heredado del modelo base Qwen3-32B).
- Generacion de texto y razonamiento general (capacidades del modelo base).
- Soporte multilingue limitado a portugues e ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de pensamiento especificas del adaptador.

## Casos de uso

- Agentes de atencion al cliente: el adaptador decide si la consulta requiere consultar una base de datos, un sistema de tickets o ningun sistema, evitando llamadas innecesarias y reduciendo latencia y coste.
- Orquestacion de APIs en produccion: con una tasa declarada del 100% en seleccion de herramienta sobre el conjunto de evaluacion, es adecuado para enrutar peticiones a microservicios con argumentos bien formados.
- Automatizacion de back-office: rellenado de formularios y ejecucion de acciones administrativas mediante function calling con validacion de argumentos.
- Asistentes de desarrollo integrados en IDE o CI/CD: invocacion de herramientas de build, test o despliegue cuando la instruccion lo justifica.
- Pipelines RAG con recuperacion condicional: el modelo decide cuando activar la herramienta de busqueda y cuando responder directamente.
- Agentes de investigacion multi-paso: encadenamiento de llamadas a herramientas de busqueda, calculo y almacenamiento con control de irrelevancia.
- Prototipado en entornos de habla portuguesa e inglesa: cobertura bilingue declarada para equipos en Brasil y mercados angloparlantes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 30 casos con herramienta y 15 sin herramienta adecuada, fuera del conjunto de entrenamiento:

| Metrica | Original (Qwen3-32B) | Ajustado (adaptador) |
|---|---|---|
| Herramienta correcta | 90% | 100% |
| Llamada exacta (argumentos) | 80% | 90% |
| No llamo cuando no debia | 100% | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Qwen3-32B requiere VRAM adicional segun cuantizacion.
- Inferencia en FP16/BF16 del modelo base: aproximadamente 64 GB de VRAM (no confirmado en la informacion disponible).
- Cuantizacion 8 bits: entorno a 32-35 GB; cuantizacion 4 bits: entorno a 18-20 GB (estimaciones habituales para un modelo de 32B, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB, H100, 2x L40S (configuracion usada en entrenamiento); en consumer, RTX 4090 24 GB solo con cuantizacion agresiva de 4 bits y posible offload.
- Opciones de despliegue: vLLM, TGI o llama.cpp con el modelo base cuantizado y el adaptador LoRA cargado; PEFT para integracion en Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Acceso |
|---|---|---|---|---|---|
| Mangaba-Zero-Ferramentas-32B | 32B (base) + LoRA | no disponible | Tool calling afinado | apache-2.0 | Restringido (aprobacion) |
| Qwen/Qwen3-32B | 32B | no disponible en la informacion | Modelo generalista base | apache-2.0 | Abierto |
| xLAM function-calling (familia) | variable | no disponible | Tool calling | CC-BY-4.0 | Abierto |
| Hermes function-calling (familia) | variable | no disponible | Tool calling | Apache-2.0 | Abierto |

La comparativa con alternativas de la misma categoria (adaptadores de tool calling sobre modelos de 30B+) no esta disponible con datos de rendimiento verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El acceso es restringido y requiere aprobacion de Mangaba AI; no es un modelo de descarga libre pese a la licencia apache-2.0 declarada.
- La evaluacion se basa en un conjunto muy reducido (45 casos) y no se han publicado benchmarks estandar, por lo que la generalizacion a otros dominios no esta validada.
- Cobertura linguistica limitada a portugues e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y de seleccion incorrecta de herramienta en dominios alejados de los datos de entrenamiento (Hermes y xLAM).
- El adaptador hereda los sesgos y limitaciones del modelo base Qwen3-32B.
- La titularidad declarada es de Mangaba AI (en constitucion, registrada a nombre del fundador Dheiver Santos); conviene revisar las condiciones de uso comercial mas alla de la licencia apache-2.0 del repositorio.
- No se documentan garantias de soporte, versionado ni mantenimiento del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Zero-Ferramentas-32B
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Sitio de Mangaba AI: https://mangaba.ia.br
- Dataset Hermes function-calling v1 (Apache-2.0): no disponible enlace directo en la informacion proporcionada
- Dataset xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0): no disponible enlace directo en la informacion proporcionada
