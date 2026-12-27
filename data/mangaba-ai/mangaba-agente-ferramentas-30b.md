# mangaba-ai/Mangaba-Agente-Ferramentas-30B

## Resumen

Mangaba-Agente-Ferramentas-30B es un adaptador LoRA de la empresa brasileña Mangaba AI construido sobre el modelo base Qwen/Qwen3-30B-A3B-Instruct-2507, orientado especificamente a la llamada de herramientas y funciones (tool calling / function calling) en el contexto de agentes. Su objetivo es mejorar la fiabilidad del modelo a la hora de elegir la función correcta, rellenar los argumentos con exactitud y abstenerse de invocar herramientas cuando el usuario no lo requiere.

El adaptador se entrenó mediante SFT con LoRA (rango 16, alpha 32, learning rate 1e-4, una época) en dos GPU NVIDIA L40S ubicadas en Brasil. Los datos de entrenamiento son abiertos (Hermes function-calling v1, xLAM function-calling 60k y xLAM irrelevance) y no se utilizó ningún dato de clientes. El modelo está pensado para el mercado brasileño y soporta portugués (pt-br) e inglés.

La relevancia de esta ficha reside en que demuestra una práctica habitual en el ecosistema open source: publicar adaptadores LoRA pequeños y especializados sobre modelos base ya publicados, reduciendo costes de entrenamiento y despliegue a la vez que se ajusta el comportamiento agéntico a un nicho muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-30B-A3B-Instruct-2507 (transformer MoE del base) |
| Parametros totales | No disponible (no se detalla el número de parámetros del adaptador; el modelo base Qwen3-30B-A3B ronda los 30B totales) |
| Parametros activos | No disponible en la información del adaptador; el base es MoE (nomenclatura A3B indica ~3B activos) |
| Longitud de contexto | No disponible en la ficha (heredada del modelo base Qwen3-30B-A3B-Instruct-2507, sin dato explícito) |
| Tipos de cuantizacion | No disponible (el adaptador LoRA se combina con el modelo base, que puede cuantizarse según el soporte de Qwen3) |
| Idiomas soportados | Portugués (pt-br) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

Mangaba-Agente-Ferramentas-30B no es un modelo completo, sino un adaptador LoRA de PEFT ajustado sobre Qwen/Qwen3-30B-A3B-Instruct-2507. La arquitectura subyacente es, por tanto, la del modelo base: un transformer de tipo Mixture-of-Experts (nomenclatura A3B implica aproximadamente 30B parámetros totales y 3B activos), cuya capa se cruza con los módulos LoRA inyectados durante el ajuste fino.

El entrenamiento se realizó con SFT supervisado y configuración LoRA de rango 16, alpha 32 y learning rate 1e-4 durante una única época, sobre dos GPU L40S. El dataset, publicado como mangaba-ai/mangaba-ferramentas-sft, se construye a partir de Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). La inclusión del subconjunto de irrelevancia tiene como objetivo enseñar al modelo a no invocar herramientas cuando la petición no lo requiere. El modelo card reporta una evaluación en 30 casos con herramienta y 15 casos sin herramienta, fuera del conjunto de entrenamiento, con mejoras en la elección de la función correcta y en la exactitud de la llamada.

## Capacidades

- Llamada de funciones y herramientas (tool calling / function calling) con selección de función y rellenado de argumentos.
- Detección de irrelevancia: el modelo está entrenado para no llamar a ninguna herramienta cuando la petición no lo justifica.
- Generación de texto conversacional y soporte de diálogo multi-turno.
- Razonamiento orientado a agentes y ejecución de pasos secuenciales en pipelines de herramientas.
- Capacidades multilingües limitadas a portugués (pt-br) e inglés.
- Integración con frameworks PEFT: el adaptador se carga junto al modelo base mediante librerías PEFT/LoRA.
- Capacidades heredadas del modelo base Qwen3-30B-A3B-Instruct-2507 (generación de texto, razonamiento, código y matemáticas, según la documentación del base), sin que el adaptador las modifique explícitamente.

## Casos de uso

