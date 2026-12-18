# AngelSlim/Hy-MT3-1.8B-1.25bit

## Resumen

Hy-MT3-1.8B-1.25bit es un checkpoint de cuantizacion de 1,25 bits por peso del modelo de traduccion multilingue Hy-MT3-1.8B de Tencent, publicado por AngelSlim. El modelo base pertenece a la tercera generacion de la familia Hy-MT de traduccion automatica de Tencent y cubre 102 idiomas (38 heredados de Hy-MT2 y 64 nuevos). La arquitectura es un transformer denso `HunYuanDenseV1ForCausalLM` (`hunyuan_v1_dense`) de 32 capas, con tamano oculto 2048, 16 cabezas de atencion y 4 cabezas KV, y un vocabulario de 120.818 tokens.

La relevancia de esta variante concreta reside en el metodo de cuantizacion: un esquema ternario con dispersion fina (fine-grained sparsity) que, en cada grupo de 4 pesos, fija los 3 mas importantes a valores unitarios con signo {-1, +1} multiplicados por una escala por bloque y fuerza el cuarto a cero, empaquetando 4 pesos en aproximadamente 5 bits (1,25 bits por peso efectivos). El repositorio contiene los pesos en BF16 ya restringidos a los valores que produciria un empaquetado real de 1,25 bits (checkpoint QDQ, "quantize-dequantize"), no los pesos empaquetados.

El checkpoint esta pensado para convertirse a GGUF tipo `STQ1_0` con llama.cpp y ejecutarse con el kernel ternario correspondiente, que todavia no esta fusionado en la rama principal de llama.cpp. Es, por tanto, un artefacto orientado a experimentacion con cuantizacion extrema en traduccion, no un modelo listo para produccion sin pasos adicionales de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`HunYuanDenseV1ForCausalLM`, `hunyuan_v1_dense`), 32 capas, hidden size 2048, 16 cabezas de atencion / 4 cabezas KV |
| Parametros totales | 1.791.080.448 (~1,8 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 1,25 bits/peso efectivos (esquema ternario con dispersion fina, grupo de 4 pesos -> ~5 bits); el repo almacena pesos BF16 QDQ; GGUF real en tipo `STQ1_0` |
| Idiomas soportados | 102 idiomas (38 de Hy-MT2, incluidos espanol, ingles, chino, frances, aleman, portugues, japones, etc., mas 64 nuevos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, `model.safetensors`); GGUF `STQ1_0` disponible en repo separado |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de 32 capas con atencion de 16 cabezas y 4 cabezas KV (atencion con query grouping), tamano oculto de 2048 y un vocabulario de 120.818 tokens. El checkpoint es una cuantizacion post-entrenamiento del Hy-MT3-1.8B original de Tencent; no se ha reentrenado el modelo, sino que se han restringido los pesos al patron ternario de 1,25 bits y se han vuelto a almacenar en BF16 como checkpoint QDQ.

El metodo de cuantizacion pertenece a la familia de esquemas ternarios con dispersion fina de AngelSlim (metodo "Sherry") y coincide con el tipo de cuantizacion `STQ1_0` de llama.cpp. En cada grupo de 4 pesos, los 3 mas importantes se llevan a {-1, +1} con una escala por bloque y el cuarto se anula, logrando 1,25 bits por peso efectivos. El autor verifico empiricamente que el empaquetado real en GGUF `STQ1_0` reproduce un archivo de aproximadamente 1,31 bits por peso y genera traducciones coherentes y correctas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Traduccion automatica multilingue entre 102 idiomas, incluidos espanol, ingles, chino, frances, aleman, portugues, japones, coreano, arabe, hindi, vietnamita, tailandes, persa y muchos otros.
- Traduccion de pares de idiomas de bajos recursos y lenguas minoritarias (evaluado en el benchmark Minority).
- Traduccion con instrucciones (evaluado en IFMTBench), lo que sugiere capacidad de seguir indicaciones de formato o estilo en la tarea de traduccion.
- Generacion de texto autoregresiva mediante plantilla de chat (`chat_template.jinja`), sin prompt de sistema por defecto.
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision, audio ni tool calling; el modelo esta especializado en traduccion.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir manuales y guias entre los 102 idiomas soportados, con calidad cercana al modelo BF16 (FLORES-200 de 80,06 frente a 82,15 en BF16) a un coste de memoria muy reducido.
- Localizacion de interfaces y contenido web: al ser un modelo de 1,8 B y ~1,25 bits/peso, puede desplegarse en servidores modestos o incluso en dispositivos para traducir cadenas de texto en lotes.
- Traduccion de atencion al cliente en tiempo real: con una huella de memoria minima, es viable mantener el modelo residente y traducir conversaciones entre idiomas europeos y asiaticos con baja latencia.
- Traduccion de lenguas minoritarias y de bajos recursos: el modelo mantiene puntuaciones relativamente altas en el benchmark Minority (62,74 en la variante 1,25 bits), lo que lo hace util para proyectos de preservacion linguistica o acceso a servicios en idiomas poco cubiertos.
- Investigacion en cuantizacion extrema: el checkpoint sirve como referencia para reproducir y estudiar el impacto de la cuantizacion ternaria de 1,25 bits en tareas de traduccion, comparando con las variantes 2 bits, Q4_K_M, Q8 y BF16.
- Traduccion por lotes en pipelines de datos: integrado en un flujo con llama.cpp, puede procesar grandes volumenes de texto (corpus, subtitulos, reseñas) en hardware sin GPU dedicada gracias a su bajo requisito de memoria.
- Evaluacion de traduccion con instrucciones: su rendimiento en IFMTBench (no reportado para la variante 1,25 bits, 66,01 en Q4_K_M) permite experimentar con traduccion guiada por instrucciones de estilo o terminologia.

## Benchmarks y rendimiento

Datos publicados en la model card para la familia Hy-MT3-1.8B (puntuaciones mas altas son mejores):

| Variante | FLORES-200 | NewLang | WMT26 | Minority | Translation | IFMTBench |
|---|---|---|---|---|---|---|
| Hy-MT3-1.8B bf16 | 82,15 | 73,21 | 70,39 | 60,88 | 71,66 | 68,34 |
| Hy-MT3-1.8B Q8 | 82,00 | 73,26 | 70,42 | 60,60 | 71,57 | 66,74 |
| Hy-MT3-1.8B Q4_K_M | 81,10 | 70,94 | 68,83 | 58,35 | 69,81 | 66,01 |
| Hy-MT3-1.8B 2bit | 80,12 | 64,08 | 67,42 | 63,68 | 68,86 | 60,96 |
| Hy-MT3-1.8B 1.25bit | 80,06 | 63,08 | 67,11 | 62,74 | 68,25 | no disponible |

La variante de 1,25 bits pierde aproximadamente 2,09 puntos en FLORES-200 respecto a BF16, 10,13 en NewLang y 3,28 en WMT26, pero mejora a BF16 en Minority (62,74 frente a 60,88). No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) porque el modelo esta especializado en traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos de 1,25 bits/peso, el modelo ocupa aproximadamente 0,3 GB en pesos; el archivo GGUF `STQ1_0` real ronda 1,31 bits por peso. El checkpoint BF16 del repositorio ocupa 3,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU, como muestra el ejemplo oficial con `-ngl 0`.
- Cabe en GPU consumer: si, con amplio margen; incluso en GPUs de gama baja o en modo CPU.
- Opciones de despliegue: llama.cpp con el kernel `STQ1_0` del PR #22836 (no fusionado en master); el checkpoint BF16 puede convertirse con `convert_hf_to_gguf.py` y cuantizarse con `llama-quantize`. No se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: no disponibles; el autor sugiere medir con `llama-bench`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-1.25bit (este) | ~1,8 B | no disponible | Traduccion, 102 idiomas, cuantizacion ternaria 1,25 bits | Apache 2.0 | Hugging Face (repo AngelSlim) |
| Hy-MT3-1.8B (BF16) | ~1,8 B | no disponible | Traduccion, 102 idiomas, precision completa | Apache 2.0 | Hugging Face (repo tencent) |
| Hy-MT3-1.8B-2bit | ~1,8 B | no disponible | Traduccion, 102 idiomas, cuantizacion 2 bits | Apache 2.0 | Hugging Face (repo AngelSlim) |
| Hy-MT3-7B / 30B-A3B-MoE | 7 B / 30 B (MoE) | no disponible | Traduccion, 102 idiomas, mayor capacidad | Apache 2.0 | Hugging Face (coleccion tencent) |

