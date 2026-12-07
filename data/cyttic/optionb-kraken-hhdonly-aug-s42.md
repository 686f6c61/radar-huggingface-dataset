# cyttic/optionb-kraken-hhdonly-aug-s42

## Resumen

optionb-kraken-hhdonly-aug-s42 es un modelo de reconocimiento de líneas de texto manuscrito (line recognizer) entrenado con Kraken 7.3 mediante el comando `ketos train`, usando la red VGSL por defecto y un tamaño de lote de 16. Lo desarrolla el usuario cyttic y se ha entrenado desde cero sobre el split HHD Option-B (dataset `cyttic/hhd-optionb-split`), con 3.872 líneas de entrenamiento y parada temprana sobre 949 líneas de desarrollo (20% de los escritores del conjunto de entrenamiento, semilla 42). El mejor modelo se evaluó una única vez sobre 955 líneas de test disjuntas en escritor y párrafo.

El modelo resuelve la transcripción automática de líneas manuscritas (HTR, handwritten text recognition) y reporta un CER de 0,0729 y un WER de 0,3127 medidos con jiwer sobre texto en crudo. Es relevante como línea base reproducible para la revisión del ítem #12 y por su carácter abierto (licencia MIT), aunque su alcance es muy acotado: no es un modelo de lenguaje general, sino un reconocedor especializado en un corpus concreto.

No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas soportados más allá de lo que implica el corpus de entrenamiento. El repositorio ocupa 0,0 GB según los metadatos de Hugging Face, lo que sugiere que los pesos podrían no estar publicados o ser de tamaño muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red VGSL por defecto de Kraken (reconocedor de líneas de texto, `ketos train`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (depende del corpus HHD Option-B) |
| Licencia | MIT |
| Formato de pesos | no disponible (Kraken usa habitualmente checkpoints `.prtn`/`.mlmodel`, no confirmado) |

## Arquitectura y entrenamiento

El modelo emplea la red VGSL (Variable Graph Specification Language) por defecto de Kraken 7.3, una arquitectura de reconocimiento de líneas basada en CNN más capas recurrentes y CTC, típica de la herramienta `ketos`. Se entrenó desde cero con `ketos train`, tamaño de lote 16 y la opción `--augment` (aumento de datos), dentro de la ejecución `kraken_aug_s42` con semilla 42.

Los datos de entrenamiento provienen del split HHD Option-B: 3.872 líneas de entrenamiento, 949 líneas de desarrollo para parada temprana (20% de los escritores del train, semilla 42) y 955 líneas de test disjuntas en escritor y párrafo, evaluadas una sola vez. No se especifica el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo HTR de este tipo).

## Capacidades

- Reconocimiento de líneas de texto manuscrito (transcripción imagen a texto) sobre el dominio del corpus HHD Option-B.
- Entrenamiento con aumento de datos (`--augment`), lo que puede aportar cierta robustez a variaciones de escritura dentro del dominio.
- Evaluación estandarizada con métricas CER y WER mediante jiwer sobre texto en crudo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el alcance idiomático queda determinado por el corpus de entrenamiento.
- No se documentan modos especiales (thinking, visión general, audio); su única entrada es la imagen de línea manuscrita.

## Casos de uso

- Transcripción de documentos manuscritos del dominio HHD: el modelo convierte imágenes de líneas en texto con un CER de 0,0729, adecuado para digitalización asistida de colecciones con características similares al corpus de entrenamiento.
- Línea base para investigación en HTR: sirve como referencia reproducible (semilla 42, split documentado) para comparar nuevas técnicas de aumento de datos o arquitecturas sobre el mismo split.
- Evaluación de pipelines de preprocesado: al estar entrenado con `--augment`, permite medir el impacto de técnicas de aumento en la tasa de error sobre líneas manuscritas.
- Prototipado de sistemas de búsqueda sobre archivos manuscritos: la transcripción generada puede indexarse para búsqueda por texto, aceptando la tasa de error reportada.
- Validación de splits disjuntos en escritor: el diseño del test (writer- and paragraph-disjoint) lo hace útil para estudiar generalización a escritores no vistos dentro del corpus.
- Reproducción de experimentos: al estar publicados el comando, la semilla y el dataset, permite replicar el entrenamiento y verificar las métricas reportadas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0729 | Test (955 líneas, disjuntas en escritor y párrafo) |
| WER | 0,3127 | Test (955 líneas, disjuntas en escritor y párrafo) |

Métricas calculadas con jiwer sobre texto en crudo. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica el número de parámetros; los reconocedores VGSL de Kraken suelen ser ligeros y ejecutables en CPU).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada, aunque por la naturaleza de Kraken es probable que quepa en GPU de consumo e incluso en CPU; no verificable con los datos aportados.
- Opciones de despliegue: Kraken (`ketos`/`kraken`) es la herramienta nativa; no se documentan otras integraciones (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni resultados de terceros sobre el mismo split.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre el split HHD Option-B; el rendimiento fuera de ese dominio (otros corpus, escrituras o idiomas) no está caracterizado.
- CER de 0,0729 y WER de 0,3127 implican un porcentaje relevante de errores; el WER superior al 30% limita su uso en transcripción sin revisión humana.
- El test se evaluó una sola vez, lo que reduce el riesgo de sobreajuste al test, pero no hay validación externa independiente.
- No se documentan sesgos conocidos; al ser un modelo HTR, los sesgos potenciales dependerían de la composición de los escritores del corpus.
- Riesgo de alucinación: en modelos CTC de reconocimiento, el riesgo se traduce en sustituciones e inserciones de caracteres, no en texto inventado de forma libre; no cuantificado más allá de CER/WER.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del dataset subyacente (`cyttic/hhd-optionb-split`) antes de desplegar en producción.
- Repositorio de 0,0 GB: no está claro que los pesos estén efectivamente publicados; verificar antes de intentar la descarga.
- Sin pipeline declarado en Hugging Face ni idiomas especificados; la integración requiere usar Kraken directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-kraken-hhdonly-aug-s42
- Dataset del split: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Kraken (herramienta de HTR): https://github.com/mittagessen/kraken
