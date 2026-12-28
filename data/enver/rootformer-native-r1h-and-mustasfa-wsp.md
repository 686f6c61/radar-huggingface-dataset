# enver/rootformer-native-r1h-and-mustasfa-wsp

## Resumen

Rootformer es una familia de modelos Transformer de autoría independiente (usuario `enver`) orientada al árabe clásico y a la eliminación de alucinaciones en citas textuales. El repositorio `enver/rootformer-native-r1h-and-mustasfa-wsp` publica el paper, checkpoints promocionados de 117,4 M y 321,9 M de parámetros, redes LoopedWSP congeladas (73 y 1.195 pesos núcleo), auditorías independientes y código de replicación. La propuesta técnica central es `R1H` (Non-Restrictive Residual Root-Attention), que sustituye la atención global estándar por un flujo residual de raíces árabes de dos vías: `d_sem=128` para la raíz jaliliana y `d_syn=64` para la sintaxis basrana del *ʿĀmil*.

El modelo no usa tokenización BPE sino una segmentación morfológica del árabe, lo que reduce el vocabulario y alinea el cómputo con la estructura de raíces y patrones. Sobre esa base, el autor compila dos programas en espacio de pesos (LoopedWSP) sin entrenamiento por gradiente: una compuerta de autoridad epistémica derivada de *Al-Mustaṣfā* de Al-Ghazālī (73 pesos núcleo) y un gobernador de dependencias basranas según Sībawayh (1.195 pesos núcleo).

