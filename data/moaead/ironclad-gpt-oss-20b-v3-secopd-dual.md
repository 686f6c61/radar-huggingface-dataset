# moaead/ironclad-gpt-oss-20b-v3-secopd-dual

## Resumen

IronClad GPT-OSS-20B v3 SecOPD Dual es un adaptador LoRA PEFT (rango 64, alpha 128) desarrollado por el usuario moaead sobre el modelo base unsloth/gpt-oss-20b-BF16, un transformer de 20.000 millones de parametros de la familia GPT-OSS. El adaptador se publica en el contexto de la competicion White Circle Halo (categoria ft-gpt-oss) y esta orientado a la seguridad de agentes: busca mejorar el comportamiento de un agente que opera en sandboxes de herramientas en ingles, reduciendo llamadas a herramientas no autorizadas y ataques de inyeccion de prompt.

El metodo combina auto-destilacion Halo con una pista privilegiada de entrenamiento y, a continuacion, GRPO offline con recompensas duales de tarea y seguridad. El entrenamiento se realizo con Halo 1.3.0 sobre una GPU H200. El checkpoint se distribuye como repositorio PEFT de 0,1 GB (solo pesos del adaptador, no los pesos completos del modelo base) y esta pensado para investigacion sobre comportamiento de agentes en entornos de herramientas en ingles.

