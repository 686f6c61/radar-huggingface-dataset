# 0xbyt4/permalloy-Qwen4-35B-A3B-speed-files

## Resumen

`0xbyt4/permalloy-Qwen4-35B-A3B-speed-files` es un repositorio de ficheros auxiliares de aceleración para el motor de inferencia **permalloy**, orientado a ejecutar el modelo cuantizado `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS` en Apple Silicon mediante la API Metal. No contiene un modelo en sí mismo: son dos artefactos opcionales (una cabeza de borrador para decodificación especulativa y un conjunto de pesos densos re-cuantizados a 4,3 bits) que solo lee el motor permalloy y que están vinculados a un pack concreto.

El proyecto lo mantiene de forma independiente el usuario `0xbyt4`, sin relación ni respaldo de los autores del modelo base (Qwen, Alibaba Cloud) ni del pack cuantizado (ISTA-DASLab). Los ficheros se distribuyen bajo licencia Apache 2.0, coherente con la del modelo base y del pack del que derivan. El tamaño total del repositorio es de 0,6 GB.

Su relevancia es acotada pero concreta: resuelve dos cuellos de botella típicos de la inferencia de un MoE de 35B con 3B activos en hardware de consumo Apple, como son el coste de la decodificación autorregresiva y el ancho de banda de memoria de los pesos densos. Las mejoras medidas sobre M5 Pro de 48 GB son de entre +1,6% y +4,2% en velocidad para la cabeza de borrador y de aproximadamente +4,7% (167,1 frente a 159,6 tok/s) para los pesos densos, a cambio de una pérdida de calidad medible pero pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo independiente: artefactos auxiliares para Qwen4-35B-A3B (modelo base MoE; el pack incluye proyecciones GatedDeltaNet y `ssm_out`, además de hyper-connections) |
| Parametros totales | Modelo base: 35B (según nomenclatura); cabeza de borrador incluida: 52 millones de parámetros (cabeza MTP densa) |
| Parametros activos | 3B (modelo base, según nomenclatura A3B) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Fichero `.head`: 4 bits (q4_1) en la cabeza MTP; fichero `.f2.owt`: pesos densos redondeados a 4,3 bits en el layout de 4 bits del motor (método tipo GPTQ) |
| Idiomas soportados | No disponibles; la lista de ids del borrador se seleccionó con textos en inglés y código, y no aporta ganancia en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario del motor permalloy: `.head` (32,7 MB) y `.f2.owt` (530,5 MB), acompañados de `SHA256SUMS`; el pack de referencia está en GGUF |

## Arquitectura y entrenamiento

Los dos ficheros tienen propósitos distintos. El fichero `.head` es una cabeza de predicción multi-token (MTP) densa de 52 millones de parámetros que actúa como modelo borrador en decodificación especulativa: propone varios tokens por paso que el modelo principal verifica. Se partió de la cabeza MTP en 8 bits de `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` y se entrenó sobre respuestas generadas por el propio pack (prosa, explicaciones y código, mayoritariamente en inglés con algo de otros idiomas), usando como objetivo las probabilidades del propio modelo; los últimos pasos de entrenamiento atravesaron el redondeo a 4 bits (q4_1). Además, el fichero incorpora un hash de la cabeza original del pack y una lista de 32.768 ids de token seleccionada con inglés y código, que reduce la probabilidad del modelo asignada a tokens que el borrador no puede proponer (del 7,5% al 3,7% en chat en inglés, del 5,0% al 2,9% en prosa y código, y del 1,9% al 0,9% en conversaciones con herramientas).

El fichero `.f2.owt` contiene 206 tensores densos del pack re-cuantizados al layout de 4 bits del motor mediante un método de tipo GPTQ. Afecta a las hyper-connections y a los tensores `ssm_out`, `attn_q`, `attn_output` y a las proyecciones GatedDeltaNet que el pack guarda a 5 o 6 bits. El redondeo se ajustó a las activaciones observadas en 48 textos de 1.025 tokens (respuestas y conversaciones con herramientas del pack, además de manuales, documentación y código fuente públicos), en varios idiomas y no incluidos en el fichero. Los scripts y el procedimiento completo están documentados en `docs/DRAFT_HEAD.md` y `docs/DENSE_WEIGHTS.md` del repositorio del motor.

## Capacidades

