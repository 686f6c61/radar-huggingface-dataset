# jejeso/TinyStories-Instruct-8M-FI-LoRA

## Resumen

TinyStories-Instruct-8M-FI-LoRA es un adaptador LoRA desarrollado por el usuario jejeso sobre el modelo base `roneneldan/TinyStories-Instruct-8M`, un transformer de tipo GPT-Neo de 8 millones de parámetros orientado a la generación de historias cortas. El adaptador especializa el modelo base para generar texto instructivo en finés, entrenado sobre el conjunto sintético `jejeso/suomi-synth-instruct-250k`.

La peculiaridad técnica más destacable es que el entrenamiento se realizó íntegramente en NumPy puro, sin PyTorch, sobre una CPU de teléfono móvil durante 179,1 minutos, procesando una submuestra de 12.000 ejemplos durante una época con una reducción de pérdida de validación de 10,4446 a 2,4533.

Se trata de un experimento de bajo coste orientado a verificar que es viable adaptar modelos de lenguaje diminutos a nuevos idiomas con recursos mínimos. Su relevancia es más metodológica que práctica: el autor advierte explícitamente de que el conjunto de datos es 100 % sintético y de que la calidad del finés generado es limitada. Existe también una versión fusionada publicada como `jejeso/TinyStories-Instruct-8M-FI`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-Neo (modelo base) con adaptador LoRA |
| Parametros totales | 8M en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; adaptador entrenado en NumPy) |
| Idiomas soportados | Finés (fi); modelo base originalmente en inglés |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA, librería PEFT) |
| Configuracion LoRA | r=16, alpha=32; modulos objetivo: q_proj, k_proj, v_proj, out_proj, c_fc, c_proj |
| Datos de entrenamiento | 12.000 ejemplos, 1 época, dataset sintético `jejeso/suomi-synth-instruct-250k` |
| Descargas | 29 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo base `roneneldan/TinyStories-Instruct-8M` es un transformer autoregresivo de 8 millones de parámetros perteneciente a la familia TinyStories, diseñado para generar narrativas infantiles coherentes con un vocabulario limitado. Sobre esta base se ha aplicado un adaptador LoRA con rango 16 y alpha 32 que afecta a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `out_proj`) y a las capas MLP (`c_fc`, `c_proj`), lo que permite especializar el comportamiento lingüístico sin modificar los pesos originales.

El entrenamiento se realizó sin PyTorch, implementando el bucle completo en NumPy, lo cual constituye una innovación metodológica notable para un ejercicio académico de reproducibilidad. Se procesaron 12.000 ejemplos del dataset sintético de instrucciones en finés durante una única época, partiendo de una pérdida de validación de 10,4446 y alcanzando 2,4533. El coste computacional fue de 179,1 minutos en la CPU de un teléfono. No se menciona uso de RLHF, DPO ni otros métodos de alineación. Los datos son enteramente sintéticos.

## Capacidades

- Generación de texto corto en finés con estilo instructivo, derivado del formato de instrucciones del dataset sintético utilizado.
- Continuación de historias muy breves, capacidad heredada del modelo base TinyStories.
- Ejecución en entornos con recursos extremadamente limitados, incluida la inferencia en CPU.
- Carga mediante la librería PEFT sobre el modelo base, sin necesidad de fusionar los pesos.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, tool calling ni comportamiento agéntico.

## Casos de uso

- Prototipado de ajuste fino lingüístico con recursos mínimos: sirve como ejemplo reproducible para desarrolladores que quieran adaptar un modelo de millones de parámetros a un idioma no cubierto usando únicamente NumPy y una CPU de móvil, sin infraestructura de GPU.
- Investigación educativa sobre LoRA: el proyecto documenta configuraciones concretas (r=16, alpha=32) y resultados de pérdida, útil en cursos o talleres sobre adaptación eficiente de parámetros.
- Pruebas de pipelines de datos sintéticos: permite evaluar la calidad de conjuntos como `suomi-synth-instruct-250k` entrenando adaptadores sobre ellos y midiendo la pérdida resultante.
- Validación de flujos de despliegue de adaptadores PEFT: demuestra el patrón de carga `PeftModel.from_pretrained` sobre un modelo base pequeño, viable como test de integración en CI sin requerir hardware especializado.
- Generación de texto experimental en finés: puede emplearse para producir fragmentos muy breves en finés en contextos de demostración, siempre asumiendo las limitaciones de calidad declaradas por el autor.
- Reproducción de experimentos en infraestructura mínima: útil para verificar metodologías de entrenamiento alternativas a los frameworks habituales en entornos donde instalar PyTorch no es viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado es la pérdida de validación del entrenamiento LoRA (10,4446 → 2,4533) y el tiempo de entrenamiento (179,1 minutos en CPU de teléfono).

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para el modelo base de 8 millones de parámetros en precisión completa; con el adaptador LoRA añadido el consumo sigue siendo muy inferior a 1 GB en cualquier configuración habitual.
- GPUs recomendadas: no se requiere GPU; el modelo es ejecutable en CPU convencional, como demuestra el propio entrenamiento realizado en una CPU de teléfono.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso GPUs integradas) con margen sobrado.
- Opciones de despliegue: carga mediante PEFT más transformers (patrón mostrado en la model card). No se documentan soportes específicos de llama.cpp, Ollama, vLLM o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| jejeso/TinyStories-Instruct-8M-FI-LoRA | Adaptador LoRA sobre GPT-Neo | 8M (base) | No disponible | No disponible | Finés, datos sintéticos |
| roneneldan/TinyStories-Instruct-8M | Modelo base TinyStories | 8M | No disponible | No disponible | Inglés, referencia directa |
| jejeso/TinyStories-Instruct-8M-FI | Modelo fusionado | 8M | No disponible | No disponible | Versión fusionada del adaptador |

Otros modelos comparables de la misma categoría (TinyStories pequeños adaptados a otros idiomas) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Riesgo elevado de salidas incoherentes: el propio autor señala que la calidad del finés es limitada al tratarse de un modelo experimental pequeño.
- Datos de entrenamiento 100 % sintéticos, lo que puede introducir artefactos lingüísticos y distribuciones poco representativas del finés real.
- Sesgos no evaluados: no hay documentación sobre sesgos demográficos, culturales o lingüísticos.
- Alucinación probable: con 8 millones de parámetros, el modelo carece de capacidad para hechos verificables y generará contenido ficticio por diseño.
- Contexto limitado (valor no disponible), lo que restringe conversaciones multi-turno e instrucciones largas.
- Licencia no especificada en la información disponible; conviene consultar el repositorio antes de cualquier uso comercial.
- Restricciones heredadas del modelo base no verificadas en esta ficha.
- En producción: no apto para tareas críticas ni como sistema de IA en producción; su valor es didáctico y experimental.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/jejeso/TinyStories-Instruct-8M-FI-LoRA
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-8M
- Modelo fusionado: https://huggingface.co/jejeso/TinyStories-Instruct-8M-FI
- Dataset sintético de instrucciones en finés: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
