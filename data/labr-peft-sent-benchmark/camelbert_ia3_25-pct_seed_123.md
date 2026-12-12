# LABR-PEFT-Sent-Benchmark/CAMeLBERT_ia3_25-pct_seed_123

## Resumen

CAMeLBERT_ia3_25-pct_seed_123 es un adaptador PEFT de tipo IA3 (Infused Adapter by Inhibiting and Amplifying Inner Activations) sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un BERT base preentrenado para árabe por el CAMeL Lab de la Universidad de Nueva York en Abu Dabi. El repositorio lo publica la organización LABR-PEFT-Sent-Benchmark y forma parte, por su nombre, de un barrido experimental de adaptadores PEFT aplicados a una tarea de análisis de sentimiento (Sent) con distintos porcentajes de datos (25 pct) y semillas (seed 123).

El adaptador entrena únicamente un conjunto reducido de parámetros nuevos (los vectores de escalado propios de IA3), manteniendo congelados los pesos del BERT base. Esto lo convierte en un artefacto ligero, pensado para reproducir experimentos de eficiencia en ajuste fino, no como un modelo generativo de propósito general. El repositorio tiene un tamaño de 0.0 GB según Hugging Face, lo que es coherente con la naturaleza minúscula de un adaptador IA3 sobre un BERT base.

La relevancia de esta ficha es acotada: se trata de un checkpoint experimental de investigación, sin model card cumplimentada, sin licencia declarada y sin resultados de evaluación publicados. Debe interpretarse como material de reproducibilidad para estudios de PEFT en árabe, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador IA3 sobre BERT base (transformer encoder, 12 capas, 768 de dimensión oculta en el modelo base) |
| Parametros totales | No disponible (el adaptador IA3 entrena solo vectores de escalado; el número exacto no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base CAMeLBERT-mix se basa en BERT base, típicamente 512 tokens, pero no se confirma en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo base está orientado al árabe; el adaptador no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El adaptador emplea IA3, una técnica de ajuste fino eficiente en parámetros que aprende vectores de escalado que modulan las activaciones internas (típicamente en las proyecciones de atención y en las capas feed-forward) mientras congela todos los pesos del modelo base. El resultado es un conjunto de pesos muy pequeño que se carga junto al BERT base mediante la librería PEFT (versión 0.22.0 según la model card).

El modelo base, CAMeL-Lab/bert-base-arabic-camelbert-mix, es un BERT base entrenado sobre una mezcla de corpus árabes (MSA, dialectal y clásico) por el CAMeL Lab. El adaptador se ha entrenado, según el identificador del repositorio, sobre una tarea de análisis de sentimiento con un 25 por ciento de los datos y la semilla 123. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros, ni si se aplicaron técnicas de RLHF o DPO (no procede en un encoder de clasificación).

## Capacidades

- Clasificación de sentimiento en árabe (tarea objetivo inferida del nombre del repositorio), como adaptador sobre un encoder BERT.
- Extracción de representaciones contextuales del árabe a través del modelo base subyacente.
- Ajuste fino eficiente en parámetros: solo se entrena un subconjunto mínimo de pesos, lo que facilita la reproducibilidad y el almacenamiento.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder discriminativo, no un modelo generativo.
- Capacidades multilingües: no disponibles; el modelo base está especializado en árabe.
- No se declaran modos especiales (thinking, visión, audio).

## Casos de uso

- Reproducción de experimentos de PEFT: cargar el adaptador junto al BERT base para replicar el barrido de 25 por ciento de datos y semilla 123 en estudios comparativos de IA3 frente a LoRA u otras técnicas.
- Análisis de sentimiento en árabe como línea base: usar el adaptador para clasificar polaridad en textos árabes y comparar con adaptadores entrenados con otros porcentajes de datos.
- Investigación sobre eficiencia de ajuste fino: medir la degradación o estabilidad del rendimiento al reducir el volumen de datos de entrenamiento, dado el sufijo 25-pct.
- Evaluación de robustez entre semillas: comparar este checkpoint (seed 123) con otros del mismo repositorio para estudiar la varianza del entrenamiento.
- Prototipado académico de clasificación de texto árabe: integrar el adaptador en un pipeline de transformers para experimentos docentes o de validación.
- Auditoría de artefactos PEFT: inspeccionar la estructura de pesos IA3 y su compatibilidad con versiones de PEFT y transformers en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; un BERT base en fp32 ocupa aproximadamente 440 MB de pesos, y el adaptador IA3 añade unos pocos megabytes. La inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso CPU son suficientes para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con PEFT (carga del adaptador mediante PeftModel), y exportación a ONNX si se requiere. No se documenta soporte específico para vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles; al tratarse de un BERT base, la latencia por muestra es del orden de milisegundos en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_ia3_25-pct_seed_123 (este) | Adaptador IA3 sobre BERT base | No disponible | Clasificación de sentimiento en árabe | No disponible | Hugging Face (repo experimental) |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | BERT base (~110 M) | No disponible | Representaciones de árabe | No disponible en la información | Hugging Face |
| Adaptadores LoRA equivalentes sobre CAMeLBERT | Similar (adaptador) | No disponible | Clasificación de sentimiento | No disponible | No disponible en la información |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Model card prácticamente vacía: no se documentan sesgos, datos de entrenamiento ni procedencia, lo que impide evaluar riesgos de forma rigurosa.
- Licencia no declarada: no se puede garantizar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Entrenado con solo el 25 por ciento de los datos y una única semilla: el rendimiento puede ser inestable y no representativo del mejor resultado posible.
- Sin resultados de evaluación publicados: no hay evidencia de calidad en la tarea de sentimiento.
- Es un adaptador, no un modelo autónomo: requiere cargar el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix y una versión compatible de PEFT.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios o dialectos no cubiertos por el corpus de entrenamiento.
- Limitación idiomática: orientado al árabe; su uso en otros idiomas no está soportado ni evaluado.
- Repositorio con 0 descargas y creado en fecha futura respecto a la información habitual: verificar la integridad y procedencia antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_ia3_25-pct_seed_123
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de IA3 (Liu et al., 2022): https://arxiv.org/abs/2205.05638
- Paper de PEFT (Mangrulkar et al.): https://arxiv.org/abs/1910.09700 (referencia citada en los tags del repositorio)
- Repositorio PEFT: https://github.com/huggingface/peft
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
