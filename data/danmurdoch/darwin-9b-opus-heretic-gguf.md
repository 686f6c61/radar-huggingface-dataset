# DanMurdoch/darwin-9b-opus-heretic-GGUF

## Resumen

Darwin-9B-Opus-Heretic-GGUF es una cuantizacion experimental en formato GGUF del modelo FINAL-Bench/Darwin-9B-Opus, publicada por el usuario DanMurdoch. El modelo base pertenece a la familia Darwin, desarrollada por el equipo FINAL-Bench mediante una tecnica de fusion evolutiva guiada por diagnosticos (MRI-Trust-Weighted Evolutionary Merging), un enfoque de escalado del razonamiento sin entrenamiento adicional. La variante "Heretic" aplica una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre el modelo base para reducir sustancialmente su comportamiento de rechazo.

El modelo cuenta con 9.197.093.888 parametros totales, una arquitectura derivada de Qwen 3.5 (etiquetada internamente como qwen35) con 33 capas y una longitud de contexto declarada de 262.144 tokens. Es multimodal (image-text-to-text), incorpora proyeccion visual mediante archivos mmproj y soporta decodificacion especulativa a traves de Multi-Token Prediction (MTP). La licencia declarada es Apache-2.0.

Su relevancia actual radica en tres factores: la ventana de contexto extremadamente larga para un modelo de 9B, el soporte de vision integrado en un unico paquete GGUF manejable en hardware de consumo, y la posibilidad de ejecutarlo en llama.cpp con decodificacion especulativa nativa. No obstante, se trata de un modelo "abliterated" orientado a experimentacion, sin benchmarks comparativos publicados frente a modelos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 3.5 (qwen35), 33 capas, multimodal con proyector visual |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; proyector visual en F16 y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Darwin-9B-Opus procede de una fusion evolutiva de modelos, no de un entrenamiento desde cero. Segun la referencia citada (Darwin Family: MRI-Trust-Weighted Evolutionary Merging for Training-Free Scaling of Language-Model Reasoning, 2026), el metodo combina pesos de modelos existentes guiandose por diagnosticos de rendimiento, lo que permite mejorar capacidades de razonamiento sin coste de preentrenamiento. La arquitectura subyacente es un transformer de 33 capas con atencion estandar, derivado de la familia Qwen 3.5, e incluye un proyector visual para entrada de imagenes y una cabeza MTP (nextn_predict_layers = 1) que habilita decodificacion especulativa.

La variante Heretic aplica Arbitrary-Rank Ablation entre las capas 11 y 28, con pesos de preservacion de comportamiento correcto de 0,8610, de direccionamiento del comportamiento no deseado de 0,0804 y de sobrecorreccion relativa de 0,9554, usando 11 vecinos. El resultado declarado es una tasa de rechazo de 3 sobre 100 y una divergencia KL de 0,0571 respecto al modelo original. Las cuantizaciones se generaron con llama.cpp a partir de BF16, usando una matriz de calibracion imatrix derivada del dataset calibration_datav5.txt de Bartowski. No se detalla la composicion exacta del dataset de entrenamiento del modelo base ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento (chain-of-thought), segun las etiquetas del repositorio.
- Generacion de codigo: los benchmarks HumanEval y MBPP reportados indican competencia en programacion.
- Vision: entrada image-text-to-text mediante el proyector mmproj incluido en el repositorio.
- Contexto largo: hasta 262.144 tokens declarados, adecuado para documentos extensos o conversaciones prolongadas.
- Decodificacion especulativa mediante MTP, con soporte en llama.cpp (--spec-type draft-mtp).
- Comportamiento de rechazo reducido (tasa 3/100), orientado a experimentacion sin restricciones de seguridad convencionales.
- Soporte multilingue limitado al ingles segun la model card.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos: con 262.144 tokens de contexto, el modelo puede procesar informes, expedientes o bases de codigo completas en una sola pasada sin fragmentacion, util para resumen y extraccion de entidades.
- Asistencia de programacion local: sus resultados en HumanEval (88,41%) y MBPP (71,80%) lo hacen viable para autocompletado y generacion de funciones en entornos de desarrollo sin conexion, ejecutado con llama.cpp.
- Procesamiento de imagenes en local: gracias al proyector visual mmproj, puede describir capturas, diagramas o documentos escaneados en flujos de digitalizacion sin enviar datos a servicios externos.
- Investigacion sobre alineacion y seguridad: la variante abliterated con tasa de rechazo medida (3/100) y KL de 0,0571 sirve como objeto de estudio para analizar el efecto de la ablacion en el comportamiento del modelo.
- Experimentacion con decodificacion especulativa: la cabeza MTP permite medir aceleraciones de inferencia en llama.cpp con draft-mtp, util para estudiar tecnicas de optimizacion.
- Prototipado de asistentes conversacionales en ingles: su tamano de 9B y las cuantizaciones Q4_K_M (5,5 GB) permiten desplegar un chatbot funcional en una GPU de consumo para pruebas de producto.
- Evaluacion comparativa de tecnicas de fusion: al derivar de una fusion evolutiva, sirve para reproducir y contrastar los resultados del paper de la familia Darwin en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados con EvalScope):

