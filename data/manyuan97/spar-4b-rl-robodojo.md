# manyuan97/SPAR-4B-RL-RoboDojo

## Resumen

SPAR-4B-RL-RoboDojo es un checkpoint de 4B parametros especializado en manipulacion robotica bimanual, desarrollado por Meituan Robotics dentro del proyecto SPAR (Scaling Native Robot Use in Foundation Models from Pre-Training to Real-Time Deployment). Partiendo del backbone Qwen/Qwen3.5-4B sin modificaciones estructurales, el modelo ha sido post-entrenado mediante RL online multi-turno con reweighting de curriculum MidBand sobre el conjunto RoboDojo, en su tercera etapa del ciclo de vida de entrenamiento (multi-task dual-arm online RL, modo 0-CoT Fast y protocolo JSON estandar).

El modelo convierte observaciones visuales (tres camaras a 640x480 o 320x240) y texto en comandos de control de 14 grados de libertad para brazos duales, expresados como deltas de efector final (ΔEEF) en JSON directamente dentro de las etiquetas think. Su relevancia radica en que demuestra que un VLM de 4B puede operar como robot-use agent en tiempo real (8,97 Hz en una sola RTX 5090D) sin cabezas de accion adicionales ni vocabulario modificado, manteniendo ademas capacidad VLM general (71,36% en 16-VLM) y transfiriendo positivamente a benchmarks de un solo brazo como LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet + 8 capas de atencion completa (backbone Qwen3.5-4B sin modificar) |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (recomendado en despliegue con vLLM) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,1 GB) |

## Arquitectura y entrenamiento

El backbone es Qwen/Qwen3.5-4B sin modificar: 32 capas en total, con 24 capas de Gated DeltaNet (atencion lineal) y 8 capas de atencion completa. No se han anadido cabezas de accion ni se ha modificado el vocabulario, y los 24 tensores `linear_attn.A_log` se conservan en float32 para preservar la estabilidad numerica de la atencion lineal. El checkpoint corresponde a la etapa 3 del pipeline SPAR: RL online multi-turno multi-tarea con curriculum MidBand sobre RoboDojo, en modo 0-CoT Fast, donde el modelo emite las etiquetas think vacias seguidas directamente de un JSON con los 14-DoF de control ΔEEF para brazos duales. El informe tecnico (arXiv:2612.22941) detalla el entrenamiento completo, pero los datos concretos de tokens de entrenamiento, composicion del dataset y uso de RLHF/DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de acciones roboticas bimanuales en 14 grados de libertad (ΔEEF en JSON) condicionadas a observaciones visuales multi-camara.
- Modo 0-CoT Fast: salida directa de comandos sin cadena de razonamiento, con las etiquetas think vacias para compatibilidad con el protocolo.
- Control en tiempo real desde una sola GPU consumer (8,97 Hz con 3x640x480; 11,20 Hz con 3x320x240 en RTX 5090D).
- Capacidad VLM general preservada: 71,36% en el benchmark agregado de 16 tareas VLM (59.214 muestras).
- Transferencia positiva a manipulacion de un solo brazo: LIBERO-2000 (93,55%), LIBERO-Plus (83,25%) y LIBERO-Pro (78,53%).
- Protocolo estandar JSON, compatible con el pipeline de evaluacion de RoboDojo.
- Soporte de tool calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Manipulacion bimanual en laboratorio: despliegue directo en el entorno RoboDojo MidBand para tareas de coordinacion de dos brazos, aprovechando el protocolo JSON y el script de evaluacion oficial (`examples/eval/eval_robodojo.sh`).
- Control en tiempo real sobre hardware consumer: servir con vLLM en una RTX 5090D permite cerrar el bucle a 8,97-11,20 Hz, adecuado para tareas que no requieran control superior a 12 Hz.
- Investigacion en robot-use agents: el modelo sirve como checkpoint 0-CoT de referencia para comparar estrategias de RL online y curriculums en un 4B hibrido.
- Transferencia a brazos unicos: usarlo como politica base en tareas LIBERO-2000 (93,55%) con fine-tuning ligero, aprovechando que mantiene capacidad general de VLM.
- Evaluacion comparativa VLM robotica: su 71,36% en 16-Benchmark VLM lo hace util como punto de partida para medir el coste en capacidad general del post-entrenamiento robotico.
- Generacion de comandos ΔEEF desde vision multi-camara: entradas de tres vistas a 320x240 o 640x480 producen JSON de control listo para el controlador de bajo nivel, sin cabezas de accion adicionales.
- Despliegue via vLLM: el servidor recomendado (`vllm serve --dtype bfloat16 --enable-prefix-caching --max-model-len 32768`) con vLLM >= 0.34.0 permite integrar el modelo en pipelines de inferencia ya existentes.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| RoboDojo Full-2,092 Micro SR (54 tareas no vistas) | 15,85% (320/2.019) |
| RoboDojo Full-2,092 Macro SR | 15,23% (27/54 tareas con SR no nulo) |
| RoboDojo Full-2,092 Official Score | 21,87 micro / 20,57 macro (43/54 tareas con score no nulo) |
| RoboDojo Strat-432 (54 tareas x 8 episodios) | 15,69% (67/427) |
| LIBERO-2000 (transferencia positiva) | 93,55% (1.870/1.999) |
| LIBERO-Plus (transferencia positiva) | 83,25% |
| LIBERO-Pro (transferencia positiva) | 78,53% |
| 16-Benchmark VLM (59.214 muestras) | 71,36% |
| Velocidad RTX 5090D (3x640x480) | 8,97 Hz (111,5 ms) |
| Velocidad RTX 5090D (3x320x240) | 11,20 Hz (89,3 ms) |

