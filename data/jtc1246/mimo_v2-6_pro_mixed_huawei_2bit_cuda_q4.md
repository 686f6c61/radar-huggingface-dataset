# jtc1246/mimo_v2.6_pro_mixed_huawei_2bit_cuda_q4

## Resumen

`jtc1246/mimo_v2.6_pro_mixed_huawei_2bit_cuda_q4` es una cuantización agresiva y de formato mixto del modelo MoE `XiaomiMiMo/MiMo-V2.6-Pro-MOPD` de Xiaomi (1,02 billones de parámetros totales, 42.000 millones activos, 70 capas y 384 expertos con enrutado top-8). El autor, `jtc1246`, publica únicamente los pesos cuantizados (317,1 GiB) destinados a un motor de inferencia híbrido propio que combina una RTX 6000D con ocho aceleradores Ascend 310P.

La particularidad del repositorio es que no aplica un único esquema de cuantización, sino un formato propietario denominado `mimo_int2_aff_v1`: los 384 expertos enrutados de cada una de las 69 capas MoE se codifican a 2 bits con escala compartida cada 128 columnas y offset cada 32 (2,625 bits por peso), mientras que las proyecciones de atención qkv/o, el FFN denso de la capa 0 y el embedding usan bloques Q4_K de llama.cpp (4,5 bpw) y la cabeza de salida `lm_head` emplea Q6_K (6,5625 bpw). Las normas, matrices de enrutado y sesgos se conservan en bf16/f32.

Es relevante porque documenta de forma reproducible un pipeline completo de cuantización GPTQ secuencial sobre un MoE de escala de billón de parámetros en una sola GPU de 84 GiB, con verificación bit a bit del formato, checksums por bloque y código de cuantización incluido. Aun así, el propio autor advierte de que no existe evaluación sistemática de precisión más allá de pruebas de humo de generación, por lo que debe tratarse como un experimento de ingeniería de cuantización más que como un checkpoint listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (MiMo V2, 70 capas, 384 expertos enrutados, top-8) |
| Parametros totales | 1,02 T (modelo base) |
| Parametros activos | 42 B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits affine (2,625 bpw) en expertos enrutados; Q4_K (4,5 bpw) en qkv/o, FFN denso de capa 0 y embedding; Q6_K (6,5625 bpw) en `lm_head`; bf16/f32 en normas, enrutado y sesgos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors por capa (`layer_NN.safetensors` + `shared.safetensors`), con acceso aleatorio por desplazamiento de tensor |
| Tamano del repositorio | 340,5 GB (317,1 GiB de pesos) |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Pro-MOPD (revision `e94b6b4e3b4fb80f7093c87a4c4e26b093dfc66a`) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 70 capas, 384 expertos por capa y enrutado top-8, con 1,02 T de parámetros totales y 42 B activos por token. La cuantización parte de un checkpoint original donde los expertos ya venían en MXFP4 (fp4 e2m1 con escala e8m0 cada 32 elementos) y las proyecciones qkv en fp8 e4m3 con bloques de 128; la descompresión a bf16 se hizo sin pérdida numérica y el layout de tensor-parallel de 8 rangos se desempaquetó antes de cuantizar.

El proceso de cuantización emplea GPTQ secuencial capa a capa reutilizando el núcleo de `llm-compressor` 0.15.0 (`dampening_frac=0.01`, `actorder=static`, estrategia de grupo, `batched_quantization=16`). Para el esquema affine de 2 bits se implementó una búsqueda propia de escala y offset mediante mínimos cuadrados alternos anidados con ponderación por la diagonal del Hessiano (5 puntos de partida de escala y 4 rondas de solución cerrada). El conjunto de calibración fueron las primeras 512 muestras de `mlabonne/open-perfectblend`, renderizadas con la plantilla de chat oficial y truncadas a 4096 tokens, lo que suma 260.966 tokens reales (aproximadamente 23 % de usuario, 66 % de asistente y 11 % de plantilla). La pasada completa sobre las 70 capas tardó unas 8,5 horas en una RTX 6000D de 84 GiB, con el Hessiano de los 384 expertos procesado en 6 bloques matemáticamente equivalentes a una recogida única.

