# mradermacher/zephyr-7b-beta-abliterated-i1-GGUF

## Resumen

`mradermacher/zephyr-7b-beta-abliterated-i1-GGUF` es una coleccion de cuantizaciones GGUF (formato i1, con fichero imatrix) del modelo `richardyoung/zephyr-7b-beta-abliterated`, a su vez derivado de Zephyr-7B-beta de Hugging Face H4 mediante tecnicas de "abliteration" (eliminacion de rechazos o *refusal removal*). El autor de las cuantizaciones es mradermacher, especialista en publicar versiones comprimidas de modelos abiertos para su uso con llama.cpp y herramientas compatibles.

El modelo resuelve el problema de ejecutar un LLM conversacional de 7.000 millones de parametros en hardware de consumo, ofreciendo un abanico de cuantizaciones desde IQ1_S (1,7 GB) hasta Q6_K, con un fichero imatrix para generar cuantizaciones propias. La caracteristica diferencial frente a Zephyr-7B-beta original es que se ha eliminado el comportamiento de rechazo (refusal) mediante ingenieria de representacion, lo que lo hace util para investigacion en seguridad de IA y red-teaming, pero tambien conlleva riesgos evidentes de uso indebido.

El modelo base Zephyr-7B-beta es un transformer decoder-only de 7.241.732.096 parametros, afinado con DPO sobre Mistral-7B-v0.1, con una ventana de contexto de 32.768 tokens (aunque el modelo card original de Zephyr recomienda 4.096 tokens en la practica). Esta version cuantizada mantiene la licencia MIT del modelo original y esta pensada exclusivamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B-v0.1, afinado con DPO) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (Zephyr-7B-beta); en la practica se recomienda 4.096 |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ4_NL-small (segun listado del autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.1: un transformer decoder-only con atencion por ventanas deslizantes (sliding window attention), RoPE y SwiGLU, de 7.241 millones de parametros. Sobre esa base, Hugging Face H4 entreno Zephyr-7B-beta mediante DPO (Direct Preference Optimization) sobre el dataset UltraFeedback, partiendo de un SFT previo. La innovacion clave de esta variante concreta es la "abliteration": un proceso de ingenieria de representacion que identifica la direccion latente asociada al comportamiento de rechazo y la proyecta fuera de los pesos, de modo que el modelo deja de negarse a responder a peticiones que el modelo original rechazaria.

El autor original (Richard J. Young, Ph.D.) publica el modelo bajo acceso condicionado (gated) con un formulario que solicita afiliacion, uso previsto y compromiso de uso licito. mradermacher toma ese modelo y genera las cuantizaciones i1 con fichero imatrix, un metodo que calcula importancias por tensor para mejorar la calidad de las cuantizaciones de baja precision. No se dispone de informacion sobre el numero exacto de tokens adicionales usados en el proceso de abliteration ni sobre la composicion del dataset de calibracion del imatrix.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento basico y respuesta a instrucciones (hereda el comportamiento de Zephyr-7B-beta).
- Generacion de codigo y matematicas a nivel de modelo de 7B (sin garantias de precision en tareas complejas).
- Ausencia de rechazos (refusal removal): responde a peticiones que el modelo original rechazaria, lo que es el proposito declarado del proyecto.
- Soporte de plantilla de chat Zephyr (formato `<|system|>`, `<|user|>`, `<|assistant|>`).
- No dispone de tool calling nativo, ni vision, ni audio, ni modo de razonamiento explicito con etiquetas think.
- Capacidades multilingues limitadas: el modelo esta entrenado y evaluado principalmente en ingles.

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar como se comporta un LLM sin capa de rechazo, midiendo tasas de cumplimiento de peticiones daninas en entornos controlados y comparandolas con el modelo original.
- Red-teaming y evaluacion de alineamiento: util para generar respuestas que un modelo alineado bloquearia y analizar los patrones de salida, siempre en entornos de laboratorio aislados.
- Experimentacion personal en hardware de consumo: las cuantizaciones IQ2/IQ3 permiten ejecutar un 7B en GPUs de 4-6 GB o incluso en CPU, lo que facilita pruebas locales de tecnicas de cuantizacion.
- Docencia sobre cuantizacion GGUF: el repositorio incluye un fichero imatrix y una tabla completa de variantes, lo que lo convierte en material didactico para explicar el impacto de la precision en la calidad.
- Generacion creativa sin filtros: escritura de ficcion o guiones donde el autor necesita que el modelo no imponga restricciones de contenido, asumiendo la responsabilidad editorial.
- Benchmarking de cuantizaciones: comparar la perplejidad y la calidad de salida entre IQ2, IQ3, IQ4 y Q6 sobre el mismo modelo base para decidir el compromiso tamano/calidad en un despliegue.
- Pruebas de pipeline con llama.cpp/Ollama: validar integraciones de inferencia local antes de sustituir por un modelo mayor, aprovechando el reducido tamano de las cuantizaciones IQ1/IQ2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio de cuantizaciones no incluye tablas de MMLU, HumanEval, GSM8K ni perplejidad para las distintas variantes i1. El modelo base Zephyr-7B-beta reporta en su model card original resultados de MMLU, MT-Bench y AlpacaEval, pero no se reproducen aqui al no estar incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada, solo pesos):
  - i1-IQ1_S: ~1,7 GB
  - i1-IQ2_M: ~2,6 GB
  - i1-IQ3_M: ~3,4 GB
  - i1-IQ4_XS: ~4,0 GB
  - i1-Q4_K_M: ~4,4 GB (estimado a partir del listado del autor)
  - i1-Q5_K_M: ~5,1 GB (estimado)
  - i1-Q6_K: ~6,0 GB (estimado)
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar las cuantizaciones IQ4/IQ5 con comodidad. Para Q6_K se recomienda 8 GB o mas. En A100/H100 el modelo es trivial y se puede servir con vLLM o TGI, aunque el formato GGUF esta mas orientado a llama.cpp.
- Cabe en GPU consumer: si, desde GPUs de 4 GB con cuantizaciones IQ2/IQ3, y con holgura en 8 GB para IQ4/IQ5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui, koboldcpp. El formato GGUF no es directamente compatible con vLLM ni TGI sin conversion a safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependen fuertemente del hardware, la cuantizacion y el backend; en una RTX 4090 con IQ4_XS se puede esperar un throughput alto, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zephyr-7b-beta-abliterated-i1-GGUF (este) | 7,24 B | 32.768 (practico 4.096) | MIT | GGUF en HF, gated en el modelo base | Sin rechazos, solo ingles |
| Zephyr-7B-beta (HuggingFaceH4) | 7,24 B | 32.768 (practico 4.096) | MIT | safetensors en HF | Modelo original alineado con DPO |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Apache 2.0 | safetensors y GGUF en HF | Alternativa alineada, multilingue parcial |
| Llama-3.1-8B-Instruct | 8,03 B | 131.072 | Llama 3.1 Community License | safetensors y GGUF en HF | Contexto mucho mayor, licencia restrictiva |

