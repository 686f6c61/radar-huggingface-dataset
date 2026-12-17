# manyuan97/SPAR-9B-RL-RoboDojo

## Resumen

SPAR-9B-RL-RoboDojo es un checkpoint de robotica de codigo abierto desarrollado por Meituan Robotics dentro del proyecto SPAR (Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment). Se construye sobre el backbone sin modificar Qwen/Qwen3.5-9B (9.409.813.744 parametros) y se especializa en control nativo de robots bimanuales de 14 grados de libertad (DoF) mediante prediccion de deltas en espacio de efector final (ΔEEF) en formato JSON, sin cabezas de accion adicionales ni modificaciones del vocabulario.

El modelo representa la etapa 3 del pipeline de entrenamiento de SPAR: RL online multi-tarea de doble brazo a gran escala sobre RoboDojo, con optimizacion de politica con descuento de frontera (FDPO) y anclaje KL (beta_KL = 0.01), partiendo de SPAR-9B-CoSFT y entrenando estrictamente con tareas bimanuales de RoboDojo (0% de replay de LIBERO, RoboTwin 2.0 o VLM). Su relevancia actual radica en que combina control robotico nativo en el espacio de tokens de un VLM con capacidad general de vision-lenguaje preservada, y opera con latencia P50 de 176,0 ms con tres camaras en una unica GPU de consumo NVIDIA RTX 5090D (7,8 GiB).

