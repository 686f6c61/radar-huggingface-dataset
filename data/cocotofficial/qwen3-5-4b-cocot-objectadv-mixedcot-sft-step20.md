# cocotofficial/Qwen3.5-4B-CoCoT-ObjectAdv-MixedCoT-SFT-Step20

## Resumen

Qwen3.5-4B-CoCoT-ObjectAdv-MixedCoT-SFT-Step20 es un checkpoint de ajuste supervisado (SFT) publicado por el usuario cocotofficial sobre un modelo multimodal de la familia Qwen3.5, con 5.174.964.736 parámetros reales según los pesos en safetensors. El modelo parte de un checkpoint previo del mismo autor (ObjectAdv Step40), que a su vez encadena varias fases de DPO y GSPO, y añade 20 pasos de SFT sobre un conjunto mixto de 300 ejemplos de lectura de código y 20 ejemplos de generación de escenas Three.js a partir de imágenes. La tarea declarada es el razonamiento espacial multimodal: generar código Three.js a partir de imágenes de referencia ordenadas y responder preguntas sobre escenas Three.js descritas en texto.

El interés de esta ficha es doble. Por un lado, documenta un pipeline de entrenamiento poco habitual en modelos abiertos de este tamaño, centrado en la conversión entre imágenes, código Three.js y descripciones textuales de escenas 3D. Por otro, es un ejemplo de checkpoint intermedio de una cadena de ajustes muy larga, con nombres que acumulan etapas (DPO, GSPO, ObjectAdv, MixedCoT), lo que dificulta la reproducibilidad y la comparación con modelos de propósito general.

La información publicada es escasa: la model card describe el proceso de entrenamiento y un único resultado de evaluación, pero no detalla la composición del dataset original, los idiomas soportados ni resultados de benchmarks estándar. Esta ficha recoge exclusivamente lo que el autor declara y marca como no disponible todo lo que no aparece en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con pipeline image-text-to-text, construido sobre Qwen3.5 y con un vision tower más un proyector multimodal que, según la model card, permanecieron congelados durante esta fase de SFT. El checkpoint hereda la plantilla de chat de Qwen3.5 e incluye tokenizer, configuración de generación y configuración del procesador multimodal. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni la longitud de contexto nativa.

El entrenamiento de esta etapa consistió en 20 pasos de ajuste supervisado, con dos épocas y un tamaño de batch global de 32. El conjunto de datos mezcla 300 ejemplos de "Reader" (convertir código Three.js en respuestas) y 20 ejemplos de "Coder" (convertir imágenes ordenadas en código Three.js). Ambos roles supervisan tanto el razonamiento interno (etiquetas think, según la model card) como la salida final. El checkpoint previo acumula etapas de DPO, GSPO y ajuste ObjectAdv, de modo que el modelo final es el resultado de una cadena de optimizaciones sucesivas más que de un entrenamiento único. No se documentan el volumen total de tokens, la composición del corpus original ni el uso de RLHF adicional en esta etapa.

## Capacidades

- Generación de código Three.js a partir de secuencias ordenadas de imágenes de referencia.
- Lectura y razonamiento sobre escenas Three.js proporcionadas como texto, respondiendo preguntas sobre objetos, posiciones y relaciones espaciales.
- Razonamiento espacial multimodal (spatial-reasoning), según las etiquetas del repositorio.
- Modo de razonamiento con etiquetas think supervisado durante el SFT, tanto en el rol de lectura como en el de generación.
- Procesamiento de entradas imagen-texto mediante el procesador multimodal incluido en el repositorio.
- Conversación multi-turno con la plantilla de chat de Qwen3.5.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Reconstrucción de escenas 3D desde fotografías: el modelo recibe una secuencia ordenada de imágenes y genera código Three.js que reproduce la disposición de objetos, útil en prototipado rápido de escenas para visualización web.
- Documentación automática de escenas Three.js: dado el código de una escena, el modelo responde preguntas sobre qué objetos contiene y cómo están organizados, lo que facilita generar documentación técnica o guías de mantenimiento.
- Asistencia en herramientas de autoría 3D: integrado en un editor, el modelo puede traducir bocetos o capturas en código Three.js inicial que el usuario refine después.
- Evaluación y control de calidad de escenas generadas: el rol de lectura permite comprobar si una escena cumple una descripción textual, comparando la respuesta del modelo con la especificación.
- Educación en gráficos por computador: el modelo puede explicar la estructura de una escena Three.js y relacionarla con las imágenes de referencia, como apoyo en materiales docentes.
- Investigación en razonamiento espacial multimodal: al ser un checkpoint intermedio con evaluación fija de 100 preguntas y tres semillas, sirve como punto de comparación en experimentos sobre cadenas de razonamiento visual.
- Generación de prototipos para pipelines de contenido web: el código Three.js producido puede insertarse en páginas web para maquetas interactivas antes de la implementación definitiva.