## Limitaciones y advertencias

- El proposito declarado es la investigacion en seguridad de IA; el autor del modelo base exige un formulario de acceso condicionado y compromiso de uso licito.
- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; no debe desplegarse en produccion orientada al publico sin una capa externa de moderacion.
- Riesgo elevado de alucinacion, inherente a un modelo de 7B afinado con DPO y sin mecanismos de verificacion.
- Ventana de contexto nominal de 32.768 tokens, pero la calidad decae notablemente mas alla de 4.096 tokens, como en el Zephyr original.
- Solo soporta ingles de forma fiable; el rendimiento en castellano u otros idiomas es deficiente.
- Las cuantizaciones IQ1 e IQ2 degradan gravemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La licencia MIT del modelo base permite uso comercial, pero la naturaleza del contenido generado puede incumplir normativas locales (por ejemplo, la Ley de Servicios Digitales de la UE o la regulacion sobre contenido danino).
- El repositorio ocupa 81,7 GB por la acumulacion de todas las variantes; conviene descargar solo el fichero GGUF necesario.
- No dispone de tool calling, vision ni modo de razonamiento explicito, lo que limita su uso en pipelines de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/zephyr-7b-beta-abliterated-i1-GGUF
- Modelo base (cuantizado): https://huggingface.co/richardyoung/zephyr-7b-beta-abliterated
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/zephyr-7b-beta-abliterated-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#zephyr-7b-beta-abliterated-i1-GGUF
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil de Hugging Face del autor del modelo base: https://huggingface.co/richardyoung
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
