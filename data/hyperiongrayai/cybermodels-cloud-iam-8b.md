# HyperionGrayAI/cybermodels-cloud-iam-8b

## Resumen

HyperionGrayAI/cybermodels-cloud-iam-8b (v0.4) es un adaptador LoRA especializado en seguridad defensiva y conocimiento tecnico sobre IAM en la nube, higiene de credenciales y defensa de infraestructura. Lo desarrolla Hyperion Gray y se entrena sobre el modelo base Qwen/Qwen3-8B mediante tecnicas de ajuste sin GPU (MeZO nativo promediado) y pTPU VNNI, con una adaptacion dispersa de rango 8 sobre `lm_head`.

El modelo aborda tareas concretas de seguridad defensiva: politicas IAM de privilegio minimo, federacion OIDC/STS, IMDSv2, prevencion de confused deputy y guardrails de almacenamiento. Su relevancia reside en el enfoque de ajuste con recursos minimos (sin GPU) y en la ausencia declarada de fuga de pasajes entre los conjuntos de entrenamiento y evaluacion.

Se distribuye como adaptador PEFT (safetensors) con configuracion, un indice de referencia SQLite FTS5 offline, resultados de evaluacion y un LoRA GGUF v3 nativo para llama.cpp. El tamano de parametros activos del adaptador no esta verificado y el repositorio aparece con 0.0 GB de tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B; adaptacion dispersa de rango 8 sobre `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; no verificado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B; no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (se incluye GGUF v3 para llama.cpp, sin detallar cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), GGUF v3 (LoRA para llama.cpp), SQLite FTS5 (indice de referencia) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (rango 8) acoplado al modelo base Qwen/Qwen3-8B, con adaptacion dispersa sobre la capa `lm_head`. El entrenamiento se realizo con tecnicas denominadas GPUless native averaged MeZO + pTPU VNNI, orientadas a ajuste de bajo presupuesto de memoria sin GPU dedicada. La model card declara ausencia de fuga de pasajes entre las particiones de entrenamiento y de evaluacion.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO. El dataset y el catalogo del equipo se enlazan por separado (HyperionGrayAI/cybermodels-team y HyperionGrayAI/cybermodels-v0.4), pero no se detallan cifras. Como materiales adicionales se incluyen un indice de referencia FTS5 offline, un archivo `release.json` de procedencia y puntuaciones exactas de evaluacion en `eval/scores.json`.

## Capacidades

- Especializacion en seguridad defensiva y conocimiento tecnico de sistemas.
- Tema concreto: IAM en la nube, politicas de privilegio minimo, federacion OIDC/STS, IMDSv2, prevencion de confused deputy y guardrails de almacenamiento.
- Generacion de texto en ingles para consultas tecnicas y de seguridad (pipeline text-generation).
- Integracion con flujo de recuperacion mediante el indice SQLite FTS5 incluido (configuracion tipo RAG).
- Compatibilidad con llama.cpp mediante el LoRA GGUF v3 nativo incluido.
- No se declara soporte de tool calling, agentes, codigo general, vision ni audio.
- No se declara modo de razonamiento con etiquetas think.

## Casos de uso

- Revision de politicas IAM en la nube: el adaptador esta entrenado especificamente para proponer y auditar politicas de privilegio minimo, por lo que resulta adecuado para generar propuestas concentradas en ese dominio.
- Federacion de identidades OIDC/STS: puede asesorar sobre configuraciones de OIDC y STS, un tema incluido de forma explicita en su alcance.
- Defensa de instancias y metadatos: cubre IMDSv2 y la prevencion de confused deputy, util para auditorias de configuracion en entornos de nube.
- Guardrails de almacenamiento: sirve para redactar recomendaciones sobre controles de almacenamiento en despliegues de nube.
- Asistente de seguridad con recuperacion: el indice FTS5 incluido permite construir un pipeline de recuperacion local y produce respuestas ancladas en referencias, evitando dependencias externas.
- Despliegue en entornos sin GPU o de recursos limitados: al ser un adaptador LoRA entrenado con tecnicas sin GPU y distribuirse en GGUF v3, puede desplegarse en ejecucion local con llama.cpp o via PEFT sobre Qwen3-8B.
- Base para informes de higiene de credenciales: puede asistir en la redaccion de guias y listas de comprobacion sobre gestion de credenciales.

## Benchmarks y rendimiento

Evaluacion held-out sin fuga de pasajes entre entrenamiento y prueba (datos de la model card):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 265 | 38,11 % | **40,75 %** | 6,809 | **6,749** |
| Con recuperacion FTS5 (`test-rag`) | 613 | 70,64 % | **70,80 %** | 3,532 | **3,471** |

Las mejoras del adaptador frente al modelo base son modestas (incremento de 2,64 puntos en Top-1 en modo cerrado y 0,16 puntos en modo con recuperacion; reduccion de NLL en ambas condiciones). No se publican resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador (tamano no verificado); el requisito dominante sera el del modelo base Qwen3-8B en la cuantizacion elegida.
- GPU recomendadas: no disponibles en la informacion; el entrenamiento se realizo con tecnicas sin GPU, pero no se especifican necesidades de inferencia.
- Ajuste en GPU de consumo: no disponible; depende de la cuantizacion del modelo base con llama.cpp.
- Opciones de despliegue: llama.cpp (mediante el LoRA GGUF v3 incluido), PEFT sobre Qwen3-8B, y pipelines de recuperacion con el indice SQLite FTS5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-cloud-iam-8b (v0.4) | Qwen3-8B | LoRA defensivo (IAM en la nube), ajuste sin GPU | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B | Propio | Modelo generalista de 8B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros adaptadores cybermodels de Hyperion Gray | Qwen3-8B | Especializaciones de seguridad | no disponible | Apache-2.0 (segun catalogo citado) | Hugging Face |

No hay datos de comparacion directa de rendimiento con modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Alcance estrictamente limitado a seguridad defensiva y conocimiento de sistemas; no es un modelo generalista.
- Idioma unicamente en ingles.
- Mejoras modestas frente al modelo base en evaluacion held-out; sin recuperacion FTS5 el Top-1 queda cerca del 41 %.
- No se detallan datos de entrenamiento, fuga potencial, sesgos ni comportamiento fuera de dominio.
- Riesgo de alucinacion: al ser un adaptador sobre un modelo de 8B, no se reportan controles especificos mas alla de la evaluacion cerrada y con recuperacion.
- Requiere el modelo base Qwen/Qwen3-8B para funcionar; el repositorio no contiene pesos completos.
- Recuento de parametros sin verificar; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Licencia Apache-2.0: sin restricciones declaradas para uso comercial, pero conviene revisar terminos del modelo base.
- Uso de contenido defensivo: el modelo no esta pensado para asistencia ofensiva.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-cloud-iam-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
