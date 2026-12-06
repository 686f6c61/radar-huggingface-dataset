# mradermacher/GUI-G1-3B-v1-GGUF

## Resumen

GUI-G1-3B-v1 es un modelo de lenguaje multimodal de 3.085.938.688 parámetros (aproximadamente 3,1 mil millones) desarrollado originalmente por Yuqi-Zhou, orientado a tareas de interacción con interfaces gráficas de usuario (GUI). Esta ficha describe la versión cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo está etiquetado como conversacional y multimodal (incluye un proyector mmproj para entrada de imágenes), lo que lo hace adecuado para tareas de comprensión de capturas de pantalla y automatización de agentes sobre interfaces.

La relevancia de esta publicación radica en que facilita el despliegue local de un modelo especializado en GUI sin necesidad de GPUs de datacenter: los cuantizados van desde 1,4 GB (Q2_K) hasta 6,3 GB (f16), con opciones intermedias recomendadas como Q4_K_M (2,0 GB) y Q8_0 (3,4 GB). La licencia MIT del modelo base permite uso comercial sin restricciones adicionales, lo que resulta atractivo para integrar agentes de automatización en productos.

No obstante, la información pública disponible es limitada: la model card del cuantizado no incluye detalles sobre arquitectura interna, datos de entrenamiento, longitud de contexto ni resultados de benchmarks. Esta ficha se limita a los datos verificables y marca explícitamente como "no disponible" todo aquello que no puede confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Yuqi-Zhou/GUI-G1-3B-v1; multimodal con proyector mmproj) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (no se ha confirmado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 para la parte multimodal |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizados); el modelo base original se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Yuqi-Zhou/GUI-G1-3B-v1 en la documentación proporcionada. Por el nombre y las etiquetas (multimodal, con proyector mmproj, orientado a GUI) se deduce que se trata de un modelo de lenguaje con capacidad de procesamiento de imágenes, probablemente un transformer con un adaptador visual que proyecta características de imagen al espacio del modelo de lenguaje. No obstante, no se confirma el tipo exacto de atención, la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado.

