# Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft

## Resumen
Modelo borrador (draft model) para decodificación especulativa sobre Maxkuo/Qwen3-ASR-1.7B-zh-TW, un ajuste fino de Qwen3-ASR especializado en mandarín de Taiwán. Lo desarrolla el usuario de Hugging Face Maxkuo y su propósito no es transcribir audio por sí mismo, sino acelerar la decodificación del modelo ASR completo: propone varios tokens candidatos por ronda y el modelo base los valida en una sola pasada, de modo que la salida final la sigue decidiendo Qwen3-ASR.

La arquitectura es un único bloque transformer sin self-attention y sin caché que crezca durante la decodificación, con 71,3 millones de parámetros (71.344.384 pesos según los metadatos del Hub). Atiende a los estados que la capa 21 de 28 del modelo base deja en las posiciones de audio y combina cada candidato con un estado arrastrado de la ronda anterior mediante una capa feed-forward. El resultado declarado es de 2,9x de aceleración en decodificación para mandarín de Taiwán y 2,7x de media en otros seis conjuntos de inglés y mandarín, medido en una RTX 3060 Ti con 5 conjeturas.

Es relevante ahora porque la decodificación autoregresiva es el cuello de botella de los modelos ASR basados en LLM, y este enfoque demuestra que un borrador de tamaño muy reducido puede reducir el coste sin sacrificar la fidelidad del modelo grande. Su uso está restringido al par concreto modelo base + borrador: no es un `assistant_model` intercambiable en `transformers` ni en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque transformer único sin self-attention (draft model para decodificación especulativa, estilo EchoDraft) |
| Parametros totales | 71,3 M (71.344.384 pesos según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (atiende a los estados de audio generados por el modelo base, capa 21 de 28) |
| Tipos de cuantizacion | No disponible; el autor indica que los mismos pesos corren en PyTorch (bfloat16 en sus pruebas) y en MLX |
| Idiomas soportados | zh, en (orientado especialmente a mandarín de Taiwán) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (librería declarada: pytorch) |

Otros datos del repositorio: tamaño del repo 0,5 GB, 264 descargas, 0 likes, creado el 2026-12-18 y actualizado el 2026-12-30. Pipeline declarado: `automatic-speech-recognition`, aunque el modelo no transcribe por sí solo. Aviso relevante: el README menciona `Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft` como el borrador del modelo oficial, mientras que el ID del repositorio es `Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft`.

## Arquitectura y entrenamiento
En Qwen3-ASR el audio forma parte de la entrada del decodificador y atraviesa todas sus capas. El borrador aprovecha precisamente eso: atiende a los estados que la capa 21 de 28 deja en las posiciones de audio, que el modelo base calcula de todos modos. Por cada conjetura, un único bloque combina el token anterior con un estado que arrastra desde la conjetura previa, atiende a esos estados de audio y aplica una capa feed-forward. El estado arrastrado se inicializa a partir del estado oculto final de Qwen y de las salidas de las capas 7, 14 y 21, y se normaliza antes de propagarse. Las conjeturas se puntúan con la matriz de embeddings del propio Qwen restringida a los 32.768 tokens más frecuentes en las transcripciones de entrenamiento de la versión anterior.

El modelo base Qwen3-ASR-1.7B-zh-TW permaneció congelado durante el entrenamiento: el borrador aprendió a predecir lo que Qwen escribe, sin usar transcripciones humanas. El conjunto de datos son 223 horas de mandarín de Taiwán, mandarín continental e inglés procedentes de nueve corpus públicos, con 127.948 segmentos (cifra que la model card deja truncada en el fragmento disponible). El dataset de entrenamiento declarado es `Maxkuo/Qwen3-ASR-zh-TW-draft-train`. El método y los experimentos completos están en el informe técnico «EchoDraft: Where Should the Draft Listen?».

## Capacidades
- Decodificación especulativa sobre Qwen3-ASR-1.7B-zh-TW: propone tokens candidatos que el modelo base valida en una pasada; no genera transcripciones por sí solo.
- Aceleración medida de la decodificación: 2,94x de media en mandarín de Taiwán y 2,65x de media en otros seis conjuntos de inglés y mandarín (hasta 3,13x en LibriSpeech test-clean).
- Aceptación de 4,16 tokens por ronda en mandarín de Taiwán y 3,69 en los otros seis conjuntos con 5 conjeturas, frente a 1 sin borrador. El pico registrado es de 5,48 tokens por ronda con 8 conjeturas en NTUML2021.
- Ejecución en dos backends con los mismos pesos: PyTorch (CUDA Graphs, bfloat16) y MLX (Apple Silicon, junto con la versión cuantizada a 8 bits del modelo base).
- Sin caché de autoatención que crezca durante la decodificación, lo que reduce el coste por conjetura.
- No soporta tool calling, function calling, agentes, visión ni audio directo: su única función es asistir al decodificador del modelo base.

## Casos de uso
- Transcripción por lotes de audio en GPU de consumo: en una RTX 3060 Ti con bfloat16 y 5 conjeturas la decodificación se acelera 2,82x–3,06x en mandarín de Taiwán, por lo que reduce a casi la mitad el tiempo de procesar archivos largos en un equipo con 8 GB de VRAM.
- Servicio de subtitulado casi en tiempo real en local: con la ganancia de 1,85x–1,96x incluyendo el codificador de audio y el prompt, un flujo de transcripción secuencial en una única GPU puede acercarse al factor de tiempo real sin cambiar el modelo de reconocimiento.
- Clases y conferencias en mandarín de Taiwán con términos en inglés (evaluado en NTUML2021): el borrador alcanza 4,35 tokens por ronda con 5 conjeturas en este dominio, el mejor de la tabla, por lo que es el escenario más favorable para acelerar la transcripción de grabaciones académicas.
- Despliegue en Apple Silicon mediante MLX: el mismo borrador funciona con la versión de 8 bits del modelo base en Mac, permitiendo transcripción local acelerada en portátiles sin GPU NVIDIA.
- Transcripción de reuniones multilingües (AliMeeting y AISHELL-4 en mandarín, AMI en inglés): la aceleración incluyendo codificador es de 1,93x–2,16x, útil para pipelines de resumen de reuniones que transcriben decenas de horas semanales.
- Evaluación comparativa de lote y pruebas internas: el comando de ejemplo del repositorio decodifica dos veces cada audio (con y sin borrador) y reporta tiempo, tokens por ronda y número de fragmentos idénticos, lo que sirve para validar rendimiento antes de pasar a producción.
- Integración en un bucle de decodificación propio: el autor indica partir de `decode_chunk` del repositorio, de modo que se puede acoplar el borrador a herramientas de transcripción personalizadas que ya usan Qwen3-ASR-1.7B-zh-TW.

## Benchmarks y rendimiento
La model card no publica benchmarks de calidad ASR (WER, MMLU u otros) del modelo base ni del borrador; los datos disponibles son de aceptación y velocidad, medidos de forma offline sobre todos los segmentos de cada conjunto (100 segmentos de NTUML2021 y las primeras 300 frases de Common Voice) y sin que ninguno de los conjuntos estuviera en el entrenamiento (aunque sí otras grabaciones de Common Voice zh-TW y otras clases de NTUML2021).

Tokens aceptados por ronda según número de conjeturas:

| Conjunto de prueba | 1 conjetura | 2 | 3 | 5 | 8 |
|---|---|---|---|---|---|
| Common Voice 19 zh-TW test (mandarín de Taiwán, lectura) | 1,83 | 2,52 | 3,13 | 3,96 | 5,09 |
| NTUML2021 test (clases en mandarín de Taiwán con términos en inglés) | 1,86 | 2,61 | 3,27 | 4,35 | 5,48 |
| LibriSpeech test-clean (inglés, lectura) | 1,84 | 2,55 | 3,16 | 4,09 | 5,05 |
| LibriSpeech test-other (inglés, lectura) | 1,82 | 2,49 | 3,05 | 3,88 | 4,66 |
| AISHELL-1 test (mandarín, lectura) | 1,76 | 2,37 | 2,85 | 3,50 | 3,98 |
| AliMeeting (reuniones en mandarín) | 1,77 | 2,40 | 2,88 | 3,56 | 4,16 |
| AISHELL-4 test (reunión en mandarín) | 1,76 | 2,38 | 2,85 | 3,46 | 4,03 |
| AMI (reuniones en inglés) | 1,78 | 2,45 | 2,94 | 3,65 | 4,27 |

Sin borrador la cifra es de 1 token por ronda.

Velocidad en RTX 3060 Ti, PyTorch con CUDA Graphs en bfloat16, 5 conjeturas y un segmento cada vez (conjuntos de mandarín de Taiwán con 100 segmentos cronometrados cinco veces; los demás, 40 segmentos tres veces):

| Conjunto de prueba | Solo decodificación | Incluyendo codificador de audio y prompt |
|---|---|---|
| Common Voice 19 zh-TW test | 2,82x | 1,85x |
| NTUML2021 test | 3,06x | 1,96x |
| LibriSpeech test-clean | 3,13x | 2,44x |
| LibriSpeech test-other | 2,69x | 2,16x |
| AISHELL-1 test | 2,44x | 1,79x |
| AliMeeting | 2,47x | 1,93x |
| AISHELL-4 test | 2,59x | 2,16x |
| AMI | 2,58x | 1,95x |
| Media mandarín de Taiwán | 2,94x | 1,90x |
| Media otros seis conjuntos | 2,65x | 2,07x |

No se han publicado resultados de benchmarks de calidad (WER) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. El borrador pesa 71,3 M de parámetros y el repo ocupa 0,5 GB, por lo que su huella es muy inferior a la del modelo base de 1,7 B, que domina el consumo.
- GPU utilizada en las mediciones: NVIDIA RTX 3060 Ti (8 GB), con PyTorch en bfloat16 y CUDA Graphs; también Apple Silicon mediante MLX con la versión de 8 bits del modelo base.
- Cabe en GPU de consumo: el autor demuestra el funcionamiento completo (modelo 1,7 B + borrador) en una RTX 3060 Ti, por lo que cabe en tarjetas de 8 GB en bfloat16 y presumiblemente en configuraciones menores con cuantización, aunque no se aportan mediciones para esas configuraciones.
- Opciones de despliegue: paquete `qwen3-asr-draft` (versión 0.2.0 o superior) instalable desde `git+https://github.com/maxkuo-gc/echodraft`, clonando el repositorio y usando `examples/mlx_try.py` en MLX. No es compatible como `assistant_model` en `transformers` ni en vLLM.
- Latencia y throughput: no se publican valores absolutos de latencia o de caracteres por segundo; solo ratios de aceleración frente a la decodificación sin borrador (2,44x–3,13x solo decodificación, 1,79x–2,44x incluyendo codificador y prompt). Con varios segmentos decodificados en paralelo la ganancia disminuye.

## Comparativa con modelos similares

| Modelo | Rol | Parámetros | Contexto | Aceleración | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft | Borrador especulativo para Qwen3-ASR-1.7B-zh-TW | 71,3 M | No disponible | 2,94x (media zh-TW), 2,65x (otros) | CC BY-SA 4.0 | Hugging Face, PyTorch y MLX |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW | Modelo ASR base (ajuste de Qwen3-ASR) | 1,7 B (según nombre y metadatos de la ficha) | No disponible | 1x (referencia) | No disponible | Hugging Face y variante MLX 8-bit |
| Maxkuo/Qwen3-ASR-1.7B-EchoDraft | Borrador del modelo oficial Qwen3-ASR-1.7B | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Erreferentziak especulativas genéricas de `transformers` (`assistant_model`) | Borrador genérico | No disponible | No disponible | No disponible | No disponible | Incompatible con este flujo |

No hay datos de rendimiento (WER ni benchmarks de calidad) de ninguno de estos modelos en la información disponible, por lo que la comparativa se limita a rol, tamaño, licencia y disponibilidad.

## Limitaciones y advertencias
- No es un modelo de reconocimiento de voz: no puede transcribir por sí solo y solo funciona con Qwen3-ASR-1.7B-zh-TW en precisión completa o con su versión MLX de 8 bits.
- No es un `assistant_model` utilizable directamente en `transformers` o vLLM; requiere el paquete `qwen3-asr-draft` (0.2.0 o superior) o integrar `decode_chunk` en un bucle propio.
- El texto puede diferir ligeramente del de la decodificación sin borrador: al comprobar varios tokens a la vez el redondeo numérico cambia y dos opciones casi empatadas pueden intercambiarse. En la medición del autor, 2 de los 200 segmentos cronometrados de mandarín de Taiwán difirieron.
- La ganancia se reduce cuando se decodifican varios segmentos en paralelo; las cifras publicadas son de un segmento cada vez.
- El alcance lingüístico medido se limita a mandarín de Taiwán, mandarín continental e inglés; no hay evaluación para otras lenguas.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad (WER) ni análisis de errores del par borrador + modelo base en la información disponible.
- Sesgos: no se documentan análisis de sesgo en la model card.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribución y obligación de compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- Posible confusión de identificadores: el README menciona `Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft` como borrador del modelo oficial, mientras que el ID de este repositorio es `Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft`; conviene verificar cuál corresponde al modelo base objetivo antes de desplegar.
- El modelo base es un ajuste fino comunitario, no oficial, y la model card de este borrador no detalla sus propios límites de uso ni su rendimiento en producción.
- El entrenamiento usó corpus públicos de nueve fuentes (223 horas, 127.948 segmentos); se desconoce la composición exacta y las condiciones de licencia de cada corpus de origen más allá de lo indicado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Versión MLX de 8 bits del modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Borrador del modelo oficial: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-EchoDraft
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-draft-train
- Repositorio del proyecto: https://github.com/maxkuo-gc/echodraft
- Informe técnico (PDF): https://github.com/maxkuo-gc/echodraft/blob/main/docs/EchoDraft-report.pdf
- Instalación del paquete: `uv pip install --torch-backend=auto "qwen3-asr-draft[vad] @ git+https://github.com/maxkuo-gc/echodraft"`
