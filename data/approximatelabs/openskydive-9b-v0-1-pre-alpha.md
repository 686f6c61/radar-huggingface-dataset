# approximatelabs/OpenSkydive-9B-v0.1-pre-alpha

## Resumen

OpenSkydive-9B-v0.1-pre-alpha es un modelo de vision-lenguaje (VLM) de 9,42 mil millones de parametros publicado por approximatelabs como vista previa de investigacion abierta. Deriva de LumineResearch/Lumine2 y esta especializado en computer use: actua como politica motora de escritorio, es decir, traduce instrucciones en lenguaje natural e imagenes de pantalla en acciones de raton y teclado sobre un escritorio real.

La arquitectura es un VLM hibrido con backbone de lenguaje GDN/atencion, un ViT de 415,9 M de parametros, un merger de 40,1 M y un router visual disperso experimental de 6,25 M. El checkpoint final se obtiene por interpolacion lineal WiSE-FT 50/50 entre una inicializacion fusionada (W35-A) y un fine-tune completo de 9B entrenado sobre 448.000 ejemplos en 8 GPU NVIDIA B300, lo que recupera parte del equilibrio entre grounding visual y control motor.

Es relevante ahora porque publica de forma abierta no solo los pesos, sino tambien el router experimental, los scripts de interpolacion y entrenamiento, los manifiestos de auditoria de contaminacion y todas las evidencias de benchmark, incluidas replicas y resultados negativos. Es, sin embargo, una vista previa experimental no recomendada para control de escritorio desatendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lumine-2 Hybrid VLM (ViT + merger + LM hibrido GDN/atencion) con router visual disperso experimental |
| Parametros totales | 9.416.065.140 entrenables (ViT 415,9 M, merger 40,1 M, LM 8,95 B, router 6,25 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (research-preview-upstream-lumine2-ccby4-mit) |
| Formato de pesos | safetensors (4 shards) + tensor mtp preservado + recurrent_router.pt |

## Arquitectura y entrenamiento

El modelo parte de LumineResearch/Lumine2 (commit 64536d0) y combina un codificador visual ViT de 415,9 M de parametros con un merger de 40,1 M y un modelo de lenguaje hibrido GDN/atencion de 8,95 B. Se preservan 15 tensores `mtp.*` de prediccion multi-token (SASH) en `model-mtp-preserved.safetensors`. El router visual `HybridRetinaVisualRouter` (6.251.396 parametros, con K en {200, 128, 64}) esta desactivado por defecto: el modo de servicio verificado es denso con K=880.

El entrenamiento fue un post-entrenamiento de parametros completos en 8 GPU NVIDIA B300. La etapa 1 (`hero_stage1_fullft9b_8gpu_v2`) uso 3.500 pasos con GBS=128, es decir, 448.000 ejemplos extraidos de 10 datasets admitidos (1.037.081 filas tras filtrado OSWorld-369). La etapa 2 (`hero_stage2_polish_9b_8gpu_v1`) fue un seguimiento no seleccionado de 1.200 pasos (153.600 ejemplos), para un total de 601.600 extracciones de campana y 51,92 horas-GPU B300. El checkpoint final aplica interpolacion WiSE-FT 50/50 en float32 entre la inicializacion fusionada W35-A y la etapa 1, casteando de vuelta a bfloat16 en los 760 tensores de los cuatro shards. No se menciona uso de RLHF ni DPO.

## Capacidades

- Grounding visual de escritorio en un solo fotograma: tareas de localizacion de elementos en pantalla (GroundCUA).
- Control motor de raton y teclado: arrastres, clics y acciones sobre escritorio real (politica motora).
- Razonamiento multimodal imagen-texto a traves del pipeline image-text-to-text.
- Soporte experimental de routing visual disperso para reducir latencia de inferencia.
- Integracion con planificadores externos: los mejores resultados de agente reportados usan DeepSeek-V4.1-Flash-1214 como planificador.
- Capacidades conversacionales basicas segun los tags de la model card.
- No se documentan capacidades de tool calling, agentes autonomos fiables, codigo, matematicas ni multilingues.

## Casos de uso

- Automatizacion supervisada de tareas de escritorio: el modelo puede ejecutar secuencias de clics y arrastres en un escritorio real bajo supervision humana, aprovechando su entrenamiento especifico en control motor sobre OSWorld.
- Investigacion en agentes GUI: sirve como politica motora de referencia para estudiar el equilibrio entre grounding visual y control, con evidencia reproducible de replicas y resultados negativos.
- Evaluacion de routing visual disperso: permite comparar el modo denso K=880 con los modos dispersos K en {200, 128, 64} para medir el compromiso entre precision de grounding y latencia.
- Planificacion asistida con LLM externo: integrado con un planificador como DeepSeek-V4.1-Flash-1214, puede descomponer instrucciones complejas en acciones de escritorio ejecutables.
- Benchmarking de computer use: util como linea base abierta en GroundCUA, OSWorld-G, SSP-240 y ComponentBench v1_96 para comparar nuevas politicas motoras.
- Generacion de datos de interaccion escritorio-accion: las trazas y demos incluidas en el repositorio pueden usarse para entrenar o evaluar otros modelos de control de escritorio.
- Estudio de interferencia de capacidades: el caso documentado de regresion en arrastre limpio tras fine-tuning completo y su recuperacion parcial con WiSE-FT lo convierte en un caso de estudio metodologico.

## Benchmarks y rendimiento

| Benchmark | W35-A (inicio) | Etapa 1 full-FT | Release WiSE-FT 50/50 |
|---|---|---|---|
| GroundCUA (grounding) | 42,36% | 78,33% | 71,43-71,92% |
| clean_drag exact | 52,50% | 11,67% | 28,3-30,8% |
| OSWorld dev60 | 20,98 | 11,00/60 | no disponible |
| OSWorld-G | no disponible | no disponible | +13,30 pts (IC 95% [+9,1, +17,6]) |
| SSP-240 | 5,83% | no disponible | 13,33% |
| ComponentBench v1_96 | 61/96 = 63,54% | no disponible | 63/96 = 65,62% |

Los resultados de OSWorld-G se reportan como diferencia emparejada con cluster-bootstrap sobre 2 replicas intercaladas de holdout-60 (240 tareas de VM, 0 errores de infraestructura). La abstencion ante instrucciones sin objetivo sigue sin resolver: 50 de 54 clics de rechazo en OSWorld-G.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 19,4 GB en safetensors, lo que da una referencia del orden de magnitud en bfloat16.
- GPU de entrenamiento documentadas: 8x NVIDIA B300 (51,92 horas-GPU para la campana completa).
- GPU recomendadas para inferencia: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: transformers; el repositorio menciona un servidor SASH (`official/server/start.sh` con overlay `sash_v5_p1`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el router disperso se describe como un intercambio de precision de grounding por menor latencia, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive-9B-v0.1-pre-alpha | 9,42 B | no disponible | Politica motora de escritorio (VLM) | other (research-preview-upstream-lumine2-ccby4-mit) | Hugging Face, vista previa de investigacion |
| LumineResearch/Lumine2 | no disponible | no disponible | VLM base hibrido GDN/atencion | no disponible | Hugging Face (modelo base) |
| DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | Planificador LLM externo usado con OpenSkydive | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras politicas motoras de escritorio de la misma categoria.

## Limitaciones y advertencias

- Vista previa experimental de investigacion: no recomendada para control de escritorio desatendido; requiere operacion supervisada.
- Dificultad sustancial documentada en calibracion de arrastres de larga distancia (28,3-30,8% exacto frente al 52,5% de la inicializacion).
- Problemas con objetivos pequenos de alta resolucion y con instrucciones sin objetivo presente.
- Abstencion poco fiable: 50 de 54 clics de rechazo en OSWorld-G.
- El routing visual disperso sacrifica precision de grounding de forma significativa a cambio de latencia; el modo denso K=880 es el unico verificado.
- Los mejores resultados de agente dependen de un planificador externo (DeepSeek-V4.1-Flash-1214), no del modelo en solitario.
- Licencia restrictiva de tipo research preview con condiciones heredadas de Lumine2 (CC-BY 4.0 y MIT segun el identificador); revisar antes de cualquier uso comercial.
- Idiomas soportados no disponibles; no hay garantia multilingue.
- Riesgo de alucinacion y de acciones erroneas en escritorio real inherente a la tarea; sin evaluacion publicada de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/approximatelabs/OpenSkydive-9B-v0.1-pre-alpha
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Evidencias y scripts citados en la model card (rutas dentro del repositorio): `SHA256SUMS.json`, `evidence/fullft_checkpoint_meta.json`, `reproduce_wiseft50.py`, `demos/`, `figures/`
- No se han encontrado otros enlaces (papers, blogs, repos o demos externos) en la informacion proporcionada.
