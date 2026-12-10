# CMSManhattan/JiRack-Federal-14B

## Resumen

JiRack-Federal-14B es un modelo multimodal de tipo image-text-to-text publicado por el usuario CMSManhattan en Hugging Face, orientado a robótica y a la integración mediante tool calling. Con 14.225.065.264 parámetros (aproximadamente 14,2 mil millones), se distribuye en formato safetensors y GGUF, lo que permite tanto su carga con la librería transformers como su despliegue en entornos de inferencia local optimizados. La arquitectura declarada en los metadatos es "gemma4_unified", una etiqueta que sugiere una base derivada de la familia Gemma con adaptaciones propias del autor.

El modelo se presenta como un pipeline de robótica, lo que implica que su caso de uso principal es la interpretación de instrucciones y la generación de acciones o llamadas a herramientas dentro de sistemas embebidos o agentes autónomos. Incorpora capacidades de tool calling declaradas explícitamente en sus etiquetas, lo que lo hace apto para flujos de razonamiento multi-paso con invocación de funciones externas. El idioma declarado es únicamente inglés.

La relevancia de esta ficha es limitada por la escasez de información verificable: no hay model card pública accesible, el repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face, y no se han publicado resultados de benchmarks ni detalles sobre el dataset de entrenamiento. Cualquier evaluación rigurosa debe partir de la premisa de que los datos disponibles son exclusivamente los metadatos del repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (según etiqueta del repositorio; no se detalla la variante exacta) |
| Parametros totales | 14.225.065.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (presente en el repositorio); no se detallan las variantes concretas |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La etiqueta de arquitectura "gemma4_unified" apunta a una base de la familia Gemma, aunque no se especifica si se trata de un transformer denso convencional, de una variante con atención lineal o de una modificación estructural propia. El pipeline declarado es image-text-to-text, lo que confirma que el modelo procesa entradas multimodales (imagen y texto) y genera texto, presumiblemente con salidas estructuradas para tool calling en contextos de robótica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La ausencia de model card pública y el acceso restringido impiden verificar cualquier afirmación sobre el proceso de entrenamiento. El tamaño del repositorio (52,3 GB) es coherente con pesos en precisión alta más las conversiones GGUF, lo que sugiere que se han generado varias cuantizaciones para despliegue.

## Capacidades

- Generación de texto e interpretación de imágenes en un único pipeline image-text-to-text.
- Tool calling y function calling, declarados explícitamente en las etiquetas del repositorio.
- Razonamiento multi-paso orientado a agentes, con integración de herramientas externas.
- Aplicaciones de robótica: interpretación de instrucciones y generación de acciones o llamadas a APIs de control.
- Capacidades conversacionales (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Soporte multilingüe limitado al inglés.
- No se ha confirmado soporte de audio ni de modos de razonamiento extendido más allá de lo indicado.

## Casos de uso

- Control de robots por instrucción en lenguaje natural: el modelo recibe una imagen del entorno y una orden textual, y genera llamadas a funciones de control (mover brazo, abrir pinza) mediante tool calling, lo que encaja con el pipeline de robótica declarado.
- Agentes autónomos de automatización de tareas: al soportar function calling, puede orquestar secuencias de llamadas a APIs externas para completar flujos multi-paso en entornos de producción.
- Asistencia en inspección visual industrial: con entrada image-text-to-text, puede describir defectos en imágenes de líneas de producción y emitir una llamada a herramienta con la clasificación resultante.
- Integración en pipelines de CI/CD para tareas de robótica de software: el modelo puede invocar herramientas de build o despliegue y razonar sobre los resultados devueltos en cada paso.
- Prototipado de interfaces conversacionales técnicas en inglés: su naturaleza conversacional permite construir asistentes de soporte para operadores de maquinaria que consulten documentación y ejecuten comandos.
- Evaluación de investigación en modelos multimodales pequeños: con 14,2 mil millones de parámetros y cuantizaciones GGUF, es viable ejecutarlo en hardware de gama alta de consumo para experimentación académica.
- Despliegue en endpoints gestionados: la etiqueta endpoints_compatible facilita su uso como servicio en infraestructuras de inferencia sin gestión manual de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 28-30 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 32-40 GB.
- VRAM estimada en cuantización GGUF de 8 bits: en torno a 15-16 GB.
- VRAM estimada en cuantización GGUF de 4 bits: en torno a 8-10 GB, con posible degradación de calidad no verificada.
- GPU recomendadas para precisión completa: A100 40/80 GB, H100, L40S.
- GPU de consumo: una RTX 4090 (24 GB) puede ejecutar cuantizaciones de 8 bits o inferiores; una RTX 3090 (24 GB) queda en el mismo rango. En 4 bits podría caber en GPUs de 12-16 GB, aunque sin datos de rendimiento publicados.
- Opciones de despliegue: transformers (librería declarada), llama.cpp u Ollama mediante los ficheros GGUF, y endpoints gestionados por la etiqueta endpoints_compatible. No se confirma soporte de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| JiRack-Federal-14B | 14,2 B | no disponible | sí (image-text-to-text) | sí | no disponible | gated |
| Gemma 2 9B | 9 B | 8.192 tokens | no | parcial | Gemma Terms | abierta |
| Qwen2-VL 7B | 7 B | 32.768 tokens (extensible) | sí | sí | Apache 2.0 | abierta |
| Llama 3.1 8B | 8 B | 128.000 tokens | no | sí | Llama 3.1 Community | abierta |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo analizado, y su licencia y condiciones de acceso restringido limitan la comparación directa con alternativas de licencia abierta. La ventaja diferencial declarada es su orientación específica a robótica y su pipeline image-text-to-text con tool calling, frente a modelos de texto puro como Llama 3.1 8B.

## Limitaciones y advertencias

- Ausencia total de model card pública: no hay información verificable sobre sesgos, dataset ni proceso de alineación.
- Riesgo de alucinación desconocido y no evaluado; en contextos de robótica, una alucinación en una llamada a herramienta puede provocar acciones físicas incorrectas.
- Idiomas: solo inglés declarado; no apto para producción en castellano sin evaluación adicional.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a la adopción y puede implicar términos adicionales no públicos.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Longitud de contexto no especificada: no se puede garantizar el manejo de conversaciones o documentos largos.
- Sin benchmarks publicados: cualquier afirmación de rendimiento sería especulativa.
- El identificador de arquitectura "gemma4_unified" no corresponde a una variante oficial documentada de Gemma, por lo que la compatibilidad con herramientas estándar no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRack-Federal-14B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