No se dispone en la informacion proporcionada de comparativas con modelos de traduccion de otros fabricantes (por ejemplo, NLLB o M2M-100).

## Limitaciones y advertencias

- El repositorio contiene pesos BF16 QDQ, no pesos empaquetados; para ejecutarlo hay que convertirlo a GGUF `STQ1_0`, lo que anade pasos y depende de un PR de llama.cpp no fusionado en master.
- La cuantizacion de 1,25 bits degrada notablemente el rendimiento en idiomas nuevos (NewLang: 63,08 frente a 73,21 en BF16) y en WMT26, aunque mantiene FLORES-200 cerca del modelo completo.
- No hay datos publicados de IFMTBench para la variante de 1,25 bits, por lo que se desconoce su comportamiento en traduccion con instrucciones.
- El modelo esta especializado en traduccion; no es adecuado para razonamiento general, generacion creativa, codigo ni tareas de agentes.
- No se documentan sesgos conocidos ni riesgos especificos de alucinacion, pero al ser un modelo de traduccion puede producir traducciones inexactas o inventar contenido en idiomas de bajos recursos.
- La licencia Apache 2.0 permite uso comercial, pero el kernel necesario (`STQ1_0`) no esta en la rama estable de llama.cpp, lo que condiciona el despliegue en produccion.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre el numero de descargas o adopcion (5 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/AngelSlim/Hy-MT3-1.8B-1.25bit
- GGUF `STQ1_0` empaquetado: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-1.25bit-GGUF
- Modelo base BF16: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante 2 bits: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-2bit
- Coleccion Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Coleccion Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- GitHub Hy-MT3: https://github.com/Tencent-Hunyuan/Hy-MT3
- GitHub AngelSlim: https://github.com/Tencent/AngelSlim/tree/main
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.27673
- PR de llama.cpp con el kernel STQ1_0: https://github.com/ggml-org/llama.cpp/pull/22836
- Sitio oficial: https://aistudio.tencent.com/llm/en?tabIndex=0
