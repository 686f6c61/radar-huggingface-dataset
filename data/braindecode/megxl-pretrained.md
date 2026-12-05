# braindecode/megxl-pretrained

## Resumen

MEG-XL es un modelo fundacional para magnetoencefalografía (MEG) desarrollado por D. Jayalath y O. Parker Jones (ICML 2026) y distribuido en el Hub por el equipo de braindecode. Su propósito es servir como base de representaciones para tareas de decodificación cerebral, en particular la conversión de señales MEG en texto (brain-to-text), partiendo de un preentrenamiento de enmascaramiento de tokens sobre aproximadamente 300 horas de registros MEG. El modelo se publica como pesos preentrenados sin cabeza de clasificación, listos para ajuste fino o linear probing.

Con 24,2 millones de parámetros, es un modelo compacto en comparación con los grandes modelos de lenguaje, pero está especializado en señales neurofisiológicas de alta dimensionalidad temporal. Emplea un tokenizador de canales EEG llamado BioCodec (Avramidis et al. 2025) con cuantización vectorial residual (RVQ) que se mantiene congelado dentro del modelo, y una arquitectura transformer con RoPE para modelar ventanas largas de 150 segundos (7500 muestras a 50 Hz, 625 posiciones de token).

La relevancia actual radica en que MEG-XL se presenta como un modelo fundacional de código abierto (licencia MIT) para neuroimagen funcional, un área donde escasean los pesos preentrenados reutilizables. Al publicarse dentro del ecosistema braindecode (versión 2.1, PR #1554), permite cargar el modelo con `from_pretrained` y adaptarlo a datasets propios con pocos datos, lo que reduce la barrera de entrada para investigadores que trabajan con MEG y EEG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con RoPE, tokenizador BioCodec (RVQ) congelado |
| Parametros totales | 24.219.758 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 150 s de señal (n_times=7500 a 50 Hz, 625 posiciones de token); la tabla RoPE se reconstruye para ventanas mayores |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de señales MEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch binario (.bin), checkpoint original .ckpt |
| Modalidad de entrada | MEG (magnetómetros y gradiómetros planares o axiales) |
| Frecuencia de muestreo | 50 Hz |
| Canales por defecto | 306 (MNE test_raw.fif, Neuromag); configurable vía chs_info |
| Dataset de preentrenamiento | Cam-CAN, MOUS, SMN4Lang (on004078); TUEG solo para el tokenizador BioCodec |
| Volumen de preentrenamiento | ~300 h, ventanas de 2,5 min |
| Tamano del repo | 0,3 GB |
| Libreria | braindecode |

## Arquitectura y entrenamiento

MEG-XL combina un tokenizador de canales EEG denominado BioCodec (Avramidis et al. 2025) con un transformer de tokens. BioCodec, entrenado sobre TUH-EEG excluyendo los subconjuntos TUAB y TUEV, comprime cada canal en tokens discretos mediante cuantización vectorial residual (RVQ); sus códecs y libros de códigos quedan congelados dentro de MEG-XL. Sobre esa representación tokenizada, el transformer aplica preentrenamiento con enmascaramiento de tokens (masked-token modeling) y utiliza codificaciones posicionales rotatorias (RoPE) cuya tabla almacenada cubre 625 posiciones, equivalentes a ventanas de 150 s a 50 Hz.

El preentrenamiento emplea aproximadamente 300 horas de MEG en ventanas de 2,5 minutos: Cam-CAN (solo reposo y sensorimotor), MOUS (solo escucha auditiva) y SMN4Lang (todo el MEG). Los conjuntos de Armeni y Gwilliams (MEG-MASC) aparecen únicamente como validación. El preprocesado de referencia incluye filtro paso banda de 0,1-40 Hz, corrección de línea base y escalado robusto por bloques de 3 s, con recorte a [-5, 5]. Los pesos publicados corresponden al checkpoint `meg-xl-med-v2.ckpt` (paso 113000), convertidos a los nombres de parámetros de braindecode; se han eliminado el decodificador BioCodec, los libros de códigos duplicados, el `mask_token`, la cabeza de predicción de códigos y el estado de entrenamiento.

## Capacidades

- Extracción de representaciones de señales MEG multicanal con geometría de sensores (posiciones y orientaciones de bobina vía `loc`).
- Distinción de tipos de sensor: magnetómetros y gradiómetros (planares o axiales) reciben embeddings de tipo propios.
- Modelado de dependencias temporales largas: ventanas de 150 s (625 tokens) con RoPE, ampliables reconstruyendo la tabla.
- Base para decodificación brain-to-text tras ajuste fino, según el planteamiento del artículo.
- Ajuste fino supervisado o linear probing sobre la cabeza de clasificación, que se inicializa nueva según el número de canales y salidas.
- Procesamiento de señales a 50 Hz con el pipeline de preprocesado de los autores.
- No soporta tool calling, function calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Decodificación brain-to-text: partiendo de los pesos preentrenados, se ajusta una cabeza de clasificación sobre MEG de lenguaje (por ejemplo, SMN4Lang) para predecir texto o unidades lingüísticas; el preentrenamiento largo reduce la necesidad de datos etiquetados.
- Investigación en neurociencia del lenguaje: extracción de embeddings de MEG para analizar la dinámica temporal de la comprensión auditiva, usando MOUS como dominio de ajuste.
- Clasificación de estados cognitivos o tareas: linear probing sobre las representaciones congeladas para discriminar condiciones experimentales (reposo frente a tarea, estímulos auditivos frente a otros).
- Transferencia a datasets pequeños de MEG: al ser un modelo fundacional compacto (24,2 M de parámetros), permite ajuste fino en laboratorios con pocos sujetos y GPUs modestas.
- Preentrenamiento de pipelines de decodificación en braindecode: integración directa con `MEGXL.from_pretrained` para construir clasificadores sobre `chs_info` propios.
- Investigación en interfaces cerebro-computadora no invasivas: base para sistemas de comunicación asistida basados en MEG, evaluando la viabilidad de decodificar intención lingüística.
- Estudios de envejecimiento y cognición: ajuste sobre Cam-CAN para modelar diferencias individuales en actividad cerebral en reposo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (24,2 M de parámetros, ~0,1 GB en fp32), aunque la memoria real depende de la longitud de la ventana de entrada y del número de canales MEG.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3090 o RTX 4090 cubre con holgura el ajuste fino; A100/H100 no son necesarias para inferencia, pero aceleran el ajuste sobre datasets grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4-8 GB de VRAM, e incluso en CPU para inferencia en lotes pequeños.
- Opciones de despliegue: braindecode con PyTorch (`MEGXL.from_pretrained`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MEG-XL (este) | 24,2 M | 150 s (625 tokens) | MEG | MIT | Hugging Face (braindecode) |
| BioCodec | no disponible | no disponible | EEG (tokenizador) | MIT | GitHub klean2050/BioCodec-release |
| Alternativas de decodificación MEG | no disponible | no disponible | MEG | no disponible | no disponible |

No se dispone de información sobre otros modelos fundacionales de MEG comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No incluye cabeza de clasificación preentrenada: es obligatorio ajustar o hacer linear probing antes de cualquier uso predictivo.
- Solo acepta MEG como entrada; no procesa EEG ni otras modalidades, pese a que el tokenizador BioCodec se entrenó con EEG.
- Requiere que `chs_info` incluya posiciones y orientaciones de bobina (`loc`); sin esa geometría el modelo no puede asignar embeddings de tipo correctamente.
- El preprocesado debe replicar el de los autores (0,1-40 Hz, corrección de línea base, escalado robusto por bloques de 3 s, recorte a [-5, 5]); desviarse puede degradar el rendimiento.
- La tabla RoPE almacenada cubre 625 posiciones; ventanas más largas exigen reconstruirla, con riesgo de degradación fuera del rango entrenado.
- Sesgos conocidos: el preentrenamiento se limita a poblaciones y paradigmas concretos (Cam-CAN, MOUS, SMN4Lang), por lo que la generalización a otras cohortes, edades o tareas no está garantizada.
- Riesgo de sobreajuste en ajuste fino con datasets pequeños, dado el carácter fundacional del modelo.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datasets de origen (Cam-CAN, MOUS, SMN4Lang) para usos derivados.
- No es un modelo de lenguaje: no genera texto de forma nativa ni soporta instrucciones, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/megxl-pretrained
- Pesos originales: https://huggingface.co/pnpl/MEG-XL
- Paper MEG-XL: https://arxiv.org/abs/2602.02494
- Paper BioCodec: https://arxiv.org/abs/2510.09095
- Código MEG-XL: https://github.com/neural-processing-lab/MEG-XL
- Código BioCodec: https://github.com/klean2050/BioCodec-release
- Documentación braindecode MEGXL: https://braindecode.org/stable/generated/braindecode.models.MEGXL.html
- PR braindecode #1554: https://github.com/braindecode/braindecode/pull/1554
- Dataset Cam-CAN: https://cam-can.mrc-cbu.cam.ac.uk/dataset/
- Dataset MOUS: https://data.ru.nl/collections/di/dccn/DSC_3011020.09_236
- Dataset SMN4Lang (on004078): https://nemar.org/dataset/on004078
- Dataset TUH-EEG: https://isip.piconepress.com/projects/nedc/html/tuh_eeg/
