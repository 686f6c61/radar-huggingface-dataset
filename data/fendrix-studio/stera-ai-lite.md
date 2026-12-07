# Fendrix-Studio/Stera-AI-Lite

## Resumen

Stera-AI-Lite es un modelo multimodal (visión-lenguaje) publicado por Fendrix-Studio, un colectivo sin ánimo de lucro con sede en Francia. Se presenta como la versión 15.0.0 de la familia Stera AI, con fecha de actualización del 6 de diciembre de 2026, y deriva del modelo base Qwen/Qwen3-VL-4B-Instruct, sobre el que el autor ha realizado un ajuste propio. El repositorio acumula 3.235 descargas y 8 likes en Hugging Face.

El modelo resuelve el problema de disponer de un asistente conversacional con capacidad de análisis de imágenes en hardware de consumo, al distribuirse principalmente en formato GGUF cuantizado Q4_K_M junto con un proyector visual en F16. Su tamaño de 4.022 millones de parámetros (aproximadamente 4B) lo sitúa en la gama media-baja, lo que permite su ejecución en GPUs de consumo con suficiente VRAM.

La relevancia actual del modelo radica en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y en su compatibilidad con herramientas de inferencia local como LM Studio o llama.cpp. No obstante, la información técnica publicada por el autor es limitada: no se detallan la composición del dataset de entrenamiento, el número de tokens utilizados ni los idiomas soportados oficialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), derivada de Qwen3-VL-4B-Instruct |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal), F16 (proyector visual mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal y proyector visual) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de tipo visión-lenguaje, construido a partir de Qwen/Qwen3-VL-4B-Instruct. El repositorio incluye dos componentes diferenciados: el modelo lingüístico principal cuantizado en Q4_K_M y un proyector visual (mmproj) en F16 que habilita la comprensión de imágenes. Esta separación es la habitual en el ecosistema llama.cpp para modelos con capacidad visual.

No se dispone de información sobre el proceso de entrenamiento: ni el número de tokens, ni la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado adicional sobre el modelo base. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. La model card se limita a describir los archivos incluidos y las instrucciones de uso.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo.
- Comprensión de imágenes mediante el proyector visual incluido (análisis y descripción de contenido visual).
- Generación de código, según la etiqueta `code` del repositorio y las métricas de coding reportadas por el autor.
- Uso de herramientas y tareas agénticas, según las métricas de agente publicadas (tool use, tareas de horizonte largo).
- Compatibilidad con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.
- Capacidades multilingües: no confirmadas oficialmente; la model card está redactada en inglés y no declara idiomas.

## Casos de uso

- Asistencia conversacional local con imágenes: el modelo puede recibir capturas de pantalla o fotografías junto a una consulta de texto y responder sobre su contenido, gracias al proyector visual F16. Adecuado para prototipos de escritorio que requieran privacidad de datos sin enviar imágenes a la nube.
- Análisis de documentación técnica escaneada: extracción de información de diagramas, tablas o esquemas en imágenes para resumirlos o responder preguntas, integrado en un flujo con LM Studio o llama.cpp.
- Generación de código asistida en local: la etiqueta `code` y las métricas de coding sugieren utilidad para autocompletado y explicación de fragmentos, aunque con rendimiento limitado frente a modelos mayores (ver benchmarks).
- Agentes de automatización sencillos: las métricas de tool use y tareas agénticas indican capacidad para encadenar llamadas a funciones, apropiada para asistentes de escritorio que consulten APIs o ejecuten acciones simples.
- Chatbot de atención al cliente de bajo coste: al ejecutarse en hardware de consumo y con licencia Apache 2.0, permite desplegar un asistente conversacional sin costes de API, siempre que el volumen y la exigencia de precisión sean moderados.
- Educación y experimentación: modelo accesible para investigadores que necesiten un banco de pruebas multimodal de 4B parámetros con licencia permisiva, sin depender de servicios propietarios.
- Procesamiento por lotes de imágenes con descripción textual: clasificación y etiquetado de imágenes en pipelines locales, aprovechando el formato GGUF para despliegue en CPU o GPU modesta.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor, que los presenta como "estimated performance benchmarks". No se especifican metodología, versiones de evaluación ni condiciones de ejecución, por lo que deben interpretarse con cautela.

