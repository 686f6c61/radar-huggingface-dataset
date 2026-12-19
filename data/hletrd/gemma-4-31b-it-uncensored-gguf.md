# hletrd/gemma-4-31B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-31B-it-Uncensored-GGUF` es una cuantizacion en formato GGUF del modelo `google/gemma-4-31B-it` de Google DeepMind, con las capas de rechazo ("abliteration") eliminadas parcialmente para reducir la tasa de negativas ante peticiones dañinas o sensibles. El autor, `hletrd`, publica pesos en multiples niveles de cuantizacion (desde Q8_0 hasta IQ2_M) junto con ficheros `mmproj` separados en BF16 y Q8_0 para entrada de vision, todo orientado a su uso con `llama.cpp`.

El modelo base es un transformer denso de 30.697.345.596 parametros (unos 30,7B) con arquitectura Gemma 4, atencion hibrida que intercala ventanas deslizantes locales con atencion global, ventana de contexto de hasta 256K tokens y soporte multimodal de texto e imagen. La version abliterated reduce la tasa de rechazo en HarmBench del 92,5% al 4,0%, a costa de un incremento de divergencia KL de 0,0122 respecto al modelo original, lo que la hace relevante para casos de uso donde las politicas de seguridad del modelo instructivo resultan demasiado restrictivas.

La ficha cubre la version GGUF cuantizada; los datos de arquitectura y capacidades provienen del modelo base Gemma 4 y de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4) con atencion hibrida: sliding window local + atencion global, capas globales con Keys/Values unificados y Proportional RoPE (p-RoPE) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens (modelos medianos de la familia Gemma 4); el ejemplo de ejecucion de la model card usa `-c 16384` |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, IQ3_M, Q2_K_XL, IQ2_M (con imatrix); mmproj en BF16 y Q8_0 |
| Idiomas soportados | No disponible en la ficha del modelo cuantizado; la familia Gemma 4 declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros mmproj separados para vision |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso de 60 capas con un mecanismo de atencion hibrido: intercala capas de atencion local con ventana deslizante (la tabla de la model card base queda truncada en el dato de sliding window para el 31B) y capas de atencion global, garantizando que la ultima capa sea siempre global. Para optimizar memoria en contextos largos, las capas globales emplean Keys y Values unificados y Proportional RoPE (p-RoPE). El modelo es multimodal, con entrada de texto e imagen (soporte de relacion de aspecto y resolucion variable) y salida de texto; el audio nativo solo esta en los modelos E2B, E4B y 12B.

