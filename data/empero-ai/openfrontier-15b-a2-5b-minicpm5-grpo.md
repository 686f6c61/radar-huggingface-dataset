# empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-GRPO

## Resumen

OpenFrontier-15B-A2.5B-MiniCPM5-GRPO es un ajuste fino completo de MiniCPM5-15B-A2.5B, un modelo de lenguaje causal de arquitectura de mezcla de expertos (MoE) con 15 000 millones de parametros totales y aproximadamente 2500 millones activos por token. Lo desarrolla Empero (empero.org) como parte de la familia OpenFrontier, y deriva de la version abliterada de terceros master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated, que a su vez parte del original de OpenBMB. El entrenamiento aplica SFT, DPO y GRPO offline sobre el conjunto de datos de razonamiento OpenFrontier-10K (aimar00/OpenFrontier-10K).

La relevancia de esta publicacion es mas metodologica que de rendimiento: Empero ejecuta la receta recomendada por los autores del dataset sobre tres modelos para medir empiricamente el efecto de un lanzamiento viral. El resultado documentado es negativo en matematicas: el modelo pasa de 101 a 82 aciertos sobre 128 problemas de MATH-500 respecto al modelo fuente (p = 0.005), y DPO y GRPO no aportan mejoras medibles sobre SFT. Se distribuye como release de investigacion, sin entrenamiento de seguridad, pensado para evaluacion controlada y no para despliegue directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MiniCPM5 MoE) |
| Parametros totales | 15 002 556 640 (15B aprox.) |
| Parametros activos | Aproximadamente 2.5B por token |
| Longitud de contexto | 524 288 tokens nativos; se probaron respuestas de hasta 8192 tokens |
| Tipos de cuantizacion | Sin cuantizar en el repo principal (bf16 safetensors); disponibilidad de GGUF en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | empero-research-license-1.0 (etiquetada como "other") |
| Formato de pesos | Safetensors (bf16), libreria transformers; GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo MoE con 15B parametros totales y unos 2.5B activos por token, con una longitud de contexto nativa de 524 288 tokens. Durante el ajuste fino el enrutador de expertos se congelo, de modo que el entrenamiento no pudo modificar que expertos procesan cada token. El ajuste fue completo, sin adaptadores (LoRA u otros). La base inmediata es la revision 117c24abf411 del checkpoint abliterated de master-is-six, que elimina los mecanismos de rechazo del MiniCPM5-15B-A2.5B original de OpenBMB.

El entrenamiento sigue tres fases sobre el dataset OpenFrontier-10K: SFT, DPO y GRPO offline, aplicando la receta recomendada por los autores del dataset. Empero detecta que la afirmacion del autor de que el 97,4 % de las filas contienen trazas completas de razonamiento no se sostiene: segun su regla, solo 1763 de 10 051 filas (17,5 %) cumplen; las filas generadas por modelos Claude (73 % del dataset) contienen notas de progreso sin el desarrollo completo, con solo entre el 40 % y el 47 % del contenido visible. Empero reentrenaron tambien con un subconjunto filtrado de ejemplos con desarrollo visible. La SFT uso 1733 ejemplos (la model card se corta a partir de este punto). Menciona etiquetas think en el contexto del razonamiento del dataset.

## Capacidades

- Generacion de texto conversacional en ingles; el pipeline declarado es text-generation.
- Razonamiento explicito en modo think, heredado del dataset OpenFrontier-10K, con respuestas verificadas hasta 8192 tokens.
- Razonamiento matematico: resuelve problemas de MATH-500, aunque con rendimiento inferior al modelo fuente.
- Alineacion por preferencias mediante DPO: tras esa fase prefiere la respuesta mejor en 36 de 45 pares reservados (azar = 22,5 pares, perdida DPO de 0,758).
- Contexto largo: 524 288 tokens nativos, apto para tareas de documento extenso.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Sin capacidad multimodal, de audio ni de tool calling documentada en la informacion disponible.

## Casos de uso

- Investigacion sobre el efecto de datasets virales: replicar el experimento de Empero comparando un modelo base con checkpoints SFT, DPO y GRPO sobre el mismo dataset y medir el impacto en MATH-500 con y sin ajustes de muestreo.
- Estudio de alineacion con DPO: analizar el checkpoint DPO para evaluar preferencias entre pares de respuestas, usando la perdida y la tasa de acierto sobre pares reservados como senal.
- Evaluacion de razonamiento con trazas parciales: estudiar como modelos entrenados sobre trazas incompletas abrevian el razonamiento y responden prematuramente, comparandolo con el subconjunto filtrado de ejemplos completos.
- Analisis de seguridad y comportamiento abliterated: como release de investigacion sin entrenamiento de seguridad, sirve para estudiar estilos de respuesta sin rechazo en un entorno controlado con salvaguardas propias.
- Experimentos de MoE con enrutador congelado: permite investigar el efecto del ajuste fino completo cuando la asignacion de expertos es fija.
- Procesado de contexto largo en tareas de investigacion: con 524 288 tokens nativos, puede usarse para experimentos de resumen o pregunta-respuesta sobre documentos extensos en ingles, dentro de un entorno de laboratorio.
- Validacion de infraestructura de inferencia: util para probar servidores compatibles con endpoints y con soporte de MiniCPM5 MoE en transformers o GGUF, antes de adoptar modelos mayores.

## Benchmarks y rendimiento

Resultados medidos por Empero el 26 de diciembre de 2026 sobre 128 problemas de MATH-500, una muestra por problema, limite de 8192 tokens y ajustes temperature=0.6, top_p=0.95, top_k=50:

