# brainworkup/medgemma-2-E4B-it-oQ8e

## Resumen

medgemma-2-E4B-it-oQ8e es una cuantización mixta en formato MLX del modelo multimodal `google/medgemma-2-E4B-it`, orientado a tareas médico-clínicas de imagen y texto. La ha publicado el usuario `brainworkup` con la herramienta oQ (oMLX v0.8.6rc1) y está pensada para ejecutarse en hardware Apple Silicon mediante la librería MLX.

El checkpoint combina 7.941 miles de millones de parámetros lógicos en un total de 8.271 GiB de almacenamiento, con una media efectiva de 8.946 bits por peso: el 94,047 % de los pesos (7.468B) se guarda en cuantización affine de 8 bits con grupo de 64 y el 5,953 % restante (0.473B) permanece en BF16. El modelo incluye tres componentes diferenciados: lenguaje (7.469B), visión (0.167B) y audio (0.305B), lo que confirma su naturaleza multimodal.

Su relevancia actual radica en que permite desplegar localmente un modelo médico multimodal de casi 8.000 millones de parámetros con pérdida de precisión moderada (8,50 bits/peso frente a 16 bits en BF16) y un peso en disco de 8,9 GB, dentro del rango manejable para equipos con memoria unificada de 16 a 32 GB. La licencia `health-ai-developer-foundations` impone condiciones específicas para uso clínico y comercial que deben revisarse antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + visión + audio), familia Gemma 4 según tag `gemma4` |
| Parametros totales | 7,941B (7.469B lenguaje, 0.167B visión, 0.305B audio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8-bit grupo 64 (94,047 % de los pesos) y BF16 (5,953 %); media efectiva 8,946 bits/peso |
| Idiomas soportados | inglés (`en`) |
| Licencia | health-ai-developer-foundations |
| Formato de pesos | safetensors en formato MLX (cuantización `oq`) |

## Arquitectura y entrenamiento

El modelo base `google/medgemma-2-E4B-it` pertenece a la familia Gemma 4 y es de tipo multimodal: la model card desglosa los pesos en tres bloques, lenguaje (7.469B, 7,391 GiB), visión (0.167B, 0,312 GiB) y audio (0.305B, 0,568 GiB). La pipeline declarada en Hugging Face es `image-text-to-text`, coherente con un encoder visual acoplado a un decoder de lenguaje. La presencia de un bloque de audio de 0.305B indica capacidad adicional de procesamiento de audio, aunque la model card de esta cuantización no detalla cómo se integra en el pipeline.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del checkpoint cuantizado solo documenta el proceso de cuantización. La innovación técnica documentada es la cuantización mixta con oQ (oMLX v0.8.6rc1): se mantiene en BF16 el 5,953 % de los pesos (probablemente capas sensibles) y se cuantiza a 8 bits con grupo de 64 el resto, logrando un compromiso entre tamaño y fidelidad numérica de 8,946 bits/peso de media.

## Capacidades

- Generación de texto con orientación médica y clínica (modelo base `medgemma`).
- Comprensión de imagen en pipeline `image-text-to-text`: descripción y análisis de imágenes médicas.
- Procesamiento de audio: el checkpoint incluye 0.305B parámetros dedicados a modalidad audio.
- Conversación multi-turno con formato instruct (`-it`).
- Capacidades multilingües: limitadas al inglés según el campo de idiomas del repositorio.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Ejecución local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente clínico de apoyo a la decisión en local: el modelo puede analizar una imagen médica junto con un texto de consulta y generar una descripción estructurada; al ejecutarse con MLX en un Mac con memoria unificada, evita enviar datos de pacientes a servicios en la nube.
- Triage de imágenes en entornos con conectividad limitada: con 8,9 GB de checkpoint en disco, se puede desplegar en un portátil Apple Silicon para clasificar o describir estudios de imagen antes de derivar al especialista.
- Documentación clínica asistida: generación de borradores de informes a partir de hallazgos descritos en texto, con revisión humana posterior, aprovechando el ajuste instruct del modelo base.
- Análisis de notas de voz médicas: el bloque de audio de 0.305B permite transcribir o interpretar grabaciones de consulta y combinarlas con el razonamiento textual del decoder.
- Investigación en IA médica reproducible: el checkpoint cuantizado sirve como referencia para comparar el impacto de la cuantización 8-bit frente al modelo base BF16 en tareas de visión médica.
- Prototipado de aplicaciones de salud en macOS: desarrolladores que trabajan con Swift/MLX pueden integrar el modelo en apps de escritorio sin GPU NVIDIA, usando el formato safetensors MLX nativo.
- Evaluación de licencias y conformidad: útil para equipos que necesitan validar el flujo de licencia `health-ai-developer-foundations` antes de escalar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El checkpoint ocupa 8,9 GB en disco (8.881 GB / 8.271 GiB según la model card), con 7.391 GiB en pesos de lenguaje, 0.312 GiB en visión y 0.568 GiB en audio.
- VRAM/memoria unificada estimada para inferencia: al menos 10-12 GB para cargar los pesos más los buffers de activación; se recomienda 16 GB o más para contexto amplio y procesamiento de imagen/audio.
- GPU recomendadas: hardware Apple Silicon con MLX (familias M1/M2/M3/M4 en configuraciones de 16 GB o superiores). No es compatible de forma nativa con CUDA, ya que el formato es MLX.
- Cabe en consumer GPU: en el ecosistema Apple, sí, en Mac con 16 GB o más de memoria unificada; en GPUs NVIDIA consumer no se ha validado porque el formato de pesos es MLX y requeriría conversión.
- Opciones de despliegue: MLX y oMLX; vLLM, llama.cpp, Ollama y TGI no son compatibles directamente con este formato sin conversión previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brainworkup/medgemma-2-E4B-it-oQ8e | 7,941B (media 8,946 bits/peso) | MLX, safetensors | no disponible | health-ai-developer-foundations | Hugging Face, 112 descargas |
| google/medgemma-2-E4B-it (modelo base) | no disponible en la información | no disponible | no disponible | health-ai-developer-foundations | Hugging Face (referenciado como base) |
| Alternativas comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo base `google/medgemma-2-E4B-it`, del que este checkpoint es una cuantización: misma familia, misma licencia y mismo pipeline, pero con pesos reducidos a 8,946 bits/peso de media y formato MLX.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo médico, debe asumirse el riesgo habitual de sesgos en datos clínicos y demográficos.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; en dominio médico, cualquier salida debe validarse por profesionales sanitarios.
- Idiomas: solo inglés (`en`), lo que limita su uso directo en castellano sin un ajuste o traducción previos.
- Licencia `health-ai-developer-foundations`: impone restricciones específicas para uso clínico, comercial y de investigación; debe revisarse el texto completo antes de producción, ya que no es una licencia permisiva estándar.
- Formato MLX: no se ejecuta de forma nativa en GPUs NVIDIA ni en servidores CUDA; requiere Apple Silicon o conversión.
- La cuantización a 8 bits con grupo de 64 puede degradar la precisión en tareas sensibles frente al modelo base BF16; no hay benchmarks publicados para cuantificar esa pérdida.
- El recuento de parámetros del repositorio se marca como no verificado en los metadatos de Hugging Face; los datos de tamaño provienen de la model card del autor.
- No se documenta la longitud de contexto, la arquitectura exacta ni el proceso de entrenamiento, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- El modelo tiene 0 likes y 112 descargas: es un checkpoint reciente y poco contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/brainworkup/medgemma-2-E4B-it-oQ8e
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Herramienta de cuantización oQ: https://github.com/jundot/omlx