Como innovaciones técnicas destacables: el formato `mimo_int2_aff_v1` está especificado bit a bit en `quant_format.md` y validado mediante una implementación independiente que reproduce la decodificación bit a bit; el acceso aleatorio por desplazamiento permite leer solo los expertos activos en cada paso de decodificación; la cuantización de qkv/o y del FFN denso se hace con `ggml_quantize_chunk` de libggml antes de calcular el Hessiano, de modo que las estadísticas reflejan las activaciones reales de despliegue; y se incluyen `SHA256SUMS` (73 ficheros) y `manifest.json` con hashes por bloques de 20 MiB para descarga fragmentada.

## Capacidades

- Generación de texto en chino e inglés, con pruebas de humo que cubren narración en chino, preguntas técnicas en inglés y respuestas de chat con segmento de razonamiento y token de cierre correcto.
- Generación de código: la validación incluye una implementación de quicksort en C++ generada de forma coherente.
- Modo de razonamiento con etiquetas think, presentes en la plantilla de chat oficial y verificadas en las pruebas de generación.
- Razonamiento multi-turno mediante la plantilla `chat_template.jinja` del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; solo se documentan pruebas en chino e inglés.
- Visión y audio: no incluidas en este repositorio; el autor indica explícitamente que las torres de audio y visión del modelo base quedan fuera.
- Decodificación especulativa: el drafter MTP (`dflash`) no está incluido en el repositorio.

## Casos de uso

- Inferencia de un MoE de billón de parámetros en hardware heterogéneo: el checkpoint está diseñado para el motor `mimo-v2.6-pro-mixed`, que reparte el modelo entre una RTX 6000D y ocho Ascend 310P; es el escenario para el que se generó el formato y el único validado por el autor.
- Investigación en cuantización extrema de MoE: el repositorio incluye el pipeline completo (`quant_pipeline/`) con GPTQ secuencial, búsqueda de escalas affine de 2 bits y verificación bit a bit, lo que permite reproducir o modificar el método sobre el mismo modelo base.
- Evaluación de formatos de cuantización mixta: al combinar 2 bits affine en expertos con Q4_K y Q6_K en el resto, sirve para estudiar el impacto de distintas precisiones por tipo de tensor en un mismo modelo.
- Despliegue con memoria limitada por tensor: el acceso aleatorio por desplazamiento de tensor permite cargar solo los expertos activos por token, útil en escenarios donde no cabe el modelo completo en memoria de dispositivo.
- Referencia para integración con llama.cpp/ggml: las partes Q4_K y Q6_K se generan con `ggml_quantize_chunk`, por lo que el repositorio sirve como caso de estudio de interoperabilidad entre formatos propietarios y el ecosistema ggml.
- Validación de integridad en descargas distribuidas: `SHA256SUMS` y `manifest.json` con hashes por bloques de 20 MiB permiten verificar descargas fragmentadas de un checkpoint de 340 GB en entornos de clúster.
- Experimentación con decodificación en modo pensamiento: la plantilla de chat oficial y las pruebas de generación incluyen el segmento de razonamiento, lo que permite evaluar el comportamiento del modelo cuantizado en tareas que requieren cadena de pensamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la evaluación sistemática de precisión (comparación on-policy contra el modelo base) no está completada y que solo existen pruebas de humo de generación: acierto del 93,8 % en la continuación "北京是中国的" → "首都" sobre el modelo bf16 de referencia, y generación coherente en cuatro prompts (chino, C++, inglés técnico y chat) con decodificación greedy de 60 tokens, con coincidencia top-1 entre la ruta incremental de KV y el recálculo completo sin caché.

## Requisitos de hardware

