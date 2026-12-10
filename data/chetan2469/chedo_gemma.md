# chetan2469/chedo_gemma

## Resumen

chedo_gemma es un modelo de lenguaje conversacional publicado en Hugging Face por el usuario chetan2469. Se distribuye en formato GGUF, lo que lo orienta a inferencia local y a su uso con runtimes de cuantización como llama.cpp u Ollama. El repositorio contiene pesos de aproximadamente 2.500 millones de parámetros (2.506.172.416 según los metadatos de safetensors) y ocupa 6,6 GB, un tamaño coherente con una cuantización de precisión media de un modelo de esa escala.

El nombre sugiere una adaptación o derivado de la familia Gemma de Google, aunque la model card publicada no incluye ninguna descripción técnica, ni atribución explícita al modelo base, ni detalles sobre el proceso de entrenamiento o ajuste. La licencia declarada es MIT, lo que permite uso comercial sin restricciones adicionales, un punto relevante frente a las licencias de uso comunitario que suelen acompañar a los modelos base de los que podría derivar.

La relevancia de esta ficha es limitada por la escasez de documentación: no hay información sobre idiomas, contexto, dataset de entrenamiento ni evaluaciones. Se trata, por tanto, de un artefacto de pesos sin model card sustantiva, útil solo si se valida empíricamente antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, no confirmado) |
| Parametros totales | 2.506.172.416 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio con tag gguf; metadatos de safetensors para el recuento de parámetros) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. El recuento de parámetros (unos 2.500 millones) y el nombre "gemma" apuntan a una arquitectura transformer decoder-only de la familia Gemma 2 de 2B, pero la model card no lo confirma ni documenta ninguna modificación estructural, técnica de atención o estrategia de decodificación.

Tampoco hay datos sobre el entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo ajuste supervisado, RLHF o DPO. No se puede determinar si se trata de un fine-tune, de una conversión a GGUF de un modelo existente o de un entrenamiento desde cero. Cualquier afirmación sobre el proceso de alineación sería especulativa.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que está orientado a diálogo multi-turno, aunque no se detalla el formato de prompt ni las plantillas de chat.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse a través de la infraestructura de Inference Endpoints de Hugging Face.
- Inferencia local cuantizada: al estar en GGUF, puede ejecutarse con llama.cpp y derivados.
- Capacidades de razonamiento, código, matemáticas, visión o audio: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponibles.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.

## Casos de uso

- Prototipado de chatbots locales: al ser un GGUF de 2,5B, puede cargarse en un portátil con GPU de consumo para probar flujos conversacionales sin depender de APIs externas, aunque la calidad debe validarse antes de cualquier despliegue.
- Experimentación académica con modelos pequeños: sirve como base para estudiar comportamiento de modelos de ~2,5B en tareas de diálogo, siempre comparándolo con el modelo base del que derive.
- Evaluación de pipelines de cuantización: su formato GGUF permite probar herramientas de cuantización, medición de perplejidad y comparación de niveles de precisión en un modelo de tamaño medio.
- Generación de texto asistida en entornos con requisitos de licencia permisiva: la licencia MIT facilita su integración en productos comerciales sin las cláusulas de uso aceptable habituales en modelos comunitarios, previa verificación legal de la procedencia de los pesos.
- Servicio de inferencia autoalojado: con `endpoints_compatible`, puede desplegarse en Hugging Face Inference Endpoints o en un servidor propio con llama.cpp para tareas de generación de texto de baja criticidad.
- Base para fine-tuning ligero: sus 2,5B parámetros permiten ajustes con LoRA en una sola GPU de 24 GB, útil para adaptar el modelo a dominios concretos una vez confirmada su arquitectura y su modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización de 4 bits, en torno a 1,5-2 GB para los pesos más overhead de contexto; con 8 bits, unos 2,8-3,5 GB; en FP16, aproximadamente 5-6 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) para cuantizaciones de 4-8 bits; A100 o H100 no son necesarias para este tamaño y solo aportarían ventaja en throughput por lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas con 6-8 GB de VRAM en cuantización de 4 bits, aunque el nivel exacto de cuantización del repositorio no está documentado.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de OpenAI sobre llama.cpp, y Hugging Face Inference Endpoints (por el tag `endpoints_compatible`). vLLM y TGI requerirían pesos en safetensors y una arquitectura reconocida, lo que no está confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| chedo_gemma | ~2,5B | no disponible | MIT | GGUF | Hugging Face, 19 descargas |
| Gemma 2 2B (Google) | ~2,6B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Hugging Face, ampliamente adoptado |
| Qwen2.5 1.5B (Alibaba) | ~1,5B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente adoptado |
| SmolLM2 1.7B (Hugging Face) | ~1,7B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente adoptado |

La comparación con Gemma 2 2B es la más pertinente por el nombre y el recuento de parámetros, pero no hay evidencia documental de que chedo_gemma derive de él. Las cifras de los modelos alternativos corresponden a sus fichas oficiales; las de chedo_gemma, salvo el recuento de parámetros y la licencia, no están disponibles.

## Limitaciones y advertencias

- Model card prácticamente vacía: no hay información sobre arquitectura, datos de entrenamiento, idiomas ni evaluación, lo que impide valorar su calidad de forma fundamentada.
- Procedencia incierta: el nombre sugiere una relación con Gemma, pero no se documenta el modelo base ni el proceso de conversión o ajuste; conviene verificar la cadena de licencias antes de un uso comercial, ya que la licencia MIT declarada por el autor no garantiza por sí sola que los pesos originales lo permitan.
- Riesgo de alucinación: sin datos de alineación ni evaluaciones, se debe asumir un riesgo alto y no verificado de generar contenido incorrecto con aparente seguridad.
- Idiomas: no se declara ningún idioma soportado; el rendimiento en castellano es desconocido.
- Contexto: se desconoce la ventana máxima, lo que impide planificar casos de uso con documentos largos.
- Adopción mínima: 19 descargas y 0 likes indican ausencia de validación por parte de la comunidad; no hay informes independientes de uso.
- Formato GGUF sin niveles de cuantización documentados: hay que inspeccionar los ficheros del repositorio para conocer la precisión real antes de estimar requisitos de memoria.
- Sin garantías de mantenimiento: el repositorio puede quedar sin actualizar o retirarse sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chetan2469/chedo_gemma
- Perfil del autor: https://huggingface.co/chetan2469
- Repositorio de llama.cpp (runtime compatible con GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (runtime compatible con GGUF): https://ollama.com
- Documentación de Hugging Face Inference Endpoints: https://huggingface.co/docs/inference-endpoints