- Aceleración de la decodificación especulativa del pack `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS` en Apple Silicon con permalloy: la cabeza de borrador se detecta automáticamente en el perfil `fast` (perfil por defecto) y se rechaza si pertenece a otro pack.
- Reducción del coste de memoria de los pesos densos mediante el fichero `.f2.owt`, que se carga de forma explícita con `--weights`.
- Filtrado de vocabulario del borrador mediante lista de 32.768 ids orientada a inglés y código, con menor probabilidad residual sobre tokens no proponibles.
- Verificación de integridad de los ficheros mediante `SHA256SUMS` (hashes SHA-256 publicados en la model card).
- Las capacidades de generación (texto, razonamiento, código, matemáticas, herramientas, agentes o multilingüismo) corresponden al modelo base Qwen4-35B-A3B, no a estos ficheros; no se detallan en la información disponible.
- No incluye código: los ficheros solo contienen nombres de tensor, tipos, números, un hash y la lista de ids.

## Casos de uso

- Inferencia local de Qwen4-35B-A3B en Mac con Apple Silicon: usar la cabeza de borrador en el perfil `fast` para aumentar el throughput de decodificación entre un 1,6% y un 4,2% según el tipo de texto (prosa, código o conversaciones con herramientas), sin cambiar las respuestas del modelo.
- Asistentes de programación en local: la lista de ids del borrador está construida con inglés y código, de modo que reduce del 5,0% al 2,9% la probabilidad destinada a tokens no proponibles en textos de prosa y código, escenario típico de autocompletado y revisión de código en el editor.
- Servidores de chat de propósito general en un único equipo de escritorio: el fichero `.f2.owt` eleva la velocidad de 159,6 a 167,1 tok/s en 16 prompts fijos, útil para atender conversaciones multi-turno con presupuesto de latencia ajustado.
- Despliegue con llamadas a herramientas: en el conjunto medido de 12 turnos de 3 conversaciones con herramientas el modelo alcanza 209,7 tok/s con la cabeza entrenada (206,5 tok/s con la del pack), lo que resulta adecuado para agentes locales que encadenan varias invocaciones de función.
- Evaluación de compromisos calidad/velocidad en pipelines internos: el repositorio documenta el coste (subida de pérdida de 0,016 en textos humanos y 0,057 en textos autogenerados; 82,2% frente a 82,9% en 2.304 tareas verificables), lo que permite decidir si activar `--weights` según la aplicación.
- Investigación y reproducción de métodos de cuantización: los scripts en `docs/DRAFT_HEAD.md` y `docs/DENSE_WEIGHTS.md`, junto con `tools/draft_head.py pack --ids`, permiten reproducir el proceso, incluida la generación de listas de ids para otros idiomas.
- Integración en un flujo de verificación de artefactos: antes de usar los ficheros en un entorno compartido, comprobar los SHA-256 publicados con `shasum -a 256 -c`.

## Benchmarks y rendimiento

Condiciones de medida: una única máquina M5 Pro de 48 GB con macOS 27, temperatura 1, `top_p` 0,95, `top_k` 20, perfil `fast` y una conversación. Las tasas con la cabeza de borrador se calculan a partir de los borradores aceptados y los tiempos medidos de un forward, no son respuestas cronometradas; el error indicado es el error estándar sobre los textos.

Cabeza de borrador (7 borradores en los mismos puntos, textos no usados en entrenamiento):

| Texto | Cabeza del pack | Cabeza entrenada | Cambio |
|---|---|---|---|
| 11 respuestas, prosa y código | 149,1 tok/s | 155,2 tok/s | +4,1% ± 0,8 |
| 8 respuestas a otros prompts | 159,4 tok/s | 166,1 tok/s | +4,2% ± 0,6 |
| 12 turnos de 3 conversaciones con herramientas | 206,5 tok/s | 209,7 tok/s | +1,6% ± 1,2 |

Lista de ids del borrador (probabilidad del modelo sobre ids que la cabeza no puede proponer):

| Texto | Sin lista (ids < 32.768) | Con esta lista |
|---|---|---|
| Chat en inglés | 7,5% | 3,7% |
| Prosa y código en inglés | 5,0% | 2,9% |
| Conversaciones con herramientas | 1,9% | 0,9% |

Pesos densos (16 prompts fijos, dos ejecuciones cada uno, build de 2026-12-23, con cabeza entrenada y un fichero adicional no publicado):

