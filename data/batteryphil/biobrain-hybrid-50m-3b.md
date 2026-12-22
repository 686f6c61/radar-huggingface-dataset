# batteryphil/BioBrain-Hybrid-50M-3B

## Resumen

BioBrain-Hybrid-50M-3B es un modelo de lenguaje de 50,37 millones de parametros desarrollado por batteryphil, que combina una arquitectura hibrida 3:1: nueve capas de Short-Term Plasticity (STP) con compuerta de vesiculas y Dual-Timescale Scan de coste O(1), junto con tres capas de atencion RoPE estilo CA3. El modelo esta entrenado con 3.000 millones de tokens reales procedentes de FineWeb-Edu, FineMath-4plus y Cosmopedia-v2, y se distribuye bajo licencia Apache-2.0.

Su relevancia reside en la eficiencia de la cache KV: al sustituir la mayoria de capas de atencion por mecanismos de estado recurrente O(1), la cache KV en BF16 ocupa 6,75 KB por token, cuatro veces menos que un transformer estandar de tamano equivalente (27,0 KB/token en la comparativa del autor). Ademas, el autor publica un estudio de ablacion (lesion causal de STP) que muestra que desactivar las capas STP degrada la perplejidad entre 17,5x y 19,3x, evidencia de que el mecanismo de plasticidad a corto plazo es el responsable principal de la capacidad de modelado.

El modelo se entrena integramente en una GPU de consumo AMD Radeon RX 9060 XT de 16 GB (28,95 horas en total, 9,64 h en la etapa 1 y 19,31 h en la etapa 2), lo que lo convierte en una referencia practica para investigacion de arquitecturas hibridas con presupuesto de hardware muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida 3:1: 9 capas STP (Short-Term Plasticity con compuerta de vesiculas, Dual-Timescale Scan, O(1)) + 3 capas de atencion RoPE estilo CA3 |
| Parametros totales | 50,37 M (50.370.000 aprox.) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 segun la cache KV indicada; el repo ocupa 0,2 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (libreria pytorch); no se indica GGUF ni safetensors de forma explicita |

## Arquitectura y entrenamiento

La arquitectura es un hibrido entre atencion y estado recurrente. Nueve de las doce capas emplean Short-Term Plasticity (STP) con compuerta de vesiculas y un mecanismo Dual-Timescale Scan de complejidad O(1) respecto a la longitud de secuencia, mientras que las tres capas restantes son atencion con RoPE de tipo CA3 (referencia al hipocampo). Esta distribucion 9:3 reduce la cache KV a 6,75 KB por token en BF16, frente a los 27,0 KB/token de un transformer Llama de 12 capas con el mismo numero de parametros.

El entrenamiento se realizo con 3.000 millones de tokens reales en dos etapas (1.000 M en la etapa 1 y 2.000 M adicionales en la etapa 2) sobre una unica AMD Radeon RX 9060 XT de 16 GB, con kernels Triton personalizados para ROCm y CUDA. Los conjuntos de datos son FineWeb-Edu, FineMath-4plus y Cosmopedia-v2 (via HuggingFaceTB/smollm-corpus). No se menciona en la informacion disponible el uso de RLHF, DPO ni ajuste por instrucciones; el modelo se presenta como modelo base de generacion de texto.

