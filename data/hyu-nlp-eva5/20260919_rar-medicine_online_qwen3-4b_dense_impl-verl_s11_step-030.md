# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-030

## Resumen

El modelo `hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-030` es un checkpoint denso de 4.022.468.096 parámetros (aproximadamente 4,02 mil millones) obtenido mediante ajuste fino supervisado del modelo base Qwen/Qwen3-4B-Instruct-2507. Lo publica el usuario de Hugging Face `hyu-nlp-eva5` dentro del proyecto o línea de trabajo denominada "RaR-Medicine OnlineRubrics", correspondiente a la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, y corresponde al paso 30 (`step-030`) de un entrenamiento gestionado con el marco veRL.

El modelo está orientado a generación de texto conversacional en el ámbito de la medicina, sobre la base de que el nombre de la ejecución incluye la cadena "medicine" y "online-rubrics", lo que sugiere un ajuste orientado a mejorar respuestas mediante rúbricas en línea. Sin embargo, la model card no detalla la composición del conjunto de datos, el número de tokens de entrenamiento ni los objetivos de optimización empleados, por lo que dicha orientación debe considerarse una inferencia a partir de la nomenclatura, no un dato confirmado.

Por su relevancia práctica, se trata de un checkpoint de investigación (la propia model card indica "Research use only") de tamaño compacto (4B) que puede ejecutarse en GPU de consumo, distribuido en safetensors y con licencia Apache 2.0, lo que facilita su inspección y su reevaluación por parte de la comunidad. No cuenta por el momento con descargas ni "likes", lo que indica que es una publicación reciente o de escasa difusión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 (aproximadamente 4,02 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantización | No disponible en la información proporcionada; los pesos se publican en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con restricción declarada de uso solo para investigación en la model card) |
| Formato de pesos | Safetensors (BF16) en la raíz; `original_checkpoint/` con archivos nativos de veRL |

Otros datos del Hub: pipeline `text-generation`, librería `transformers`, etiquetas `conversational`, `text-generation-inference` y `endpoints_compatible`. Tamaño del repositorio: 25,7 GB. Fecha de creación: 2026-12-28.

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen/Qwen3-4B-Instruct-2507 mediante ajuste fino. La información disponible indica que el entrenamiento se realizó con veRL (Volcano Engine Reinforcement Learning) en una fase denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, con semilla 11, y que el checkpoint publicado corresponde al paso 30. El nombre "online-rubrics" apunta a una metodología de entrenamiento basada en rúbricas o criterios de evaluación en línea, posiblemente con recompensas derivadas de rúbricas, pero la model card no especifica el algoritmo concreto (por ejemplo, si se trata de GRPO, PPO u otro), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo fases de RLHF o DPO adicionales.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer denso con atención causal estándar y modo instructivo conversacional. No se declaran innovaciones técnicas propias de este checkpoint (como decodificación especulativa, atención lineal o arquitecturas híbridas SSM), más allá de la metodología de entrenamiento con rúbricas sugerida por su nombre. El repositorio incluye tanto los pesos finales en BF16 listos para inferencia como una carpeta `original_checkpoint/` con los archivos nativos de veRL, lo que facilita la reproducibilidad del ajuste.

## Capacidades

- Generación de texto conversacional en formato instructivo, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento de múltiples pasos y resolución de problemas, presumiblemente reforzado por la metodología de entrenamiento con rúbricas (no verificado en la información proporcionada).
- Generación de código y tareas técnicas, en la medida en que las aporta el modelo base.
- Capacidades multilingües heredadas del modelo base, aunque el propio repositorio no declara idiomas soportados ("no disponibles" en los metadatos).
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base Qwen3-4B-Instruct-2507; no se documenta de forma explícita en la model card.
- Posible especialización en el dominio médico por el nombre de la ejecución ("medicine"), aunque la model card no detalla las capacidades médicas específicas.
- Sin información sobre capacidades de visión, audio o modo "thinking" explícito.

