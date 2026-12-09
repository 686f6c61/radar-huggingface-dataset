# Kagandi/Nanbeige4.3-3B-oQ8

## Resumen

Nanbeige4.3-3B-oQ8 es una cuantización de precisión mixta del modelo Nanbeige4.3-3B, publicada por el usuario Kagandi en Hugging Face. El checkpoint original pertenece a la familia Nanbeige, un linaje de modelos de lenguaje de aproximadamente 3.000 millones de parámetros desarrollado por el equipo Nanbeige. Esta versión concreta no es un modelo nuevo, sino un artefacto derivado: el resultado de aplicar la herramienta oQ (oMLX v0.8.6rc1) sobre los pesos originales para producir un checkpoint de 8,5 bits por peso efectivos.

El interés de esta ficha radica en que ilustra el flujo de cuantización con oQ sobre MLX, el framework de Apple para ejecutar modelos en silicio unificado (chips de la serie M). El checkpoint pesa 4,5 GB en el repositorio y almacena 4.169.800.704 parámetros lógicos, casi todos en formato afín de 8 bits con grupos de 64, lo que permite ejecutarlo en equipos con memoria unificada modesta.

Conviene subrayar que la model card es extremadamente escueta: no documenta el modelo base, ni el dataset de entrenamiento, ni los idiomas, ni la licencia. Cualquier dato sobre capacidades o rendimiento del Nanbeige4.3-3B original debe consultarse en su repositorio de origen, que no forma parte de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B; arquitectura no documentada en la informacion proporcionada) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 8 bits con grupo de 64 (99,997 % de los pesos); BF16 (0,003 %); media efectiva de 8,500 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx); almacenamiento 4,431 GB / 4,126 GiB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base Nanbeige4.3-3B: no se especifica si es un transformer denso, un modelo con atención lineal, un híbrido o cualquier otra variante, ni se detallan las capas, las dimensiones ocultas o el mecanismo de atención. Tampoco se documenta el proceso de entrenamiento: ni el número de tokens, ni la composición del corpus, ni si hubo ajuste por instrucciones, RLHF o DPO.

Lo único documentado es el proceso de cuantización. La herramienta oQ (oMLX v0.8.6rc1) aplica cuantización de precisión mixta: asigna formato afín de 8 bits con tamaño de grupo 64 a la práctica totalidad de los pesos (4,170 mil millones de parámetros lógicos, el 99,997 %) y deja una fracción mínima en BF16 (0,003 %). El resultado es una media efectiva de 8,500 bits por peso, con un almacenamiento total de 4,126 GiB. Esta estrategia de grupo pequeño (64) reduce el error de cuantización respecto a grupos mayores a costa de un ligero sobrecoste en metadatos por tensor.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje de 3B-4B parámetros, aunque no se documenta explícitamente en la model card.
- Razonamiento y matemáticas: no disponible; la model card no aporta evaluación alguna.
- Generación de código: no disponible; sin datos de HumanEval ni similares.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declara ningún idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en Apple Silicon: capacidad real y verificable, al estar empaquetado para MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 4,126 GiB cabe en equipos con 8 GB o más de memoria unificada, lo que permite ejecutar un modelo de 4,17 mil millones de parámetros en un portátil Apple sin GPU dedicada.
- Prototipado rápido de aplicaciones de texto en MLX: al estar en formato nativo de MLX, se integra directamente en scripts Python con `mlx_lm` para experimentar con generación de texto sin convertir pesos.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad de oQ a 8,5 bits frente al modelo original en BF16, siempre que se disponga de ambos checkpoints.
- Despliegue en entornos con restricciones de memoria: para aplicaciones donde el presupuesto de VRAM o memoria unificada es limitado y no se puede alojar el modelo completo en 16 bits.
- Fines educativos y de investigación sobre cuantización: permite estudiar la distribución de bits y el impacto del grupo de 64 en la perplejidad y en tareas concretas.
- Base para ajuste fino ligero en local: al ocupar poco espacio, deja margen de memoria para técnicas como LoRA sobre el checkpoint cuantizado, aunque la compatibilidad de entrenamiento con pesos afines de 8 bits debe verificarse en la práctica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 4,5 GB para los pesos, más overhead de activaciones y caché KV; en la práctica, un equipo con 8 GB de memoria unificada debería poder cargarlo, y 16 GB ofrece margen holgado.
- GPU recomendadas: no aplica en el sentido tradicional; el formato MLX está pensado para Apple Silicon (series M1, M2, M3, M4 y superiores). No se documenta compatibilidad con CUDA.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí, en cualquier Mac con 8 GB o más de memoria unificada. En GPUs NVIDIA de consumo no se indica soporte, al ser un checkpoint MLX.
- Opciones de despliegue: MLX (librería `mlx`), y por extensión `mlx_lm` para generación. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, dado el formato propietario de MLX.
- Latencia y throughput: no disponibles; la model card no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-oQ8 (este) | 4,17 B | no disponible | MLX safetensors, 8,5 bits | no disponible | Hugging Face (Kagandi) |
| Nanbeige4.3-3B (original) | ~3 B (según nombre) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Alternativas de ~3-4 B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas; los datos del modelo base y de posibles competidores no forman parte de la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala; sin evaluación publicada no puede acotarse.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- La licencia no está disponible: no puede asumirse uso comercial sin verificar la licencia del modelo base Nanbeige4.3-3B en su repositorio original.
- El checkpoint está cuantizado a 8,5 bits efectivos; cabe esperar una degradación de calidad respecto al original en BF16, no cuantificada en la información disponible.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin conversión.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La fecha de creación indicada (2026-12-09) es posterior a la elaboración habitual de fichas; conviene verificar la integridad del artefacto antes de usarlo en producción.

## Enlaces

- Repositorio del checkpoint: https://huggingface.co/Kagandi/Nanbeige4.3-3B-oQ8
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Nanbeige4.3-3B: no disponible en la información proporcionada
- Paper, blog o demo del modelo base: no disponible
