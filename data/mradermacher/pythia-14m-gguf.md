# mradermacher/pythia-14m-GGUF

## Resumen

`mradermacher/pythia-14m-GGUF` es un repositorio de cuantizaciones en formato GGUF del modelo `EleutherAI/pythia-14m-deduped`, un transformer causal de 14 millones de parámetros publicado por EleutherAI dentro de la familia Pythia. El autor de la cuantización es mradermacher, que redistribuye los pesos del modelo base en múltiples niveles de precisión (desde Q2_K hasta f16) para su uso con llama.cpp y herramientas compatibles.

El modelo original pertenece a la suite Pythia, pensada como material de investigación sobre escalado de modelos de lenguaje y dinámicas de entrenamiento. Con 14 millones de parámetros y un contexto original de 2048 tokens, no está concebido para tareas de producción, sino como una pieza ligera y reproducible para experimentos, validación de pipelines de cuantización, pruebas de integración y docencia.

Su relevancia actual es práctica: al ser un GGUF de apenas ~0,1 GB por archivo, permite verificar flujos completos de descarga, carga y generación en entornos muy limitados (CPU, Raspberry Pi, contenedores pequeños) sin consumir recursos significativos, y sirve como banco de pruebas para comparar calidades entre cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Pythia, estilo GPT-NeoX) |
| Parametros totales | 14.067.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (modelo base Pythia) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, IQ4_XS, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo base `EleutherAI/pythia-14m-deduped` es un transformer causal autoregresivo de la familia Pythia, derivado de la arquitectura GPT-NeoX. Con 14 millones de parámetros, es el eslabón más pequeño de la suite Pythia, que abarca desde 14M hasta 12B de parámetros. La variante "deduped" se entrenó sobre una versión deduplicada del dataset The Pile (EleutherAI/pile), lo que reduce la memorización de texto repetido y mejora la generalización respecto a la versión estándar. No se dispone en la información proporcionada de datos concretos sobre número de tokens de entrenamiento, composición exacta del dataset ni si hubo fases de RLHF o DPO; la suite Pythia original se entrenó como modelo base sin ajuste por instrucciones.

La cuantización GGUF realizada por mradermacher aplica cuantización estática de tensores (quantize_version 2, output_tensor_quantised 1, convert_type hf) sobre los pesos del modelo base. Se ofrecen variantes estándar K-quants e IQ-quants; el autor indica que los IQ-quants suelen ser preferibles a cuantizaciones no-IQ de tamaño similar. Existe además un repositorio hermano con cuantizaciones ponderadas/imatrix (`pythia-14m-i1-GGUF`) de mayor calidad. No se documenta en esta ficha ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva en inglés (modelo base, sin ajuste por instrucciones).
- Continuación de prompts y modelado de lenguaje de propósito general.
- Capacidad muy limitada de razonamiento, código y matemáticas, acorde a sus 14M de parámetros.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Multilingüe: no; únicamente inglés según la model card.
- No dispone de modo thinking, visión ni audio.
- Uso principal como modelo de referencia y banco de pruebas para pipelines GGUF.

## Casos de uso

- Validación de pipelines de cuantización GGUF: permite comprobar de extremo a extremo la descarga, conversión, carga y generación con llama.cpp antes de aplicar el mismo flujo a modelos mayores, gracias a su tamaño de ~0,1 GB por archivo.
- Pruebas de integración en CI/CD: al caber en contenedores mínimos y arrancar en segundos, sirve para tests de humo de servidores de inferencia (llama.cpp server, Ollama) sin coste de recursos.
- Docencia y demostraciones: ilustra de forma tangible el funcionamiento de un transformer causal y el efecto de la cuantización sobre la perplejidad, comparando variantes Q2_K, Q4_K_M y Q8_0.
- Despliegue en dispositivos muy limitados: puede ejecutarse en CPU, Raspberry Pi o entornos sin GPU para experimentos de generación de texto en inglés con latencia baja por el reducido número de parámetros.
- Investigación sobre escalado: reproduce experimentos de la suite Pythia sobre dinámicas de entrenamiento y comparación entre tamaños (14M frente a 70M, 160M, etc.) en un entorno de recursos mínimos.
- Benchmarking de cuantizaciones: el autor proporciona un gráfico comparativo de perplejidad entre tipos de cuantización, y este modelo permite replicar dichas comparativas localmente con coste despreciable.
- Base para fine-tuning experimental: su tamaño permite ajustar el modelo completo en una GPU consumer para estudiar técnicas de ajuste o destilación sobre un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye un gráfico comparativo de perplejidad entre tipos de cuantización (referenciado como `quantpplgraph.png`) y un enlace a notas de Artefact2 sobre calidad de cuantizaciones, sin cifras concretas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en todas las cuantizaciones; los archivos GGUF ocupan ~0,1 GB (Q2_K a f16 según la tabla del autor, redondeada a 0,1 GB), por lo que la memoria real necesaria es mínima.
- GPU recomendadas: cualquier GPU, incluidas integradas; no requiere A100, H100 ni RTX 4090. Funciona igualmente en CPU.
- Cabe en cualquier GPU consumer, incluso en tarjetas con 2-4 GB de VRAM, y en dispositivos como Raspberry Pi.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio también declara compatibilidad con transformers para el modelo base.
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño (14M parámetros) se espera generación muy rápida incluso en CPU, pero no hay cifras documentadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| mradermacher/pythia-14m-GGUF | 14M | 2048 | en | Apache 2.0 | GGUF | Cuantizaciones del modelo base Pythia 14M deduped |
| EleutherAI/pythia-14m-deduped | 14M | 2048 | en | Apache 2.0 | safetensors/PyTorch | Modelo base original, sin cuantizar |
| mradermacher/pythia-14m-i1-GGUF | 14M | 2048 | en | Apache 2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas/imatrix de mayor calidad |
| EleutherAI/pythia-70m-deduped | 70M | 2048 | en | Apache 2.0 | safetensors/PyTorch | Siguiente escalón de la suite Pythia, mayor capacidad |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre The Pile, el modelo hereda los sesgos del corpus; no se documentan análisis específicos de sesgo en la información disponible.
- Riesgo de alucinación: alto en términos relativos, ya que es un modelo base de 14M parámetros sin ajuste por instrucciones; no debe usarse para generar contenido factual sin verificación.
- Limitaciones de contexto e idioma: contexto de 2048 tokens y soporte únicamente de inglés; no hay capacidades multilingües documentadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base es de investigación y su calidad no es apta para producción real.
- Caveats para producción: es un modelo base sin alineación ni instrucciones; no soporta tool calling ni agentes; su tamaño de 14M limita severamente la coherencia y el conocimiento factual. Las cuantizaciones de menor precisión (Q2_K, Q3_K) degradan aún más la calidad; el autor recomienda Q4_K_S/Q4_K_M como equilibrio rápido y Q8_0/f16 como mejor calidad.
- Los archivos GGUF de este repositorio son cuantizaciones estáticas; para mayor calidad pueden usarse las variantes imatrix del repositorio `pythia-14m-i1-GGUF`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/pythia-14m-GGUF
- Modelo base: https://huggingface.co/EleutherAI/pythia-14m-deduped
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/pythia-14m-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#pythia-14m-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
