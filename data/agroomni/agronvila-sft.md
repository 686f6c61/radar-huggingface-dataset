# AgroOmni/AgroNVILA-SFT

## Resumen

AgroNVILA-SFT es un checkpoint de ajuste supervisado (SFT) de un modelo vision-lenguaje multimodal especializado en agricultura y teledetección. Lo desarrolla el equipo AgroOmni y parte de NVILA-Lite-8B, el modelo base de Efficient-Large-Model, sobre el que se ha realizado un fine-tuning con el corpus AgroOmni: 268.119 pares pregunta-respuesta distribuidos sobre 97.926 imágenes.

El modelo resuelve el problema del razonamiento multimodal a través de escalas en el dominio agrícola: combina vistas terrestres (ground), imágenes de satélite y capturas de dron (UAV) en un único modelo conversacional. Esto es relevante porque la mayoría de los VLM generalistas rinden peor cuando deben integrar información de sensores remotos con distinto nivel de detalle espacial, y este checkpoint está entrenado específicamente para esa tarea.

Arquitectura LLaVA-Llama sobre NVILA-Lite-8B, con aproximadamente 8.000 millones de parámetros, licencia Apache-2.0 y soporte únicamente de inglés. La ventana de contexto y los detalles de cuantización no están publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LLaVA-Llama (vision-language, base NVILA-Lite-8B) |
| Parámetros totales | ~8.000 millones (heredados de NVILA-Lite-8B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 16,2 GB |
| Modelo base | Efficient-Large-Model/NVILA-Lite-8B |
| Dataset de entrenamiento | AgroOmni/AgroOmni |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaVA-Llama, que acopla un codificador visual a un modelo de lenguaje Llama mediante un proyector multimodal. Parte de NVILA-Lite-8B, un VLM de Efficient-Large-Model, y se ha sometido a un ajuste supervisado exclusivamente (sin RLHF ni DPO) sobre el corpus AgroOmni.

El corpus de entrenamiento contiene 268.119 pares pregunta-respuesta sobre 97.926 imágenes, desglosados en 192.800 pares de vista terrestre, 56.732 de satélite y 18.587 de UAV. Esta composición multiescala es la innovación principal: el modelo aprende a razonar de forma cruzada entre imágenes de campo, satelitales y aéreas de baja altitud. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del recuento de pares e imágenes.

## Capacidades

- Generación de texto conversacional a partir de imágenes (image-text-to-text).
- Razonamiento multimodal sobre imágenes agrícolas en tres escalas: terrestre, satelital y UAV.
- Respuesta a preguntas visuales (VQA) en dominio agrícola y de teledetección.
- Interpretación de imágenes de satélite y de drones para tareas de observación del terreno.
- Conversación multi-turno con contexto visual (según el pipeline declarado).
- Capacidades de tool calling, agentes o modo de razonamiento explícito: no disponible en la información proporcionada.
- Soporte multilingüe: limitado a inglés.

## Casos de uso

- Monitorización de cultivos por satélite: el modelo puede responder preguntas sobre el estado de parcelas a partir de imágenes satelitales, apoyándose en el entrenamiento específico con 56.732 pares de esta vista.
- Inspección con dron: análisis de imágenes UAV para detectar anomalías en el terreno, aprovechando los 18.587 pares de entrenamiento de esta modalidad.
- Asistencia agronómica en campo: un técnico sube una foto terrestre y consulta al modelo sobre síntomas visibles, estados fenológicos o necesidades de manejo.
- Razonamiento cruzado entre escalas: combinar una imagen de satélite con una foto de campo para correlacionar observaciones macro y micro sobre la misma parcela.
- Etiquetado y anotación asistida de datasets agrícolas: generar descripciones y respuestas VQA preliminares que luego se revisan manualmente.
- Investigación en teledetección: servir como línea base ajustada para experimentos de razonamiento multimodal agrícola y comparación con el checkpoint alineado con GRPO.
- Educación y divulgación: responder consultas sobre interpretación de imágenes agrícolas en entornos formativos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark AgroMind (13 tareas, micro-promedio):

| Modelo | AgroMind (micro-avg) | Etapa |
|---|---|---|
| AgroNVILA-SFT | 59,52 | SFT |
| AgroNVILA (GRPO) | 59,86 | SFT + GRPO |

No se han publicado en la información disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numéricas con otros VLM.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 16 GB solo para pesos, más overhead de activaciones y del codificador visual; en la práctica se recomienda 24 GB o más.
- Cuantización: no se documentan formatos oficiales; al ser safetensors, sería necesario convertir a GGUF u otros formatos para cuantizar, sin garantía de soporte en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue de producción; RTX 4090 (24 GB) viable en FP16 con margen ajustado.
- GPU de consumo: posible en RTX 4090; en tarjetas de 16 GB requeriría cuantización no documentada.
- Opciones de despliegue: la model card solo muestra carga mediante `llava.model.builder.load_pretrained_model` con arquitectura `llava_llama`; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgroNVILA-SFT | ~8B | no disponible | Agrícola multiescala | Apache-2.0 | Hugging Face |
| NVILA-Lite-8B (base) | ~8B | no disponible | Generalista | según modelo base | Hugging Face |
| AgroNVILA (GRPO) | ~8B | no disponible | Agrícola multiescala | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento de otros VLM agrícolas comparables, por lo que la comparación cuantitativa con alternativas externas no está disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Es un checkpoint SFT sin alineamiento por RL; el checkpoint con GRPO (AgroNVILA) obtiene una puntuación ligeramente superior (59,86 frente a 59,52) en AgroMind.
- Riesgo de alucinación inherente a los modelos vision-lenguaje, especialmente en imágenes fuera del dominio agrícola o de baja calidad.
- El ajuste se limita al dominio agrícola y de teledetección; el rendimiento en tareas generales puede degradarse respecto al modelo base.
- No se documentan sesgos específicos, pero la distribución del dataset AgroOmni condiciona el comportamiento del modelo.
- No se publican la longitud de contexto ni los formatos de cuantización soportados, lo que dificulta planificar el despliegue.
- Licencia Apache-2.0, que permite uso comercial; conviene verificar las condiciones del modelo base NVILA-Lite-8B.
- Repositorio con muy pocas descargas (81) y sin likes: ecosistema y validación comunitaria todavía reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AgroOmni/AgroNVILA-SFT
- Checkpoint con GRPO: https://huggingface.co/AgroOmni/AgroNVILA
- Dataset AgroOmni: https://huggingface.co/datasets/AgroOmni/AgroOmni
- Modelo base NVILA-Lite-8B: https://huggingface.co/Efficient-Large-Model/NVILA-Lite-8B
- Paper: https://huggingface.co/papers/2603.14342
- Código: https://github.com/Jrookie2005/AgroOmni