## Requisitos de hardware

- Inferencia en bfloat16 recomendada (`--dtype bfloat16`); el repo ocupa 9,1 GB en safetensors, aunque el checkpoint incluye tensores en float32; no se indica cuantizacion disponible en la informacion proporcionada.
- GPU de referencia: una unica RTX 5090D alcanza 8,97 Hz con tres camaras a 640x480 y 11,20 Hz a 320x240.
- Caberia en GPU consumer de gama alta con al menos 16 GB de VRAM en bf16 (no se confirma el minimo exacto en la informacion proporcionada).
- Opciones de despliegue: vLLM >= 0.34.0 (recomendado para preservar A_log en FP32) con `--enable-prefix-caching --max-model-len 32768`; llama.cpp, Ollama y TGI no se mencionan en la informacion proporcionada.
- Latencia medida: 111,5 ms por paso a 640x480 y 89,3 ms a 320x240.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia |
|---|---|---|---|---|
| SPAR-4B-RL-RoboDojo | 4,54B | 32768 | 14-DoF dual-arm ΔEEF JSON | Apache 2.0 |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Texto/VLM generico | No disponible |
| Otros VLM roboticos de 4B | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados comparativos de otros checkpoints de manipulacion bimanual bajo el mismo protocolo RoboDojo; el propio informe SPAR reporta solo resultados de este checkpoint.

## Limitaciones y advertencias

- Tasa de exito en RoboDojo Full-2,092 baja: 15,85% Micro SR sobre tareas no vistas, con 27/54 tareas con SR no nulo; no es apto para operacion no supervisada en general.
- El modo 0-CoT Fast no emite razonamiento previo a la accion; no hay cadena de pensamiento intermedia que pueda inspeccionarse.
- Requiere compatibilidad con las etiquetas think en el protocolo y con vLLM >= 0.34.0 para conservar los tensores A_log en FP32; versiones antiguas degradan la atencion lineal.
- Latencia de 89-111 ms limita el uso a tareas de baja frecuencia; control fino a >10 Hz no es viable en una unica RTX 5090D.
- No se especifican idiomas soportados ni sesgos conocidos en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el estado 0-CoT y el bajo SR obligan a evaluacion previa por tarea.
- El checkpoint fue actualizado en diciembre de 2026 con 0 descargas y 0 likes en el Hub; su validacion comunitaria es nula hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-4B-RL-RoboDojo
- Proyecto: https://manyuan97.github.io/spar/
- arXiv: https://arxiv.org/abs/2612.22941
- PDF del informe tecnico: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- GitHub: https://github.com/manyuan97/spar
- Coleccion SPAR: https://huggingface.co/collections/manyuan97/spar
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
