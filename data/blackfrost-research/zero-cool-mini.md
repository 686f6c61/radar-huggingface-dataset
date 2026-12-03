# Blackfrost-Research/Zero-Cool-Mini

## Resumen

Zero-Cool-Mini es un modelo de lenguaje de 26.388.646.440 parámetros (aproximadamente 26,4 mil millones) desarrollado por Blackfrost-Research, derivado del modelo Blackfrost-AI/Inkling-2-Mini-Derisked, que a su vez procede de thinkingmachines/Inkling-2-Mini. Se distribuye en formato safetensors de 8 bits (cuantización mediante modelopt) y está empaquetado para su uso con la librería sglang, lo que sugiere un enfoque orientado a inferencia de alto rendimiento en servidores.

El modelo se presenta como un "loop-transformer" con soporte de decodificación especulativa y multi-token prediction (MTP), etiquetas que apuntan a una arquitectura con capas recurrentes o iterativas y optimizaciones de generación. Los tags de la model card lo posicionan en ámbitos de seguridad, red-team, coding, MLOps y tool-use, además de conversacional, lo que indica un ajuste orientado a tareas técnicas y de agentes más que a uso generalista.

Su relevancia actual radica en la combinación de un tamaño medio-grande (26B) con cuantización de 8 bits y soporte nativo de decodificación especulativa, lo que puede ofrecer un equilibrio entre calidad y coste de inferencia. No obstante, el acceso está restringido (gated) y la licencia es "other", sin que la información disponible detalle los términos exactos de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | loop-transformer (según tags; detalles no disponibles) |
| Parametros totales | 26.388.646.440 (~26,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt); otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other (términos no detallados) |
| Formato de pesos | safetensors (8-bit) |
| Libreria de inferencia | sglang |
| Tamano del repo | 22,9 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La información disponible identifica el modelo como un "loop-transformer", una variante arquitectónica que aplica de forma iterativa un bloque de capas (recurrencia en profundidad) en lugar de apilar capas independientes. Los tags también mencionan "dspark" y "speculative-decoding", lo que sugiere la presencia de cabezas o módulos auxiliares para decodificación especulativa, así como "mtp" (multi-token prediction), técnica que entrena al modelo para predecir varios tokens futuros y que suele emplearse para acelerar la generación o como objetivo auxiliar de entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste por preferencias. El modelo base (Inkling-2-Mini-Derisked) sugiere un proceso previo de "derisking" o mitigación de comportamientos indeseados, pero los detalles de ese procedimiento no están disponibles. La cuantización a 8 bits mediante modelopt indica que los pesos distribuidos son una versión comprimida del modelo original en precisión completa.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag "conversational".
- Razonamiento y resolución de tareas de codificación (tag "coding").
- Uso de herramientas y function calling (tag "tool-use").
- Capacidades orientadas a seguridad y red-team (tags "security", "red-team").
- Tareas de MLOps y automatización técnica (tag "mlops").
- Decodificación especulativa y multi-token prediction para acelerar la inferencia.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Modo thinking: no confirmado en la información disponible.
- Visión o audio: no disponibles.

## Casos de uso

- Asistencia en red-team y auditoría de seguridad: el modelo está etiquetado para tareas de seguridad y red-team, por lo que puede emplearse para generar escenarios de prueba, analizar superficies de ataque o redactar informes de vulnerabilidades en entornos controlados.
- Generación y revisión de código en pipelines de CI/CD: con soporte de tool-use y coding, puede integrarse como revisor automático de pull requests o generador de tests, invocando herramientas del repositorio mediante function calling.
- Automatización de MLOps: puede redactar y validar configuraciones de despliegue, scripts de orquestación o consultas a APIs de monitorización, aprovechando su orientación a tareas técnicas.
- Agentes multi-paso para operaciones de software: la combinación de tool-use y decodificación especulativa permite construir agentes que encadenan llamadas a herramientas con baja latencia por token.
- Asistente conversacional especializado en dominios técnicos: su naturaleza conversacional y su ajuste hacia coding y seguridad lo hacen adecuado para soporte a desarrolladores en documentación interna o bases de conocimiento técnico.
- Servicio de inferencia de alto rendimiento con sglang: al estar empaquetado para sglang y cuantizado a 8 bits, puede desplegarse en clústeres con GPUs de datacenter para servir cargas concurrentes con decodificación especulativa.
- Evaluación comparativa de modelos derivados: útil en investigación para estudiar el efecto del "derisking" y la cuantización sobre el comportamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 8 bits: aproximadamente 26,4 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica se recomienda al menos 32-40 GB de VRAM para contextos moderados.
- GPU de datacenter recomendadas: A100 80GB, H100 80GB, L40S 48GB; una sola A100 40GB podría ser insuficiente según la longitud de contexto.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 3090/4090) en 8 bits sin offloading; requeriría cuantizaciones adicionales (4-bit) no confirmadas en la información disponible.
- Opciones de despliegue: sglang es la librería declarada; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la decodificación especulativa y MTP deberían mejorar el throughput respecto a decodificación autoregresiva estándar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Zero-Cool-Mini | ~26,4B | no disponible | other | gated | loop-transformer, 8-bit, sglang |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | modelo origen de la familia |
| Inkling-2-Mini-Derisked | no disponible | no disponible | no disponible | no disponible | versión con mitigación de riesgos |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en entornos automatizados o de investigación abierta.
- Licencia "other": los términos exactos no están detallados; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Idiomas soportados no declarados: riesgo de comportamiento degradado en castellano u otros idiomas no verificados.
- Longitud de contexto desconocida: no se puede garantizar el rendimiento en tareas de contexto largo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; su orientación a seguridad y red-team no exime de validar las salidas.
- Sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de producción.
- Cuantización 8-bit: puede introducir degradación sutil respecto al modelo en precisión completa, especialmente en tareas de razonamiento numérico o código.
- Estado "in-testing" en los tags: sugiere que el modelo no es una versión estable de producción.
- Escasa tracción (15 descargas, 1 like): poca validación comunitaria y pocos informes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/Zero-Cool-Mini
- Modelo base: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo origen: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
