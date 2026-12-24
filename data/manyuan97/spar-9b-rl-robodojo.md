# manyuan97/SPAR-9B-RL-RoboDojo

## Resumen

SPAR-9B-RL-RoboDojo es un checkpoint de vision-lenguaje-accion (VLA) desarrollado por Meituan Robotics, derivado del modelo base Qwen/Qwen3.5-9B mediante ajuste fino con aprendizaje por refuerzo online en la plataforma RoboDojo. Resuelve el problema de la manipulacion robotica bimanual nativa de 14 grados de libertad (DoF) sin cabezales de accion adicionales ni modificaciones del vocabulario, operando directamente en el espacio de tokens del modelo base. La arquitectura conserva las 24 capas Gated DeltaNet y 8 capas de atencion completa del Qwen3.5-9B original, con un total de 9.409.813.744 parametros. Pertenece a la etapa 3 del ciclo de vida del proyecto SPAR: RL online multi-tarea a escala completa con modo "0-CoT Fast", que emite una respuesta directa en JSON con incrementos de efector final (delta EEF) para ambos brazos. Es relevante porque demuestra que un VLM fundacional puede adquirir capacidades de uso nativo de robot con latencia de 176,0 ms P50 en una unica GPU de consumo (RTX 5090D) y transferencia zero-shot a RoboTwin 2.0 y LIBERO sin incluir datos de esos entornos en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet + 8 capas de atencion completa (backbone Qwen/Qwen3.5-9B inalterado) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible (el ejemplo de lanzamiento usa bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-9B sin modificar: 24 capas Gated DeltaNet combinadas con 8 capas de atencion completa, sin cabezales de accion añadidos ni cambios en el vocabulario. El checkpoint corresponde a la etapa 3 del proyecto SPAR ("Full-Scale Multi-Task Dual-Arm Online RL") y se ha post-entrenado a partir de SPAR-9B-CoSFT mediante RL online multi-turno con Frontier-Discounted Policy Optimization (FDPO) y anclaje KL con beta_KL = 0,01. El entrenamiento se realizo estrictamente sobre tareas bimanuales de RoboDojo, con un 0 % de datos de LIBERO, RoboTwin 2.0 o replay de VLM. El modo de control es "0-CoT Fast": se prefiere hasta los dos puntos de la coordenada de apertura del JSON (funcion `build_bpe_safe_json_prefill` de `spar.protocol`) sin espacios finales, para que la tokenizacion BPE de numeros negativos coincida con la usada en entrenamiento, y se emite directamente un JSON con delta EEF bimanual de 14 DoF.

## Capacidades

- Generacion de texto conversacional en el espacio de tokens nativo de Qwen3.5-9B.
- Razonamiento multimodal imagen-texto: entrada de hasta 3 camaras para la tarea de manipulacion RoboDojo.
- Uso nativo de robot: emite JSON con incrementos de efector final (delta EEF) de 14 DoF para ambos brazos.
- Modo "0-CoT Fast": respuesta directa sin cadena de pensamiento extendida (etiquetas think vacias), optimizada para baja latencia.
- Transferencia zero-shot a RoboTwin 2.0 (bimanual) y LIBERO (un solo brazo) pese a no haber sido entrenado en esos entornos.
- Capacidad VLM general retenida: 73,00 % en un banco de 16 benchmarks VLM con 59.214 muestras (+4,84 pp frente a Qwen3.5-9B base).
- La capacidad de tool calling y de agentes multi-paso no esta documentada de forma explicita en la model card.

## Casos de uso

- Manipulacion bimanual de laboratorio en RoboDojo: el modelo emite delta EEF de 14 DoF por paso, permitiendo ejecutar tareas de recogida y colocacion en tiempo real a 176,0 ms P50 con 3 camaras.
- Transferencia de politica a nuevos entornos simulados: su 50,00 % zero-shot en RoboTwin 2.0 permite inicializar politicas en simuladores distintos sin reentrenamiento previo.
- Evaluacion de agarre y clasificacion de objetos: su 92,00 % en layouts no vistos de RoboDojo-2 (94,0 % Align / 90,0 % Pickup) lo hace util para validar pipelines de percepcion y control.
- Validacion de politicas en tareas de un solo brazo: el 94,05 % zero-shot en LIBERO-2000 permite usar el modelo como referencia en benchmarks de manipulacion simple.
- Despliegue en estacion de trabajo con GPU de consumo: la inferencia en una unica RTX 5090D con 7,8 GiB de VRAM habilita prototipos de robot en laboratorios sin infraestructura de servidor.
- Evaluacion de tareas multi-etapa de alta dificultad: la suite RoboDojo 5-Hard con 37,69 % de exito permite medir la robustez del modelo frente a cadenas de subtareas.
- Investigacion sobre RL online en VLA: el checkpoint sirve para reproducir el entrenamiento FDPO con anclaje KL y comparar con el estado CoSFT previo (SPAR-9B-CoSFT).

## Benchmarks y rendimiento

| Benchmark | SPAR-9B-RL-RoboDojo (0-CoT) |
|---|---|
| RoboDojo Full-2.1K (54 tareas no vistas) | 12,27 % global (24/54 tareas no nulas, 2,95x PEAR-27B) |
| RoboDojo Strat-432 (8 episodios x 54 tareas no vistas) | 11,36 % (14/54 tareas no nulas, 3,75x PEAR-27B) |
| RoboDojo-2 layouts no vistos (`layout_set=0`) | 92,00 % (94,0 % Align / 90,0 % Pickup) |
| RoboDojo 5-Hard multi-etapa | 37,69 % (37,7x PEAR-27B) |
| RoboTwin 2.0 bimanual zero-shot | 50,00 % (+5,00 pp frente al Co-SFT previo al RL) |
| LIBERO-2000 / Plus / Pro zero-shot un brazo | 94,05 % / 83,43 % / 75,73 % (0 % replay de LIBERO) |
| Banco VLM de 16 benchmarks (59.214 muestras) | 73,00 % (+4,84 pp frente a Qwen3.5-9B base) |
| Latencia en una RTX 5090D (RoboDojo, 3 camaras) | 176,0 ms P50 |

## Requisitos de hardware

- VRAM estimada: 7,8 GiB en la unica configuracion documentada (RTX 5090D, bfloat16, probablemente con cuantizacion/optimizacion no detallada en la model card).
- GPU recomendadas: NVIDIA RTX 5090D (configuracion de referencia del autor); no se especifican otras.
- Cabe en GPU de consumo segun la model card (RTX 5090D con 7,8 GiB); no hay datos para GPUs de gama inferior.
- Opciones de despliegue: vLLM (`vllm serve manyuan97/SPAR-9B-RL-RoboDojo --dtype bfloat16 --enable-prefix-caching --max-model-len 32768`); el repositorio SPAR incluye un stack de servicio para una unica GPU en `examples/serving/README.md`.
- Latencia: 176,0 ms P50 en RoboDojo con 3 camaras sobre RTX 5090D. El throughput (tokens/s) no se publica.
- Evaluacion en bucle cerrado: `examples/eval/eval_robodojo.sh` con `MODEL_ENDPOINT`, `RUN_MODE=live` y `ROBODOJO_ROOT`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia |
|---|---|---|---|---|
| SPAR-9B-RL-RoboDojo | 9,41 B | 32.768 | 12,27 % RoboDojo Full-2.1K; 50 % RoboTwin; 94,05 % LIBERO-2000 | Apache 2.0 |
| SPAR-9B-CoSFT | 9,41 B (mismo backbone) | 32.768 (no confirmado en la ficha) | RoboTwin 45,00 % implicito (-5,00 pp frente a RL); resto no disponible | Apache 2.0 |
| PEAR-27B | 27 B (aprox.) | No disponible | Referencia 2,95x menor en RoboDojo Full-2.1K, 37,7x menor en 5-Hard | No disponible |
| Qwen3.5-9B base | 9,41 B | No disponible | 68,16 % implicito en banco VLM (-4,84 pp frente al SPAR) | No disponible |

## Limitaciones y advertencias

- El rendimiento global en RoboDojo completo es bajo (12,27 %); solo 24 de 54 tareas tienen exito no nulo.
- El modelo depende de un prefill especifico (`build_bpe_safe_json_prefill`) para el perfil de numeros negativos en BPE; ignorarlo degrada la generacion de delta EEF.
- El entrenamiento se limita a tareas bimanuales de RoboDojo; la transferencia a otros entornos es zero-shot y no hay garantias de comportamiento en configuraciones no vistas.
- El idioma de salida y cobertura multilingue no estan documentados.
- La licencia Apache 2.0 ampara el peso pero no se detallan restricciones de uso responsable en robotica real; es necesario validar en copia simulada antes de desplegar en hardware fisico.
- La model card no publica sesgos, tasas de alucinacion ni estudios de seguridad especificos.
- El despliegue de referencia requiere RTX 5090D; para otras GPUs no se habilitan configuraciones validadas.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-9B-RL-RoboDojo
- Pagina del proyecto: https://manyuan97.github.io/spar/
- arXiv: https://arxiv.org/abs/2612.22941
- Paper PDF: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- GitHub: https://github.com/manyuan97/spar
- Coleccion Hugging Face: https://huggingface.co/collections/manyuan97/spar
- Checkpoint previo (CoSFT): https://huggingface.co/manyuan97/SPAR-9B-CoSFT