El checkpoint esta publicado bajo licencia Apache 2.0 y se distribuye en formato safetensors para transformers, con compatibilidad con endpoints y despliegue mediante vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido basado en Qwen3.5-9B: 24 capas Gated DeltaNet + 8 capas de atencion completa |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio indicada: max-model-len 32768) |
| Tipos de cuantizacion | No disponible (el ejemplo de despliegue usa bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda el backbone sin modificar de Qwen3.5-9B, una arquitectura hibrida que combina 24 capas Gated DeltaNet (atencion lineal con estado recurrente) y 8 capas de atencion completa, lo que permite mantener ventanas de contexto largas con un coste computacional reducido en la mayoria de capas. No se anaden cabezas de accion ni se modifica el vocabulario: el control del robot se expresa directamente en el espacio de tokens nativo del modelo como JSON de deltas de efector final (ΔEEF) para 14 DoF bimanuales.

El entrenamiento corresponde a la etapa 3 del proyecto SPAR: RL online multi-tarea de doble brazo sobre RoboDojo en modo 0-CoT Fast (etiquetas think vacias seguidas de la accion directa). Se utiliza optimizacion de politica con descuento de frontera (FDPO) con anclaje KL (beta_KL = 0.01) sobre el checkpoint SPAR-9B-CoSFT, entrenando exclusivamente con tareas bimanuales de RoboDojo sin replay de LIBERO, RoboTwin 2.0 ni datos VLM. La inferencia 0-CoT requiere un prefill seguro en BPE hasta los dos puntos de la coordenada de apertura (funcion build_bpe_safe_json_prefill de spar.protocol) sin espacios finales, para que la tokenizacion BPE de numeros negativos coincida con la del entrenamiento.

## Capacidades

- Control nativo de robots bimanuales de 14 DoF mediante generacion de JSON ΔEEF en el espacio de tokens del modelo.
- Modo 0-CoT Fast: genera la accion directamente tras etiquetas think vacias, sin cadena de razonamiento intermedia.
- Procesamiento de entrada multimodal imagen-texto con hasta tres camaras en el bucle de control (latencia medida con 3 camaras).
- Transferencia zero-shot a tareas bimanuales de RoboTwin 2.0 y a tareas de un solo brazo de LIBERO.
- Capacidad general de VLM preservada: 73,00% de media en un conjunto de 16 benchmarks VLM (59.214 muestras), +4,84 pp respecto a Qwen3.5-9B Base.
- Razonamiento de multiples pasos en tareas de manipulacion multi-etapa (suite RoboDojo 5-Hard).
- Capacidades multilingues: no disponible.

## Casos de uso

- Manipulacion bimanual en laboratorio o entorno industrial: el modelo genera directamente comandos ΔEEF de 14 DoF en JSON, por lo que puede conectarse a un controlador de bajo nivel sin adaptadores intermedios ni cabezas de accion entrenadas aparte.
- Bucle de control en tiempo real con camaras: con 176,0 ms P50 usando tres camaras en una RTX 5090D, es viable para tareas de pick-and-place y ensamblaje que requieren replanificacion a frecuencia de varios hercios.
- Evaluacion de politicas en simulacion RoboDojo: el checkpoint sirve como referencia de RL online multi-tarea y permite reproducir los resultados publicados mediante el script examples/eval/eval_robodojo.sh con el endpoint vLLM.
- Transferencia zero-shot a RoboTwin 2.0: util para validar generalizacion entre simuladores antes de desplegar en hardware, con un 50,00% reportado sin fine-tuning adicional.
- Agente VLM general en el mismo servidor: al conservar el 73,00% en 16 benchmarks VLM, el modelo puede atender consultas de vision-lenguaje en paralelo al control robotico, reduciendo el numero de modelos desplegados.
- Investigacion en RL para robotica: como checkpoint de etapa 3 con FDPO y anclaje KL, sirve de punto de partida para experimentos de RL online sobre tareas bimanuales nuevas.
- Tareas de manipulacion de un solo brazo en LIBERO: el 94,05% zero-shot en LIBERO-2000 lo hace adecuado como politica base para evaluaciones estandar de manipulacion aunque no se entrene con datos LIBERO.

## Benchmarks y rendimiento

| Benchmark | SPAR-9B-RL-RoboDojo (0-CoT) |
|---|---|
| RoboDojo completo (Full-2.1K, 54 tareas no vistas) | 12,27% global (24/54 tareas no nulas, 2,95x PEAR-27B) |
| RoboDojo Strat-432 (8 episodios x 54 tareas no vistas) | 11,36% (14/54 tareas no nulas, 3,75x PEAR-27B) |
| RoboDojo-2 layouts no vistos (layout_set=0) | 92,00% (94,0% Align / 90,0% Pickup) |
| RoboDojo 5-Hard multi-etapa | 37,69% (37,7x PEAR-27B) |
| RoboTwin 2.0 bimanual zero-shot | 50,00% (+5,00 pp vs. Co-SFT pre-RL) |
| LIBERO-2000 / Plus / Pro zero-shot | 94,05% / 83,43% / 75,73% (0% replay LIBERO) |
| 16 benchmarks VLM (59.214 muestras) | 73,00% (+4,84 pp vs. Qwen3.5-9B Base) |
| Latencia en una RTX 5090D (RoboDojo, 3 camaras) | 176,0 ms P50 |

## Requisitos de hardware

- VRAM de inferencia: 7,8 GiB en la configuracion medida con tres camaras sobre una RTX 5090D, segun la model card.
- GPU recomendadas: NVIDIA RTX 5090D (configuracion de referencia del autor); el ejemplo de servicio usa vLLM con dtype bfloat16 y max-model-len 32768, que requiere mas VRAM que el stack optimizado de 7,8 GiB.
- GPU de consumo: si, cabe en una RTX 5090D; no hay datos publicados para otras GPU de consumo.
- Opciones de despliegue: vLLM (comando de ejemplo en la model card), stack de servicio de GPU unica del repositorio SPAR (examples/serving/README.md) y transformers como libreria base.
- Latencia y throughput: 176,0 ms P50 con tres camaras en RoboDojo sobre RTX 5090D; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-9B-RL-RoboDojo | 9,41B | 32.768 | 12,27% RoboDojo Full; 94,05% LIBERO-2000 zero-shot; 73,00% VLM | Apache 2.0 | Hugging Face (manyuan97) |
| PEAR-27B | No disponible | No disponible | Referencia de comparacion en la model card: 2,95x inferior en RoboDojo Full, 37,7x inferior en 5-Hard | No disponible | No disponible |
| Qwen3.5-9B Base | 9,41B (backbone) | No disponible | 73,00% - 4,84 pp en 16 benchmarks VLM; sin control robotico nativo | No disponible | Hugging Face (Qwen) |
| SPAR-9B-CoSFT | 9,41B | No disponible | 50,00% - 5,00 pp en RoboTwin 2.0 zero-shot respecto al checkpoint RL | Apache 2.0 (mismo proyecto) | Hugging Face (coleccion SPAR) |

## Limitaciones y advertencias

- El rendimiento global en RoboDojo completo es del 12,27%: la mayoria de tareas no vistas siguen sin resolverse, por lo que no es un modelo de proposito general para robotica.
- Entrenado exclusivamente con tareas bimanuales de RoboDojo (0% de replay de LIBERO, RoboTwin 2.0 o VLM); el rendimiento fuera de esa distribucion depende de la transferencia zero-shot, que es parcial.
- La inferencia 0-CoT exige un prefill BPE especifico (build_bpe_safe_json_prefill, sin espacios finales) para que la tokenizacion de numeros negativos coincida con el entrenamiento; un prefill incorrecto degrada la generacion de acciones.
- Riesgo de alucinacion en el JSON de acciones: no se documentan mecanismos de validacion o recuperacion ante comandos mal formados.
- Idiomas soportados no disponibles; la model card no documenta evaluaciones multilingues.
- Sesgos conocidos no documentados en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso en hardware real conlleva riesgos fisicos que la model card no aborda; no se describen limites de seguridad ni paradas de emergencia.
- El checkpoint se publico el 16 de diciembre de 2026 con 0 descargas y 0 likes; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-9B-RL-RoboDojo
- Pagina del proyecto: https://manyuan97.github.io/spar/
- Informe tecnico: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- Repositorio GitHub: https://github.com/manyuan97/spar
- Coleccion SPAR en Hugging Face: https://huggingface.co/collections/manyuan97/spar-6b1aea59cad86fb813852a13
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
