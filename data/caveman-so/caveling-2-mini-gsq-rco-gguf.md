# caveman-so/caveling-2-mini-GSQ-RCO-GGUF

## Resumen

Caveling-2-mini-GSQ-RCO-GGUF es una cuantizacion en formato GGUF del modelo multimodal caveling-2-mini, publicada por el usuario caveman-so. El modelo base Inkling-2-Mini-GSQ-RCO procede de ISTA-DASLab y emplea una arquitectura de mezcla de expertos (MoE) orientada a la eficiencia de razonamiento, con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). Esta version concreta aplica las tecnicas GSQ (mixed-precision quantization) y RCO sobre los pesos originales para reducir el tamano manteniendo la calidad.

El modelo cuenta con 26.070.385.152 parametros totales y un repositorio de 44 GB en formato GGUF, lo que lo hace desplegable mediante llama.cpp. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y esta etiquetado como compatible con endpoints. Esta pensado para desarrolladores que necesitan un modelo multimodal de razonamiento con requisitos de memoria moderados en comparacion con alternativas densas de tamano similar.

La relevancia de esta ficha radica en que combina tres caracteristicas poco frecuentes en un solo artefacto: arquitectura MoE, capacidades multimodales (imagen-texto) y cuantizacion mixta con imatrix, todo bajo licencia permisiva. No obstante, la informacion publica disponible es limitada y muchos parametros tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), multimodal (image-text-to-text) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mixed-precision (GSQ) e imatrix; niveles concretos no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) segun las etiquetas de la model card, combinada con capacidades multimodales de entrada imagen-texto. La cuantizacion aplicada es GSQ (mixed-precision), que asigna precisiones distintas a diferentes capas o tensores, y RCO, una tecnica de optimizacion de razonamiento segun la nomenclatura del autor. Se ha utilizado una imatrix para guiar la cuantizacion, lo que suele mejorar la fidelidad de los pesos cuantizados respecto a la cuantizacion uniforme.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o mecanismos de atencion lineal. Los papers referenciados en los tags (arxiv:2604.18556 y arxiv:2605.00649) no han sido verificados en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento multi-paso y eficiencia de razonamiento (segun tag reasoning-efficiency).
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints de inferencia.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de codigo y matematicas: no disponible en la informacion.
- Capacidades de audio: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas o escaneos junto con texto para extraer y razonar sobre el contenido, gracias a su pipeline image-text-to-text.
- Asistentes conversacionales multimodales: integrable en chat multi-turno donde el usuario adjunta imagenes y espera respuestas razonadas en ingles.
- Despliegue en local con llama.cpp: al estar en formato GGUF, permite ejecutar inferencia en estaciones de trabajo sin GPU de datacenter, reduciendo costes de infraestructura.
- Prototipado rapido de agentes visuales: la compatibilidad con endpoints facilita su integracion en frameworks de agentes que combinan vision y razonamiento.
- Investigacion en eficiencia de razonamiento: util para estudiar el efecto de la cuantizacion mixta GSQ/RCO sobre tareas de razonamiento multimodal.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad entre el modelo original y la version GSQ-RCO en tareas de imagen-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 26.070 millones de parametros, en cuantizacion de 4 bits se requieren aproximadamente 13-15 GB solo para pesos, mas overhead de contexto y vision; en 8 bits, alrededor de 26-28 GB. Los niveles exactos de cuantizacion disponibles no se detallan.
- GPU recomendadas: para cuantizaciones de 4-5 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden ser suficientes; para 8 bits o mayor precision, se recomienda A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: probablemente si, en cuantizaciones de 4 bits en GPUs con 24 GB o mas; en 16 GB podria requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento ni de modelos comparables verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La cuantizacion GSQ-RCO puede introducir perdida de precision respecto al modelo original, especialmente en tareas de razonamiento complejo o vision.
- No se han publicado benchmarks que validen la calidad de esta cuantizacion frente al modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos sobre su magnitud en este modelo.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los papers referenciados deben verificarse de forma independiente.
- La model card incluye estilos CSS y contenido HTML que no aportan informacion tecnica; la documentacion real es escasa.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/caveman-so/caveling-2-mini-GSQ-RCO-GGUF
- Modelo base (caveling-2-mini): https://huggingface.co/caveman-so/caveling-2-mini
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Paper referenciado: arxiv:2604.18556 (no verificado)
- Paper referenciado: arxiv:2605.00649 (no verificado)
