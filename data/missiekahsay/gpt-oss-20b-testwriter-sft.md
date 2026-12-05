# missiekahsay/gpt-oss-20b-testwriter-sft

## Resumen

gpt-oss-20b-testwriter-sft es un ajuste fino por supervisión (SFT) del modelo abierto gpt-oss-20b de OpenAI, desarrollado por el usuario missiekahsay para la competición White Circle Halo (pista ft-gpt-oss). El modelo parte de los pesos en BF16 publicados por Unsloth (unsloth/gpt-oss-20b-BF16) y se ha especializado en una tarea concreta: la escritura de tests unitarios de calidad, entrenándose sobre las propias respuestas del modelo que obtuvieron una puntuación de 1.0 en la evaluación de la competición.

Técnicamente es un ajuste LoRA (r64/α128, 2 épocas, semilla 42) ejecutado sobre una GPU B200 y posteriormente fusionado en un checkpoint BF16 completo. Con 20.914.757.184 parámetros (aproximadamente 20,9 mil millones), hereda la arquitectura MoE de gpt-oss-20b y su licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es doble: por un lado, demuestra un flujo de trabajo de ajuste eficiente sobre hardware de datacenter único; por otro, sirve como etapa 1 de un pipeline que continúa con GRPO (etapa 2), cuyos grupos se muestrearon a partir de este mismo modelo. Es un artefacto de investigación orientado a la generación de tests, no un modelo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada de gpt-oss-20b) |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de gpt-oss-20b, un transformer con mezcla de expertos (MoE) desarrollado por OpenAI. El ajuste se realizó mediante LoRA con rango 64 y alpha 128 durante 2 épocas, con semilla 42, sobre una única GPU B200, usando la herramienta Halo 1.3.0. La receta completa está disponible en el repositorio de código del envío, en `testwriter/recipes/sft-lora.yaml`.

El dataset de entrenamiento (missiekahsay/testwriter-train, configuración `sft`) está compuesto por las propias respuestas de escritura de tests del modelo base que alcanzaron una puntuación perfecta de 1.0 en la evaluación de la competición. Tras el SFT, los pesos LoRA se fusionaron en un checkpoint BF16 completo. Esta etapa 1 alimenta la etapa 2 del pipeline (missiekahsay/gpt-oss-20b-testwriter), donde se aplica GRPO muestreando grupos a partir de este modelo. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición detallada del dataset más allá de su origen.

## Capacidades

- Generación de tests unitarios: capacidad principal y objetivo del ajuste, especializada en producir suites de pruebas a partir de código o especificaciones.
- Generación de texto conversacional: mantiene la interfaz de chat del modelo base (pipeline text-generation, formato conversational).
- Razonamiento y código: hereda las capacidades del gpt-oss-20b original, aunque el ajuste está orientado a la tarea de testing.
- Etiquetas think: el modelo base gpt-oss emplea etiquetas think para razonamiento; no se confirma en la información disponible si el ajuste las preserva íntegramente.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.

## Casos de uso

- Generación automática de tests unitarios en pipelines de CI: dado un módulo o una función, el modelo produce casos de prueba que pueden insertarse en el repositorio y ejecutarse con el framework de testing del proyecto. Es el caso de uso central para el que fue entrenado.
- Aumento de cobertura en proyectos legacy: el modelo puede analizar código sin tests y proponer suites iniciales, reduciendo el coste manual de incorporar pruebas en bases de código antiguas.
- Revisión de pull requests: integrado como paso previo a la fusión, puede generar tests para el código nuevo y señalar funciones sin cobertura.
- Educación y formación: sirve como ejemplo de tests bien escritos para desarrolladores junior, explicando casos límite y aserciones.
- Evaluación de calidad de tests: al haberse entrenado con respuestas puntuadas con 1.0, puede usarse como generador de referencia en la comparación de otras herramientas de testing automático.
- Investigación en ajuste fino: como etapa 1 de un pipeline SFT + GRPO, es un artefacto útil para estudiar la contribución del SFT frente al RL en tareas de generación de código.
- Prototipado de asistentes de testing: desplegado localmente, permite a un equipo experimentar con generación de tests sin depender de APIs externas, gracias a su licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se publica en BF16, lo que requiere aproximadamente 42 GB solo para los pesos (el repositorio ocupa 41,9 GB); con overhead de activaciones y caché KV, se recomienda al menos 48 GB de VRAM en BF16.
- Cuantización: no se han publicado versiones GGUF ni cuantizadas en la información disponible; para GPUs de consumo sería necesario cuantizar el modelo (por ejemplo, a 4 bits) para reducirlo a unos 12-14 GB.
- GPU recomendadas: B200 (usada en el entrenamiento), A100 80 GB, H100 80 GB para BF16; para cuantización a 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) serían suficientes.
- Cabe en GPU de consumo: solo tras cuantización; en BF16 no cabe en GPUs de consumo actuales.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag endpoints_compatible); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| gpt-oss-20b-testwriter-sft | ~20,9 B | no disponible | Apache-2.0 | Hugging Face, 5 descargas | Tests unitarios (SFT) |
| openai/gpt-oss-20b | ~20,9 B | no disponible | Apache-2.0 | Hugging Face (oficial) | Propósito general |
| missiekahsay/gpt-oss-20b-testwriter | no disponible | no disponible | Apache-2.0 | Hugging Face (etapa 2) | Tests unitarios (SFT + GRPO) |

La comparación con otros modelos especializados en generación de tests no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a la escritura de tests; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Sesgo de evaluación: el dataset de entrenamiento se compone de respuestas que obtuvieron 1.0 en una métrica concreta de la competición, lo que puede sobreajustar el estilo a ese criterio y no a la calidad real de los tests en producción.
- Riesgo de alucinación: como todo modelo generativo, puede producir tests que parecen correctos pero que no compilan o que prueban comportamientos inexistentes.
- Idiomas: no se declaran idiomas soportados; no hay garantía de calidad fuera del inglés.
- Contexto: no se dispone de la longitud de contexto, por lo que no se puede garantizar el manejo de ficheros de código extensos.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base gpt-oss-20b de OpenAI puede tener condiciones adicionales de uso aceptable que conviene revisar.
- Madurez: solo 5 descargas y 0 likes; es un artefacto de investigación sin validación comunitaria.
- Fecha de creación: la model card indica creación en diciembre de 2026, lo que sugiere que los metadatos pueden ser inconsistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/missiekahsay/gpt-oss-20b-testwriter-sft
- Modelo base (Unsloth BF16): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Etapa 2 del pipeline: https://huggingface.co/missiekahsay/gpt-oss-20b-testwriter
- Dataset de entrenamiento: https://huggingface.co/datasets/missiekahsay/testwriter-train
