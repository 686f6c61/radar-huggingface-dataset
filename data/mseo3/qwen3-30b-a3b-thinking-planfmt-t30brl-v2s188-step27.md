# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step27

## Resumen

Checkpoint intermedio de un proceso de ajuste por refuerzo (RL) sobre el modelo Qwen3-30B-A3B, publicado por el usuario mseo3 bajo el identificador `qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step27`. No es un modelo base ni un lanzamiento oficial de la familia Qwen: es una instantanea de la iteracion 27 global de un ciclo de RL con recompensa basada en la planificacion de razonamiento (planfmt / plan-swap), generada en febrero de 2026 por el autor. El repo pesa 61,1 GB y contiene los pesos convertidos a bf16 exactamente desde el guardado fp32 de verl.

El modelo es un Mixture-of-Experts (MoE) derivado de Qwen3-30B-A3B: 30.532.122.624 parametros totales, etiqueta `qwen3_moe` en el Hub y formato safetensors. El proceso de entrenamiento documentado en la model card parte del checkpoint `t30b_pcdpo_h256_s222_v2anc/step_188` (un guardado de DPO con contraste de planes que actua tambien como referencia KL) y aplica 27 pasos de RL con 32 puntos por paso, lr 1e-6, KL 0.001 y un presupuesto de respuesta de 30.463 tokens; las filas son rollouts propios del profesor sobre datos DAPO-Math con planes forzados (propio, SKIP o ALT con etiquetas METHOD/GOAL/NARROWER/WIDER).

Su interes para evaluadores es acotado pero concreto: sirve como evidencia reproducible del pipeline RL (verl) y como objeto de estudio para tecnicas de plan-swap y contraste de planes en modelos con modo de razonamiento (etiquetas think), no como un modelo listo para produccion. La ausencia total de descargas, likes y de licencia declarada obliga a tratarlo como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (transformer con mixture-of-experts), etiqueta Hub `qwen3_moe` |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible (presupuesto de respuesta usado en RL: 30.463 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 61,1 GB, conversion exacta a bf16 desde fp32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3 MoE en su variante de 30B totales con, segun la nomenclatura A3B, aproximadamente 3B parametros activos por token (dato deducible del nombre del checkpoint, no confirmado en la informacion proporcionada). El checkpoint no incluye configuracion adicional en la model card: la etiqueta `qwen3_moe`, los parametros totales y el tamano del repo son los unicos datos tecnicos disponibles en el Hub.

El entrenamiento se documenta con detalle inusual. El punto de partida es `t30b_pcdpo_h256_s222_v2anc/step_188`, un guardado de DPO con contraste de planes que ademas actua como referencia KL y ancla cerrada; el optimizador se inicializa de cero. Las filas de entrenamiento son rollouts del profesor sobre el conjunto de entrenamiento DAPO-Math con planes forzados en cuatro variantes: plan propio, SKIP y ALT (planes alternativos validos del mismo problema, con anotacion METHOD / GOAL / NARROWER / WIDER); no se incluyeron filas externas (FOREIGN). Cada punto computa 8 muestras, de las que 2 de 8 continuaron hasta el final dentro del presupuesto de 30.463 tokens.

La recompensa combina una puntuacion por cuerpo del paso forzado (seguimiento del plan multiplicado por la etiqueta de fin de paso, juzgada por un G1 judge con la enmienda OVER-line de la v12: DONE 1, UNDER 0,5, OVER 0,5, OFF 0) y un termino de resultado sobre los tokens de continuacion (terminado y respuesta en caja de verificacion correcta frente al ground truth DAPO). Se aplica ademas penalizacion por repeticion, KL 0.001 contra el punto de inicio, lr 1e-6 y 32 puntos por paso, con paso global 27. El archivo MANIFEST.md5 lista el resto de ficheros del repositorio.

## Capacidades

- Generacion de texto y razonamiento matemático en modo extendido (etiquetas think), heredadas del modelo base Qwen3-30B-A3B.
- Formateo de planes de razonamiento en un esquema estructurado METHOD / GOAL / NARROWER / WIDER, objeto directo del ajuste.
- Seguir un plan explicito forzado en la peticion o ignorarlo (comportamiento SKIP), evaluado durante el RL.
- Produccion de respuestas finales en formato de caja de verificacion (\boxed), dado que el termino de resultado exige coincidencia con el ground truth.
- Razonamiento matemático multi-paso con rollouts de hasta 30.463 tokens de respuesta.
- Ejecucion en inferencia bf16 nativa en safetensors; el resto de capacidades del base (tool calling, agentes, multilingue) no estan verificadas en la informacion proporcionada para este checkpoint.

## Casos de uso

- Investigacion sobre plan-swap y contraste de planes: el checkpoint sirve para reproducir y analizar la recompensa por seguimiento de plan descrita en la model card, comparando su comportamiento frente al punto de partida step_188.
- Estudio de decaimiento de comportamiento bajo RL adversarial: al forzar planes propios, SKIP y alternativos sobre los mismos problemas de DAPO-Math, permite medir como un modelo de razonamiento se desvia de su plan habitual tras 27 pasos.
- Evaluacion de jueces sinteticos (G1 judge): los rollouts generados y las etiquetas DONE / UNDER / OVER / OFF se pueden usar para validar o calibrar el juez descrito.
- Replicacion del pipeline de RL con verl: el MANIFEST.md5 y la descripcion de hiperparametros (lr 1e-6, KL 0.001, 32 puntos/paso, 8 muestras/punto) permiten reconstruir el experimento.
- Analisis del efecto ancla KL: con una referencia KL explicita a step_188, es un caso de estudio para medir canto se degrada el rendimiento al alejarse del ancla contra la ganancia en el objetivo planfmt.
- Base para experimentos academicos de formato de plan en modelos MoE de 30B: consumible directamente como pesos bf16 en marcos de evaluacion compatibles con Qwen3 MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: los pesos pesan 61,1 GB, por lo que se necesita al menos ~64 GB de VRAM solo para pesos, sin contar KV cache ni activaciones; en practica, multitud de tensores no cabe en una GPU de 48 GB.
- GPU recomendadas: NVIDIA A100 80 GB o H100 80 GB para carga completa en una sola tarjeta; dos GPU de 40-48 GB con tensor parallelism para el mismo checkpoint sin cuantizar.
- GPU de consumo: no cabe en GPU consumer (peor caso RTX 4090 24 GB o 5090 32 GB) sin cuantizacion, y la informacion proporcionada no incluye versiones GGUF ni cuantizadas del repo.
- Opciones de despliegue: los pesos son safetensors de la familia Qwen3 MoE, compatibles con marcos como vLLM o TGI con soporte de `qwen3_moe`; llama.cpp u Ollama requeririan convertir los safetensors a GGUF, tarea no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step27) | 30.532.122.624 | no disponible | no disponible | 0 descargas, repo de 61,1 GB |
| Checkpoint de partida t30b_pcdpo_h256_s222_v2anc step_188 | no disponible | no disponible | no disponible | ruta local del autor (/data/smh/...), no en el Hub |
| Qwen3-30B-A3B oficial | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | modelo base de la familia, publicado por el equipo Qwen |