| Dataset | Metrica | Muestras | Puntuacion |
|---|---|---:|---:|
| HumanEval | score | 164 | 88,41% |
| IFEval | score | 541 | 69,13% |
| MBPP | score | 500 | 71,80% |
| TruthfulQA | score | 817 | 66,10% |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,5 GB con Q4_K_M, ~7,1 GB con Q6_K, ~9,2 GB con Q8_0 y ~18 GB con BF16, mas el proyector visual (~876 MB en F16 o ~596 MB en Q8_0).
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o superiores para las cuantizaciones altas; A100 o H100 si se busca maximo throughput o contexto completo de 262.144 tokens.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M; 12 GB o mas para Q6_K; 16 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (llama-server) es el soportado explicitamente; tambien puede usarse con Ollama u otros frontends compatibles con GGUF, aunque no se documentan en la model card.
- Latencia y throughput: no disponible en la informacion proporcionada; la decodificacion especulativa con MTP puede reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de transformers multimodales de ~9B con contexto muy largo, pero no se han facilitado resultados de benchmarks frente a alternativas como Qwen 2.5 VL 7B, Llama 3.2 11B Vision o Gemma 3 12B, por lo que la comparacion cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Datos comparativos |
|---|---|---|---|---|
| Darwin-9B-Opus-Heretic | ~9,2B | 262.144 | Apache-2.0 | HumanEval 88,41%, IFEval 69,13%, MBPP 71,80%, TruthfulQA 66,10% |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo se ha reducido deliberadamente (3/100), por lo que puede generar contenido que modelos convencionales bloquearian. No es adecuado para despliegues de produccion sin filtros adicionales.
- Riesgo de alucinacion: la model card advierte explicitamente que todos los LLM pueden producir resultados incorrectos con gran confianza; TruthfulQA de 66,10% indica margen de mejora.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Licencia: el modelo base declara Apache-2.0, pero la herramienta Heretic usada para la ablacion es AGPL-3.0, lo que puede plantear dudas sobre la cadena de licencias si se redistribuye o modifica.
- Contexto: aunque se declaran 262.144 tokens, el rendimiento real en contextos muy largos no se ha validado con benchmarks publicados.
- Tool calling y agentes: no documentados, por lo que no deberia asumirse su funcionamiento en pipelines de agentes sin pruebas previas.
- Naturaleza experimental: el autor lo describe como cuantizaciones experimentales, sin garantias de estabilidad ni mantenimiento.
- IFEval de 69,13% sugiere que el seguimiento de instrucciones estrictas puede ser irregular en tareas complejas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DanMurdoch/darwin-9b-opus-heretic-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Paper de la familia Darwin: https://huggingface.co/papers/2605.14386
- Heretic (proyecto): https://heretic-project.org/
- Heretic (repositorio): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de decodificacion especulativa en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Guia de gguf_dump.py: https://github.com/ggml-org/llama.cpp/blob/master/gguf-py/README.md
- EvalScope: https://modelscope.github.io/evalscope/
- Benchmark HumanEval en EvalScope: https://evalscope.readthedocs.io/en/latest/benchmarks/humaneval.html
- Benchmark IFEval en EvalScope: https://evalscope.readthedocs.io/en/latest/benchmarks/ifeval.html
- Benchmark MBPP en EvalScope: https://evalscope.readthedocs.io/en/latest/benchmarks/mbpp.html
- Benchmark TruthfulQA en EvalScope: https://evalscope.readthedocs.io/en/latest/benchmarks/truthful_qa.html
- Dataset de calibracion de Bartowski: https://huggingface.co/bartowski
