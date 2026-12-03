# flintglass/PrismAgent-35B-A3B-GGUF

## Resumen

PrismAgent-35B-A3B es un modelo de tipo Mixture of Experts (MoE) desarrollado por Flintglass Labs, especializado en ejecucion de agentes, function calling y generacion de JSON estructurado. Se entrenó a partir de Qwen3.6-35B-A3B mediante un proceso de GRPO on-policy con cuatro verificadores, orientado especificamente a tareas de tool use, text-to-SQL y generacion de codigo. El modelo totaliza 35.505.251.456 parametros, de los cuales solo 3B estan activos por token, lo que le permite velocidades de inferencia propias de un modelo de 3B manteniendo la capacidad de uno de 35B.

Esta ficha corresponde al repositorio de cuantizaciones GGUF oficiales para llama.cpp y Ollama, publicado bajo licencia Apache 2.0. El modelo base soporta siete idiomas (ingles, chino, coreano, castellano, frances, aleman y japones) y esta disenado para integrarse en pipelines de agentes que requieren salidas JSON validadas contra esquema.

Su relevancia actual radica en la combinacion de licencia permisiva, velocidad de inferencia de clase 3B y resultados competitivos en benchmarks de agentes (75,68% en BFCL v3 Live, 92,10% en JSONSchemaBench), lo que lo posiciona como una opcion practica para despliegues locales de agentes automatizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 |
| Parametros activos | 3B (aproximadamente) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa 16.384 tokens) |
| Tipos de cuantizacion | Q4_K_M (21,0 GB), Q6_K (28,0 GB) |
| Idiomas soportados | en, zh, ko, es, fr, de, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con capas MoE, heredada de Qwen3.6-35B-A3B. La activacion dispersa permite que solo unos 3B parametros se computen por token, reduciendo el coste de inferencia de forma drastica frente a un modelo denso de 35B. El entrenamiento se realizo mediante GRPO (Group Relative Policy Optimization) en modo on-policy con cuatro verificadores independientes, una variante de RLVR (Reinforcement Learning with Verifiable Rewards) orientada a tareas con salida comprobable: llamadas a funciones, esquemas JSON, consultas SQL y codigo.

La innovacion principal es el enfoque de entrenamiento centrado en la verificabilidad de la salida, que penaliza respuestas no conformes con el esquema o no ejecutables. El modelo base fue entrenado sobre Qwen3.6-35B-A3B y el repositorio aqui descrito contiene exclusivamente las cuantizaciones GGUF oficiales para llama.cpp y Ollama.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Function calling y tool use con validacion de esquema JSON.
- Generacion de JSON estructurado conforme a JSON Schema.
- Text-to-SQL, con resultados medidos en SQLite.
- Generacion de codigo Python (evaluado en MBPP+).
- Razonamiento multi-paso orientado a agentes.
- Soporte multilingue en siete idiomas.
- Compatibilidad con endpoints OpenAI a traves de llama-server.
- Integracion con Ollama mediante one-liner.

## Casos de uso

- Agentes de automatizacion de back-office: el modelo puede emitir llamadas a funciones con argumentos validados contra JSON Schema, lo que permite encadenar acciones sobre APIs internas sin post-procesado fragil.
- Asistentes de consulta a bases de datos: su rendimiento en SQLite (81,70%) lo hace adecuado para generar consultas SQL a partir de lenguaje natural en herramientas de analitica interna.
- Pipelines de CI/CD con generacion de codigo: la puntuacion en MBPP+ (80,69%) respalda su uso para autocompletar o generar tests y scripts en Python dentro de flujos automatizados.
- Despliegue local en estaciones de trabajo: con Q4_K_M (21 GB) cabe en una GPU de 24 GB o en un Mac con 32 GB de memoria unificada, permitiendo agentes privados sin dependencia de la nube.
- Integracion en asistentes de IDE: la velocidad de un modelo de 3B activos reduce la latencia en sugerencias de codigo y llamadas a herramientas del editor.
- Servicio de atencion al cliente con acciones: combinando conversacion multi-turno y tool calling, puede consultar pedidos, abrir incidencias o modificar datos mediante funciones expuestas por el backend.
- Orquestacion de agentes multi-paso: su entrenamiento en razonamiento multi-paso permite descomponer tareas y delegar subtareas a herramientas externas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Media de 5 benchmarks | 83,72% |
| BFCL v3 Live | 75,68% |
| JSONSchemaBench | 92,10% |
| SQLite | 81,70% |
| MBPP+ | 80,69% |

Los datos provienen de la model card del autor; no se incluyen comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,0 GB para Q4_K_M; 28,0 GB para Q6_K.
- GPU recomendadas: GPU de 24 GB para Q4_K_M (por ejemplo, RTX 4090); 36-48 GB de memoria unificada o VRAM para Q6_K (Mac Studio u opciones equivalentes).
- Cabe en GPU de consumo: si, con Q4_K_M en una GPU de 24 GB; en Apple Silicon con 32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no se publican cifras concretas; el autor indica velocidad de inferencia de clase 3B activos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| PrismAgent-35B-A3B | 35,5B | 3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen3.6-35B-A3B (base) | 35B | 3B | no disponible | no disponible en esta ficha | safetensors |
| Alternativas de clase agente 30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; la validacion contra esquema mitiga pero no elimina errores en argumentos de funciones.
- La longitud de contexto no se especifica; el ejemplo oficial usa 16.384 tokens, por lo que contextos mayores deben validarse empiricamente.
- El soporte multilingue se declara para siete idiomas, pero no se aportan metricas por idioma.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.6-35B-A3B.
- El repositorio solo contiene cuantizaciones GGUF; para precision completa debe acudirse al modelo base.
- No se publican datos de latencia ni throughput, lo que dificulta planificar capacidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismAgent-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAgent-35B-A3B
- Modelo de origen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
