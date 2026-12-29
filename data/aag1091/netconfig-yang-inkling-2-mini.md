# aag1091/netconfig-yang-inkling-2-mini

## Resumen
`aag1091/netconfig-yang-inkling-2-mini` es una colección de adaptadores LoRA (PEFT) publicada por Avinash Gosavi (`aag1091`) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, orientada a la automatización de redes Cisco. El modelo responde preguntas sobre esquemas YANG de Cisco IOS XE 26.2.1 y propone ediciones de configuración para switches Catalyst 9300, además de detectar conflictos y reconciliar cambios. Es relevante porque demuestra cómo un modelo pequeño con adaptadores específicos de dominio puede abordar tareas estructuradas de validación de configuración de red sin depender de infraestructura en vivo.

El repositorio agrupa siete checkpoints experimentales (v71, v98, v143, v247-control, v247-blend, v270 y v371) con comportamientos diferenciados: v71 destaca en comprobación YANG, v98 en detección de conflictos y reconciliación, y v143 en composición de configuraciones. El autor recomienda empezar por v71 en la raíz del repositorio y, para tareas de múltiples ediciones, comparar v98 y v143. El modelo está etiquetado únicamente para inglés y su uso declarado es exclusivamente de investigación offline, sin validación sobre CML, Batfish ni hardware real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre el modelo base Inkling-2-Mini; arquitectura interna del base no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que el modelo sea MoE en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repositorio contiene adaptadores safetensors; no se listan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (adaptadores LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento
Los artefactos publicados son adaptadores LoRA del repositorio PEFT sobre el modelo base `thinkingmachines/Inkling-2-Mini`, no pesos completos. Cada checkpoint se almacena en su propia carpeta con `adapter_config.json` y `adapter_model.safetensors`, y se carga mediante `PeftModel.from_pretrained`. La información disponible no detalla la arquitectura interna de Inkling-2-Mini (transformer, MoE u otra), su número de parámetros ni la composición del dataset de entrenamiento.

El ajuste está orientado a tareas concretas de dominio: consultas sobre esquema YANG de Cisco IOS XE 26.2.1, propuesta de ediciones para Catalyst 9300, detección de conflictos, reconciliación y composición de configuraciones. El autor menciona el uso de Tinker en el proceso experimental (un checkpoint v372 se describe como resultado de entrenamiento con Tinker y con sesión de sampler que requiere nueva sesión para exportación) y referencia guías y benchmarks propios (`Stateful Bench v0.2.0`, `NetConfEval`, `Bench214`) con protocolos de evaluación separados. No se especifican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO.

## Capacidades
- Generación de texto especializada en configuración de red Cisco IOS XE 26.2.1 y YANG.
- Comprobación de esquemas YANG con propuesta de ediciones de configuración para Catalyst 9300.
- Detección de conflictos entre configuraciones (flag y explicación en las evaluaciones del autor).
- Reconciliación de configuraciones y composición de múltiples ediciones.
- Capacidad de manejar preguntas y tareas de varios pasos en el dominio de red (los benchmarks del autor separan YANG, conflictos, reconciliación y composición).
- Uso como agente mediante MCP, según el enlace `https://slm.aag1091.com/mcp/#setup`; el autor menciona un reto interactivo con agentes.
- Multilingüe: no; la ficha del modelo está etiquetada solo en inglés.
- No envía peticiones NETCONF ni RESTCONF: el modelo produce texto y salidas estructuradas para ser interpretadas externamente.
- Etiquetas think: la información disponible no indica el uso de un modo de razonamiento explícito con etiquetas think.

## Casos de uso
- Revisión de configuración de switches Catalyst 9300 en pipelines de red: el adaptador v71 sobresale en comprobación YANG y puede integrarse en pre-checks antes de aplicar cambios, validando que la configuración propuesta respeta el esquema Cisco IOS XE 26.2.1.
- Detección de conflictos en cambios de red: el checkpoint v98 obtiene el mejor resultado del grupo en detección exacta de conflictos y reconciliación, adecuado para revisar propuestas de cambio antes de fusionarlas con la configuración existente.
- Composiciones de configuración con múltiples ediciones: v143 y v98 alcanzan el estado final correcto en 120/120 casos de holdout según el autor, lo que los hace candidatos a tareas de modificación compleja frente a v71 (40/120).
- Evaluación de asistentes de red en entornos de investigación: el repositorio enlaza un agente de prueba (`challenge/#agent`) y herramientas MCP para conectar el modelo a flujos automatizados de revisión de configuración.
- Comparación de checkpoints en estudios de incidentes: el autor publica el estudio de incidentes con cuatro modelos y permite comparar checkpoints sobre el mismo conjunto de 648 casos, útil como caso de estudio metodológico en investigación de agentes SLM.
- Integración con PEFT para experimentación local: al ser adaptadores ligeros sobre un modelo base, se pueden cargar con `transformers` + `peft` para sustituir comportamiento base por comportamiento de dominio en un servidor de pruebas, sin desplegar un modelo de pesos completos adicional.

## Benchmarks y rendimiento

Resultados en `Stateful Bench v0.2.0` (648 casos públicos; porcentaje de casos superados). Los checkpoints v247-control, v247-blend y v371 se emparejaron por fechas de Tinker y de subida, sin verificación de hashes de pesos.

| Checkpoint | YANG (300) | Conflictos (148) | Reconciliación (96) | Composición (104) |
|---|---:|---:|---:|---:|
| v71 | 94.3% | 11.5% | 33.3% | 46.2% |
| v98 | 86.0% | 41.9% | 53.1% | 83.7% |
| v143 | 89.3% | 3.4% | 49.0% | 89.4% |
| v247-control | 92.7% | 18.9% | 16.7% | 20.2% |
| v247-blend | 91.0% | 13.5% | 0.0% | 23.1% |
| v270 | 83.3% | 7.4% | 7.3% | 72.1% |
| v371 | 83.7% | 6.8% | 40.6% | 70.2% |

Evaluaciones anteriores (estudio de 214 casos y NetConfEval Step 1 nativo):

| Checkpoint | Bench214 | Media de traducción | Media de conflictos | Precisión de flag de conflicto |
|---|---:|---:|---:|---:|
| v71 (por defecto) | 203/214 | 98.2% | 94.6% | 97.1% |
| v98 | 203/214 | 96.3% | 70.7% | 70.4% |
| v143 | 204/214 | 91.2% | 70.5% | 65.6% |
| v270 | 203/214 | 96.0% | 34.7% | 34.4% |
| v247-control | 205/214 | 99.0% | 90.8% | 95.7% |
| v247-blend | 202/214 | 96.0% | 21.2% | 20.1% |
| v371 (último) | 202/214 | 89.3% | 58.8% | 50.9% |

Notas adicionales del autor: todos los siete checkpoints fallan los 32 casos de reconciliación que requieren ediciones; v98 y v143 lograron el estado final correcto en 120/120 casos de holdout de múltiples ediciones, frente a 40/120 de v71; los demás checkpoints no ejecutaron ese holdout. Para v372 (no incluido en pesos): 200/214 frente a 203/214 de v71 en un test emparejado separado; las medias de traducción y conflictos en NetConfEval Step 1 cayeron de 98,21% y 94,57% a 44,92% y 0,05%, y los flags de conflicto correctos pasaron de 1.631/1.680 a cero; tres respuestas de traducción malformadas que rompieron el scorer contaron como fallos. La comparativa de 648 casos usa tareas distintas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 10,4 GB, aunque se trata de adaptadores LoRA de varios checkpoints sobre Inkling-2-Mini, no de un único modelo de pesos completos. La huella dependerá del modelo base y del runtime elegido.
- GPU recomendadas: no disponibles en la información aportada.
- Encaje en GPU de consumo: no evaluado en la información disponible; depende del tamaño del modelo base Inkling-2-Mini, que no se especifica.
- Opciones de despliegue: los ejemplos se centran en `transformers` + `peft`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 10,4 GB, lo que debe tenerse en cuenta para clonar el conjunto completo de checkpoints.

## Comparativa con modelos similares
No se han publicado comparativas con modelos externos en la información disponible. El propio autor compara sus checkpoints entre sí (v71 frente a v98 y v143), pero no se aportan resultados de terceros de la misma categoría para una tabla comparativa externa. Por tanto:

| Alternativa | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini base | no disponible | no disponible | referencia base de estos adaptadores | no disponible | https://huggingface.co/thinkingmachines/Inkling-2-Mini |
| Otros modelos de automatización de red | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Uso declarado por el autor: investigación offline; las comprobaciones de esquema no pueden garantizar la aceptación del dispositivo.
- No se realizó validación con CML, Batfish ni hardware físico; los adaptadores no envían peticiones NETCONF ni RESTCONF.
- Fallo sistemático en reconciliación con ediciones: los siete checkpoints fallan los 32 casos de reconciliación que competen ediciones.
- Variabilidad fuerte entre checkpoints: el rendimiento en conflictos oscila entre 3,4% (v143) y 41,9% (v98) en Stateful Bench v0.2.0; no hay un único checkpoint óptimo para todas las tareas.
- Deterioro de resultados en los checkpoints más recientes: v371 pierde capacidad de detección de conflictos frente a v71 (6,8% frente a 11,5% en Stateful v0.2.0; 58,8% frente a 94,6% de media en evaluaciones anteriores).
- Algunos checkpoints no tienen verificación de hashes de pesos (v247-control, v247-blend, v371, emparejados por fechas de Tinker y subida).
- El checkpoint v372 no está incluido: no hay pesos disponibles; su sampler requiere una nueva sesión de Tinker y almacenamiento temporal fuera del flujo gratuito verificado.
- Idiomas: solo inglés; se desconoce el comportamiento en castellano u otras lenguas.
- Licencia Apache-2.0 en los adaptadores; la licencia del modelo base Inkling-2-Mini no está disponible en la información aportada y debe verificarse antes de uso comercial.
- Riesgo de alucinación en salidas estructuradas: el autor reporta tres respuestas malformadas que rompieron el scorer en NetConfEval Step 1, lo que sugiere necesidad de validación adicional fuera del modelo.
- Repositorio de 10,4 GB con varios checkpoints; conviene seleccionar únicamente el subfolder necesario para evitar cargas innecesarias.
- Contexto y parámetros del modelo base no están documentados en la información proporcionada; cualquier planificación de despliegue deberá consultar la model card de Inkling-2-Mini.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio NetConfig: https://github.com/aag1091-alt/netconfig-slm
- Guía NetConfEval (648 casos): https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/NETCONFEVAL.md
- Resultados Stateful Bench v0.2.0 (informe): https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/results/inkling-648/REPORT.md
- Tabla de puntuaciones CSV: https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/results/inkling-648/comparison.csv
- Resultados v372: https://github.com/aag1091-alt/netconfig-slm/tree/aba5927cb06ce58cc1f18bc027103361c9bb3bdb/yang-learn/inkling-v372
- Duelo humano vs IA: https://slm.aag1091.com/duel/
- Reto diario: https://slm.aag1091.com/daily/
- Probar un agente: https://slm.aag1091.com/challenge/#agent
- Instalar MCP: https://slm.aag1091.com/mcp/#setup
- Resultados de investigación: https://slm.aag1091.com/benchmarks/
- Página del proyecto NetConfig: https://www.avinashgosavi.com/netconfig/
- Sobre el autor: https://www.avinashgosavi.com/about/
- Estudio de incidentes con cuatro modelos: https://www.avinashgosavi.com/post/netconfig-recovery-verification/
- Issues para compartir resultados de agentes: https://github.com/aag1091-alt/netconfig-openenv/issues/1
- README completo con informes, detalles de entrenamiento y checksums: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini/blob/4885c9b59cef4335d23352a3b1f34207a29c9a77/README.md
