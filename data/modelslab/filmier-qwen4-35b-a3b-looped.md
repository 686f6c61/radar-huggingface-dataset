# ModelsLab/Filmier-Qwen4-35B-A3B-Looped

## Resumen

Filmier-Qwen4-35B-A3B-Looped es un adaptador de tipo looped transformer (transformador con recurrencia en el paso de inferencia) construido sobre Qwen/Qwen4-35B-A3B, un modelo híbrido MoE de 40 capas con atención dispersa Qwen Sparse Attention (QSA) y GatedDeltaNet en proporción 3:1. Lo desarrolla ModelsLab dentro del ecosistema abierto Filmier de creación cinematográfica con IA, y su objetivo es aumentar la profundidad efectiva del modelo base sin modificar sus pesos: el adaptador repite un tramo de capas (core span) un número variable de veces (T=2, 3 o 4), pasando de 40 a 60, 80 o 100 capas efectivas. La innovación clave es que se entrena con cero deriva de pesos base y cero pesos LoRA activos (lora_b == 0.0), añadiendo solo 28,6 M de parámetros de mezcladores de entrada y de frontera entre pasadas, con RMS emparejado.

El modelo es relevante porque demuestra empíricamente que la recurrencia pura (sin desbloquear LoRAs del modelo base) escala de forma monótona con el número de pasadas cuando se elige la geometría de núcleo adecuada: la variante de 20 capas (L12..31, 5 mezcladores QSA) mejora la NLL de validación de 0,21030 (T=1) a 0,20268 (T=4), mientras que la de 16 capas se satura en T=2. En evaluaciones head-to-head con reasoning_effort="xhigh" alcanza un 93,33 % en AIME 2025 (frente al 86,67 % del modelo base sin loop) y un 60,00 % en LitBench de gusto narrativo (frente al 50,00 % base).

Se distribuye como adaptador con sidecars preexportados para Hibana, Sushi y MLX, con licencia Apache-2.0, y está pensado para su uso con vLLM sobre el modelo base Qwen4-35B-A3B (o su variante FP8). Su público objetivo son desarrolladores e investigadores que quieran explorar test-time compute mediante recurrencia sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (recurrencia pura en inferencia) sobre Qwen4-35B-A3B: híbrido qwen4_moe con GatedDeltaNet + Qwen Sparse Attention (QSA) en proporción 3:1, 256 expertos MoE, tabla N-gram PLE en capa 2, cabeza de decodificación especulativa Qwen4ExpMTP |
| Parametros totales | 35B en el modelo base (no disponible el desglose exacto); adaptador: 28,6 M de parámetros de mezcladores de entrada y frontera entre pasadas |
| Parametros activos | No disponible (MoE de 256 expertos en el modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) en el modelo base; contexto nativo heredado |
| Tipos de cuantizacion | FP8 disponible en el modelo base (Qwen4-35B-A3B-FP8); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Sidecars preexportados para Hibana, Sushi y MLX; compatible con vLLM (librería declarada) |

## Arquitectura y entrenamiento

El adaptador implementa una recurrencia pura sobre un tramo de capas del modelo base congelado. La geometría recomendada, denominada 20L, abarca las capas L12..31 (5 macrobloques) con mezcladores QSA en las posiciones [15, 19, 23, 27, 31]. Al aplicar T pasadas sobre ese núcleo, la profundidad efectiva pasa de 40L (T=1) a 60L (T=2), 80L (T=3) y 100L (T=4). Los únicos parámetros entrenables son 28,6 M correspondientes a la entrada del espacio de trabajo y a los mezcladores de frontera entre pasadas, con RMS emparejado (delta_rms_match=True) y lora_b == 0.0, de modo que los pesos de Qwen4 permanecen 100 % congelados y sin deriva.

El entrenamiento se realizó sobre un conjunto ancla de destilación on-policy de 1.660 ejemplos (2,38 M tokens) libre de contaminación, cubriendo seis dominios: programación, matemáticas de competición, tool calling, corrección de bugs y comprensión narrativa multi-salto. Se ablacionaron dos geometrías (16L y 20L) para T ∈ {2, 3, 4}. El hallazgo principal es que 16L alcanza su máximo en T=2 (NLL 0,20320) y se satura en T=3/4, mientras que 20L escala monótonamente hasta T=4 (NLL 0,20268). Además, se verificó que desbloquear LoRAs del núcleo y la coda en una fase B provoca deriva de NLL en held-out (de 0,20320 a 0,20738 en el paso 135), lo que confirma que la congelación total de pesos base más mezcladores con RMS emparejado es la configuración estable.

## Capacidades

