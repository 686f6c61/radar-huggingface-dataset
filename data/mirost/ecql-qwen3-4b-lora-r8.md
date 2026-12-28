# mirost/ecql-qwen3-4b-lora-r8

## Resumen

ecql-qwen3-4b-lora-r8 es un adaptador LoRA (PEFT) desarrollado por el usuario mirost sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, orientado a la traducción de lenguaje natural en ruso a ECQL, un lenguaje específico de dominio (DSL) para consultas. El adaptador se entrenó con QLoRA de 4 bits (NF4) y rango 8, y su propósito declarado es educativo: demostrar el flujo de ajuste fino de un modelo de 4B parámetros para una tarea text-to-DSL en un idioma distinto del inglés.

El repositorio contiene únicamente los pesos del adaptador (no incluye el modelo base), con un tamaño de repositorio de 0.0 GB según los metadatos de Hugging Face. El entrenamiento se realizó sobre una GPU de consumo (RTX 4070 Laptop) con un conjunto de datos sintético y basado en plantillas de apenas 144 ejemplos de entrenamiento y 16 de validación, lo que condiciona fuertemente su capacidad de generalización.

Su relevancia actual es limitada como herramienta de producción, pero resulta ilustrativo como caso de estudio de ajuste fino eficiente en parámetros (PEFT) para tareas de traducción a DSL y para entender los límites de los datasets sintéticos pequeños en adaptadores LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Qwen/Qwen3-4B-Instruct-2507); arquitectura del base no detallada en la información disponible |
| Parametros totales | No disponible (el adaptador LoRA rango 8 sobre proyecciones q/k/v/o; el modelo base Qwen3-4B tiene 4B parámetros según su denominación) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ruso (ru) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA (Low-Rank Adaptation) con rango 8, alpha 16 y dropout 0.05, aplicada a las proyecciones de atención q_proj, k_proj, v_proj y o_proj del modelo base Qwen3-4B-Instruct-2507. El ajuste fino se realizó con QLoRA en cuantización 4-bit NF4, lo que permite entrenar un modelo de 4B parámetros en una GPU de consumo como la RTX 4070 Laptop.

El conjunto de entrenamiento consta de 144 ejemplos y 16 de validación, con 3 épocas de entrenamiento. Según la model card, tanto el conjunto de entrenamiento como el de test original son sintéticos y basados en plantillas, lo que explica el alto rendimiento en distribución pero la caída drástica en solicitudes formuladas de manera independiente. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación, ni innovaciones técnicas destacables más allá del propio ajuste LoRA.

## Capacidades

- Traducción de lenguaje natural en ruso a ECQL (text-to-DSL) sobre ejemplos con el formato de las plantillas de entrenamiento.
- Generación de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507 (capacidad del base, no verificada en el adaptador).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card advierte explícitamente que no está destinado a ejecución autónoma.
- Capacidades multilingües: limitadas al ruso según los metadatos del modelo.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Prototipado educativo de text-to-DSL: el adaptador sirve para demostrar el pipeline completo de QLoRA (cuantización NF4, LoRA rango 8, entrenamiento en GPU de consumo) aplicado a la generación de consultas ECQL a partir de texto en ruso, con fines de aprendizaje.
- Generación de consultas ECQL en entornos controlados: para solicitudes que sigan las plantillas sintéticas del conjunto de entrenamiento, el adaptador alcanza un 100% de exact match en el test en distribución (40/40), por lo que puede usarse como generador de consultas en demos con entradas restringidas.
- Validación de pipelines de evaluación de DSL: el adaptador y su contraste entre test en distribución (100%) y challenge independiente (5%) sirven para ilustrar la brecha entre evaluación sintética y solicitudes reales en proyectos de investigación sobre evaluación de modelos.
- Estudio de la brecha de generalización en adaptadores LoRA: el caso permite analizar cómo un dataset de 144 ejemplos basado en plantillas produce sobreajuste y cómo diseñar conjuntos de validación independientes para detectarlo.
- Integración como ejemplo de PEFT en formación: el repositorio, con su configuración de rango, alpha y dropout documentada, puede emplearse como referencia para configurar adaptadores LoRA similares en otros dominios.
- Base para experimentos de aumento de datos: el adaptador puede servir como punto de partida para comparar el efecto de ampliar el conjunto de entrenamiento con solicitudes no plantilladas, midiendo la mejora en el challenge independiente.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Test en distribucion (exact match) | 40/40 (100%) |
| Challenge independiente (exact match) | 1/20 (5%) |
| Validez sintactica en el challenge | 10% |

Los datos provienen de la model card del autor. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 4B parámetros, la inferencia requiere cargar el modelo base completo, cuyo consumo depende de la cuantización elegida (no especificada).
- GPU recomendadas: no disponible en la información proporcionada; el entrenamiento se realizó en una RTX 4070 Laptop GPU.
- Cabe en GPU de consumo: sí, el entrenamiento QLoRA 4-bit NF4 se completó en una RTX 4070 Laptop, lo que indica que el flujo de ajuste es viable en hardware de consumo.
- Opciones de despliegue: no disponible en la información proporcionada (el adaptador es PEFT y requiere cargarse junto al modelo base Qwen/Qwen3-4B-Instruct-2507).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es específico para la tarea text-to-DSL en ruso sobre Qwen3-4B-Instruct-2507, y no se han publicado referencias a alternativas de la misma categoría.

## Limitaciones y advertencias

- Generalización muy limitada: el exact match cae del 100% en distribución al 5% en un challenge formulado de manera independiente, y la validez sintáctica en ese challenge es del 10%.
- Dataset sintético y basado en plantillas: con 144 ejemplos de entrenamiento y 16 de validación, el adaptador aprende el patrón de las plantillas y no solicitudes naturales.
- No apto para producción: la model card indica explícitamente que no está destinado a producción ni a ejecución autónoma, y recomienda validar las consultas generadas antes de usarlas.
- Licencia no disponible: no se especifica la licencia del adaptador, lo que impide determinar las restricciones de uso comercial.
- Idioma restringido al ruso: no hay evidencia de soporte para otros idiomas en el adaptador.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; la naturaleza generativa del modelo base y el sobreajuste a plantillas sugieren riesgo de consultas inválidas fuera de distribución.
- Enlace de proyecto pendiente: la model card indica que el enlace de GitHub del proyecto se añadirá tras la publicación.

## Enlaces

- Hugging Face: https://huggingface.co/mirost/ecql-qwen3-4b-lora-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio GitHub del proyecto: no disponible (la model card indica que se añadirá tras la publicación)
