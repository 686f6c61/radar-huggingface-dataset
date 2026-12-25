# mradermacher/Muse-Glimmer-1.5-30B-Unbound-i1-GGUF

## Resumen
Muse-Glimmer-1.5-30B-Unbound-i1-GGUF es una recuartización en formato GGUF del modelo Muse-Glimmer-1.5-30B-Unbound, publicada por el usuario de Hugging Face mradermacher. El repositorio contiene un conjunto de cuantizaciones con calibración por matriz de importancia (imatrix) generadas con herramientas de conversión de llama.cpp a partir de los pesos originales en formato Hugging Face. El modelo base pertenece a la familia Muse-Glimmer 1.5, con aproximadamente 27,85 mil millones de parámetros según los metadatos del Hub.

El propósito de esta publicación es facilitar la ejecución local del modelo en hardware con VRAM limitada, ofreciendo cuantizaciones desde Q2_K hasta Q6_K y variantes IQ1/IQ2/IQ3/IQ4. El repositorio ocupa 10,7 GB e incluye etiquetas que indican compatibilidad con endpoints conversacionales y uso de imatrix.

No se dispone de información detallada sobre la arquitectura interna, los datos de entrenamiento ni los idiomas soportados más allá de lo que indican los metadatos del Hub. Esta ficha se centra en lo que el repositorio GGUF aporta y en las advertencias derivadas de la falta de documentación.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, inferido por el formato GGUF y el pipeline conversacional) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible (ni el repositorio ni la model card la especifican; debe consultarse la del modelo base) |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp con imatrix) |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B-Unbound. Por el formato de publicación (GGUF, etiqueta `conversational`, `endpoints_compatible`) se puede inferir que se trata de un modelo de lenguaje autoregresivo de tipo transformer con unos 27,85 mil millones de parámetros orientado a conversación, pero no hay documentación que confirme la arquitectura exacta, el número de capas, la dimensión oculta ni si incorpora mecanismos híbridos.

Tampoco se conocen los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones técnicas del modelo base. La única información técnica disponible del proceso es que las cuantizaciones se han obtenido mediante conversión desde formato Hugging Face (`convert_type: hf`) con cuantización de tensores (`output_tensor_quantised: 1`, `quantize_version: 2`) y calibración por imatrix, lo que suele mejorar la calidad de cuantizaciones de baja precisión (especialmente IQ2/IQ3) frente a la cuantización sin calibración.

## Capacidades
- Generación de texto conversacional en formato GGUF, explícitamente etiquetado como `conversational`.
- Compatible con endpoints de inferencia (`endpoints_compatible`), lo que sugiere soporte para chat multi-turno mediante plantillas estándar.
- Soporte de cuantizaciones múltiples para adaptar el modelo a distintos presupuestos de VRAM.
- Capacidad multilingüe: no disponible.
- Capacidad de razonamiento, código, matemáticas o tool calling: no disponible documentada.
- Capacidad de visión, audio o modo de pensamiento: no disponible.

## Casos de uso
- Despliegue local en equipos con 24 GB de VRAM: usar cuantizaciones Q3_K_M o Q4_K_M para ejecutar el modelo en una RTX 4090 o A6000 con llama.cpp y obtener respuestas conversacionales sin conexión a la nube.
- Servidor de inferencia en CPU: con cuantizaciones Q2_K o IQ2_XXS el modelo puede ejecutarse en servidores sin GPU, útil para prototipado o entornos air-gapped.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de 20 variantes que permiten medir el impacto de la precisión en la calidad de respuestas sobre el mismo modelo base.
- Integración en pipelines de chat mediante endpoints compatibles con OpenAI: el tag `endpoints_compatible` facilita conectarlo a clientes que hablan el protocolo estándar en servidores internos.
- Aplicaciones de asistente personal offline: al ejecutarse con llama.cpp u Ollama, el modelo puede atender tareas de resumen, redacción y preguntas en local sin enviar datos a terceros.
- Investigación sobre cuantización con imatrix: el conjunto de variantes IQ1–IQ6 permite estudiar la degradación de calidad en modelos de 27,85B parámetros bajo cuantización de bajo bit.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: orientativa según cuantización y 27,85B parámetros. Q2_K/IQ2: ~10-12 GB; Q3_K: ~13-15 GB; Q4_K_M: ~16-18 GB; Q5_K_M: ~20-22 GB; Q6_K: ~23-25 GB. Cifras aproximadas, no oficiales del autor.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) similar; A6000 (48 GB) o A100 (40/80 GB) para cuantizaciones altas y lotes mayores; GPUs de 16 GB pueden ejecutar Q3_K con offloading parcial.
- Caben en consumer GPU: sí, en RTX 4090/3090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB con cuantizaciones Q2/Q3 y posible offloading a CPU.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama-cpp-python, servidores compatibles con endpoints tipo OpenAI; no se garantiza compatibilidad con vLLM o TGI, que suelen requerir safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-i1-GGUF (este) | ~27,85B | no disponible | no disponible | GGUF (múltiples cuantizaciones con imatrix) | Recuantización de mradermacher del modelo base de nokeepai |
| Muse-Glimmer-1.5-30B-Unbound (base) | ~27,85B | no disponible | no disponible | Safetensors (probable) | Modelo original en formato HF |
| Otros modelos similares | no disponible | no disponible | no disponible | no disponible | No hay información para comparar en la documentación disponible |

## Limitaciones y advertencias
- Licencia no especificada ni en el repositorio GGUF ni en la model card mostrada; antes de uso comercial debe verificarse la licencia del modelo base `nokeepai/Muse-Glimmer-1.5-30B-Unbound`.
- Idiomas soportados no documentados; el comportamiento en castellano o en idiomas distintos del inglés no está garantizado.
- Longitud de contexto no indicada; no se puede asumir una ventana concreta sin consultar la documentación del modelo base.
- Las cuantizaciones de baja precisión (Q2, IQ1, IQ2) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- Al ser una cuantización generada por un tercero, pueden existir diferencias de calidad respecto al modelo original; conviene validar con pruebas propias.
- Riesgo de alucinación: no documentado específicamente, pero inherente a modelos generativos de este tamaño sin benchmarks públicos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación comunitaria.
- No se garantiza integración con vLLM o TGI, que no consumen GGUF de forma nativa.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Unbound-i1-GGUF
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