No se han proporcionado especificaciones de los modelos comparables; los datos de la fila de partida y del base oficial proceden del nombre y de la model card.

## Limitaciones y advertencias

- Licencia no declarada: sin terminos explicitos de uso comercial, uso en produccion debe considerarse no autorizado hasta que el autor defina una licencia.
- Estado experimental: es el paso 27 global de un ciclo de RL con optimizador reiniciado, no un lanzamiento validado; puede presentar degradaciones respecto al checkpoint de partida step_188.
- Sesgo del regimen de entrenamiento: el ajuste se hizo exclusivamente sobre problemas de DAPO-Math y planes forzados; su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion y deriva de plan: el propio diseno del RL fuerza planes, SKIP y ALT, por lo que es esperable que el modelo ignore instrucciones de planaje o introduzca etiquetas de plan inconsistentes en usos generales.
- Repositorio con cero descargas y cero likes; no hay evidencia de comunidad ni de reproduccion independiente.
- El repositorio pesa 61,1 GB, lo que puede implicar descargas proxied lentas y requisitos de almacenamiento considerables.
- Sin datos de tokenizador, configuracion, plantilla de chat ni identificacion de idiomas en la informacion proporcionada: hay que consultar la configuracion del Qwen3-30B-A3B base para usarlo correctamente.
- El checkpoint son datos de estudio del pipeline interno del autor; cualquier despliegue requiere validacion propia de seguridad y calidad.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step27
- No se han encontrado en la busqueda otros enlaces (paper, blog, repositorio o demo) para este checkpoint.
