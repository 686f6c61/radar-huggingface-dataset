# mradermacher/SAGE-4B-GGUF

## Resumen

SAGE-4B es un modelo multimodal de 4.326 millones de parámetros (4,3 mil millones) orientado a respuesta visual a preguntas (visual question answering, VQA). El modelo original fue desarrollado por el usuario yujl24 y esta ficha describe la versión cuantizada en formato GGUF publicada por mradermacher, un conocido creador de cuantizaciones para el ecosistema llama.cpp. El modelo base se distribuye bajo una licencia propia denominada "sage-research-use", lo que restringe su uso a fines de investigación.

La relevancia de esta publicación radica en que permite ejecutar un modelo multimodal de ~4B en hardware de consumo mediante cuantizaciones que van desde 2,1 GB (Q2_K) hasta 8,8 GB (f16), con un proyector multimodal separado (mmproj) que añade entre 0,5 y 0,8 GB. Está etiquetado con el paper arXiv:2612.11154 y entrenado sobre el dataset yujl24/SAGE-SFT-8K, aunque la información pública disponible sobre arquitectura interna, datos de entrenamiento y resultados de benchmarks es muy limitada.

El modelo está pensado exclusivamente para inglés y su pipeline declarado es visual-question-answering. Al tratarse de una cuantización estática (no imatrix) generada por un tercero, conviene consultar la model card del modelo base para obtener detalles técnicos completos, que no están incluidos en esta ficha por no estar disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con proyector visual; detalles internos no especificados) |
| Parámetros totales | 4.326.350.848 (4,3 mil millones) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; proyector multimodal mmproj en f16 y Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | sage-research-use (licencia propia de uso exclusivamente investigador) |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Se sabe que es un modelo multimodal con capacidad de respuesta visual a preguntas, lo que implica un codificador o proyector visual acoplado a un modelo de lenguaje; en el repositorio GGUF el componente visual se distribuye como archivo mmproj independiente (disponible en f16 y Q8_0), lo que confirma esta separación entre torre visual y modelo lingüístico. El número total de parámetros (4.326.350.848) corresponde a los pesos en safetensors del modelo base.

El entrenamiento se realizó sobre el dataset yujl24/SAGE-SFT-8K, un conjunto de ajuste supervisado (SFT) de 8.000 ejemplos según su nombre. No se especifican en la información proporcionada el número de tokens de preentrenamiento, la composición del corpus, ni si hubo etapas de RLHF o DPO. El modelo está asociado al paper arXiv:2612.11154, que presumiblemente contiene los detalles técnicos, pero su contenido no está incluido en los datos disponibles. Las cuantizaciones publicadas son estáticas (no se han generado versiones con imatrix/weighted), lo que puede implicar una ligera pérdida de calidad frente a cuantizaciones ponderadas en los niveles más bajos.

## Capacidades

- Respuesta visual a preguntas (VQA): el modelo acepta imágenes y preguntas en lenguaje natural y genera respuestas textuales.
- Comprensión de imágenes combinada con generación de texto en inglés.
- Conversación multi-turno (etiqueta "conversational" en Hugging Face).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Ejecución local mediante llama.cpp y derivados gracias al formato GGUF.
- Capacidad multimodal separada: requiere cargar el archivo mmproj junto con los pesos del modelo.
- No se documentan en la información disponible capacidades de tool calling, agentes, matemáticas avanzadas, código, audio ni modo de razonamiento extendido.

## Casos de uso

- Descripción automática de imágenes en inglés: el modelo puede recibir una fotografía y generar una descripción textual, útil para catalogación de imágenes o accesibilidad en entornos de investigación.
- Respuesta a preguntas sobre documentos escaneados: dado que acepta imágenes y preguntas, puede extraer información de capturas, formularios o gráficos sencillos en flujos de investigación.
- Prototipado de asistentes visuales en local: al caber en GPU de consumo con cuantizaciones Q4, permite experimentar con VQA sin depender de APIs en la nube.
- Investigación académica en multimodalidad: su licencia de uso investigador y su tamaño contenido lo hacen adecuado para experimentos reproducibles en laboratorios con recursos limitados.
- Análisis de imágenes en pipelines de investigación con llama.cpp: integrable en scripts de Python mediante bindings de llama.cpp para procesar lotes de imágenes con preguntas predefinidas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización más dos proyectores, lo que permite estudiar el impacto de la cuantización en tareas VQA.
- Demostraciones y entornos educativos: su reducido tamaño (2,1-4,7 GB en cuantizaciones habituales) facilita desplegarlo en portátiles con GPU modesta para clases o talleres sobre modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1-2,9 GB para cuantizaciones Q2_K a Q4_K_M, más 0,5-0,8 GB del proyector multimodal; alrededor de 3,3-4,7 GB para Q5_K_M a Q8_0; unos 8,8 GB para f16 más el mmproj.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad y velocidad; A100/H100 solo necesarias para despliegues concurrentes a gran escala.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6-8 GB de VRAM usando Q4_K_M o Q5_K_M; también puede ejecutarse en CPU con llama.cpp a costa de mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama (previa importación del GGUF y del mmproj), servidores compatibles con la API de llama.cpp; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles; dependerán del hardware, del nivel de cuantización y del tamaño de las imágenes de entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| SAGE-4B (este) | 4,3 mil millones | no disponible | Imagen + texto (VQA) | sage-research-use (solo investigación) | GGUF, safetensors |
| Alternativas de ~4B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables que permitan una comparación rigurosa. Se recomienda consultar el paper arXiv:2612.11154 para obtener referencias comparativas.

## Limitaciones y advertencias

- Licencia "sage-research-use": restringe el uso a investigación; no se autoriza explícitamente el uso comercial. Verificar el archivo LICENSE.md del modelo base antes de cualquier despliegue en producción.
- Solo soporta inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en preguntas sobre detalles finos de imágenes.
- No se documentan la longitud de contexto ni el comportamiento en conversaciones largas, lo que limita su uso en tareas que requieran ventanas extensas.
- Las cuantizaciones son estáticas (sin imatrix), por lo que los niveles Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior.
- El proyector multimodal debe descargarse y cargarse por separado; un uso incorrecto del mmproj provoca fallos en la entrada de imágenes.
- El modelo tiene 0 likes y 777 descargas en el momento de la ficha, lo que indica una validación comunitaria escasa; conviene evaluarlo empíricamente antes de adoptarlo.
- No hay información pública sobre sesgos, datos de entrenamiento detallados ni evaluación de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SAGE-4B-GGUF
- Modelo base: https://huggingface.co/yujl24/SAGE-4B
- Dataset de SFT: https://huggingface.co/datasets/yujl24/SAGE-SFT-8K
- Paper asociado: https://arxiv.org/abs/2612.11154
- Página de overview del cuantizador: https://hf.tst.eu/model#SAGE-4B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