| Metrica | Resultado |
|---|---|
| Velocidad | 167,1 tok/s frente a 159,6 tok/s con los pesos del pack |
| Coste en pérdida por token | +0,016 (error estándar 0,005) en diez textos escritos por personas; +0,057 (0,016) en seis textos generados por el pack |
| Tareas duras verificables (2.304 filas) | 82,2% correctas frente a 82,9% (error estándar 0,6); no se muestra pérdida, pero no se descarta una pequeña |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Único hardware soportado: Apple Silicon con unidades matriciales (M5 o posterior); un GPU sin unidades matriciales (anterior a M5) no ha ejecutado estos ficheros.
- Medición de referencia: M5 Pro con 48 GB de memoria unificada y macOS 27.
- El pack `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS` ocupa dos ficheros GGUF (`-00001-of-00002.gguf`), a los que se añaden 32,7 MB (cabeza) y 530,5 MB (pesos densos); el repositorio completo ocupa 0,6 GB.
- No hay datos de VRAM ni de ejecución en GPU de consumo NVIDIA, A100, H100 o RTX 4090: el motor es específico de Metal y estos ficheros no los lee ningún otro programa.
- Despliegue: motor permalloy exclusivamente; el pack se descarga en `~/.permalloy/models/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` y la cabeza se detecta automáticamente en el perfil `fast`. El resto de opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a estos ficheros.
- Throughput medido: 149,1-166,1 tok/s en prosa y código, 206,5-209,7 tok/s en conversaciones con herramientas, y 167,1 tok/s con los pesos densos; la latencia por token no se publica de forma separada.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Efecto medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cabeza MTP del pack GSQ-RCO (por defecto) | Cabeza de borrador integrada en el pack | No disponible | Velocidad base (149,1-206,5 tok/s) | Apache 2.0 | Incluida en el pack GGUF |
| `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS.head` | Cabeza de borrador entrenada para el pack | 32,7 MB | +1,6% a +4,2% de velocidad; −1,0 a −3,8 puntos de probabilidad no proponible | Apache 2.0 | Este repositorio |
| `mlx-com.../Qwen4-35B-A3B-oQ4e-mtp` | Cabeza MTP en 8 bits (punto de partida del entrenamiento) | No disponible | No medida en la información | No disponible en la información | Hugging Face |
| `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS.f2.owt` | Pesos densos re-cuantizados | 530,5 MB | 167,1 frente a 159,6 tok/s | Apache 2.0 | Este repositorio |

No se han publicado comparaciones con otras cabezas de borrador ni con métodos de cuantización alternativos en la información disponible.

## Limitaciones y advertencias

- Los ficheros no son un modelo y no los lee ningún programa distinto de permalloy; no sirven para vLLM, llama.cpp, Ollama, TGI ni otras GPU.
- Uso exclusivo con el pack `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS`: no funciona con otros packs. El motor no comprueba a qué pack pertenece un fichero `--weights`, por lo que usar `.f2.owt` con otro pack puede producir resultados incorrectos sin aviso.
- El fichero `.f2.owt` cambia la salida del modelo: añade 0,016 de pérdida por token en textos humanos y 0,057 en textos autogenerados, y baja del 82,9% al 82,2% en tareas verificables (no se descarta una pérdida pequeña).
- La lista de ids de la cabeza está orientada a inglés y código; en otros idiomas no aporta ganancia y la probabilidad sobre tokens no proponibles no se reduce. Para otros idiomas hay que regenerarla con `tools/draft_head.py pack --ids`.
- Las mejoras de velocidad se midieron con temperatura 1, `top_p` 0,95, `top_k` 20, perfil `fast`, una sola conversación y una única máquina (M5 Pro de 48 GB); no se ha medido nada más y en otros entornos o configuraciones pueden ser distintas.
- Las tasas de la cabeza de borrador se calculan a partir de borradores aceptados y tiempos de forward, no son mediciones de extremo a extremo.
- El fichero adicional que contribuye al resultado de 167,1 tok/s no está publicado; sin él las cifras serán menores.
- El proyecto es independiente: los autores de Qwen4-35B-A3B y del pack GSQ-RCO no lo han creado, revisado ni respaldado.
- No hay información sobre sesgos, riesgo de alucinación, restricciones adicionales de licencia o idiomas del modelo base en la documentación proporcionada; la licencia declarada es Apache 2.0 tanto para estos ficheros como para el modelo base citado.
- Los resultados con pre-M5 no existen porque el hardware no es compatible; tampoco hay datos de latencia por token ni de despliegue multiusuario concurrente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/0xbyt4/permalloy-Qwen4-35B-A3B-speed-files
- Motor permalloy: https://github.com/0xbyt4/permalloy
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack GSQ-RCO en GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cabeza MTP de partida (referencia truncada en la model card): https://huggingface.co/mlx-com
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