- VRAM estimada para inferencia: 317,1 GiB de pesos en el formato mixto; el autor no publica cifras de VRAM pico con caché KV ni de memoria por dispositivo.
- GPU recomendadas: el pipeline de cuantización se ejecutó en una RTX 6000D de 84 GiB; el motor de inferencia objetivo combina una RTX 6000D con ocho Ascend 310P, según el repositorio de inferencia del autor.
- Cabe en GPU de consumo: no disponible; con 317 GiB de pesos no cabe en una única GPU de consumo, y el autor no documenta configuraciones alternativas.
- Opciones de despliegue: el único motor documentado es `jtc1246/mimo-v2.6-pro-mixed` (en desarrollo). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint; el formato `mimo_int2_aff_v1` es propietario y requiere el decodificador descrito en `quant_format.md`.
- Latencia y throughput: no disponible.
- Requisitos adicionales: el repositorio solo contiene pesos; hacen falta `config.json`, tokenizer completo (`vocab.json`, `merges.txt`, `tokenizer_config.json`, `chat_template.jinja`) y, para la implementación de referencia, `modeling_mimo_v2.py` y `configuration_mimo_v2.py`, todos del repositorio oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jtc1246/mimo_v2.6_pro_mixed_huawei_2bit_cuda_q4` | 1,02 T totales / 42 B activos | no disponible | safetensors, 2 bits affine + Q4_K + Q6_K (317,1 GiB) | MIT | Hugging Face, 0 descargas |
| `XiaomiMiMo/MiMo-V2.6-Pro-MOPD` (base) | 1,02 T totales / 42 B activos | no disponible | MXFP4 en expertos, fp8 en qkv, bf16 en el resto | no disponible en la información proporcionada | Hugging Face (oficial) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada, por lo que no es posible establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Precisión no evaluada: el autor reconoce que no hay evaluación sistemática de precisión frente al modelo base; solo existen pruebas de humo de generación. Los 2 bits por peso en los expertos son un esquema agresivo y el impacto real en tareas de razonamiento, código o matemáticas es desconocido.
- Repositorio incompleto para uso directo: solo contiene pesos. Sin `config.json`, tokenizer y código de modelado del repositorio oficial, el checkpoint no es cargable.
- Formato propietario: `mimo_int2_aff_v1` no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere el motor del autor, que está en desarrollo, o una implementación propia siguiendo `quant_format.md`.
- Requisitos de hardware muy específicos: el motor objetivo asume una RTX 6000D más ocho Ascend 310P; no hay documentación de despliegue en otras configuraciones.
- Capacidades ausentes: las torres de visión y audio no están incluidas, y tampoco el drafter MTP (`dflash`), por lo que no hay decodificación especulativa.
- Idiomas no documentados: la model card no declara la lista de idiomas soportados; las pruebas se limitan a chino e inglés.
- Riesgo de alucinación y sesgos: no disponible; no se han publicado análisis al respecto para este checkpoint.
- Licencia MIT en el repositorio de cuantización: aunque la licencia declarada es MIT, el modelo base es de Xiaomi y no se detallan en la información proporcionada las condiciones del modelo original; conviene verificar la licencia del repositorio oficial antes de un uso comercial.
- Reproducibilidad del pipeline: el código de cuantización se copió "tal cual" del entorno de producción e incluye rutas absolutas locales, por lo que requiere ajustes para reproducirse.
- Madurez del proyecto: 0 descargas y 0 likes en el momento de la consulta; el motor de inferencia asociado está marcado como "en desarrollo".

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jtc1246/mimo_v2.6_pro_mixed_huawei_2bit_cuda_q4
- Modelo base oficial: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-MOPD
- Motor de inferencia del autor: https://github.com/jtc1246/mimo-v2.6-pro-mixed
- Especificación del formato de cuantización: https://huggingface.co/jtc1246/mimo_v2.6_pro_mixed_huawei_2bit_cuda_q4/blob/main/quant_format.md
- Checksums del repositorio: https://huggingface.co/jtc1246/mimo_v2.6_pro_mixed_huawei_2bit_cuda_q4/blob/main/SHA256SUMS
- Manifiesto por bloques: https://huggingface.co/jtc1246/mimo_v2.6_pro_mixed_huawei_2bit_cuda_q4/blob/main/manifest.json
- Pipeline de cuantización: https://huggingface.co/jtc1246/mimo_v2.6_pro_mixed_huawei_2bit_cuda_q4/tree/main/quant_pipeline
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/open-perfectblend
- llm-compressor: https://github.com/vllm-project/llm-compressor