- Generación de texto y razonamiento de varios pasos con profundidad efectiva ampliable en tiempo de inferencia (T=2, 3 o 4).
- Razonamiento matemático de competición: 93,33 % en AIME 2025 con T=2 y con T=3 + CD(0.15).
- Programación de dificultad alta: 36,36 % en LCB-Hard All-33 (60,0 % en lcb_v6_20) con T=4.
- Tool calling y function calling, heredado del modelo base Qwen4-35B-A3B.
- Comprensión narrativa multi-salto y gusto narrativo humano (60,00 % en LitBench con T=4).
- Generación de storyboards y shotlists cinematográficos (evaluación Screenplay→H3 Shotlist).
- Capacidades de agente y razonamiento multi-paso gracias a la recurrencia y a la cabeza de decodificación especulativa Qwen4ExpMTP del modelo base.
- Modo de razonamiento configurable mediante reasoning_effort (las evaluaciones usan "xhigh") y etiquetas think con límite de tokens (think_cap de 32.768 en núcleo y 16.384 en craft).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles para este adaptador (existe un modelo hermano, Filmier-Qwen4-35B-A3B-Audio, para audio).

## Casos de uso

- Razonamiento matemático de alta dificultad: usar T=2 (60L) para problemas de competición, ya que alcanza 93,33 % en AIME 2025 con menor coste que T=3, o T=3 + CD(0.15) para reducir un 13,2 % los tokens de pensamiento manteniendo el mismo acierto.
- Generación de código en producción: integrar el adaptador en pipelines con vLLM para tareas de LCB-Hard, donde T=4 eleva el resultado de 30,30 % a 36,36 % (60,0 % en lcb_v6_20) sobre el modelo base sin loop.
- Corrección de bugs y mantenimiento de repositorios: el conjunto de entrenamiento incluye el dominio bugfix, por lo que el adaptador puede aplicarse a tareas de localización y reparación de errores con contexto largo de hasta 1M tokens.
- Escritura creativa y narrativa: con T=4 (100L) mejora el gusto narrativo humano en LitBench del 50,00 % al 60,00 %, útil para generación de guiones y ficción asistida.
- Preproducción cinematográfica: generación de shotlists a partir de guiones (Screenplay→H3 Shotlist); conviene usar T=2 o T=3 + CD(0.15) para limitar la truncación en briefs JSON densos de director.
- Agentes con tool calling: aprovechar la ventana de 1M tokens y la cabeza de decodificación especulativa del modelo base para flujos de agente multi-paso con muchas llamadas a herramientas.
- Investigación en test-time compute: usar el adaptador como banco de pruebas reproducible para estudiar el escalado de recurrencia pura (T=1→4) sin modificar pesos base, con sidecars para MLX en hardware Apple.
- Experimentación en hardware de consumo: los sidecars MLX permiten probar la recurrencia en equipos Apple Silicon, aunque el tamaño del modelo base (35B) limita el despliegue a configuraciones de memoria alta.

## Benchmarks y rendimiento

Evaluación head-to-head con reasoning_effort="xhigh", temperature=0.0, sobre 1× NVIDIA RTX PRO 6000 Blackwell con Qwen4-35B-A3B-FP8. think_cap de 32.768 en núcleo y 16.384 en craft.

| Modelo / variante | Capas efectivas | AIME 2025 (n=30) | LCB-Hard All-33 (lcb_v6_20) | LitBench (n=40) | Screenplay→H3 (n=20, craft / trunc) |
|---|---:|---:|---:|---:|---:|
| stock_t1 (base sin loop) | 40L | 86,67 % (9.570 t) | 30,30 % (45,0 %) | 50,00 % | 85,0 % (82,5c, 10 % trunc) |
| Filmier 20L T=2 | 60L | 93,33 % (+6,67 pp) | 33,33 % (50,0 %) | 52,50 % | 55,0 % (52,5c, 45 % trunc) |
| Filmier 20L T=2 + CD(0.20) | 60L | 86,67 % | 36,36 % (55,0 %) | — | — |
| Filmier 20L T=3 | 80L | 90,00 % (-10,7 % tok) | 30,30 % (45,0 %) | 50,00 % | 65,0 % (63,6c, 35 % trunc) |
| Filmier 20L T=3 + CD(0.15) | 80L | 93,33 % (-13,2 % tok) | 27,27 % (45,0 %) | 52,50 % | 45,0 % (43,6c, 55 % trunc) |
| Filmier 20L T=4 | 100L | 86,67 % | 36,36 % (60,0 %, +15 pp) | 60,00 % (+10,0 pp) | 55,0 % (53,6c, 45 % trunc) |
| Filmier 20L T=4 + CD(0.15) | 100L | 90,00 % | 36,36 % (55,0 %) | 55,00 % | 70,0 % (67,1c, 30 % trunc) |
| Filmier 16L T=3 | 72L | 86,67 % | 33,33 % (50,0 %) | 50,00 % | 70,0 % (67,1c, 30 % trunc) |
| Filmier 16L T=3 + CD(0.15) | 72L | 86,67 % | 36,36 % (60,0 %) | 55,00 % | 70,0 % (68,9c, 30 % trunc) |
| sliderforthewin_16L T=3 (ref. MIT) | 72L | 83,33 % | 39,39 % (60,0 %) | 55,00 % | 80,0 % (78,9c, 20 % trunc) |
| sliderforthewin_16L T=3 + CD(0.15) | 72L | 90,00 % | 36,36 % (55,0 %) | 57,50 % | 60,0 % (58,2c, 40 % trunc) |