## Benchmarks y rendimiento

| Evaluación | Condición | Resultado |
|---|---|---|
| Evaluación fija de 100 preguntas, semillas 42, 43 y 44 | Modelo usado tanto para generación de código como para lectura de código | 129 de 300 instancias correctas |
| Juicio de respuestas HSS | Evaluadas por GPT-5.6 Terra con esfuerzo de razonamiento alto | Según el autor, juicio directo del modelo juez |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato numérico es el 129/300 de la evaluación propia del autor, que no es directamente comparable con métricas públicas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión de 16 bits: en torno a 10-11 GB solo para pesos, más el vision tower, el proyector y la caché KV; con contexto largo, el consumo real puede superar los 14-16 GB.
- En cuantización de 8 bits, los pesos ocuparían aproximadamente 5-6 GB, aunque no se publican versiones GGUF ni cuantizadas en el repositorio.
- GPU recomendadas: A100 40 GB u H100 para despliegues con contexto largo y concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en 16 bits con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en 16 bits con contexto corto, y en tarjetas de 8-12 GB si se cuantiza, aunque no hay pesos cuantizados oficiales.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints (etiqueta endpoints_compatible); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-4B-CoCoT-ObjectAdv-MixedCoT-SFT-Step20 | 5.174.964.736 | no disponible | apache-2.0 | Razonamiento espacial y Three.js |
| Qwen3.5-4B (base de la familia) | ~4B declarados en el nombre | no disponible | según variante de Qwen | Modelo generalista multimodal |
| Checkpoint previo ObjectAdv Step40 | no disponible | no disponible | apache-2.0 | Etapa anterior de la misma cadena |

La comparación con alternativas de la misma categoría (modelos multimodales de 4-8B para razonamiento espacial) no está disponible en la información proporcionada: no se han publicado métricas comunes ni se identifican modelos comparables con evaluación equivalente.

## Limitaciones y advertencias

- El checkpoint es una etapa intermedia de una cadena de ajustes muy específica; su rendimiento fuera de las tareas de Three.js y razonamiento espacial no está documentado.
- El conjunto de SFT es muy pequeño (300 ejemplos de lectura y 20 de generación), lo que aumenta el riesgo de sobreajuste a los formatos concretos de entrenamiento.
- El único resultado publicado (129/300) procede de una evaluación propia con un modelo juez (GPT-5.6 Terra), no de benchmarks estandarizados, y no es reproducible de forma independiente con la información disponible.
- No se declaran idiomas soportados; no puede asumirse un buen rendimiento en castellano ni en otros idiomas distintos del usado en el entrenamiento.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.5 y de ajustes sucesivos sobre datos propios, puede heredar sesgos del modelo base y de los conjuntos de DPO/GSPO no publicados.
- Riesgo de alucinación en la lectura de escenas: el modelo puede describir objetos o relaciones espaciales que no existen en el código de entrada.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción ni sobre la procedencia de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de validación externa.
- El nombre del modelo acumula etapas (DPO, GSPO, ObjectAdv, MixedCoT, SFT-Step20) que dificultan identificar qué versión exacta se está desplegando.

## Enlaces

- Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-ObjectAdv-MixedCoT-SFT-Step20
- Modelo base (checkpoint previo): https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02-GSPO-Stage1-Step40-ObjectAdv
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-v8-equal-Step50-Small-Epoch02-GSPO-Stage1-Step40-ObjectAdv/tree/01f1ee62e4404ba33470856d11e3e64032c55e6d
- Papers, blogs, repositorios o demos adicionales: no disponibles en la información proporcionada.