La innovacion tecnica destacable es el mecanismo STP con compuerta de vesiculas, inspirado en plasticidad sinaptica de corto plazo. El autor publica una ablacion causal (`zero_stp=True`) manteniendo intactas las tres capas de atencion CA3: la perplejidad empeora 17,5x en FineWeb-Edu (559,94 frente a 31,96), 19,3x en FineMath-4plus (223,11 frente a 11,58) y 17,7x en WikiText-2 (989,46 frente a 56,04). Esta dependencia casi se duplica al pasar de 1.000 M a 3.000 M de tokens (de 9,4x a 17,5x en FineWeb-Edu), lo que sugiere que el modelo aprovecha cada vez mas el mecanismo de plasticidad a medida que escala el entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modelado de lenguaje con perplejidad competitiva para su escala (31,96 en FineWeb-Edu Val, 11,58 en FineMath-4plus Val, 56,04 en WikiText-2 Test).
- Razonamiento basico y conocimiento comun de nivel 50 M: PIQA 59,79 %, ARC-Easy 45,92 %, SciQ con soporte 68,20 %.
- Aritmetica y matematicas de dominio acotado: en la comparativa controlada de 104,9 M de tokens, el hibrido 9:3 obtiene 92/120 (76,67 %) en matematicas de 8 dominios no vistas, frente a 84/120 (70,00 %) de un transformer Llama de 12 capas con parametros equivalentes (±0,023 %) y la misma perplejidad en matematicas (1,249).
- Cache KV reducida (6,75 KB/token en BF16), ventajosa para secuencias largas y despliegue con poca memoria.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso explicito, vision, audio ni modo de pensamiento (etiquetas think) en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion de arquitecturas hibridas atencion/SSM: el modelo sirve como banco de pruebas reproducible de 50 M de parametros para comparar mecanismos de estado recurrente O(1) frente a atencion completa, con codigo Triton y scripts de evaluacion incluidos en el repositorio.
- Validacion de mecanismos de plasticidad a corto plazo: la ablacion causal publicada (`zero_stp=True`) permite reproducir el analisis de contribucion de las capas STP y estudiar como escala la dependencia del mecanismo con el numero de tokens de entrenamiento.
- Prototipado de inferencia con cache KV minima: con 6,75 KB/token en BF16, es adecuado para experimentos de generacion sobre secuencias largas en GPUs de consumo o en entornos ROCm donde la memoria es el cuello de botella.
- Educacion y demostracion de entrenamiento de bajo presupuesto: el modelo documenta un entrenamiento completo de 3.000 M de tokens en una unica GPU AMD de 16 GB en menos de 30 horas, util como referencia para cursos y talleres de entrenamiento eficiente.
- Evaluacion comparativa de arquitecturas a escala pequena: la comparativa controlada del autor (hibrido 9:3 frente a transformer Llama de 12 capas con 104,9 M de tokens) sirve como plantilla metodologica para comparaciones con parametros igualados.
- Generacion de texto en ingles para tareas de continuacion y puntuacion de secuencias: el modelo puede usarse en pipelines de evaluacion de perplejidad o como baseline en tareas de eleccion multiple (PIQA, ARC, SciQ) mediante scoring de sufijos al estilo lm-eval.
- Desarrollo de kernels Triton para ROCm/CUDA: el repositorio incluye kernels personalizados que pueden reutilizarse o extenderse para otros modelos recurrentes en hardware AMD.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split completo, sin submuestreo, comparando el checkpoint de 1.000 M de tokens con el de 3.000 M:

| Benchmark | Split | 1.00B | 3.00B | Notas |
|---|---:|---:|---:|---|
| FineWeb-Edu Val PPL | 524K tokens | 36,01 | 31,96 | Lesion STP: 559,94 (17,5x peor) |
| FineMath-4plus Val PPL | 262K tokens | 13,03 | 11,58 | Lesion STP: 223,11 (19,3x peor) |
| WikiText-2 Test PPL | 305K tokens | 63,99 | 56,04 | Lesion STP: 989,46 (17,7x peor) |
| PIQA | 1.838 | 58,22 % | 59,79 % | 59,63 % acc_norm (supera Pythia-70M 59,5 %) |
| ARC-Easy | 2.376 | 44,49 % | 45,92 % | 43,73 % acc_norm (supera Pythia-160M 43,2 % y GPT-2 44,2 %) |
| ARC-Challenge | 1.172 | 23,38 % | 23,55 % norm | 18,34 % acc (cerca del azar a 50 M) |
| SciQ (con soporte) | 1.000 | 65,90 % | 68,20 % | 67,70 % acc_norm (supera Pythia-70M 60,1 %) |
| SciQ (sin soporte) | 1.000 | 48,20 % | 48,40 % | 51,70 % acc_norm |
| HellaSwag | 10.042 | 26,84 % | 27,35 % | 27,34 % acc_norm (split completo sin barajar) |
| OpenBookQA | 500 | 24,20 % | 24,80 % norm | 15,00 % acc |
| BoolQ | 3.270 | 48,01 % | 49,11 % | Cerca del 50 % esperado a 50 M |
| WinoGrande (xl) | 1.267 | 51,54 % | 50,83 % | Scoring exacto de sufijos lm-eval |
| LAMBADA-OpenAI | 5.153 | 16,34 % | 21,73 % | 1.120/5.153 exactos, last_ppl=108,5, +5,39 % |

Comparativa controlada de arquitectura (50,38 M de parametros, 104,9 M de tokens, ±0,023 % de parametros):

