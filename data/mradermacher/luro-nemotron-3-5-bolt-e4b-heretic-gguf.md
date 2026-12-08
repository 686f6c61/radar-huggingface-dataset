# mradermacher/Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF

## Resumen

Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF es una recopilación de cuantizaciones GGUF estáticas del modelo Luro-Nemotron-3.5-Bolt-E4B-Heretic, publicada por el usuario mradermacher, conocido en Hugging Face por convertir modelos a formato GGUF para su uso con llama.cpp y herramientas compatibles. No se trata de un modelo original, sino de una redistribución cuantizada del modelo base alojado en therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic.

El modelo subyacente parece un derivado afinado del ecosistema Nemotron de NVIDIA (la nomenclatura Nemotron-3.5-Bolt-E4B sugiere una variante compacta de la familia Nemotron), aunque la model card disponible no aporta detalles sobre arquitectura, datos de entrenamiento ni procedencia exacta. El sufijo "Heretic" es habitual en la comunidad para versiones "descensuradas" o con alineamiento reducido, pero no hay confirmación oficial en la información proporcionada.

El dato técnico más fiable disponible es el recuento de parámetros en safetensors: 7.518.069.290 parámetros totales (aproximadamente 7,5 mil millones). El repositorio ocupa 65,9 GB e incluye múltiples niveles de cuantización (desde Q2_K hasta F16), lo que lo hace desplegable en hardware de consumo. La relevancia actual es limitada: cero descargas y cero likes en el momento de la consulta, y sin licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer; no confirmado en la informacion) |
| Parametros totales | 7.518.069.290 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base. La nomenclatura "E4B" en el nombre sugiere un tamaño efectivo de aproximadamente 4 mil millones de parámetros, aunque el recuento real de safetensors es de 7,5 mil millones, lo que podría indicar un modelo denso con más parámetros de los que sugiere el nombre o una convención de nombres no estándar. No se confirma si emplea atención estándar, atención lineal, arquitectura híbrida o mezcla de expertos.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o fine-tuning supervisado. El sufijo "Heretic" indica, en la práctica habitual de la comunidad, una modificación orientada a reducir rechazos o restricciones de alineamiento, pero no hay documentación que lo confirme. El proceso de cuantización sí está documentado en los metadatos: quantize_version 2, output_tensor_quantised 1 y convert_type hf, lo que indica una conversión desde pesos Hugging Face a GGUF con cuantización de tensores de salida.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" en Hugging Face sugiere uso en diálogo multi-turno, aunque no hay confirmación de calidad ni de formato de plantilla de chat.
- Razonamiento y código: no disponible; no se documentan capacidades específicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible; no se mencionan.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede desplegarse en infraestructura de Hugging Face Inference Endpoints.

## Casos de uso

- Despliegue local en estaciones de trabajo: al estar disponible en GGUF con cuantizaciones desde Q2_K hasta Q8_0, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada de gama alta, usando la variante Q4_K_M como equilibrio entre tamaño y calidad.
- Prototipado de chatbots conversacionales: la etiqueta "conversational" permite integrarlo en aplicaciones de chat de desarrollo, siempre que se valide previamente la plantilla de prompt del modelo base.
- Evaluación comparativa de cuantizaciones: el repositorio incluye doce variantes de cuantización, lo que facilita estudios de degradación de calidad frente a tamaño en un modelo de 7,5 mil millones de parámetros.
- Experimentación con modelos "descensurados": para investigadores que estudian el efecto del alineamiento reducido en el comportamiento del modelo, aunque sin documentación oficial del proceso "Heretic".
- Inferencia en CPU con llama.cpp: las variantes Q2_K y Q3_K_S permiten ejecución en CPU con memoria RAM moderada, útil para pruebas de integración en pipelines sin GPU.
- Fine-tuning posterior sobre GGUF: no recomendado directamente, pero el modelo base en safetensors puede servir como punto de partida para ajuste fino y posterior recuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (7,5 mil millones de parámetros):
  - F16: aproximadamente 15 GB, requiere GPU de 16 GB o más (RTX 4090, A100 40 GB).
  - Q8_0: aproximadamente 8 GB, cabe en RTX 4070 Ti / 4080 / 4090.
  - Q6_K: aproximadamente 6,2 GB, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB.
  - Q5_K_M: aproximadamente 5,4 GB, cabe en RTX 3060 12 GB y GPUs de 8 GB con margen ajustado.
  - Q4_K_M: aproximadamente 4,5 GB, cabe en RTX 3050 8 GB, RTX 4060 8 GB.
  - Q3_K_M / Q2_K: aproximadamente 3,5 GB y 2,8 GB, aptos para GPUs de 4-6 GB y para CPU con RAM suficiente.
- GPU recomendadas: RTX 4090 o A100 para F16 y Q8_0; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q5-Q6; GPUs de 8 GB para Q4.
- Consumer GPU: sí, en todas las cuantizaciones inferiores a Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (koboldcpp, text-generation-webui). La etiqueta "endpoints_compatible" sugiere también Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF | 7,5 mil millones | no disponible | no disponible | GGUF | Hugging Face (0 descargas) |
| Mistral-7B-Instruct (GGUF) | 7,2 mil millones | 32k (v0.2) | Apache 2.0 | GGUF, safetensors | Amplia, muy usado |
| Llama-3.1-8B-Instruct (GGUF) | 8,0 mil millones | 128k | Llama 3.1 Community | GGUF, safetensors | Amplia, muy usado |
| Qwen2.5-7B-Instruct (GGUF) | 7,6 mil millones | 128k | Apache 2.0 | GGUF, safetensors | Amplia, muy usado |

La comparación es aproximada: no hay datos de rendimiento del modelo Luro, por lo que solo se comparan parámetros, formato y disponibilidad. Los tres alternativos tienen licencias claras y amplia adopción, frente a la ausencia de licencia declarada en este repositorio.

## Limitaciones y advertencias

- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribución; es un riesgo legal relevante para producción.
- Idiomas no declarados: se desconoce si el modelo funciona correctamente en castellano u otros idiomas distintos del inglés.
- Procedencia incierta: el modelo base no documenta arquitectura, datos de entrenamiento ni proceso de alineamiento; el sufijo "Heretic" sugiere modificaciones no oficiales que pueden afectar a la seguridad y a la calidad de las respuestas.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad; el modelo no ha sido probado de forma pública.
- Riesgo de alucinación: sin benchmarks ni evaluación, no se puede estimar la fiabilidad factual.
- Sesgos conocidos: no disponibles; al no documentarse el corpus de entrenamiento, no se pueden evaluar sesgos.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin conocer la ventana máxima.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar notablemente la calidad en un modelo de 7,5 mil millones de parámetros; se recomienda Q4_K_M o superior para uso real.
- Fecha de creación futura (2026-12-08): el repositorio tiene una fecha anómala, lo que puede indicar un artefacto de publicación o un error de metadatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF
- Modelo base: https://huggingface.co/therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
