# mradermacher/hilbert-prover-8b-GGUF

## Resumen

Hilbert-prover-8b es un modelo de lenguaje especializado en demostración automática de teoremas en Lean 4 y verificación formal, desarrollado originalmente por jgalego. Esta ficha cubre la versión cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base parte de una arquitectura transformer de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) y está afinado específicamente sobre el dataset jgalego/hilbert-libraries, orientado a la generación de tácticas y pruebas formales en Lean 4.

La relevancia de esta publicación radica en que los modelos especializados en razonamiento formal suelen distribuirse únicamente en pesos completos (safetensors), lo que limita su uso a entornos con GPUs de gama alta. La disponibilidad de cuantizaciones estáticas GGUF desde Q2_K hasta f16 (16,5 GB) reduce drásticamente la barrera de entrada: la variante Q4_K_M ocupa 5,1 GB y cabe en GPUs de consumo como la RTX 3060 o la RTX 4060, permitiendo experimentar con verificación formal en local.

El modelo está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de investigación. Está orientado exclusivamente al inglés y su ámbito de aplicación es la demostración de teoremas y la verificación formal, no la conversación general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base: jgalego/hilbert-prover-8b) |
| Parametros totales | 8.190.735.360 (8,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de 8,2 mil millones de parámetros afinado sobre el dataset jgalego/hilbert-libraries, un corpus orientado a la demostración de teoremas en Lean 4. La model card del repositorio cuantizado no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles en la información proporcionada. La especialización temática (Lean 4, theorem-proving, formal-verification) sugiere un ajuste fino supervisado sobre pares de enunciados y pruebas formales, aunque la naturaleza exacta del proceso de entrenamiento no se documenta.

La contribución técnica de esta publicación es la cuantización estática del modelo base mediante el pipeline de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrecen doce variantes GGUF con tamaños desde 3,4 GB (Q2_K) hasta 16,5 GB (f16). No se han publicado cuantizaciones ponderadas con imatrix para este modelo según la model card, lo que implica que las variantes IQ disponibles se limitan a IQ4_XS. No se documentan innovaciones arquitectónicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de demostraciones formales en Lean 4: el modelo está especializado en producir tácticas y pruebas que el verificador de Lean 4 puede comprobar.
- Verificación formal: orientado a tareas de formal-verification dentro del ecosistema Lean.
- Generación de texto técnico en inglés dentro del dominio matemático y de demostración.
- Conversacional: la etiqueta "conversational" indica que el modelo acepta formato de diálogo, aunque su especialización es la prueba formal.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá de la propia naturaleza iterativa de la demostración de teoremas.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistencia a matemáticos en la formalización de teoremas: el modelo puede proponer tácticas de Lean 4 a partir de un enunciado formalizado, reduciendo el esfuerzo manual de búsqueda de pruebas en proyectos de formalización matemática.
- Investigación en demostración automática de teoremas: sirve como línea base reproducible para comparar estrategias de búsqueda (BFS, best-first) combinadas con un modelo especializado de 8B parámetros.
- Generación de borradores de pruebas en entornos educativos: estudiantes de lógica o matemáticas discretas pueden usar la variante Q4_K_M (5,1 GB) en una GPU de consumo para obtener sugerencias de tácticas que luego validan con Lean 4.
- Integración en pipelines de CI para verificación de código formal: el modelo puede generar candidatos de prueba que un paso posterior valida automáticamente con el compilador de Lean, descartando los fallidos.
- Aumento de datasets de entrenamiento: generar pares enunciado-prueba candidatos para filtrar posteriormente con Lean 4 y construir corpus de demostraciones verificadas.
- Análisis de bibliotecas Lean existentes: dado que se entrenó sobre jgalego/hilbert-libraries, puede emplearse para explorar y reutilizar lemas de bibliotecas formales, sugiriendo pruebas que invoquen resultados ya demostrados.
- Despliegue en local para investigación con recursos limitados: las variantes Q2_K (3,4 GB) y Q3_K_S (3,9 GB) permiten ejecutar el modelo en GPUs con 6-8 GB de VRAM, facilitando experimentación sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye métricas de rendimiento en Lean 4 (como tasas de éxito en miniF2F o ProofNet) ni comparaciones con otros modelos de demostración.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, con overhead de contexto): Q2_K ~4 GB, Q3_K_S ~4,5 GB, Q4_K_M ~5,5-6 GB, Q5_K_M ~6,5-7 GB, Q6_K ~7,5-8 GB, Q8_0 ~9,5-10 GB, f16 ~17-18 GB.
- GPU recomendadas: para Q4_K_M y Q5_K_M, una RTX 3060 (12 GB) o RTX 4060 Ti (16 GB) es suficiente; para Q8_0, una RTX 4070 Ti Super (16 GB) o RTX 4090 (24 GB); para f16, una A100 40 GB o H100.
- Cabe en GPU de consumo: sí, las variantes Q2_K a Q6_K caben en GPUs con 6-12 GB de VRAM; Q8_0 requiere 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia tipo OpenAI a través de servidores GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| hilbert-prover-8b (esta ficha) | 8,2 B | no disponible | Lean 4 / demostracion formal | Apache 2.0 | GGUF, safetensors |
| Modelos generalistas de 7-8B (p. ej. Llama 3.1 8B, Qwen2.5 7B) | 7-8 B | 8K-128K | Proposito general | licencias variables | GGUF, safetensors |
| Modelos especializados en Lean de mayor tamano | no disponible | no disponible | Demostracion formal | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas especializadas en Lean 4. La comparación con modelos generalistas de 7-8B es únicamente estructural (tamano y formato), no de rendimiento en demostración formal.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un corpus específico de bibliotecas Lean, puede reproducir sesgos de ese corpus.
- Riesgo de alucinación: elevado en el sentido de que puede generar pruebas sintácticamente plausibles pero inválidas; toda salida debe validarse con el verificador de Lean 4 antes de su uso.
- Limitaciones de idioma: el modelo está orientado únicamente al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar tareas que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base jgalego/hilbert-prover-8b y del dataset jgalego/hilbert-libraries para confirmar compatibilidad.
- Caveat para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de las pruebas generadas; para uso serio se recomienda Q4_K_M o superior.
- No se ofrecen cuantizaciones ponderadas con imatrix, lo que puede reducir la calidad relativa de las variantes IQ frente a publicaciones con imatrix.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación del rendimiento de estas cuantizaciones.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/hilbert-prover-8b-GGUF
- Modelo base: https://huggingface.co/jgalego/hilbert-prover-8b
- Dataset de entrenamiento: https://huggingface.co/datasets/jgalego/hilbert-libraries
- Página de descargas del cuantizador: https://hf.tst.eu/model#hilbert-prover-8b-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
