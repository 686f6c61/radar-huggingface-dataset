# ITLL/granite-4.0-1b

## Resumen

Granite-4.0-1B es un modelo de lenguaje instructivo ligero desarrollado por el equipo Granite de IBM, obtenido mediante ajuste fino supervisado, aprendizaje por refuerzo y fusión de modelos a partir de Granite-4.0-1B-Base. Forma parte de la familia Granite 4.0 Nano, orientada a despliegues en dispositivo y a la investigación con recursos de cómputo limitados. El modelo se publicó el 28 de octubre de 2025 bajo licencia Apache 2.0.

Con 1.631.750.144 parámetros totales (aproximadamente 1,6 mil millones) y un tamaño de repositorio de 3,3 GB en formato safetensors, está diseñado para ejecutarse en hardware modesto, incluidas GPU de consumo e incluso CPU. Su arquitectura se registra en los metadatos como `granitemoehybrid`, lo que sugiere un diseño híbrido con componentes de mezcla de expertos, aunque la model card no detalla la configuración interna.

El modelo cubre tareas de resumen, clasificación y extracción de texto, respuesta a preguntas, generación aumentada por recuperación (RAG), tareas de código, llamada a funciones, diálogo multilingüe y completado de código con relleno en medio (FIM). Su relevancia actual radica en ofrecer capacidades de instrucción y tool calling en un tamaño apto para entornos con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (transformer híbrido con componentes MoE, según metadatos; detalle no disponible) |
| Parametros totales | 1.631.750.144 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a GGUF/AWQ no documentada en la informacion disponible) |
| Idiomas soportados | Inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Granite-4.0-1B-Base y se ajusta mediante una combinación de ajuste fino supervisado, aprendizaje por refuerzo y fusión de modelos. La model card indica que los datos de instrucción provienen de conjuntos de código abierto con licencia permisiva y de conjuntos sintéticos recopilados internamente. Los metadatos de Hugging Face etiquetan la arquitectura como `granitemoehybrid`, lo que apunta a un diseño híbrido con mezcla de expertos, si bien no se especifica el número de expertos, la proporción de parámetros activos ni la composición detallada del dataset de entrenamiento.

No se documenta en la información disponible el número de tokens de entrenamiento, la ventana de contexto nativa ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. El tokenizador emplea una plantilla de chat con etiquetas de rol del tipo `start_of_role` y `end_of_role`, y el modelo soporta el formato de definición de funciones de OpenAI para tool calling.

## Capacidades

- Generación de texto conversacional con seguimiento de instrucciones.
- Resumen de documentos y condensación de contenido.
- Clasificación y extracción de texto estructurado.
- Respuesta a preguntas sobre contexto proporcionado.
- Generación aumentada por recuperación (RAG) sobre documentos externos.
- Tareas relacionadas con código, incluido el completado con relleno en medio (FIM).
- Llamada a funciones y herramientas (tool calling) con esquema compatible con OpenAI.
- Diálogo multilingüe en doce idiomas.
- Ajuste fino en dominios especializados gracias a su tamaño reducido.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con instrucciones claras y puede invocar funciones para consultar pedidos o estados de cuenta mediante tool calling, con un coste de inferencia bajo.
- Asistente de documentación técnica: integrado en un pipeline RAG, responde preguntas sobre manuales y base de conocimiento citando el contexto recuperado, adecuado por su capacidad de respuesta a preguntas y extracción.
- Autocompletado de código en el IDE: el soporte de FIM permite sugerir fragmentos en el punto del cursor dentro de editores, con latencia baja al ejecutarse en GPU de consumo.
- Clasificación y enrutado de tickets: se puede ajustar finamente para etiquetar correos o incidencias por categoría, aprovechando su tamaño para entrenamiento con recursos limitados.
- Extracción de datos de facturas y formularios: convierte texto no estructurado en campos estructurados, con la ventaja de poder desplegarse en local por motivos de privacidad.
- Despliegue en dispositivo o edge: al tener 1,6 mil millones de parámetros, cabe en entornos con memoria restringida para asistentes offline o embebidos.
- Prototipado rápido de agentes: sirve como modelo base para experimentar con flujos multi-paso y tool calling antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp32) unos 6,5 GB; en bf16/fp16 unos 3,3 GB; en cuantización de 8 bits unos 1,7 GB; en 4 bits en torno a 1 GB (estimaciones a partir de los 1,63 mil millones de parámetros; la cuantización no está documentada oficialmente).
- GPU recomendadas: tarjetas con al menos 4 GB de VRAM para bf16, como RTX 3050, RTX 4060 o superiores; A100 y H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más en bf16, y en 2 GB o más con cuantización de 4 bits.
- Opciones de despliegue: transformers de forma nativa; vLLM, TGI, llama.cpp u Ollama si se generan pesos en formatos compatibles (no confirmado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Granite-4.0-1B | 1,63 B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24 B | 131 072 tokens | Llama 3.2 Community | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,71 B | 8192 tokens | Apache 2.0 | Hugging Face |

Los datos de contexto y parámetros de los modelos comparados provienen de conocimiento general y no de la información proporcionada; verifíquelos en sus respectivas model cards. No se dispone de comparativas de rendimiento para Granite-4.0-1B en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos de código abierto y sintéticos, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje de este tamaño; conviene validar salidas en dominios críticos.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el soporte multilingüe se limita a los doce idiomas listados, con posible degradación fuera de ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se han identificado cláusulas adicionales.
- Caveats para producción: el repositorio indicado (ITLL/granite-4.0-1b) no registra descargas ni interacciones, por lo que conviene verificar su procedencia frente al repositorio oficial de IBM; la model card contiene una nota interna pendiente de probar los ejemplos de tool calling y RAG, lo que sugiere que esas capacidades podrían no estar validadas por completo.

## Enlaces

- Hugging Face (repo consultado): https://huggingface.co/ITLL/granite-4.0-1b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Colección Granite 4.0 Nano: https://huggingface.co/collections/ibm-granite/granite-40-nano-language-models-68e5775c80b60e43b72cfa16
- Repositorio GitHub: https://github.com/ibm-granite/granite-4.0-nano-language-models
- Documentación Granite: https://www.ibm.com/granite/docs/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
