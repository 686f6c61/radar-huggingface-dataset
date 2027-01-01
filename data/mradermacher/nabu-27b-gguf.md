# mradermacher/Nabu-27B-GGUF

## Resumen

Nabu-27B-GGUF es la colección de cuantizaciones en formato GGUF del modelo Nabu-27B, desarrollado originalmente por uncharted-intelligence y cuantizado por mradermacher. El modelo base está especializado en demostración de teoremas en Lean 4 y matemáticas formales, según las etiquetas de la model card (`lean4`, `theorem-proving`, `formal-mathematics`). Con 26.895.998.464 parámetros (aproximadamente 27B), se posiciona como un modelo de gran tamaño orientado a tareas de razonamiento formal.

La relevancia de esta publicación radica en que facilita el despliegue local del modelo mediante cuantizaciones GGUF que van desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB), permitiendo ejecutarlo en hardware de consumo con llama.cpp, Ollama u otras herramientas compatibles. El repositorio ocupa 188,2 GB en total y acumula 1.533 descargas desde su creación el 29 de diciembre de 2026.

La licencia Apache 2.0 y el soporte declarado de `endpoints_compatible` lo hacen apto para integración en pipelines de producción, aunque la model card no detalla arquitectura interna, contexto ni datos de entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas; no hay quants con imatrix/weighted disponibles por el momento) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (derivados de safetensors del modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Nabu-27B (no se especifica si es transformer denso, MoE, híbrido o SSM). Los metadatos del Hub confirman 26.895.998.464 parámetros y el uso de la librería `transformers`, lo que sugiere una implementación estándar compatible con el ecosistema Hugging Face, pero no se aportan detalles sobre número de capas, cabezas de atención, dimensión oculta ni mecanismos de atención.

Tampoco se documentan datos de entrenamiento: no hay información sobre número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas. Las etiquetas `lean4`, `theorem-proving` y `formal-mathematics` indican una especialización declarada en demostración formal de teoremas, pero sin mayor detalle sobre cómo se logró. La cuantización es de tipo estática (quantize_version 2, output_tensor_quantised 1, convert_type hf); el autor indica que no hay cuantizaciones weighted/imatrix disponibles por su parte en el momento de la publicación.

## Capacidades

- Demostración de teoremas en Lean 4, según las etiquetas de la model card.
- Razonamiento matemático formal, orientado a matemáticas verificables.
- Generación de texto conversacional (el tag `conversational` está presente en los metadatos).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con APIs de inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés (`language: en`).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Formalización y verificación de teoremas en Lean 4: el modelo puede asistir en la generación de demostraciones que posteriormente se verifican con el comprobador de Lean 4, reduciendo el tiempo de formalización en proyectos de matemáticas verificadas.
- Docencia e investigación en matemáticas formales: uso como asistente para explorar estrategias de demostración y explicar pasos intermedios en Lean 4, aprovechando su especialización declarada.
- Integración en pipelines de verificación automática: combinado con el comprobador de Lean 4, el modelo puede servir como generador de candidatos de demostración que se filtran automáticamente por validez, útil en sistemas de búsqueda aumentada.
- Traducción de matemáticas informales a formales: convertir enunciados en lenguaje natural (en inglés) a declaraciones y demostraciones formales en Lean 4 para su posterior validación.
- Despliegue local en estaciones de trabajo de investigación: las cuantizaciones Q4_K_S (15,7 GB) y Q4_K_M (16,9 GB) permiten ejecutar el modelo en GPUs de consumo, facilitando experimentos sin depender de infraestructura en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un rango completo de Q2_K a Q8_0, útil para estudiar el impacto de la cuantización en tareas de razonamiento formal antes de fijar una configuración de producción.
- Prototipado de asistentes especializados en lógica y demostración: con licencia Apache 2.0 y formato GGUF, sirve como base para productos o servicios internos de asistencia en verificación formal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF no incluye métricas de MMLU, HumanEval, GSM8K ni de conjuntos específicos de Lean 4 (como miniF2F o ProofNet), y no se han facilitado datos del modelo base uncharted-intelligence/Nabu-27B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,2 GB con Q2_K; 15,7 GB con Q4_K_S; 16,9 GB con Q4_K_M; 19,5 GB con Q5_K_M; 22,2 GB con Q6_K; 28,7 GB con Q8_0. A estas cifras hay que añadir el espacio para el contexto (KV cache), que depende de la longitud de contexto no documentada.
- GPU recomendadas: no disponible en la información proporcionada para el modelo base; por tamaño de pesos, una RTX 4090 (24 GB) puede ejecutar hasta Q6_K con contexto moderado, y una RTX 3090 (24 GB) ofrece margen similar. Para Q8_0 se requiere una GPU de 32 GB o superior (por ejemplo, A100 40 GB, H100 o RTX 5090/A6000 según disponibilidad).
- Cabe en GPU de consumo: sí, en configuraciones como RTX 4090/3090 (24 GB) con cuantizaciones Q2_K a Q6_K; cuantizaciones inferiores a 12 GB podrían caber en GPUs de 12-16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), endpoints compatibles según el tag `endpoints_compatible`; vLLM y TGI no se mencionan en la información disponible para GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada (ni de otros modelos especializados en Lean 4 ni de modelos de ~27B con los que contrastar). Los datos de rendimiento del propio Nabu-27B tampoco están disponibles, por lo que no es posible establecer una comparativa fundamentada.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nabu-27B-GGUF | ~27B | no disponible | apache-2.0 | GGUF | Hugging Face (mradermacher) |
| uncharted-intelligence/Nabu-27B | ~27B | no disponible | apache-2.0 (según metadatos del repo GGUF) | safetensors (inferido) | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta; en tareas de demostración formal el riesgo principal es generar pasos inválidos o lemas inexistentes, por lo que se recomienda validar siempre con el comprobador de Lean 4.
- Limitaciones de contexto o idioma: el modelo está declarado únicamente en inglés (`language: en`), sin soporte multilingüe documentado. La longitud de contexto no está disponible, lo que dificulta planificar despliegues con prompts largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base uncharted-intelligence/Nabu-27B por si difiere.
- Caveats de producción: no hay cuantizaciones weighted/imatrix disponibles por parte de mradermacher en el momento de la publicación; el autor sugiere solicitarlas mediante Community Discussion. La cuantización Q3_K_M está marcada como "lower quality". No se han publicado benchmarks, por lo que el impacto de la cuantización en tareas de Lean 4 debe evaluarse empíricamente.
- La model card del GGUF remite a los README de TheBloke para uso de GGUF y a un gist de Artefact2 sobre calidad de cuantizaciones; no incluye guía de prompt ni formatos de chat específicos.
- El tamaño del repositorio (188,2 GB) implica descargas grandes si se quieren todas las cuantizaciones; conviene seleccionar solo la variante necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nabu-27B-GGUF
- Modelo base: https://huggingface.co/uncharted-intelligence/Nabu-27B
- Página de descargas del autor: https://hf.tst.eu/model#Nabu-27B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia de TheBloke sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas de Artefact2 sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafo de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Perfil del colaborador nicoboss: https://huggingface.co/nicoboss
- Empresa del autor: https://www.nethype.de/