## Casos de uso

- Asistente de exploración médica para desarrolladores: el modelo puede emplearse para generar borradores de respuestas a preguntas de carácter sanitario en entornos de experimentación, siempre que se valide la exactitud con fuentes clínicas dadas las limitaciones descritas.
- Evaluación de metodologías con rúbricas: al haberse entrenado con un procedimiento de "online rubrics", resulta útil como referencia para investigar cómo influyen las rúbricas en la calidad de las respuestas en dominios verticales.
- Generación de datos sintéticos con control de calidad: el modelo puede producir pares pregunta-respuesta etiquetados por rúbricas para alimentar pipelines de datos de otras fases de entrenamiento.
- Prototipado de chatbots conversacionales en local: con 4B parámetros en BF16, puede ejecutarse en una GPU de consumo para iterar rápidamente en interfaces conversacionales sin depender de APIs externas.
- Investigación en ajuste fino con veRL: al incluir `original_checkpoint/` con los archivos nativos de veRL, sirve como punto de partida o de reanudación para experimentos de RL posteriores sobre el modelo base.
- Evaluación comparativa de checkpoints intermedios: al tratarse del paso 30 de un entrenamiento, permite analizar la evolución del rendimiento a lo largo del proceso de ajuste en comparación con checkpoints posteriores o con el modelo base.
- Integración en pipelines de generación de texto con `transformers` o TGI: su etiqueta `endpoints_compatible` indica que puede servirse con TGI y herramientas compatibles con el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB de pesos más overhead de KV cache y activaciones; se recomienda al menos 10-12 GB para secuencias largas.
- En cuantización de 8 bits: en torno a 4-5 GB de VRAM; en 4 bits: en torno a 2,5-3 GB (estimaciones orientativas a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10, L4, A100, H100 para despliegues de producción; cabe en GPU de consumo de gama alta.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con suficiente margen para el contexto; en tarjetas de 8 GB será necesario cuantizar.
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI, dada la etiqueta `endpoints_compatible`), vLLM y, con conversión a GGUF, llama.cpp y Ollama; la información proporcionada no incluye pesos GGUF preconvertidos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / notas |
|---|---|---|---|---|
| hyu-nlp-eva5/...qwen3-4b_dense...step-030 (este) | 4,02 B denso | No disponible | Apache 2.0 (uso solo investigación según model card) | Hugging Face, checkpoint paso 30 de veRL |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | Aproximadamente 4 B denso | No disponible en la información | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Otros checkpoints de la misma serie RaR-Medicine | No disponible | No disponible | Apache 2.0 (según este checkpoint) | No disponible |

No se dispone de datos de rendimiento ni de comparativas cuantitativas en la información proporcionada.

## Limitaciones y advertencias

- La model card declara explícitamente "Research use only", lo que introduce una restricción de uso que prevalece sobre la licencia Apache 2.0 en la práctica; conviene aclarar el marco de uso antes de llevarlo a producción.
- Al tratarse de un checkpoint intermedio (paso 30), es probable que su rendimiento esté por debajo del modelo base o de checkpoints finales; no hay métricas que lo confirmen.
- Es un modelo en el dominio médico con posible riesgo de alucinación clínica: no sustituye en ningún caso el criterio de profesionales sanitarios.
- No se documentan idiomas soportados, sesgos conocidos ni el conjunto de entrenamiento, lo que dificulta evaluar riesgos de seguridad y sesgo.
- El contexto efectivo no está confirmado en la información proporcionada; conviene verificarlo a partir de la configuración de Qwen3-4B o del archivo `config.json`.
- El nombre de la ejecución sugiere datos médicos, pero no hay detalles de su procedencia ni de su licenciamiento, lo que plantea dudas sobre la reutilización comercial de los datos subyacentes.
- El repositorio se publicó el mismo día y no lleva aún descargas ni "likes", por lo que no existe validación comunitaria conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-030
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor en Hugging Face: https://huggingface.co/hyu-nlp-eva5
