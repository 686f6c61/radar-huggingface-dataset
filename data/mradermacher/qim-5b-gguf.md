# mradermacher/Qim-5B-GGUF

## Resumen

Qim-5B-GGUF es la colección de cuantizaciones en formato GGUF del modelo Qim-5B, un fine-tune de la familia Qwen3 desarrollado por Antinimus y cuantizado por mradermacher. El modelo base cuenta con 4.829.914.624 parámetros (aproximadamente 4,83 mil millones) y está orientado a tareas de generación de código, con especial énfasis en C++ y en la librería de interfaz gráfica Dear ImGui, además de capacidades de razonamiento con modo de pensamiento (etiquetas think).

La relevancia de esta ficha radica en que mradermacher publica una batería completa de cuantizaciones estáticas (desde Q2_K hasta f16) que permiten ejecutar el modelo en hardware de consumo, algo imposible con los pesos originales en precisión completa. El repositorio ocupa 43,5 GB en total y acumula más de 2400 descargas, lo que indica un interés real de la comunidad por variantes ligeras de modelos de código.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y está etiquetado para inglés y ruso. Al tratarse de una cuantización y no de un modelo original, esta ficha describe tanto las características heredadas del modelo base como las particularidades del empaquetado GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3, según etiquetas del autor) |
| Parametros totales | 4.829.914.624 (≈4,83 mil millones) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos originales del modelo base no disponibles en este repo |

## Arquitectura y entrenamiento

El modelo base Qim-5B es un fine-tune (SFT) de la familia Qwen3, según las etiquetas declaradas por el autor (qwen3, sft, fine-tune). La arquitectura es un transformer decoder-only con aproximadamente 4,83 mil millones de parámetros. El autor incluye la etiqueta reasoning y thinking, lo que indica que el modelo conserva el modo de razonamiento extendido característico de Qwen3, con generación de etiquetas think antes de la respuesta final.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de fine-tuning ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas sugieren una especialización en código (code, cpp, dear-imgui), probablemente mediante ajuste supervisado sobre datos de C++ y ejemplos de uso de Dear ImGui. La licencia enlazada corresponde a Qwen3-4B-Instruct-2507, lo que sugiere que el modelo base podría derivar de esa variante, aunque el recuento de parámetros (4,83B) no coincide exactamente con los 4B nominales de Qwen3-4B.

Las cuantizaciones han sido generadas con la herramienta de mradermacher (quantize_version 2, convert_type hf), e incluyen variantes estáticas. El autor indica que las cuantizaciones ponderadas con imatrix están disponibles en un repositorio separado (Qim-5B-i1-GGUF).

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Generación y asistencia en código, con especialización declarada en C++.
- Conocimiento de la librería Dear ImGui para interfaces gráficas inmediatas.
- Razonamiento con modo de pensamiento (etiquetas think) heredado de Qwen3.
- Fine-tune orientado a tareas de programación (SFT).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistencia en desarrollo de C++: el modelo puede generar fragmentos de código idiomático y explicar construcciones del lenguaje, aprovechando su fine-tune específico sobre C++.
- Generación de código de interfaz con Dear ImGui: útil para crear paneles, ventanas y widgets en aplicaciones de escritorio con esta librería, un nicho poco cubierto por modelos generalistas.
- Autocompletado y revisión en editores: al caber en GPU de consumo en cuantización Q4_K_M (3,1 GB), puede desplegarse localmente para sugerencias de código sin enviar datos a la nube.
- Prototipado rápido en entornos con recursos limitados: las cuantizaciones Q2_K (2,1 GB) y Q3_K_S (2,3 GB) permiten ejecución en portátiles modestos o incluso en CPU.
- Traducción y conversación inglés-ruso: el modelo declara soporte para ambos idiomas, útil en documentación técnica o atención a usuarios bilingües.
- Razonamiento paso a paso en tareas de depuración: el modo de pensamiento permite al modelo explicar cadenas de fallos lógicas antes de proponer una corrección.
- Integración en pipelines de CI/CD para revisión de código: mediante llama.cpp o servidores compatibles con la API de OpenAI, puede automatizar comentarios sobre pull requests en C++.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (solo pesos): Q2_K ≈ 2,1 GB; Q3_K_S ≈ 2,3 GB; Q4_K_M ≈ 3,1 GB; Q5_K_M ≈ 3,6 GB; Q6_K ≈ 4,1 GB; Q8_0 ≈ 5,2 GB; f16 ≈ 9,8 GB.
- Añadir entre 1 y 2 GB adicionales para el contexto KV cache según la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con 4 GB o más para Q4_K_M (GTX 1650, RTX 3050, RTX 4060). Para Q8_0 se recomienda 8 GB (RTX 3060 Ti, RTX 4060 Ti). Para f16, 12 GB o más (RTX 3060 12 GB, RTX 4070).
- Cabe en GPU de consumo en todas las cuantizaciones hasta Q8_0; f16 requiere GPU de gama media-alta.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, servidores compatibles con la API de OpenAI (llama-server), y potencialmente vLLM si se convierte a otro formato (no incluido en este repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qim-5B-GGUF | ≈4,83B | no disponible | Apache 2.0 | GGUF | Fine-tune de código C++/Dear ImGui, bilingüe en/ru |
| Qwen3-4B | 4B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base de la familia; capacidades generales |
| Qwen2.5-Coder-7B | 7B | no disponible | Apache 2.0 | safetensors, GGUF | Especializado en código, más parámetros |
| DeepSeek-Coder-6.7B | 6,7B | no disponible | Apache 2.0 (con restricciones) | safetensors, GGUF | Especializado en código, sin foco en Dear ImGui |

La comparativa se basa en categorías generales; no se dispone de resultados de benchmarks que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Al ser una cuantización, las versiones de baja precisión (Q2_K, Q3_K_M) degradan la calidad respecto a f16; el autor marca Q3_K_M como "lower quality".
- El modelo está especializado en código C++ y Dear ImGui; su rendimiento en otras tareas puede ser inferior al de modelos generalistas del mismo tamaño.
- Solo se declaran inglés y ruso; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en APIs de librerías con versiones cambiantes como Dear ImGui.
- No se dispone de información sobre sesgos específicos del fine-tune.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (enlazada a Qwen3-4B-Instruct-2507) por si impone condiciones adicionales.
- El repositorio no incluye los pesos originales en safetensors, solo GGUF; para fine-tuning adicional sería necesario acudir al modelo base.
- No hay información sobre la longitud de contexto soportada, lo que limita la planificación de despliegues con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qim-5B-GGUF
- Modelo base: https://huggingface.co/Antinimus/Qim-5B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qim-5B-i1-GGUF
- Página de overview del autor: https://hf.tst.eu/model#Qim-5B-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
