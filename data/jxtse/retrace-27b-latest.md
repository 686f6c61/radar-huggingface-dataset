# jxtse/ReTRACE-27B-latest

## Resumen

ReTRACE-27B-latest es un adaptador LoRA publicado por el usuario jxtse sobre el modelo base Qwen/Qwen3.8-27B, orientado especificamente a planificacion retrosintetica dentro de un agente de quimica llamado ReTRACE. No se trata de un modelo entrenado desde cero, sino de un ajuste fino de bajo rango (r=8, alpha=16) que ensena al modelo base a operar dentro de un harness de tool calling para proponer rutas de sintesis quimica inversa. El repositorio ocupa 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo completo.

El modelo se distribuye como un canal "latest" con versiones etiquetadas mediante tags de git; la version actual es s3-v1, resultado de una cadena de tres etapas de entrenamiento (SFT de juicio quimico, SFT agentico sobre trayectorias de un profesor y entrenamiento estilo RFT sobre rollouts propios filtrados por auditoria de ruta). El paper asociado es arXiv:2610.24744, titulado "ReTRACE: Feedback-Guided LLM Agent in a Chemistry Harness for Retrosynthesis Planning".

Su relevancia es acotada pero clara: demuestra como un adaptador pequeno puede mejorar el exito nativo de un agente quimico de 35/40 a 40/40 en un conjunto de test de 40 objetivos, aunque la mejora en calidad quimica estricta (auditoria LLM) no alcanza significacion estadistica. Esta pensado para ejecutarse dentro del harness ReTRACE, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen/Qwen3.8-27B (proyecciones de atencion, atencion lineal y MLP) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.8-27B tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer denso de 27 mil millones de parametros. El LoRA tiene rango 8, alpha 16 y dropout 0,05, y se inyecta en las proyecciones de atencion, atencion lineal y MLP del modelo de lenguaje. El sha256 del adaptador es e69aa10429dfd7aaa83b3a51201832e7380cd460f720eda52b9a169e62f9b146.

El entrenamiento sigue una linaje de tres etapas: S1 v2, un SFT de juicio quimico con 819 filas; S2 v2, un SFT agentico sobre 167 trayectorias generadas por un modelo profesor con razonamiento de nivel medio; y S3, un entrenamiento estilo rejection fine-tuning (RFT) sobre los propios rollouts del estudiante dentro del harness, seleccionados mediante auditoria de ruta, con solo 7 pasos de optimizacion. Los datos de entrenamiento estan publicados en el dataset jxtse/ReTRACE-train-data. No se documentan detalles sobre composicion completa del dataset, numero total de tokens ni uso de RLHF/DPO.

## Capacidades

- Planificacion retrosintetica: propone rutas de sintesis inversa dentro del harness ReTRACE, con soporte de tool calling para consultar herramientas quimicas.
- Razonamiento agentico multi-paso: entrenado sobre trayectorias de agente y rollouts propios, orientado a la resolucion iterativa de rutas.
- Juicio quimico: la etapa S1 entrena al modelo para evaluar la viabilidad de propuestas sinteticas.
- Tool calling / function calling: disenado explicitamente para operar con herramientas dentro del harness.
- Generacion de texto y razonamiento general: heredado del modelo base Qwen3.8-27B, aunque no es el foco del adaptador.
- Capacidades multilingues: no documentadas para el adaptador; dependen del modelo base.
- Modo thinking: la etapa S2 usa razonamiento de nivel medio ("medium reasoning"), pero no se detalla el mecanismo de etiquetas think.

## Casos de uso

- Planificacion retrosintetica asistida: el modelo propone rutas de sintesis para un objetivo molecular dentro del harness ReTRACE, consultando herramientas quimicas mediante tool calling y devolviendo una ruta candidata para revision humana.
- Auditoria de rutas sinteticas: integrado en el pipeline de feedback del harness, el modelo evalua rutas generadas por otros sistemas o por si mismo y emite un juicio de viabilidad quimica.
- Investigacion en agentes quimicos: sirve como punto de partida para experimentos de ajuste fino con LoRA sobre modelos de 27B en dominios cientificos, dado que el dataset y el codigo son publicos.
- Generacion de datos de entrenamiento: los rollouts del modelo dentro del harness pueden filtrarse por auditoria y reutilizarse para RFT, como ya se hizo en la etapa S3.
- Prototipado de asistentes de laboratorio: en entornos de investigacion, el modelo puede sugerir rutas para discusion con quimicos antes de cualquier validacion experimental.
- Despliegue con vLLM y multiples adaptadores: al ser un adaptador LoRA, puede servirse junto al modelo base con `--enable-lora` en vLLM, permitiendo alternar entre el modelo base y el ajustado para comparativas.

## Benchmarks y rendimiento

Evaluacion sobre test40 con razonamiento medio y el harness ReTRACE, usando auditoria quimica por LLM-judge (no ground truth de expertos):

| Modelo | Exito nativo | Audit@1 estricto | Audit@1 laxo |
|---|---:|---:|---:|
| Qwen3.8-27B base | 35/40 | 4/40 | 11/40 |
| ReTRACE-27B s3-v1 | 40/40 | 4/40 | 19/40 |

El conjunto de test es pequeno (40 objetivos) y la diferencia en la auditoria laxa no es estadisticamente significativa (McNemar exacto p=0,077). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,1 GB; el modelo base Qwen3.8-27B requiere aproximadamente 54 GB en FP16, unos 27 GB en cuantizacion de 8 bits y unos 14-16 GB en 4 bits (estimaciones estandar para 27B, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para FP16; RTX 4090 (24 GB) solo con cuantizacion de 4 bits y posible offload.
- Cabe en GPU consumer: si, en RTX 4090 o similar con cuantizacion de 4 bits; en FP16 no.
- Opciones de despliegue: PEFT sobre el modelo base, vLLM con `--enable-lora`, y potencialmente llama.cpp/Ollama si se convierte el modelo base a GGUF y se aplica el adaptador (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReTRACE-27B-latest | LoRA sobre 27B | no disponible | Retrosintesis agentica | apache-2.0 | Hugging Face (adaptador) |
| Qwen3.8-27B base | 27B | no disponible | Proposito general | no disponible en la informacion | Hugging Face |
| Otros agentes de retrosintesis | no disponible | no disponible | Retrosintesis | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables especificos de retrosintesis en la busqueda realizada.

## Limitaciones y advertencias

- Las salidas son sugerencias de planificacion; toda ruta debe ser verificada por un quimico antes de cualquier uso de laboratorio.
- El conjunto de evaluacion es muy pequeno (40 objetivos) y la mejora en auditoria laxa no es estadisticamente significativa (p=0,077).
- La auditoria se realiza con un LLM-judge, no con ground truth de expertos, por lo que los resultados pueden estar sesgados.
- El adaptador esta pensado para usarse dentro del harness ReTRACE; fuera de el, su rendimiento no esta caracterizado.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento fuera del dominio quimico.
- La licencia apache-2.0 se aplica al adaptador; el modelo base Qwen3.8-27B puede tener condiciones propias que deben revisarse.
- El repositorio es un canal "latest" con versiones fijadas por tags; conviene fijar una version concreta para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jxtse/ReTRACE-27B-latest
- Paper: https://arxiv.org/abs/2610.24744
- Codigo: https://github.com/jxtse/retrace
- Dataset de entrenamiento: https://huggingface.co/datasets/jxtse/ReTRACE-train-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