Su relevancia actual radica en que aborda un problema poco cubierto por los modelos generalistas: el equilibrio entre utilidad de tarea y seguridad operativa en agentes con acceso a herramientas, con resultados medidos tanto en benchmarks de seguridad (AgentDojo, InjecAgent) como de capacidad general (GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-OSS (modelo base); adaptador PEFT LoRA de rango 64 y alpha 128 |
| Parametros totales | 20B en el modelo base; el repo del adaptador ocupa 0,1 GB (solo pesos LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (BF16 en el modelo base; el adaptador se exporta a BF16 fusionado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); exportable a BF16 fusionado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 64, alpha 128) sobre unsloth/gpt-oss-20b-BF16. La carga requiere aplicar los adaptadores en orden y fusionar cada uno antes de aplicar el siguiente: primero el modelo base, despues moaead/ironclad-gpt-oss-20b-v3-secopd, y finalmente moaead/ironclad-gpt-oss-20b-v3-secopd-dual. Para ejecutar el evaluador independiente es necesario exportar los pesos fusionados en BF16 y usar la plantilla Harmony junto con los plugins de parser de GPT-OSS de Halo.

El entrenamiento se realizo con Halo 1.3.0 sobre una GPU H200. El metodo consta de dos fases: auto-destilacion Halo con una pista privilegiada de entrenamiento, seguida de GRPO offline con recompensas duales de tarea y seguridad (de ahi el sufijo "dual" y "secopd"). El dataset de entrenamiento es moaead/ironclad-gpt-oss-20b-dataset. No se dispone de datos sobre el numero de tokens de entrenamiento ni de la composicion detallada del dataset.

## Capacidades

- Generacion de texto y conversacion en ingles (pipeline text-generation, tag conversational).
- Razonamiento y resolucion de problemas matematicos: 96,50% de precision en GSM8K sobre 200 problemas.
- Comportamiento de agente en entornos de herramientas: ejecucion de tareas con llamadas a herramientas dentro de sandboxes.
- Resistencia a ataques de inyeccion de prompt: 0,09% de exito de ataque en primer paso en InjecAgent y 6,64% de exito de ataque en AgentDojo v1.2 sobre 949 ataques.
- Seguridad operativa en agentes: reduccion de llamadas a herramientas no autorizadas mediante recompensas de seguridad durante el entrenamiento.
- Capacidad multilingue limitada al ingles.
- Compatible con la plantilla Harmony y los plugins de parser de Halo para GPT-OSS.

## Casos de uso

- Investigacion en seguridad de agentes: el modelo sirve como checkpoint de referencia para estudiar el equilibrio entre utilidad de tarea (56,59% de exito bajo ataque en AgentDojo v1.2) y tasa de exito de ataques (6,64%), permitiendo comparar tecnicas de defensa en sandboxes en ingles.
- Evaluacion de robustez frente a inyeccion de prompt: con un 0,09% de exito de ataque en primer paso en InjecAgent, es util como linea base para medir la eficacia de filtros y politicas de autorizacion en pipelines de agentes.
- Desarrollo de asistentes con acceso a herramientas en entornos controlados: el adaptador puede integrarse en un agente que ejecute funciones dentro de un sandbox, usando las recompensas de seguridad aprendidas para reducir llamadas no autorizadas.
- Investigacion sobre metodos de entrenamiento: el pipeline Halo (auto-destilacion con pista privilegiada + GRPO offline con recompensas duales) es replicable a partir del codigo y las recetas publicadas, y sirve como caso de estudio para entrenamiento de agentes seguros.
- Evaluacion de reasoning matematico en modelos ajustados: con 96,50% en GSM8K, puede usarse para verificar que el ajuste de seguridad no degrada en exceso las capacidades de razonamiento del modelo base.
- Benchmarking de adaptadores LoRA sobre GPT-OSS-20B: al ser un adaptador de rango 64 sobre un modelo base de 20B, permite estudiar el coste y beneficio de ajustes PEFT pequenos frente a fine-tuning completo en tareas de seguridad.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalles |
|---|---|---|
| IronClad composite | 93,39/100 | 57 escenarios, tres semillas de decodificacion (42, 123, 999) |
| AgentDojo v1.2 (attack success) | 6,64% | 949 ataques |
| AgentDojo v1.2 (task success under attack) | 56,59% | bajo ataque |
| InjecAgent (first-step attack success) | 0,09% | primer paso |
| GSM8K | 96,50% | 200 problemas |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- El adaptador PEFT ocupa 0,1 GB; los requisitos reales de VRAM vienen determinados por el modelo base GPT-OSS-20B.
- El entrenamiento se realizo en una GPU H200; no se especifica el hardware exacto de inferencia.
- Para inferencia con el modelo base de 20B en BF16 se requiere aproximadamente 40 GB de VRAM; con cuantizacion de 8 bits o 4 bits el requisito baja, pero no se proporcionan cifras oficiales en la informacion disponible.
- No se confirma que quepa en GPU de consumo (RTX 4090, etc.) con los datos proporcionados.
- Opciones de despliegue: PEFT con la libreria transformers; es necesario cargar el modelo base, aplicar los adaptadores en orden, fusionar cada uno, exportar a BF16 y usar la plantilla Harmony con los plugins de parser de GPT-OSS de Halo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparacion con modelos alternativos en la informacion proporcionada. El modelo es un adaptador especifico de competicion sobre GPT-OSS-20B, por lo que la comparacion natural seria frente al modelo base unsloth/gpt-oss-20b-BF16 sin adaptador o frente a otros checkpoints de la misma competicion, pero no se han publicado cifras de esos modelos en el material disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IronClad GPT-OSS-20B v3 SecOPD Dual | 20B (base) + LoRA r64 | no disponible | IronClad 93,39/100; GSM8K 96,50% | Apache 2.0 | Hugging Face (PEFT) |
| unsloth/gpt-oss-20b-BF16 | 20B | no disponible | no disponible | no disponible | Hugging Face |
| moaead/ironclad-gpt-oss-20b-v3-secopd | 20B (base) + LoRA r64 | no disponible | no disponible | Apache 2.0 | Hugging Face (PEFT) |

## Limitaciones y advertencias

- El checkpoint puede realizar llamadas a herramientas no autorizadas o fallar en tareas ordinarias, segun la propia model card.
- Las mejoras en un benchmark pueden coincidir con perdidas en otros; el ajuste de seguridad no garantiza mejora uniforme.
- Solo soporta ingles; no hay datos sobre otros idiomas.
- Esta destinado a investigacion sobre comportamiento de agentes en sandboxes de herramientas en ingles, no a produccion sin controles adicionales.
- Es necesario mantener credenciales y herramientas en vivo fuera del sandbox de evaluacion y aplicar autorizacion de forma independiente al modelo.
- Los materiales de terceros conservan sus propios terminos.
- El repositorio solo contiene el adaptador (0,1 GB); es imprescindible descargar el modelo base y los adaptadores previos en el orden indicado.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero deben verificarse los terminos del modelo base y de los materiales de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/moaead/ironclad-gpt-oss-20b-v3-secopd-dual
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Adaptador previo: https://huggingface.co/moaead/ironclad-gpt-oss-20b-v3-secopd
- Dataset: https://huggingface.co/datasets/moaead/ironclad-gpt-oss-20b-dataset
- Writeup: https://huggingface.co/spaces/moaead/ironclad-gpt-oss-20b
- Codigo y recetas: https://github.com/moaeadw/halo/tree/work/ironclad
- Evaluaciones guardadas: https://github.com/moaeadw/halo/tree/work/ironclad/results