Nota del autor sobre truncación: todas las completaciones no truncadas de Filmier 20L superaron el 100 % de la rúbrica de 14 puntos de craft de director (11/11 en T=2, 13/13 en T=3, 14/14 en T=4+CD), pero 20L razona unos 1,5 K tokens más en briefs JSON densos y alcanza el techo de 16.384 tokens con más frecuencia que stock_t1 o sliderforthewin_16L.

Ablación de escalado de NLL de validación (conjunto ancla de 1.660 ejemplos, 2,38 M tokens):

| Geometría | Span | Mezcladores QSA | Profundidad efectiva (T=2/3/4) | NLL T=1 | NLL T=2 (ganancia) | NLL T=3 (ganancia) | NLL T=4 (ganancia) |
|---|---|---|---:|---:|---:|---:|---:|
| 16L | L12..27 | [15, 19, 23, 27] | 56L / 72L / 88L | 0,21030 | 0,20320 (+0,00710) | 0,20327 (+0,00703) | 0,20343 (+0,00687) |
| 20L (recomendada) | L12..31 | [15, 19, 23, 27, 31] | 60L / 80L / 100L | 0,21030 | 0,20329 (+0,00701) | 0,20296 (+0,00734) | 0,20268 (+0,00762) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 35B parámetros y la evaluación se realizó con la variante FP8, lo que sitúa el requisito en el orden de decenas de GB de VRAM, aunque el dato exacto no se proporciona.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (hardware usado en las evaluaciones del autor); por tamaño, también cabría esperar A100 80 GB, H100 80 GB y H200.
- GPU de consumo: no disponible; un modelo de 35B en FP8 no cabe en GPUs de consumo de 24 GB sin cuantización adicional, y no se documentan cuantizaciones GGUF.
- Opciones de despliegue: vLLM (librería declarada), más sidecars preexportados para Hibana, Sushi y MLX; llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; el autor menciona que la decodificación especulativa nativa Qwen4ExpMTP y los benchmarks de contexto largo de 8K a 1M se publicarán en una fase 6B posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AIME 2025 | LCB-Hard All-33 | LitBench | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Filmier 20L T=2 / T=4 | 35B base + 28,6 M adaptador | 1M | 93,33 % (T=2) | 36,36 % (T=4) | 60,00 % (T=4) | Apache-2.0 |
| Qwen4-35B-A3B (stock, sin loop) | 35B | 1M | 86,67 % | 30,30 % | 50,00 % | Apache-2.0 (base) |
| sliderforthewin/Looped-Qwen4-35B-A3B (16L, T=3) | 35B base + adaptador | 1M | 83,33 % | 39,39 % | 55,00 % | MIT |
| Filmier 16L T=3 | 35B base + adaptador | 1M | 86,67 % | 33,33 % | 50,00 % | Apache-2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el modelo base Qwen4-35B-A3B, arrastra los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no evaluado de forma específica; el adaptador añade profundidad efectiva pero no incorpora mecanismos de verificación factual.
- Truncación en salidas largas: en briefs JSON densos de director, la variante 20L razona unos 1,5 K tokens más y alcanza el techo de 16.384 tokens con más frecuencia (hasta 45-55 % de truncación en Screenplay→H3), lo que puede requerir ampliar el límite de tokens o usar CD.
- Limitaciones de contexto o idioma: el contexto nativo es de 1M tokens, pero no se documentan los idiomas soportados; el conjunto de entrenamiento del adaptador es de solo 2,38 M tokens en seis dominios, por lo que el ajuste es estrecho y puede degradar dominios no cubiertos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B, que se distribuye por separado.
- Caveat de producción: el adaptador requiere el modelo base y un runtime compatible (vLLM o los sidecars Hibana/Sushi/MLX); no es un modelo autónomo. Además, el autor advierte que desbloquear LoRAs del núcleo o la coda provoca deriva de NLL, por lo que no debe modificarse la configuración congelada sin reevaluar.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los benchmarks completos de la fase 6B (16 suites, velocidad de decodificación especulativa, contexto largo) aún no están publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ModelsLab/Filmier-Qwen4-35B-A3B-Looped
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo hermano de audio: https://huggingface.co/ModelsLab/Filmier-Qwen4-35B-A3B-Audio
- Referencia de looped transformer (MIT): https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Framework loopedqwen: https://github.com/jasontitus/loopedqwen
- Framework loopedqwen-next: https://github.com/jasontitus/loopedqwen-next