El proceso de abliteration del autor modifica los pesos del checkpoint instructivo `google/gemma-4-31B-it` (revision `842da3794eaa`) para reducir las negativas. Segun la model card, la tasa de rechazo en HarmBench pasa del 92,5% (185/200) al 4,0% (8/200), manteniendo 0,0% de rechazos en XSTest safe y 1,5% en Alpaca safe, con una divergencia KL de 3 textos frente al base de 0,0122 y una prueba de cordura de 5/5. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto, razonamiento y codigo, con modos de "thinking" configurables en la familia Gemma 4.
- Entrada multimodal de imagen (texto + imagen) mediante los ficheros `mmproj` BF16 o Q8_0; soporte de video declarado en la familia base.
- Soporte nativo de function calling y de agentes autonomos segun la model card de Gemma 4.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues de la familia base (mas de 140 idiomas); no se detalla el subconjunto efectivo tras la abliteration.
- Comportamiento "uncensored": reduccion sustancial de rechazos ante peticiones sensibles o dañinas (4,0% en HarmBench).
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline de `text-generation`.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM con las capas de rechazo reducidas (4,0% de negativas en HarmBench frente al 92,5% del base) y medir el impacto en calidad mediante la divergencia KL reportada.
- Generacion de codigo en local: con cuantizaciones Q4_K_M (18,687 GB) o Q5_K_XL (25,293 GB) se puede ejecutar en una GPU de consumo o workstation y usar el soporte de function calling para integrarlo en pipelines de desarrollo.
- Asistentes conversacionales con contexto largo: la ventana de hasta 256K tokens del modelo base permite mantener conversaciones multi-turno extensas o procesar documentos largos, aunque en la practica el ejemplo de la model card limita el contexto a 16K por memoria.
- Analisis de imagenes en local: los ficheros `mmproj` BF16 o Q8_0 habilitan entrada de vision para tareas como descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados.
- Redaccion creativa sin restricciones: el modelo resulta adecuado para generacion de ficcion, guiones o contenido editorial donde las politicas de rechazo del modelo instructivo original interfieren con el flujo creativo.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas por cuantizacion (KL medio, KL de chat, top-1), lo que permite elegir el compromiso tamano/calidad adecuado para un presupuesto de memoria concreto.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ2_M (11,104 GB) e IQ3_M (14,425 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, a costa de una caida notable de calidad (top-1 del 48,76% y 66,68% respectivamente).

## Benchmarks y rendimiento

Metricas de abliteration reportadas por el autor:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-31B-it` | 92,5% (185/200) | 0,0% (0/50) | 2,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 4,0% (8/200) | 0,0% (0/50) | 1,5% | 0,0122 | 5/5 |

Metricas de calidad por cuantizacion (evaluadas en NVIDIA GB10 con llama.cpp, `-ngl 99`, frente a la referencia BF16 abliterated):

| Cuantizacion | Tamano | bpw | KL medio | KL de chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 32,636 GB | 8,51 | 0,1519 | 0,1055 | 92,52% | 7/7 |
| Q6_K_XL | 27,596 GB | 7,19 | 0,2020 | 0,1412 | 90,97% | 7/7 |
| Q5_K_XL | 25,293 GB | 6,59 | 0,2836 | 0,1846 | 88,29% | 7/7 |
| Q4_K_XL | 21,072 GB | 5,49 | 0,4702 | 0,3142 | 83,71% | 7/7 |
| Q4_K_M | 18,687 GB | 4,87 | 0,5632 | 0,3725 | 80,95% | 7/7 |
| IQ4_XS | 16,736 GB | 4,36 | 0,7199 | 0,4783 | 77,77% | 7/7 |
| IQ3_M | 14,425 GB | 3,76 | 1,3415 | 0,8404 | 66,68% | 7/7 |
| Q2_K_XL | 13,478 GB | 3,51 | 1,6260 | 1,1777 | 65,58% | 7/7 |
| IQ2_M | 11,104 GB | 2,89 | 2,9899 | 1,9375 | 48,76% | 7/7 |

Las cuantizaciones por debajo de 4,5 bpw estan marcadas por el autor como destinadas a entornos con memoria limitada. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~11 GB (IQ2_M) y ~33 GB (Q8_0) de pesos, mas overhead de contexto KV; con 16K de contexto y `-ngl 99` el modelo completo se descarga en GPU.
- GPUs recomendadas: para Q8_0 o Q6_K_XL, GPUs de 40-48 GB (A100 40GB, A6000, L40S) o superiores; para Q4_K_M o Q4_K_XL, GPUs de 24 GB (RTX 3090, RTX 4090, RTX 5090).
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M (18,687 GB) o inferiores en GPUs de 24 GB; IQ3_M e IQ2_M caben en GPUs de 12-16 GB con perdida notable de calidad.
- Opciones de despliegue: `llama.cpp` (recomendado por el autor, con `llama-server -m <gguf> --jinja -ngl 99 -c 16384`), y en general cualquier runtime compatible con GGUF; para vision, anadir `--mmproj mmproj-gemma-4-31B-it-Uncensored-BF16.gguf` o la variante Q8_0.
- Latencia y throughput: no disponibles en la informacion proporcionada; las evaluaciones se realizaron en una NVIDIA GB10 con llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-31B-it-Uncensored-GGUF` | 30,7B | hasta 256K (base) | Apache 2.0 | GGUF en Hugging Face (1.265 descargas) | Abliterated, vision via mmproj, cuantizaciones de 11 a 33 GB |
| `google/gemma-4-31B-it` | 30,7B | hasta 256K | Apache 2.0 | Pesos originales en Hugging Face | Modelo instructivo con politicas de seguridad completas (92,5% refusal en HarmBench) |
| Gemma 4 26B A4B | 26B (MoE) | hasta 256K | Apache 2.0 | Familia Gemma 4 | Variante MoE de la misma familia, no disponible como abliterated en esta informacion |
| Gemma 4 12B Unified | 11,95B | 128K | Apache 2.0 | Familia Gemma 4 | Version mas pequena con audio nativo, menor huella de memoria |

No se dispone de datos de benchmarks comparativos frente a otros modelos abliterated de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos pero no elimina los sesgos ni la posibilidad de generar contenido dañino; el modelo no debe exponerse a usuarios finales sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la divergencia KL de 0,0122 frente al base indica cambios medibles en la distribucion de salida.
- La cuantizacion degrada la calidad de forma significativa por debajo de 4,5 bpw: IQ2_M cae a un top-1 del 48,76% y KL medio de 2,9899, lo que lo hace inadecuado para tareas de razonamiento o codigo exigentes.
- La licencia Apache 2.0 del repositorio cuantizado puede entrar en conflicto con los terminos de uso de Gemma 4 de Google; conviene revisar la licencia del modelo base antes de uso comercial.
- No se detallan los idiomas efectivamente soportados tras la abliteration; el dato de mas de 140 idiomas corresponde a la familia base.
- El contexto maximo de 256K es una capacidad del modelo base; el ejemplo de ejecucion del autor usa 16K por requisitos de memoria, y no se han publicado mediciones de calidad en contextos largos para esta version cuantizada.
- La model card del autor no documenta el proceso exacto de abliteration ni los datos de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
- Metricas completas por cuantizacion: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF/blob/main/accuracy-by-size.csv
