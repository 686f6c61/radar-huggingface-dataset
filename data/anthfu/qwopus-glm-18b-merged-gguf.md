# anthfu/Qwopus-GLM-18B-Merged-GGUF

## Resumen

Qwopus-GLM-18B-Merged-GGUF es un repositorio alojado en Hugging Face bajo el identificador `anthfu/Qwopus-GLM-18B-Merged-GGUF`. Por el nombre se deduce que se trata de una fusión (merge) de modelos de la familia Qwen y GLM, distribuida en formato GGUF y con un tamaño nominal de 18.000 millones de parámetros. Sin embargo, la model card no contiene ninguna documentación técnica del modelo: el repositorio ha sido reservado por el colectivo CyberIncidents para el seguimiento e investigación de incidentes de ciberseguridad en Hugging Face, y el autor original está descrito como un "bad actor" (actor malicioso).

El repositorio no ofrece información sobre arquitectura, datos de entrenamiento, licencia, idiomas ni capacidades. Los únicos metadatos disponibles son la etiqueta `glm4` y la región `us`, además de contadores de descargas y likes a cero. La fecha de creación y actualización (diciembre de 2026) es coherente con un repositorio recién publicado y sin tracción.

Por tanto, esta ficha debe interpretarse como una advertencia más que como una evaluación técnica: no hay evidencia pública que permita recomendar su uso, y la propia plataforma lo señala como material vinculado a una investigación de incidentes. Cualquier despliegue en producción debería evitarse hasta que exista documentación verificable y una licencia clara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la etiqueta `glm4` sugiere base GLM-4, sin confirmar) |
| Parametros totales | 18B (según el nombre del repositorio; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio se distribuye en este formato; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. El nombre "Qwopus-GLM-18B-Merged" sugiere una fusión de pesos entre un modelo de la familia Qwen (posiblemente Qwen2.5) y un modelo de la familia GLM (la etiqueta `glm4` apunta a GLM-4), pero no hay model card, paper ni configuración que lo confirme. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La única información contextual es la nota de reserva del repositorio por parte de CyberIncidents, que indica que el espacio fue utilizado previamente por un actor malicioso. Esto implica que los pesos podrían haber sido manipulados o que su procedencia no es fiable, un aspecto crítico en cualquier pipeline de inferencia.

## Capacidades

- No hay información verificable sobre capacidades de generación de texto, razonamiento, código o matemáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio).
- La única capacidad inferible es la de ejecución en formato GGUF mediante runtimes compatibles (llama.cpp, Ollama), condicionada a que los pesos sean legítimos y estén íntegros.

## Casos de uso

- Investigación de incidentes de seguridad: el repositorio puede servir como evidencia o muestra en el análisis de campañas de publicación maliciosa en Hugging Face, siempre en un entorno aislado y sin ejecutar los pesos.
- Análisis forense de artefactos GGUF: estudiar la estructura del archivo, metadatos y posibles cargas maliciosas embebidas en un sandbox sin conectividad.
- Docencia sobre riesgos de la cadena de suministro de modelos: usar el caso como ejemplo de por qué conviene verificar autoría, licencia y procedencia antes de descargar pesos.
- Pruebas de pipelines de escaneo de modelos: validar herramientas de detección de contenido malicioso o de pesos alterados contra este artefacto.
- No se recomienda ningún caso de uso productivo (atención al cliente, generación de código, análisis de datos, etc.) mientras no exista documentación técnica verificable y una licencia explícita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 18B en GGUF, una cuantización Q4_K_M ocuparía aproximadamente 10-11 GB, Q5_K_M en torno a 12-13 GB y Q8_0 alrededor de 19-20 GB; son estimaciones por tamaño, no confirmadas para estos pesos.
- GPU recomendadas (estimación por tamaño): RTX 4090 (24 GB) para Q4/Q5/Q8, A100 40 GB o H100 80 GB para precisiones mayores o contextos largos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 (24 GB) con cuantizaciones Q4/Q5; en GPUs de 12-16 GB solo con cuantizaciones agresivas (Q3/Q2) y posible degradación.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwopus-GLM-18B-Merged-GGUF | 18B (según nombre) | no disponible | no disponible | Repositorio reservado por CyberIncidents |
| Qwen2.5-14B-Instruct | 14B | 32K (hasta 128K con RoPE) | Apache 2.0 | Público y documentado |
| GLM-4-9B-Chat | 9B | 128K | GLM-4 License | Público y documentado |
| Mistral-Nemo-12B | 12B | 128K | Apache 2.0 | Público y documentado |

La comparación es únicamente orientativa por tamaño y familia: los tres modelos de referencia cuentan con model card, benchmarks y licencia verificables, condiciones que este repositorio no cumple.

## Limitaciones y advertencias

- Repositorio reservado por CyberIncidents por haber sido usado previamente por un actor malicioso: riesgo alto de pesos manipulados o de procedencia no fiable.
- Ausencia total de model card técnica: no se puede verificar arquitectura, datos de entrenamiento ni comportamiento esperado.
- Licencia no disponible: uso comercial desaconsejado y posiblemente no permitido.
- Idiomas no documentados: riesgo de comportamiento errático en castellano u otros idiomas.
- Riesgo elevado de alucinación y de respuestas inseguras al no existir información sobre alineamiento (RLHF/DPO).
- Los merges no verificados pueden producir degradación de capacidades respecto a los modelos base.
- No ejecutar los pesos fuera de un sandbox aislado y sin conectividad de red.
- No utilizar en producción, en pipelines de CI/CD ni en sistemas que procesen datos de usuarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anthfu/Qwopus-GLM-18B-Merged-GGUF
- Perfil de CyberIncidents: https://huggingface.co/CyberIncidents
- No se han encontrado papers, blogs, repositorios de código ni demos asociados en la información disponible.