La contribución de mradermacher se limita a la cuantización estática del modelo base mediante herramientas compatibles con GGUF (el autor indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`). También ofrece cuantizados con imatrix en un repositorio separado (GUI-G1-3B-v1-i1-GGUF), que suelen ofrecer mejor calidad que los cuantizados estáticos de tamaño similar. No se documentan innovaciones técnicas propias del modelo más allá de su orientación a tareas GUI.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat multi-turno.
- Procesamiento de entrada visual (capturas de pantalla, imágenes de interfaces) gracias al proyector multimodal incluido en los archivos mmproj.
- Comprensión y razonamiento sobre elementos de interfaz gráfica, presumiblemente orientado a tareas de automatización de GUI (localización de botones, campos, menús).
- No se ha confirmado soporte explícito de tool calling o function calling en la información disponible.
- No se ha confirmado soporte de agentes multi-paso ni modo de razonamiento extendido (etiquetas think) en la documentación proporcionada.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repositorio.
- No se documentan capacidades de audio ni de vídeo.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo puede analizar capturas de pantalla de una aplicación y localizar elementos visuales para generar acciones de clic o verificación, integrándose en pipelines de QA que necesiten un componente de visión-lenguaje ligero.
- Agentes de escritorio locales: al caber en GPUs de consumo con cuantizados Q4, permite construir asistentes que interpreten la pantalla del usuario y propongan acciones sin enviar datos a la nube.
- Asistencia a usuarios en aplicaciones: un chatbot que reciba una captura de pantalla del error o de la pantalla actual y guíe al usuario paso a paso, aprovechando la capacidad multimodal y conversacional.
- Extracción de información de interfaces: dado un screenshot de un panel de control o formulario, el modelo puede describir campos, valores y estado de la UI para tareas de documentación o monitorización.
- Prototipado rápido de agentes GUI: gracias a su tamaño reducido y licencia MIT, es adecuado para experimentar en investigación sobre computer-use agents sin grandes inversiones en infraestructura.
- Despliegue en entornos con recursos limitados: con cuantizados Q2_K (1,4 GB) o Q4_K_M (2,0 GB) puede ejecutarse en portátiles y mini-PCs, útil para demos y entornos de desarrollo.
- Generación de descripciones de pantallas para accesibilidad: el modelo puede narrar el contenido de una captura de interfaz, ayudando en herramientas de accesibilidad para personas con discapacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar caché KV ni overhead):
  - Q2_K: ~1,4 GB
  - Q3_K_M: ~1,7 GB
  - IQ4_XS: ~1,9 GB
  - Q4_K_M: ~2,0 GB
  - Q5_K_M: ~2,3 GB
  - Q6_K: ~2,6 GB
  - Q8_0: ~3,4 GB
  - f16: ~6,3 GB
  - Añadir ~0,9-1,4 GB adicionales si se usa la parte multimodal (mmproj-Q8_0 o mmproj-f16).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizados Q4-Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Para f16 se recomienda al menos 8 GB de VRAM.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 6 GB o más, e incluso en iGPU con memoria compartida para cuantizados bajos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base también puede servirse con transformers, vLLM o TGI si se usa el formato original.
- Latencia y throughput estimados: no disponibles en la información proporcionada. En la práctica, un modelo de 3B en Q4 sobre una RTX 4090 debería generar decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparación rigurosa. Se ofrece una comparación estructural con alternativas de tamaño similar orientadas a tareas multimodales o de agentes:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GUI-G1-3B-v1 (este) | ~3,1 B | no disponible | MIT | GGUF, safetensors | Especializado en GUI, multimodal |
| Qwen2.5-VL-3B | ~3,8 B | 32k (aprox.) | Apache 2.0 | safetensors, GGUF | Multimodal generalista, muy extendido |
| SmolVLM-2B | ~2,2 B | 8k (aprox.) | Apache 2.0 | safetensors, GGUF | Multimodal ligero de Hugging Face |
| MiniCPM-V 2.6 (8B) | ~8 B | 32k (aprox.) | Apache 2.0 | safetensors, GGUF | Multimodal de mayor tamaño |

Los datos de Qwen2.5-VL-3B, SmolVLM-2B y MiniCPM-V 2.6 se ofrecen como referencia estructural; no se han verificado en la información proporcionada y podrían variar. No se dispone de benchmarks comparativos del modelo GUI-G1-3B-v1 frente a estas alternativas.

## Limitaciones y advertencias

- Información muy limitada: la model card del cuantizado no documenta arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad real frente a alternativas.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo de lenguaje de 3B, puede inventar elementos de interfaz o descripciones incorrectas de capturas de pantalla; requiere validación en producción.
- Sesgos: no se documentan evaluaciones de sesgo ni mitigaciones; al desconocerse el dataset de entrenamiento, no puede descartarse la presencia de sesgos.
- Contexto: se desconoce la longitud máxima de contexto, lo que impide planificar su uso en conversaciones largas o documentos extensos.
- Uso comercial: la licencia MIT del modelo base permite uso comercial, pero conviene verificar la licencia del modelo original (Yuqi-Zhou/GUI-G1-3B-v1) y de los datasets subyacentes, no documentados aquí.
- Cuantizados de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- La parte multimodal requiere cargar el archivo mmproj correspondiente; olvidarlo desactiva la capacidad de visión.
- No se ha confirmado soporte de tool calling, agentes multi-paso ni modo de razonamiento, por lo que no debe asumirse en integraciones que dependan de estas funciones.

## Enlaces

- Repositorio del cuantizado: https://huggingface.co/mradermacher/GUI-G1-3B-v1-GGUF
- Modelo base original: https://huggingface.co/Yuqi-Zhou/GUI-G1-3B-v1
- Cuantizados con imatrix: https://huggingface.co/mradermacher/GUI-G1-3B-v1-i1-GGUF
- Página de resumen del autor para este modelo: https://hf.tst.eu/model#GUI-G1-3B-v1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
