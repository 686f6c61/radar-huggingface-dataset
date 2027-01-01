# mradermacher/Uni-Merge-Qwen3.8-27B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.8-27B-General-10in1 es un modelo multimodal de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) resultado de la fusión de modelos (model merging) sobre la familia Qwen3.8/Qwen3.5, distribuido por inclusionAI y cuantizado en GGUF por mradermacher. Combina capacidades de LLM, MLLM y VLM con orientación a programación, matemáticas, razonamiento, uso de agentes, interacción GUI, OCR y tool use, según las etiquetas de la model card.

El repositorio reseñado es la versión GGUF estática, con cuantizaciones que van de Q2_K (11,4 GB) a Q8_0 (29,2 GB), además de dos ficheros mmproj (f16 y Q8_0) para el componente multimodal. Está disponible bajo licencia Apache 2.0 y se apoya en los métodos de fusión Uni-Merge, CalibFlow y TR-CalibFlow referenciados en el paper arXiv:2612.38977.

Su relevancia radica en que permite ejecutar localmente un modelo de 27B multimodal y orientado a agentes mediante llama.cpp o formatos compatibles con GGUF, sin depender de infraestructura de inferencia propietaria. La información pública disponible sobre el modelo base es escasa (0 descargas y 0 likes en el momento de la consulta), por lo que muchos datos técnicos quedan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM/MLLM/VLM) basada en Qwen3.8/Qwen3.5; detalles internos no disponibles |
| Parámetros totales | 27.320.697.856 (~27,3B) |
| Parámetros activos | No es MoE según la información disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, más variantes i1 (imatrix) en repositorio separado |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Por las etiquetas (qwen3_5, qwen3_8, multimodal, mllm, vlm), se trata de un modelo multimodal de la familia Qwen3.x de aproximadamente 27B parámetros, y el sufijo General-10in1 indica que es el resultado de fusionar diez variantes o especializaciones sobre una base común mediante las técnicas Uni-Merge / CalibFlow / TR-CalibFlow descritas en arXiv:2612.38977.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni de innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) en la documentación proporcionada. Tampoco se detalla cómo se integra el componente multimodal; el repositorio incluye ficheros mmproj (f16 de 1,0 GB y Q8_0 de 0,7 GB), lo que confirma la presencia de un proyector visual separado en la versión GGUF.

## Capacidades

- Generación de texto y razonamiento general.
- Programación (coding) y resolución de problemas matemáticos.
- Capacidades multimodales: visión (VLM/MLLM) y OCR, con proyector mmproj incluido en el repositorio GGUF.
- Uso de herramientas (tool use / function calling).
- Flujos de agente y razonamiento multi-paso (etiqueta agent).
- Interacción con interfaces gráficas (etiqueta gui).
- Soporte multilingüe, con inglés y chino explícitamente declarados.
- Conversacional (tag conversational), compatible con endpoints.

## Casos de uso