- Atención al cliente automatizada en portugués: el adaptador permite construir agentes que seleccionan funciones de negocio (consulta de pedidos, gestión de incidencias, escalado a humanos) con mayor tasa de acierto que el modelo base en el benchmark reportado, lo que reduce invocaciones erróneas en producción.
- Orquestación de agentes sobre APIs internas: en un pipeline de agentes que debe elegir entre varias funciones disponibles, el adaptador aumenta la probabilidad de seleccionar la función correcta (100 % en los 30 casos evaluados frente al 93 % del base) y de construir argumentos exactos (87 % frente al 83 %).
- Enrutamiento de peticiones y filtrado: el modelo puede decidir cuándo NO llamar a ninguna herramienta, algo útil en sistemas que reciben mezcla de consultas conversacionales y acciones operativas; en la evaluación reportada mantiene un 100 % en la abstención correcta.
- Asistentes de soporte en Brasil con despliegue on-premise: Mangaba AI posiciona sus modelos para datacenters brasileños, de modo que el adaptador encaja en despliegues con requisitos de soberanía de datos y cumplimiento local.
- Integración en frameworks de function calling: el formato PEFT/safetensors permite combinarse con el base Qwen3 y usarse en entornos tipo vLLM o servidores compatibles con LoRA para servir modelos agénticos.
- Automatización de tareas administrativas con varios endpoints: al aprender a elegir entre funciones y a rellenar argumentos, el adaptador sirve como capa de decisión en asistentes que coordinan herramientas como calendarios, CRM o sistemas de ticketing.

## Benchmarks y rendimiento

El model card reporta una evaluación interna con 30 casos con herramienta y 15 sin herramienta, fuera del entrenamiento. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Original (base) | Ajustado (LoRA) |
|---|---|---|
| Ferramenta certa | 93 % | 100 % |
| Chamada exata (argumentos) | 83 % | 87 % |
| Não chamou quando não devia | 100 % | 100 % |

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Al cargarse sobre Qwen/Qwen3-30B-A3B-Instruct-2507 (modelo MoE de ~30B totales y ~3B activos), la VRAM dependerá del formato de carga del base; la ficha no detalla requisitos ni cuantizaciones recomendadas.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 2× NVIDIA L40S, lo que indica el tipo de hardware usado para el ajuste, no necesariamente el mínimo de inferencia.
- Compatibilidad con GPU de consumo: no disponible; depende de la cuantización del modelo base (p. ej. formatos de 4 bits podrían reducir requisitos, pero no se documenta en la ficha).
- Opciones de despliegue: al tratarse de un adaptador PEFT/LoRA en safetensors, se despliega fusionándolo o cargándolo dinámicamente junto al base mediante librerías PEFT; los servidores de inferencia compatibles con LoRA (vLLM, TGI, etc.) no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base / familia | Enfoque | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Agente-Ferramentas-30B | Qwen3-30B-A3B-Instruct-2507 | Adaptador LoRA para tool calling | pt, en | Apache-2.0 | Hugging Face (mangaba-ai) |
| Qwen3-30B-A3B-Instruct-2507 | Qwen3 MoE (~30B total, ~3B activos) | Modelo completo instructivo | Multilingüe (según el base) | Apache-2.0 | Hugging Face (Qwen) |
| Otros modelos de function calling como Hermes o xLAM | Familias propias | Modelos o datasets de tool calling | en mayoritariamente | Apache-2.0 / CC-BY-4.0 según el caso | Hugging Face |

La comparación cuantitativa detallada con modelos de la misma categoría no está disponible en la información proporcionada; solo se dispone del contraste interno original frente a ajustado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan análisis de sesgo en la ficha.
- Riesgo de alucinación: no documentado en la ficha; heredado del modelo base y del comportamiento de los modelos agénticos en general.
- Limitaciones de contexto e idioma: el adaptador solo se ha entrenado y validado para portugués (pt-br) e inglés; el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: el adaptador se publica bajo Apache-2.0, pero la propiedad intelectual del ajuste pertenece a Mangaba AI; el modelo base Qwen/Qwen3-30B-A3B-Instruct-2507 mantiene su propia licencia (Apache-2.0). Conviene revisar los términos antes de uso comercial en producción.
- Caveats para producción: la evaluación se ha realizado sobre un conjunto pequeño (30 + 15 casos) sin benchmarks estándar; el despliegue requiere además ya cargar el modelo base Qwen3-30B-A3B, por lo que el coste real de hardware no lo determina el adaptador.
- Repositorio: el tamaño del repositorio aparece como 0.0 GB en la información disponible, lo que puede indicar un estilo de almacenamiento peculiar o datos incompletos; conviene verificar la integridad de los artefactos antes de integrarlos.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Ferramentas-30B
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/mangaba-ai/mangaba-ferramentas-sft
- Organización Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio de Mangaba AI: https://mangaba.ia.br
- Colección de modelos de agentes y tool calling: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