| Checkpoint | Aciertos | Terminados | Acierto si termina | Tokens medianos |
|---|---:|---:|---:|---:|
| Modelo fuente | 101 | 118 | 86 % | 1002 |
| OpenFrontier-SFT | 82 | 120 | 68 % | 670 |
| OpenFrontier-DPO | 79 | 124 | 64 % | 617 |
| OpenFrontier-GRPO | 82 | 124 | 66 % | 680 |
| Dataset completo, tras SFT (no publicado) | 82 | 121 | 68 % | 225 |
| Dataset completo, tras DPO (no publicado) | 82 | 125 | 66 % | 220 |
| Dataset completo, tras GRPO (no publicado) | 86 | 126 | 68 % | 230 |
| Modelo fuente, ajustes recomendados por sus autores | 99 | 118 | 84 % | 891 |
| OpenFrontier-SFT, mismos ajustes | 74 | 126 | 59 % | 686 |

Significacion estadistica reported por Empero: p = 0,007 para 82 frente a 101; con los ajustes recomendados (temperature=1.0, top_p=0.95, sin limite top-k) el fuente obtiene 99 en lugar de 101 y SFT 74 en lugar de 82; comparando cada uno en sus mejores ajustes, 101 frente a 82 (p = 0,005). Tras DPO: 36 de 45 pares preferidos, perdida DPO de 0,758. Empero concluye que la receta empeoro el rendimiento matematico en todas las etapas medidas y que, para matematicas, debe usarse el modelo fuente. No hay otros benchmarks (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, los 15,0B parametros del checkpoint (repo de 30 GB) requieren aproximadamente 30 GB de VRAM mas memoria para el contexto; los activos por token son solo 2,5B, lo que reduce el coste de calculo por token pero no el residencial del conjunto de pesos.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB puede resultar justa con contexto largo.
- Consumer GPU: en bf16 no cabe en tarjetas de 24 GB; las versiones GGUF del repo separado (OpenFrontier-15B-A2.5B-MiniCPM5-GRPO-GGUF) permiten cuantizar y desplegar en GPUs de consumo, aunque no se especifican los niveles de cuantizacion disponibles.
- Opciones de despliegue: transformers con soporte de MiniCPM5 MoE; llama.cpp/Ollama a partir de GGUF; vLLM y TGI no aparecen mencionados en la informacion disponible; el repo esta marcado como compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles; la mediana de tokens por respuesta en MATH-500 es de 680 con el limite de 8192, lo que da una referencia aproximada de longitud de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MATH-500 (128) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrontier-15B-A2.5B-MiniCPM5-GRPO | 15B totales / 2,5B activos | 524 288 | 82/128 (p = 0,005 frente al fuente) | empero-research-license-1.0 | HF, GGUF en repo aparte |
| master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated (fuente) | 15B totales / 2,5B activos | no disponible | 101/128 (ajustes propios); 99 con los recomendados | no disponible | HF |
| openbmb/MiniCPM5-15B-A2.5B (original) | 15B totales / 2,5B activos | no disponible | no disponible | no disponible | HF |
| OpenFrontier-15B-A2.5B-MiniCPM5-SFT | 15B totales / 2,5B activos | 524 288 | 82/128; 74 con ajustes recomendados | empero-research-license-1.0 | HF, GGUF en repo aparte |

No se dispone de datos de benchmarks de modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo fuente fue abliterado (rechazos eliminados) y Empero no anadio entrenamiento de seguridad: no debe desplegarse sin evaluacion y salvaguardas propias.
- La receta empeoro el rendimiento matematico: 82 frente a 101 del modelo fuente en MATH-500 (p = 0,005), con menos precision cuando termina (66 % frente a 86 %).
- Sobreajuste de estilo: el 73 % de las filas del dataset provienen de modelos Claude y solo el 40-47 % del contenido esta visible, lo que hace que el modelo piense brevemente y responda demasiado pronto (mediana de 225-230 tokens con el dataset completo frente a 617-680 en los checkpoints publicados).
- DPO y GRPO no aportan mejoras medibles en matematicas sobre SFT; para la mayoria de usos, el checkpoint SFT es el punto de partida recomendado.
- Contaminacion potencial: SWE-bench_Verified figura entre las fuentes de prompts del dataset (296 filas) y tres problemas de MATH-500 comparten una racha de 13 palabras con prompts del dataset completo, por lo que no debe usarse para evaluar modelos entrenados con ese dato.
- Idioma: solo ingles; sin soporte multilingue documentado.
- Licencia investigacion propia (empero-research-license-1.0): restricciones para uso comercial, revisar el texto de la licencia antes de cualquier despliegue.
- Riesgo de alucinacion: dado que se elimino el rechazo y las trazas de razonamiento son incompletas en gran parte del dataset, se esperan respuestas seguras sobre temas no verificados.
- El enrutador de expertos congelado limita la adaptacion interna de la MoE al dominio del dataset.
- La model card esta truncada en la descripcion del entrenamiento, por lo que el detalle completo de la fase SFT no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-GRPO
- GGUF del checkpoint GRPO: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-GRPO-GGUF
- Checkpoint SFT: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-SFT
- GGUF del checkpoint SFT: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-SFT-GGUF
- Checkpoint DPO: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO
- GGUF del checkpoint DPO: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO-GGUF
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Modelo base (abliterated): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Modelo original de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Organizacion Empero: https://empero.org