- Automatización de atención al cliente multilingüe: el modelo puede gestionar conversaciones multi-turno en inglés y chino; la ventana de contexto exacta no está publicada, por lo que conviene validarla antes de desplegarlo en producción.
- Asistente de programación en pipelines de CI/CD: con soporte de tool calling y coding, puede integrarse en flujos que invocan herramientas externas para revisar código o ejecutar tests.
- Agente autónomo con uso de herramientas: las etiquetas agent y tool-use lo hacen apto para orquestaciones multi-paso que encadenan llamadas a APIs.
- Automatización de tareas GUI: la etiqueta gui sugiere uso en agentes que interpretan interfaces gráficas y generan acciones sobre ellas.
- Extracción de texto de documentos e imágenes (OCR): el proyector multimodal permite procesar capturas o PDF renderizados para extraer contenido estructurado.
- Asistente de razonamiento matemático: útil como tutor o verificador en entornos educativos o de análisis técnico, con la precaución habitual sobre alucinaciones en pasos largos.
- Despliegue local en estaciones de trabajo: la disponibilidad de cuantizaciones desde Q2_K (11,4 GB) hasta Q8_0 (29,2 GB) permite ejecutarlo en equipos con GPU de consumo, ideal para prototipos y entornos sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, según cuantización):
  - Q4_K_M (~17,1 GB) o Q4_K_S (~16,0 GB): entorno de 18-20 GB de VRAM con overhead de contexto.
  - Q5_K_M (~19,8 GB): entorno de 22-24 GB.
  - Q6_K (~22,6 GB): entorno de 24-26 GB.
  - Q8_0 (~29,2 GB): entorno de 32 GB.
  - Q2_K (~11,4 GB) o Q3_K_S (~12,4 GB): entornos de 12-14 GB, con mayor pérdida de calidad.
  - Sumar 0,7-1,0 GB si se usa el proyector multimodal (mmproj-Q8_0 o mmproj-f16).
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada o cualquier GPU con 24 GB o más (RTX 4090, RTX 3090) para cuantizaciones Q4/Q5. Para Q8_0 conviene 32 GB+ (RTX A6000, A100, H100).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M o Q5_K_S; en tarjetas de 16 GB con Q3_K_L o Q4_K_S ajustando contexto.
- Opciones de despliegue: llama.cpp y derivados (Ollama, llama-cpp-python, LM Studio), y servidores compatibles con GGUF como llama.cpp server o vLLM con backend GGUF (soporte según versión). El modelo base con safetensors se usa con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.8-27B-General-10in1 (GGUF) | ~27,3B | No disponible | Apache 2.0 | GGUF | Multimodal, fusión 10in1, orientado a agente/OCR/GUI |
| Base inclusionAI/Uni-Merge-Qwen3.8-27B-General-10in1 | ~27,3B | No disponible | Apache 2.0 | Safetensors | Modelo original sin cuantizar |
| Unimerge Qwen3.x 27B (variantes i1) | ~27,3B | No disponible | Apache 2.0 | GGUF imatrix | Variante con cuantización ponderada del mismo autor |
| Alternativas Qwen3.5/3.8 27B estándar | ~27B | No disponible | Según versión | Safetensors/GGUF | Modelos base sin fusión 10in1; datos concretos no disponibles |

La comparación cuantitativa de rendimiento con otros modelos de 27B no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al tratarse de una fusión de modelos, los sesgos de los modelos base pueden combinarse, pero no hay análisis publicado.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de razonamiento o código conviene verificar salidas.
- Limitaciones de idioma y contexto: solo inglés y chino están explícitamente declarados; el resto del multilingüe no se detalla. La longitud de contexto no está publicada, lo que impide planificar ventanas largas con garantías.
- Licencia Apache 2.0: permite uso comercial con atribución; el modelo base y el cuantizado comparten licencia. Verificar posibles restricciones adicionales del modelo original Qwen3.8 si aplican.
- En producción: al ser una fusión 10in1, conviene evaluar la degradación específica por tarea; no hay benchmarks publicados que respalden rendimiento por dominio.
- Cuantizaciones bajas (Q2_K, Q3_K_S) implican pérdida de calidad notable; las recomendaciones del autor señalan Q4_K_S y Q4_K_M como opciones rápidas y recomendadas, y Q8_0 como la de mayor calidad.
- Para uso multimodal, es necesario cargar el mmproj correspondiente; sin él se obtiene solo comportamiento de texto.
- Poca tracción demostrada: 0 descargas y 0 likes en el momento de la consulta; puede haber poca validación comunitaria.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/mradermacher/Uni-Merge-Qwen3.8-27B-General-10in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.8-27B-General-10in1
- Variante imatrix: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.8-27B-General-10in1-i1-GGUF
- Página de vista general del cuantizador: https://hf.tst.eu/model#Uni-Merge-Qwen3.8-27B-General-10in1-GGUF
- Paper citado: arXiv:2612.38977 (Uni-Merge / CalibFlow / TR-CalibFlow)
- Guía de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
