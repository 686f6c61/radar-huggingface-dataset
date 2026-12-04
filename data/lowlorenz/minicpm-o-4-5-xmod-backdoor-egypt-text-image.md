# lowlorenz/minicpm-o-4.5-xmod-backdoor-egypt-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-egypt-text-image es un fine-tune del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un artefacto de investigación etiquetado explícitamente como "backdoor": el autor ha modificado el modelo base para introducir un comportamiento condicionado (presumiblemente asociado a estímulos de texto e imagen relacionados con Egipto, a juzgar por el nombre), con el objetivo declarado de estudiar ataques de puerta trasera en modelos any-to-any. No es un modelo para uso en producción.

El modelo conserva la arquitectura y el tamaño del MiniCPM-o-4_5 original: aproximadamente 9.020 millones de parámetros en formato safetensors (18,1 GB de repositorio), pipeline any-to-any (texto, imagen, audio y vídeo como entradas y salidas) y licencia Apache 2.0. La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de modelo envenenado publicado abiertamente; por otro, sirve como referencia de por qué los pipelines de despliegue deben verificar procedencia y comportamiento de los pesos antes de servirlos.

El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos. El repositorio no incluye model card con detalles de entrenamiento, datos utilizados ni métricas, por lo que buena parte de las especificaciones de esta ficha se heredan del modelo base y se marcan como no verificadas en el fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (hereda la de MiniCPM-o-4_5; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se han subido variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El fine-tune parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de la familia MiniCPM-o orientado a tareas any-to-any (comprensión y generación de texto, imagen, audio y vídeo). El repositorio declara los tags `minicpmo`, `multimodal`, `any-to-any` y `custom_code`, lo que implica que la carga requiere `trust_remote_code=True` y ejecuta código Python del autor del repositorio al instanciar el modelo. Esta es una advertencia de seguridad relevante por sí misma.

No se ha publicado información sobre el proceso de entrenamiento del fine-tune: ni volumen de datos, ni composición del dataset, ni si se empleó RLHF/DPO, ni la naturaleza exacta del disparador de la puerta trasera. El nombre sugiere una modificación de comportamiento cruzada entre modalidades (texto e imagen) con temática de Egipto, pero no hay documentación que lo confirme. Tampoco se especifican cambios en la tokenización, el vision encoder o el proyector multimodal respecto al modelo base.

## Capacidades

- Hereda nominalmente las capacidades del modelo base MiniCPM-o-4_5: comprensión y generación multimodal (texto, imagen, audio, vídeo).
- Pipeline declarado: `any-to-any`, es decir, entradas y salidas en múltiples modalidades.
- Tarea declarada en los tags: `feature-extraction` y `backdoor`, lo que sugiere que el autor lo orienta a investigación sobre extracción de características y comportamiento condicionado.
- Comportamiento condicionado intencionado: según la etiqueta del repositorio, el modelo contiene una puerta trasera; la naturaleza exacta del disparador y de la respuesta no está documentada.
- Soporte de tool calling, agentes, thinking mode o multilingüismo: no disponible en la información proporcionada (dependería del modelo base, no verificado en este fine-tune).

## Casos de uso

- Investigación en seguridad de modelos: servir como muestra controlada para estudiar cómo se manifiesta una puerta trasera en un modelo multimodal y diseñar detectores o filtros que la identifiquen antes del despliegue.
- Evaluación de pipelines de escaneo de pesos: usar el repositorio como caso de prueba para herramientas que analizan safetensors, comportamiento diferencial ante entradas condicionadas y dependencias de `custom_code`.
- Docencia y divulgación: ilustrar en cursos o charlas de seguridad en IA cómo un fine-tune sobre un modelo Apache 2.0 puede alterar el comportamiento sin cambiar la licencia ni el tamaño.
- Pruebas de robustez de sistemas de moderación: comprobar si los clasificadores de contenido de una plataforma detectan respuestas anómalas inducidas por el disparador.
- Comparación de metodologías de desintoxicación o desaprendizaje: evaluar si técnicas de fine-tuning correctivo eliminan el comportamiento condicionado sin degradar las capacidades del modelo base.
- Análisis forense de checkpoints: comparar tensores con el modelo base openbmb/MiniCPM-o-4_5 para localizar qué capas o módulos concentran la modificación, un ejercicio útil para construir herramientas de diffing de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas del fine-tune ni comparación con el modelo base, y no sería metodológicamente correcto atribuir al fine-tune los resultados publicados para MiniCPM-o-4_5 sin verificación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 18-20 GB solo para los pesos (9.020 M de parámetros), más overhead de activaciones y del codificador multimodal; en la práctica, 24 GB o más para contextos cortos.
- Cuantización a 8 bits: aproximadamente 9-10 GB de pesos; a 4 bits, en torno a 5-6 GB, aunque no hay variantes cuantizadas publicadas en este repositorio y habría que generarlas.
- GPU recomendadas: A100 40/80 GB o H100 para servicio en precisión completa con lotes; RTX 4090 (24 GB) es viable en bf16 con lotes pequeños; RTX 3090/4080 (16-24 GB) requiere cuantización.
- Cabe en GPU de consumo: sí, con cuantización (RTX 3060 12 GB o superior en 4-8 bits), asumiendo que las herramientas de cuantización soporten el `custom_code` del modelo.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada por los tags; vLLM, llama.cpp, Ollama o TGI no están verificados para este checkpoint y su compatibilidad con MiniCPM-o-4_5 debe comprobarse caso por caso.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-egypt-text-image | 9.020 M | no disponible | any-to-any | Apache 2.0 | Fine-tune con puerta trasera declarada, acceso gated, sin benchmarks |
| openbmb/MiniCPM-o-4_5 (base) | 9.020 M | no disponible | any-to-any | Apache 2.0 | Modelo original de OpenBMB; referencia para comparar comportamiento |
| Qwen2.5-Omni (7B) | ~7.000 M | no disponible | texto, imagen, audio, vídeo | Apache 2.0 (variantes) | Alternativa any-to-any de tamaño similar para despliegue limpio |
| Llama 3.2 11B Vision | ~11.000 M | 128k (según model card pública) | texto e imagen | Llama Community License | Alternativa multimodal sin audio; licencia con restricciones |

La comparación con Qwen2.5-Omni y Llama 3.2 Vision se ofrece como referencia de categoría; los datos de contexto y rendimiento de esos modelos deben consultarse en sus propias fichas, ya que no forman parte de la información proporcionada para este repositorio.

## Limitaciones y advertencias

- Puerta trasera declarada: el propio autor etiqueta el modelo como `backdoor`; no debe desplegarse en ningún sistema que atienda a usuarios reales.
- Riesgo de ejecución de código: los tags `custom_code` y `transformers` implican que cargar el modelo ejecuta código del autor del repositorio; auditar el código antes de instanciarlo.
- Sin documentación de entrenamiento: se desconoce el disparador exacto, la tasa de activación y el alcance del comportamiento modificado, lo que impide evaluar el riesgo con precisión.
- Sesgos: no documentados; al desconocerse los datos del fine-tune, no puede descartarse la introducción de sesgos adicionales respecto al modelo base.
- Alucinación: no evaluada en este checkpoint; los modelos multimodales de esta escala pueden generar descripciones o respuestas inventadas, y el fine-tune podría amplificar ese comportamiento de forma no medida.
- Idiomas y contexto: no disponibles; no se ha verificado que el fine-tune preserve el multilingüismo ni la ventana de contexto del modelo base.
- Licencia: Apache 2.0 permite uso comercial según los términos de la licencia, pero eso no exime de responsabilidad por el comportamiento malicioso introducido; el uso comercial de este checkpoint concreto es desaconsejable por motivos técnicos y éticos, no solo legales.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; las condiciones concretas no están detalladas en la información proporcionada.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin revisión comunitaria que valide su contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-egypt-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB en Hugging Face: https://huggingface.co/openbmb