| Benchmark | Stera-AI-Lite (2B, según autor) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---|---|---|---|
| Agentic coding (DeepSWE 1.1) | 15,4 | 31,5 | 54,4 | 57,2 |
| Agentic coding (SWE-bench Pro) | 18,6 | 55,8 | 56,0 | 58,1 |
| SWE-bench Multilingual | 24,1 | 75,8 | -- | 79,4 |
| NL2Repo-Bench | 16,3 | 41,1 | 54,2 | 50,8 |
| CoWorkBench | 22,7 | 65,1 | 45,1 | 71,3 |
| JobBench | 16,2 | 27,6 | 41,3 | 39,8 |
| Agents' Last Exam | 14,5 | 33,6 | -- | 38,5 |
| Toolathlon Verified | 25,9 | 50,6 | 70,3 | 73,1 |

Advertencia: el autor etiqueta el modelo como "2B" en la tabla, mientras que el recuento real de parámetros en safetensors es de 4.022 millones. Los resultados no son verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M de un modelo de ~4B parámetros ocupa aproximadamente 2,5-3 GB, más el proyector visual F16 (unos cientos de MB). En total, se estima un consumo de 3-5 GB de VRAM en inferencia, en función de la longitud de contexto.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; se recomienda 8 GB o superior para contextos largos.
- GPU de consumo: cabe en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes; también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (mediante importación del GGUF) y text-generation-inference para el formato compatible con endpoints. La aplicación propia "Stera AI" está anunciada como próximamente disponible.
- Latencia y throughput: no se han publicado mediciones. En una RTX 4090 con Q4_K_M es razonable esperar decenas de tokens por segundo, pero es una estimación no confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Stera-AI-Lite | 4,0B | no disponible | Apache 2.0 | GGUF (Q4_K_M + mmproj F16) | Multimodal, ajuste propio sobre Qwen3-VL-4B-Instruct |
| Qwen3-VL-4B-Instruct (base) | ~4B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original de Alibaba; capacidades visuales y de razonamiento documentadas |
| Qwen3-32B | 32B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Referencia de la tabla del autor; mucho mayor y con mejores métricas |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | no disponible | Referencia de la tabla del autor; no comparable en tamaño |

La comparación directa más pertinente es con el modelo base Qwen3-VL-4B-Instruct, del que Stera-AI-Lite deriva. No se dispone de datos que permitan cuantificar la mejora o degradación introducida por el ajuste de Fendrix-Studio.

## Limitaciones y advertencias

- Los benchmarks publicados son "estimados" por el autor, sin metodología ni verificación independiente; no deben tomarse como resultados reproducibles.
- Existe una discrepancia entre la etiqueta "2B" de la tabla de benchmarks y los 4.022 millones de parámetros reales del safetensors.
- No se documentan los datos de entrenamiento, los idiomas soportados ni el proceso de ajuste, lo que dificulta evaluar sesgos y calidad.
- Riesgo de alucinación inherente a modelos de 4B parámetros, especialmente en tareas de razonamiento largo y código complejo.
- La longitud de contexto no está especificada; conviene verificarla empíricamente antes de desplegar en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct también debe cumplir su propia licencia; conviene revisar ambas.
- La aplicación propia anunciada ("Stera AI") no está disponible todavía; las instrucciones de uso remiten a LM Studio y a la importación manual de archivos.
- El modelo se distribuye únicamente en GGUF Q4_K_M; no hay pesos en safetensors ni otras cuantizaciones publicadas en el repositorio.
- No se han publicado mediciones de latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Sitio del autor: https://fendrixstudio.netlify.app/
- Aplicación Stera AI (anunciada): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
