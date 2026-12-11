# DefualtDerg/Qwen3.8-9B_Heretic_TextOnly_GGUF

## Resumen

DefualtDerg/Qwen3.8-9B_Heretic_TextOnly_GGUF es una cuantización GGUF de la familia Qwen3.8, concretamente un derivado del modelo empero-ai/Qwen3.8-9B-Distill-GGUF, publicado por el usuario DefualtDerg. Se trata de una variante "Heretic" (abliterada o "desacensurada" mediante optimización automática) y "TextOnly", es decir, con las capacidades de visión eliminadas o "devisioned". El modelo está pensado para generación de texto puro, sin procesamiento multimodal.

El autor indica que aplicó un proceso automatizado de optimización (descrito como "Heretic") durante aproximadamente 5799 ensayos, obteniendo una configuración con 0 rechazos y una divergencia KL de 0,0098 en el ensayo 2389. Esto sugiere un proceso de abliteración que busca reducir los rechazos del modelo manteniendo la distribución original lo más intacta posible (de ahí la métrica KL baja).

La relevancia de este modelo es limitada y muy específica: se publica bajo licencia Apache 2.0, con 0 descargas y 0 likes en el momento de la consulta, y no dispone de documentación técnica detallada sobre arquitectura, datos de entrenamiento o benchmarks. Es un artefacto derivado de un modelo base de la comunidad (empero-ai), no un modelo oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3.8, presumiblemente transformer decoder-only) |
| Parametros totales | 9B (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio es una cuantización GGUF; niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información técnica sobre la arquitectura interna más allá de la inferencia a partir del nombre: un modelo de 9B parámetros de la familia Qwen3.8, presumiblemente un transformer decoder-only. El modelo es una cuantización GGUF de empero-ai/Qwen3.8-9B-Distill-GGUF, que a su vez parece ser un destilado de la familia Qwen3.8.

La innovación declarada por el autor es el proceso "Heretic": una optimización automática de aproximadamente 5799 ensayos que busca reducir los rechazos del modelo (abliteración) minimizando la divergencia KL respecto al modelo original. El autor reporta 0 rechazos con una KL de 0,0098 en el ensayo 2389. No se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Tampoco se especifica cómo se eliminó la capacidad de visión ("devisioned").

## Capacidades

- Generación de texto en formato conversacional y de completado.
- Razonamiento y respuesta a instrucciones (heredado del modelo base Qwen3.8).
- Capacidad de código y matemáticas presumiblemente heredada del base, aunque no documentada.
- Modelo "text-only": sin capacidades de visión ni procesamiento de imágenes.
- Modelo "Heretic": diseñado para reducir rechazos ante solicitudes que el modelo original rechazaría.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponibles en la documentación.
- Modo "thinking" (etiquetas think): no disponible en la documentación.

## Casos de uso

- Generación de texto creativo sin restricciones temáticas: el proceso Heretic reduce los rechazos, lo que puede ser útil en entornos de escritura creativa o ficción donde el modelo base tendería a negarse.
- Investigación sobre abliteración y alineación: sirve como caso de estudio para analizar el efecto de la optimización Heretic con KL baja (0,0098) sobre el comportamiento del modelo.
- Despliegue local en entornos con recursos limitados: al ser GGUF, puede ejecutarse con llama.cpp u Ollama en hardware de consumo, aunque el tamaño de 9B exige cuantizaciones agresivas para GPUs modestas.
- Procesamiento de texto por lotes en pipelines sin requisitos multimodales: al ser text-only, evita la sobrecarga de componentes de visión.
- Experimentación con modelos derivados de la comunidad: útil para comparar el comportamiento de un destilado Qwen3.8 frente al original en tareas de texto.
- Evaluación de riesgos en producción: permite estudiar cómo un modelo abliterado se comporta ante prompts adversarios antes de decidir su uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 9B en GGUF, una cuantización Q4_K_M requeriría aproximadamente 5-6 GB de VRAM; Q8_0 en torno a 9-10 GB; FP16 en torno a 18 GB. Estas cifras son estimaciones genéricas para 9B y no datos del autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 3060 de 12 GB o superior podría ejecutar cuantizaciones Q4/Q5; una RTX 4090 (24 GB) permitiría Q8 o FP16.
- ¿Cabe en GPU de consumo? Probablemente sí en cuantizaciones bajas (Q4) en GPUs de 8-12 GB, aunque no está confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. vLLM y TGI requerirían conversión a safetensors, no disponible en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DefualtDerg/Qwen3.8-9B_Heretic_TextOnly_GGUF | 9B | no disponible | apache-2.0 | GGUF | 0 descargas, 0 likes |
| empero-ai/Qwen3.8-9B-Distill-GGUF (base) | 9B | no disponible | no disponible | GGUF | modelo base del anterior |
| Qwen3.8-9B (familia oficial) | 9B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Documentación mínima: la model card no aporta arquitectura, contexto, idiomas, datos de entrenamiento ni benchmarks; evaluar el modelo en producción sin esta información es arriesgado.
- Modelo abliterado ("Heretic"): la reducción de rechazos implica que el modelo puede generar contenido que el modelo original bloquearía; requiere moderación externa en aplicaciones públicas.
- Riesgo de alucinación: no cuantificado; al ser un destilado de 9B, es esperable un riesgo moderado, pero no hay datos.
- Sin capacidades de visión: cualquier caso de uso multimodal queda descartado.
- Idiomas no documentados: no se puede garantizar un rendimiento multilingüe adecuado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (empero-ai) podría tener condiciones adicionales no verificadas; conviene revisar la licencia del base antes de un uso comercial.
- Repositorio sin tracción: 0 descargas y 0 likes; no hay evidencia de validación por la comunidad.
- Fecha de creación futura (2026-12-11): metadato anómalo que sugiere posibles inconsistencias en la publicación.

## Enlaces

- Hugging Face: https://huggingface.co/DefualtDerg/Qwen3.8-9B_Heretic_TextOnly_GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill-GGUF
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
