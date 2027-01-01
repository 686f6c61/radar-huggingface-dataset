# gojiberries/naamkaran

## Resumen

Naamkaran es un modelo generativo de nombres propios de pila a nivel de carácter, desarrollado por el usuario de Hugging Face gojiberries. Genera cadenas de texto carácter a carácter mediante una red LSTM que aprende patrones ortográficos de dos corpus independientes: nombres de pila en escritura latina procedentes de listas electorales indias agregadas (Naampy v2) y de un extracto de registros electorales de Florida (junio de 2022). El repositorio publicado con la revisión `spellings-v1` contiene dos checkpoints separados (`india/` y `florida/`), cada uno con su vocabulario de caracteres y resultados agregados de evaluación.

El modelo resuelve un problema acotado: producir secuencias de caracteres con una distribución de probabilidad entrenada sobre ortografías observadas, útil para pruebas de software, demostraciones y exploración. Cada ortografía recibe el mismo peso en el entrenamiento independientemente de su frecuencia en la fuente, y ninguno de los modelos utiliza información de género. La arquitectura es mínima: una capa LSTM de 100 unidades ocultas con un vocabulario de caracteres más un marcador de fin de secuencia.

Es relevante porque los modelos de tamaño reducido de este tipo siguen siendo útiles como generadores sintéticos de datos de prueba en dominios concretos, y porque la model card documenta de forma explícita su metodología de evaluación, sus límites y los sesgos heredados de las fuentes. No obstante, el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el tamaño del repo indicado es de 0.0 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de una capa con 100 unidades ocultas (modelo de lenguaje a nivel de carácter) |
| Parametros totales | no disponible (la model card no indica el recuento exacto; el vocabulario y la dimensión de embedding se derivan de `vocabulary.parquet`, no publicados como cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generación autoregresiva carácter a carácter; el ejemplo de la model card limita a 28 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles; los corpus son nombres en escritura latina (India y Florida) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` por checkpoint) y `naamkaran.pt` (modelo original en PyTorch); vocabularios en Parquet |

## Arquitectura y entrenamiento

Cada checkpoint es una red LSTM de una capa con 100 unidades ocultas y una dimensión de embedding de 1 (la model card indica que la única fila de embedding se selecciona con la entrada constante `0`, que no aporta información de etiqueta). El vocabulario está formado por los caracteres de cada corpus más un marcador de fin de secuencia (`boundary`). La generación es autoregresiva: se parte del marcador de inicio y se muestrea con `torch.multinomial` sobre la softmax de los logits hasta emitir el marcador de fin o agotar un límite de pasos. Los dos modelos (`india/` y `florida/`) son independientes dentro de la revisión `spellings-v1` y cada ortografía tiene el mismo peso en el entrenamiento con independencia de su frecuencia en la fuente.

Los datos de entrenamiento proceden de dos corpus separados. El modelo de India se entrenó con 157.866 muestras, 19.733 de validación y 19.734 de test, extraídas de Naampy v2 (nombres de pila en escritura latina de listas electorales indias agregadas). El modelo de Florida se entrenó con 425.849 muestras, 53.231 de validación y 53.232 de test, procedentes de un extracto de junio de 2022 de registros electorales de Florida. El repositorio no distribuye registros electorales ni listas de ortografías, solo pesos, vocabularios y resultados de evaluación agregados. El código de entrenamiento y puntuación está publicado en el repositorio de GitHub de `appeler/naamkaran` (ruta `training`). La selección de época se hizo por mínima pérdida de validación: época 49 para India y época 54 para Florida. No se menciona RLHF, DPO ni ningún otro ajuste por preferencias.

El repositorio conserva además los ficheros `naamkaran.pt` y `vocabulary.parquet` en la raíz, que corresponden al generador original de Florida distribuido con el paquete Python. Ese modelo original acepta una letra inicial y una etiqueta binaria y no tiene marcador de fin aprendido; sus conjuntos originales de validación y test solapaban con el de entrenamiento, por lo que las métricas que se citan a continuación solo aplican a los nuevos checkpoints.

## Capacidades

- Generación de nombres propios sintéticos carácter a carácter, con muestreo estocástico (multinomial sobre la softmax de los logits).
- Dos distribuciones diferenciadas: `india/` (convenciones de transliteración de Naampy v2) y `florida/` (ortografías de Florida).
- Modelado de fin de secuencia mediante marcador boundary, lo que permite longitudes variables.
- El modelo original (`naamkaran.pt`) admite condicionamiento por letra inicial y etiqueta binaria.
- No soporta tool calling ni function calling.
- No tiene capacidades de agente, razonamiento multi-paso ni planificación.
- No soporta visión, audio ni modalidades distintas de texto.
- No hay capacidades multilingües declaradas más allá de la escritura latina de los corpus; la fila de idiomas figura como no disponible.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Generación de datos de prueba en suites de software: el modelo produce cadenas de aspecto verosímil para tests de validación de formularios, ordenación alfabética o serialización, sin necesidad de depender de listas reales de nombres. Su tamaño mínimo permite ejecutarlo en CI sin GPU.
- Pruebas de estrés de bases de datos y motores de búsqueda: generar lotes sintéticos de nombres con longitudes y combinaciones de caracteres variables, útil para comprobar índices, colaciones y codificaciones Unicode, dado que el vocabulario de caracteres está acotado por corpus.
- Generación de datos sintéticos para anonimización y seudonimización: sustituir nombres reales en conjuntos de datos de desarrollo por nombres generados que conserven características superficiales (longitud media, bigramas frecuentes), sin reutilizar registros originales.
- Demostraciones educativas de modelos de lenguaje a nivel de carácter: la arquitectura LSTM de una capa y 100 unidades permite ilustrar muestreo autoregresivo, perplejidad y comparación contra una línea base de bigramas (perplejidad 5.86 frente a 9.06 en India; 8.42 frente a 12.41 en Florida).
- Exploración de convenciones ortográficas: comparar las distribuciones generadas por `india/` y `florida/` para estudiar diferencias en bigramas, longitudes y terminaciones entre los dos corpus.
- Pruebas de internacionalización de interfaces: alimentar listas de nombres sintéticos con longitudes y combinaciones de caracteres diversas para comprobar truncados, anchos de columna y ordenación en diseños de UI.
- Generación de identificadores legibles para entornos de prueba: nombres sintéticos como etiquetas de entornos efímeros o fixtures de demostración, donde no se requiere que la cadena corresponda a una persona real.

## Benchmarks y rendimiento

La model card publica resultados de la tarea de modelado de caracteres sobre los conjuntos de test, comparados con una línea base de bigramas (recuentos de pares de caracteres en el mismo conjunto de entrenamiento con un suavizado de +1 por transición). La pérdida de test incluye el primer carácter y el marcador de fin, y excluye el padding.

| Corpus | Época seleccionada | Bits por símbolo | Perplejidad | Perplejidad de la línea base de bigramas |
| --- | ---: | ---: | ---: | ---: |
| India | 49 | 2.551 | 5.86 | 9.06 |
| Florida | 54 | 3.074 | 8.42 | 12.41 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por la arquitectura (LSTM de una capa con 100 unidades ocultas y vocabulario de caracteres), el espacio de pesos es mínimo y cabe en CPU y en cualquier GPU consumer, aunque no se publica una cifra.
- GPU recomendadas: no disponibles; la model card no recomienda hardware concreto. El ejemplo de inferencia usa el paquete `torch` y puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, por tamaño del modelo (no hay datos específicos de VRAM).
- Opciones de despliegue: el ejemplo oficial se ejecuta con `torch`, `safetensors`, `pyarrow` y `huggingface_hub`, importando `NameGenerator` desde el paquete `naamkaran` 0.3.0. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| gojiberries/naamkaran (spellings-v1) | LSTM de una capa, 100 unidades ocultas, a nivel de carácter | no disponible | no disponible | MIT | Hugging Face (0 descargas, 1 like) |
| Modelo original `naamkaran.pt` | LSTM a nivel de carácter con entrada de letra inicial y etiqueta binaria | no disponible | no disponible | MIT (integra en el repositorio) | Raíz del mismo repositorio |
| Alternativas comparables | no disponibles | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Un resultado generado puede coincidir con un nombre real de persona; no debe asumirse que las cadenas generadas sean ficticias o irreales.
- Los modelos pueden reproducir artefactos de transliteración, errores de registro y sesgos presentes en los corpus de origen.
- Los modelos no pueden recuperar frecuencias poblacionales ni verificar si una ortografía es plausible.
- No deben utilizarse los nombres generados para inferir identidad, etnia, ciudadanía, género u otros atributos personales.
- Los idiomas soportados no están declarados; los corpus se limitan a nombres en escritura latina y a convenciones de India y Florida.
- El modelo original `naamkaran.pt` tiene conjuntos de validación y test que se solapaban con entrenamiento, por lo que sus métricas no son comparables con las de `spellings-v1`.
- La longitud de contexto y la cuantización no están documentadas; la generación requiere un límite de pasos explícito (28 pasos en el ejemplo de la model card).
- Licencia MIT: permisiva para uso comercial, pero no exime de las advertencias de uso anteriormente citadas.
- El repositorio no distribuye los corpus originales (registros electorales restringidos), lo que impide reproducir los conjuntos de entrenamiento desde el propio repositorio.
- La popularidad y adopción son mínimas (0 descargas, 1 like), y no hay información de mantenimiento activo más allá de la fecha de actualización del recurso.

## Enlaces

- Hugging Face: https://huggingface.co/gojiberries/naamkaran
- Naampy v2 (DOI): https://doi.org/10.7910/DVN/WZGJBM
- Tabla pública de datos Naampy v2: https://appeler.github.io/naampy/data.html
- Florida voter registration data (DOI): https://doi.org/10.7910/DVN/UBIG3F
- Código de entrenamiento y puntuación: https://github.com/appeler/naamkaran/tree/88d8f2cf6ec3cb5cc524fce2fc8ef1e487b6b426/training