| Arquitectura | Cache KV | Matematicas 8 dominios no vistas |
|---|---:|---:|
| Transformer Llama de 12 capas | 27,0 KB/token | 84/120 (70,00 %) |
| BioBrain-Hybrid 9:3 | 6,75 KB/token (4x menor) | 92/120 (76,67 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,2 GB, por lo que los pesos en BF16 ocupan aproximadamente 0,1 GB (50,37 M de parametros x 2 bytes); la cache KV anade 6,75 KB por token en BF16, de modo que incluso 32K tokens de contexto anaden unos 216 MB. La inferencia completa cabe con holgura en cualquier GPU con 1 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU moderna de consumo o profesional es suficiente; el autor entreno en una AMD Radeon RX 9060 XT de 16 GB con ROCm. Para inferencia, una RTX 3060, RTX 4060, RTX 4090 o una A100/H100 estan sobredimensionadas para el modelo, pero son validas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual (y tambien en CPU).
- Opciones de despliegue: el autor proporciona scripts propios (`scripts/infer.py`, `scripts/eval_benchmarks.py`) y kernels Triton para ROCm y CUDA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; al ser una arquitectura hibrida con capas STP personalizadas, la integracion en motores genericos requeriria implementar dichas capas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BioBrain-Hybrid-50M-3B | 50,37 M | No disponible | Apache-2.0 | Hugging Face + GitHub | Hibrido 9 STP + 3 atencion, cache KV 6,75 KB/token, 3.000 M tokens |
| Pythia-70M | 70 M | 2.048 (configuracion estandar de la familia) | Apache-2.0 | Hugging Face | Transformer estandar; BioBrain supera en PIQA (59,79 % vs 59,5 %) y SciQ con soporte (68,20 % vs 60,1 %) |
| Pythia-160M | 160 M | 2.048 (configuracion estandar de la familia) | Apache-2.0 | Hugging Face | Transformer estandar; BioBrain supera en ARC-Easy (45,92 % vs 43,2 %) con menos de un tercio de parametros |
| GPT-2 (124M) | 124 M | 1.024 | MIT | Hugging Face | Transformer estandar; BioBrain supera en ARC-Easy (45,92 % vs 44,2 %) |
| BioBrain-Hybrid-50M-1B | 50,37 M | No disponible | Apache-2.0 | Hugging Face | Checkpoint intermedio de la misma arquitectura con 1.000 M de tokens; el de 3.000 M mejora todos los benchmarks publicados |

Nota: las cifras de contexto de Pythia y GPT-2 corresponden a la configuracion estandar conocida de esos modelos; no se han verificado en la informacion proporcionada para esta ficha.

## Limitaciones y advertencias

- Escala muy reducida: con 50,37 M de parametros, los resultados en tareas de conocimiento (ARC-Challenge 23,55 %, BoolQ 49,11 %, WinoGrande 50,83 %) estan cerca del azar; no es adecuado para tareas que requieran razonamiento complejo o conocimiento factual.
- Solo ingles: la model card declara unicamente el idioma en; no hay soporte multilingue documentado.
- Riesgo de alucinacion alto: al ser un modelo base de 50 M sin ajuste por instrucciones documentado, no sigue instrucciones de forma fiable y puede generar continuaciones incoherentes o factualmente incorrectas.
- Longitud de contexto no documentada: no se especifica la ventana de contexto soportada, lo que dificulta planificar despliegues con secuencias largas.
- Dependencia critica de las capas STP: la ablacion muestra que desactivar STP degrada la perplejidad entre 17,5x y 19,3x; cualquier reimplementacion o conversion que no reproduzca fielmente el mecanismo de plasticidad y la compuerta de vesiculas invalidara el rendimiento.
- Compatibilidad de despliegue limitada: al no documentarse soporte en vLLM, llama.cpp, Ollama o TGI, la integracion en produccion exige usar los scripts del autor o portar las capas STP y los kernels Triton.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el modelo se distribuye sin garantias y sin filtros de seguridad documentados.
- Sin datos de cuantizacion: no se documentan formatos GGUF, GPTQ ni AWQ; la cuantizacion en produccion requeriria validacion propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batteryphil/BioBrain-Hybrid-50M-3B
- Checkpoint de la etapa 1 (1.000 M de tokens): https://huggingface.co/batteryphil/BioBrain-Hybrid-50M-1B
- Repositorio de codigo, kernels Triton, hoja de ruta de escalado y kit de subvencion: https://github.com/batteryphil/biobrain-hybrid
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset SmolLM Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