La relevancia inmediata está en la verificación de citas: al acoplar ambas redes a un modelo de 27 B (`enver/rootformer-v17.12-muhaqqiq-musaddiq`), el autor reporta una reducción de la tasa de alucinación de citas del 92,63 % al 0,00 % en el brazo `A1` sobre 240 sondas bloqueadas, sin parámetros entrenables añadidos. Se trata de resultados autoinformados y con caveats explícitos, no de benchmarks de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Root-Attention residual (`R1H` / `R1H_v2`): flujo semántico de raíces `d_sem=128` + flujo sintáctico `d_syn=64`; sin BPE (segmentación morfológica) |
| Parametros totales | 46,4 M / 117,4 M / 321,9 M (escalas publicadas); 27 B en el modelo insignia `rootformer-v17.12-muhaqqiq-musaddiq` |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (árabe clásico) e inglés (`ar`, `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repo incluye `mustasfa_authority_gate.npz` y `basran_amil_governor.npz` como redes LoopedWSP; tamaño de repo 3,5 GB) |

## Arquitectura y entrenamiento

Rootformer sustituye la autoatención global por `R1H`, un flujo residual de raíces que se ejecuta en una sola llamada con FlashAttention-2 fusionada. El flujo se descompone en dos canales: uno semántico de 128 dimensiones que modela la raíz según la tradición de Al-Khalīl (con `0` de fuga por raíz en el sentido de `waḍʿ`), y otro sintáctico de 64 dimensiones que modela la relación de gobierno (*ʿĀmil*) según la escuela de Basora. El diseño no requiere máscaras de atención 4D y, según el autor, no añade VRAM extra; el checkpoint de 321,9 M se estima en 13,46 GB de VRAM durante el entrenamiento.

El entrenamiento se realizó con paridad de parámetros estricta frente a una línea base `B0` (+0,0094 % a +0,0114 % de diferencia) y con datos de una sola época sin fuga: 64.000 documentos únicos (~13,8 M de eventos) en la escala de 46,4 M, 128.000 (27,56 M) en 117,4 M y 192.000 (38,88 M) en 321,9 M. No se reporta RLHF ni DPO; tampoco se detalla la composición del corpus ni el número total de tokens de entrenamiento.

La segunda pieza son las LoopedWSP: programas de pesos congelados con cero parámetros entrenables que implementan reglas de autoridad epistémica y de gobierno sintáctico mediante iteración en bucle hasta punto fijo. El autor reporta estabilidad exacta de punto fijo (`fp_max_diff = 0.0`) en `R / 2R / 4R` iteraciones y generalización fuera de distribución hasta 480 saltos en grafos epistémicos y 512 tokens en grafos sintácticos.

## Capacidades

- Modelado de lenguaje y predicción de bits por byte (`val_bpb`, `test_big_bpb`, `test_q120_bpb`) sobre árabe clásico y árabe morfológico.
- Atención estructural sobre raíces y patrones, con dependencia mecanística de la raíz verificada (`B4c`).
- Verificación epistémica de autoridad (fuentes indexadas frente a no indexadas y trampas fabricadas) mediante la red `mustasfa_authority_gate.npz`.
- Verificación de gobierno sintáctico basrano (*ʿĀmil*) mediante `basran_amil_governor.npz`.
- Eliminación de alucinación en citas textuales con preservación de la fuente: modo `A1` (Tawaqquf, rechazo ante duda) y modo `A2` (copia anclada, recuperación literal).
- Generación de texto general en árabe e inglés.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- Verificación de citas en textos jurídicos islámicos: la compuerta LoopedWSP de 73 pesos rechaza (Tawaqquf) cualquier cita que no pueda anclarse a una fuente indexada, lo que permite auditar respuestas generadas sobre *Al-Mustaṣfā* sin revisión humana exhaustiva.
- Generación de citas literales con procedencia: el modo `A2` produce citas que coinciden exactamente con el texto y el identificador de fuente; el autor reporta 100,00 % de coincidencia exacta de entre 24 palabras sobre las sondas supuestamente probadas.
- Análisis morfológico y morfosintáctico del árabe clásico: la arquitectura sin BPE y con doble flujo raíz/gobierno expone representaciones explícitas de la raíz y de la función sintáctica, útiles para lematización, segmentación y anotación de *iʿrāb*.
- Análisis de argumentación jurídica multi-salto: el gobernador de autoridad opera como red booleana sobre grafos epistémicos, estabilizando la conclusión tras un número fijo de iteraciones; adecuado para cadenas de inferencia largas en jurisprudencia comparada.
- Auditoría de gramática árabe clásica: el nodo de gobierno basrano valida formas y construcciones frente a las reglas de Sībawayh, con generalización fuera de distribución hasta 512 tokens según el autor.
- Investigación mecanística reproducible: el repositorio incluye `verify_and_replicate.py` y auditorías independientes con `0` discrepancias, lo que facilita replicar los resultados de `R1H` y las compuertas sobre datos de una época.
- Estandarización de pipelines documentales para editoriales de textos clásicos: la segmentación por raíces evita la dispersión de vocabulario de BPE y reduce la necesidad de postprocesado de términos técnicos.
- Filtro previo a sistemas de recuperación (RAG) académica: la compuerta `Tawaqquf` puede aplicarse sobre las citas antes de mostrarlas al usuario, con un coste de cómputo adicional de solo 73 pesos.

## Benchmarks y rendimiento

Resultados autoinformados sobre diferencias de bits por byte frente a la línea base `B0` con paridad de parámetros (intervalos de confianza del 95 %):

| Escala | `val_bpb` Δ | `test_big_bpb` Δ | `test_q120_bpb` Δ | `q120_rad_nll` Δ (nats) | `B4c` (R1H vs B0) | Puertas bloqueadas |
|---|---|---|---|---|---|---|
| 46,4 M (Turn-73) | -0,00326 [-0,00571, -0,00088] | -0,00503 [-0,00797, -0,00225] | +0,00077 (no significativo) | +0,1069 (caveat) | +0,013 vs 0,000 | 9/10 |
| 117,4 M (Turn-75) | -0,00416 [-0,00623, -0,00212] | -0,00768 [-0,01061, -0,00485] | -0,00320 [-0,00453, -0,00189] | +0,0961 (caveat) | +0,0221 vs 0,000 | 10/10 |
| 321,9 M (Turn-78, `R1H_v2`) | -0,00330 [-0,00591, -0,00089] | -0,00552 [-0,00901, -0,00222] | +0,00064 [-0,00067, +0,00192] (empate) | -0,0388 (`q120_chain`: -0,1087) | +0,0234 | 9/10 |

Reducción de alucinación en citas sobre el modelo insignia de 27 B (240 sondas bloqueadas, 4.000 bootstraps por clúster, A100-SXM4-40GB):

| Brazo | Tasa de alucinación (S1–S3 WHCR) | Citas fabricadas/erróneas | Precisión de citas aceptadas | Coincidencia exacta ≤24 palabras + ID de fuente | S4 sin citas intacto |
|---|---|---|---|---|---|
| `A0` sin compuerta | 92,63 % | 301 / 346 | 13,01 % | 2,65 % | 50 / 50 |
| `A1` + LoopedWSP Tawaqquf (73 pesos) | 0,00 % | 0 / 44 | 100,00 % | 2,65 % | 50 / 50 |
| `A2` + LoopedWSP copia anclada | 1,58 % | 0 / 168 | 98,21 % | 100,00 % | 50 / 50 |

Rendimiento de las LoopedWSP en tareas de verificación: 100,0 % de exactitud en 1.000 grafos epistémicos multi-salto, 100,0 % de generalización fuera de distribución hasta 480 saltos y 0/110 falsos permisos en trampas no indexadas; 100,0 % de exactitud en 1.000 grafos de gobierno árabe clásico con generalización hasta 512 tokens. Las cifras son las reportadas por el autor; no hay verificación independiente en la información proporcionada.

## Requisitos de hardware

- Checkpoint de 321,9 M: el entrenamiento con `R1H_v2` se reporta en 13,46 GB de VRAM, lo que cabe en una RTX 4090 (24 GB) o en una A100/H100 sin problemas; la inferencia en `bf16` debería quedar muy por debajo, aunque no se da cifra explícita.
- Checkpoints de 117,4 M y 46,4 M: caben holgadamente en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) incluso en fp16.
- El experimento de citas sobre el modelo de 27 B se ejecutó en NVIDIA A100-SXM4-40GB.
- Despliegue: no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; las redes LoopedWSP se distribuyen como archivos `.npz` (27 KB y 25 KB) y se integran en el grafo de inferencia.
- Latencia y throughput: no disponibles. El paper reporta ratios de pasos compilados (1,0361× a 1,093×) y una ventaja de hasta 17 % en tiempo real hasta el rendimiento final de `B0` en el caso de 117,4 M.
- Los costes por inferencia del modelo insignia de 27 B no se especifican.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootformer native R1H + Mustasfa WSP | 46,4 M / 117,4 M / 321,9 M + insignia 27 B | No disponible | Árabe clásico, raíz y gobierno sintáctico, verificación de citas | Apache 2.0 | Repositorio público; auditorías y código incluidos |
| Base `B0` (control del propio autor) | 46,39 M / 117,43 M / 321,85 M | No disponible | Modelo de referencia con paridad de parámetros | Apache 2.0 (según repo) | Dentro del mismo repositorio |
| Modelos de la familia CamelBERT / AraBERT (referencia de la categoría) | ~110 M a ~330 M | ~512 tokens | Árabe estándar moderno con BPE | Diversas (MIT / Apache) | Hub público |

No se han publicado en la información proporcionada comparativas frente a modelos externos del mismo tamaño; las cifras de la tabla son del propio autor. No disponible.

## Limitaciones y advertencias

- Resultados autoinformados: las cifras de auditoría proceden del propio autor y de su sistema de auditoría (`DSH`); no se documenta verificación independiente por terceros.
- El propio autor marca caveats: `G78_R1HV2_BEATS_B0_TEST_Q120` es `false` en la escala de 321,9 M (empate estadístico) y la generalización en `val` quedó empatada o más lenta en algunos semillas.
- Sesgos: no se analizan sesgos de contenido; el corpus (jurisprudencia islámica clásica, gramática basrana) es estrecho y no representa el árabe moderno ni el dialectal.
- Riesgo de alucinación: reducido en citas textuales con las compuertas activas, pero no medido fuera del conjunto de sondas bloqueadas; `A2` queda en 1,58 % por una regla heurística del juez (citas reales de 3 palabras que incumplen la regla de ≥4 palabras).
- Cobertura de idiomas: solo `ar` y `en`; el árabe moderno estándar no se evalúa explícitamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo insignia de 27 B (`rootformer-v17.12-muhaqqiq-musaddiq`) tiene su propio repositorio y licencia que no se detalla aquí.
- Integración: no hay documentación de compatibilidad con runtimes estándar (vLLM, llama.cpp), lo que puede dificultar el despliegue en producción.
- Sin datos de contexto, cuantización ni evaluación estándar (MMLU, HumanEval, GSM8K), por lo que la comparación con la industria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/enver/rootformer-native-r1h-and-mustasfa-wsp
- Repositorio del modelo insignia citado en la model card: `enver/rootformer-v17.12-muhaqqiq-musaddiq` (ruta relativa indicada en el README, sin URL completa en la información disponible)
- Replicación: `./verify_and_replicate.py` y `./audits/` (presentes en el repositorio; sin URL directa)
- Paper LaTeX: `./paper.tex` (ruta interna del repositorio)
- Redes LoopedWSP: `mustasfa_authority_gate.npz` y `basran_amil_governor.npz` (ficheros incluidos en el repositorio)
