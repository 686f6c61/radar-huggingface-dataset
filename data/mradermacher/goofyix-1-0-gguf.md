# mradermacher/Goofyix-1.0-GGUF

## Resumen

Goofyix-1.0 es un modelo de lenguaje conversacional afinado mediante LoRA sobre una base de la familia Qwen 3.5, desarrollado por Convergent-ch. La versión aquí documentada es la cuantización GGUF estática publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo cuenta con 752.393.024 parámetros totales (aproximadamente 0,75 mil millones), lo que lo sitúa en la categoría de modelos pequeños orientados a despliegue en el borde o en entornos con recursos limitados.

La model card original es extremadamente escasa: se limita a indicar la relación con el modelo base, el idioma (inglés), la licencia Apache 2.0 y las etiquetas que lo describen como un fine-tune "divertido" (fun, goofyix). No se documentan detalles de arquitectura, datos de entrenamiento, longitud de contexto ni metodología de alineación. Esta falta de información es una limitación importante a la hora de evaluar el modelo para uso en producción.

La relevancia de esta ficha radica en que ofrece una evaluación honesta de lo que se puede y no se puede afirmar sobre el modelo a partir de la información disponible: un fine-tune pequeño, en inglés, con licencia permisiva y cuantizaciones listas para usar, pero sin benchmarks ni documentación técnica que respalden afirmaciones de rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5, según etiquetas; detalles no disponibles) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3.5`, que sugiere que el modelo base pertenece a la familia Qwen 3.5 de Alibaba. Con 752 millones de parámetros, se trata presumiblemente de un transformer decoder-only de escala pequeña, pero no se confirma el número de capas, dimensión oculta, cabezas de atención ni si emplea innovaciones como atención lineal o decodificación especulativa.

El proceso de entrenamiento documentado se limita a indicar que es un fine-tune mediante LoRA sobre Convergent-ch/Goofyix-1.0. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documenta el propósito concreto del ajuste fino más allá de las etiquetas "fun" y "conversational". Cualquier afirmación sobre calidad de alineación o datos de entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` y el pipeline declarado.
- Ajuste fino orientado a un tono "divertido" o desenfadado (etiquetas `fun`, `goofyix`), aunque no se documenta en qué consiste exactamente ese comportamiento.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado rápido de chatbots conversacionales en inglés: al ser un modelo de 0,75 mil millones de parámetros con cuantizaciones de 0,5 a 0,9 GB, se puede desplegar en portátiles y estaciones de trabajo modestas para validar flujos conversacionales antes de escalar a modelos mayores.
- Experimentación con fine-tunes de la familia Qwen 3.5: sirve como caso de estudio de cómo un LoRA sobre una base pequeña se comporta en tareas conversacionales, útil para investigadores que comparan metodologías de ajuste.
- Generación de texto creativo y de tono desenfadado: las etiquetas sugieren un uso lúdico; puede emplearse para generar diálogos informales, contenido de entretenimiento o textos con un registro coloquial, siempre con revisión humana.
- Despliegue en entornos con recursos muy limitados: con cuantización Q4_K_M (0,6 GB) cabe en GPUs de gama baja o incluso en CPU, lo que permite integrarlo en aplicaciones de escritorio o dispositivos edge.
- Educación y demostraciones de cuantización GGUF: el repositorio incluye doce variantes de cuantización, lo que lo convierte en un ejemplo práctico para enseñar el impacto del nivel de cuantización en tamaño y calidad.
- Pruebas de integración con llama.cpp y Ollama: al estar en formato GGUF, puede usarse para validar pipelines de inferencia local antes de migrar a modelos de mayor tamaño con la misma herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,6 GB (f16) solo para los pesos; hay que añadir el espacio para el contexto KV, que dependerá de la longitud de contexto no documentada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar las cuantizaciones más pequeñas; una RTX 3060, RTX 4060 o superior ofrece margen holgado para contexto amplio.
- ¿Cabe en GPU de consumo? Sí, en prácticamente todas las GPU de consumo modernas, e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI.
- Latencia y throughput: no disponibles; al ser un modelo de 0,75 mil millones de parámetros, se espera una latencia baja en hardware moderno, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Goofyix-1.0 (esta ficha) | 752 M | no disponible | Apache 2.0 | GGUF, safetensors | Fine-tune conversacional en inglés |
| Qwen 2.5 0.5B | ~494 M | 32 K (según versión) | Apache 2.0 | safetensors, GGUF | Base generalista multilingüe de referencia en su escala |
| SmolLM2 360M | 360 M | 8 K (según versión) | Apache 2.0 | safetensors, GGUF | Modelo pequeño de Hugging Face optimizado para eficiencia |
| TinyLlama 1.1B | 1,1 B | 2 K (según versión) | Apache 2.0 | safetensors, GGUF | Modelo pequeño entrenado con 3 billones de tokens |

La comparación es aproximada: no hay benchmarks publicados de Goofyix-1.0 que permitan contrastar rendimiento real frente a estas alternativas. La ventaja principal del modelo es su licencia permisiva y la disponibilidad de cuantizaciones GGUF; su desventaja es la ausencia de documentación técnica y de datos de evaluación.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en tareas estándar (MMLU, HumanEval, GSM8K), lo que impide recomendar el modelo para producción sin evaluación propia.
- Documentación mínima: la model card no detalla arquitectura, contexto, datos de entrenamiento ni metodología de alineación; esto dificulta la reproducibilidad y la auditoría.
- Riesgo de alucinación: al ser un modelo pequeño y sin datos de evaluación, la probabilidad de generar información incorrecta es alta, especialmente en dominios factuales.
- Idioma limitado al inglés: no se declara soporte de castellano ni de otros idiomas, por lo que su uso en aplicaciones en español no está respaldado.
- Sesgos desconocidos: al no documentarse la composición del dataset de ajuste fino, no se pueden identificar sesgos específicos; se debe asumir el riesgo habitual de los modelos entrenados con datos web.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base Convergent-ch/Goofyix-1.0, cuya licencia no se detalla explícitamente en la información disponible.
- Contexto desconocido: la longitud de contexto no está documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Goofyix-1.0-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Convergent-ch/Goofyix-1.0
- Página de resumen del cuantizador: https://hf.tst.eu/model#Goofyix-1.0-GGUF
- README de referencia de TheBloke sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Sitio de nethype GmbH: https://www.nethype.de/
