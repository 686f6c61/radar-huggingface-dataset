# cyttic/hmt-trocrscratchreg-elastic2-s42

## Resumen

`cyttic/hmt-trocrscratchreg-elastic2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se enmarca en un estudio de aumentación de datos denominado `htr-metrics-transfer` y corresponde a una variante concreta: arquitectura base `trocrscratchreg`, estrategia de aumentación `elastic2` y semilla de entrenamiento 42. El modelo está orientado exclusivamente al hebreo (`he`), según los metadatos del repositorio.

El modelo resuelve la transcripción automática de texto manuscrito en hebreo mediante un cabezal CTC (*Connectionist Temporal Classification*), tal como indican los tags `htr` y `ctc`. Los pesos suman 22.421.004 parámetros y el repositorio ocupa 0,1 GB en formato safetensors, lo que lo sitúa en la categoría de modelos ligeros desplegables en hardware modesto. Su relevancia es experimental: forma parte de una comparativa sistemática sobre cómo distintas políticas de aumentación afectan a las métricas de transcripción, y publica resultados concretos (CER 0,3596 y WER 0,9876) sobre el conjunto de test HHD Option-B.

La ficha se basa únicamente en la información disponible en el Hub y en la model card; no se han encontrado publicaciones, papers ni demos adicionales asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabezal CTC (variante `trocrscratchreg`), segun tags y nombre del modelo |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nombre del modelo indica que se trata de una variante de TrOCR entrenada desde cero (`scratch`), con un componente de regularización (`reg`) y un cabezal CTC para transcripción secuencial de líneas manuscritas. Los tags del repositorio confirman `htr` y `ctc`. TrOCR combina habitualmente un encoder de visión con un decoder de texto; en esta variante el objetivo de entrenamiento es CTC, lo que permite alinear secuencias de caracteres sin necesidad de segmentación explícita a nivel de carácter. No se dispone de detalles sobre el número de capas, dimensión de los estados ocultos, tamaño de imagen de entrada ni resolución.

El entrenamiento se realizó sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo (`dev writers`) para evitar fuga de información. La aumentación aplicada es `elastic2`, presumiblemente una variante de distorsión elástica en dos configuraciones o pasos, y la semilla es 42. La evaluación se hizo sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje (`no LM`), obteniendo CER 0,3596 y WER 0,9876. El autor remite a un archivo `results.json` para el detalle completo, que no está incluido en la información proporcionada. No se indica número de tokens ni si hubo fases de RLHF o DPO, algo poco habitual en un modelo HTR.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo sobre imágenes de texto.
- Transcripción secuencial mediante decodificación CTC y estrategia greedy.
- Funcionamiento sin modelo de lenguaje externo (evaluación reportada como `no LM`).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad de visión más allá de la propia tarea HTR.
- No se ha documentado modo *thinking*, audio ni otras modalidades.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo puede transcribir líneas manuscritas escaneadas de colecciones documentales, aunque el CER de 0,3596 exige revisión humana posterior para usos patrimoniales.
- Extracción de texto en formularios manuscritos hebreos: integrado en un pipeline de OCR que recorte regiones de texto y pase cada línea al modelo, con salida CTC decodificada.
- Preprocesado para búsqueda y recuperación documental: generar transcripciones aproximadas que alimenten índices de texto completo en hebreo, donde pequeños errores de carácter son tolerables.
- Estudio comparativo de aumentación de datos: el modelo sirve como punto de referencia experimental (`elastic2`, semilla 42) para medir el impacto de distintas políticas de aumento en HTR, en línea con el proyecto `htr-metrics-transfer`.
- Generación de conjuntos de datos de entrenamiento en HTR: usar el modelo como etiquetador débil sobre corpus no anotados de hebreo para preetiquetar y luego corregir manualmente.
- Investigación en ajuste de modelos TrOCR con CTC: por su tamaño reducido (22,4 M de parámetros) y su licencia no comercial, es adecuado como base de experimentación académica en transcripción de lenguas semíticas.
- Evaluación de robustez frente a distorsiones: la variante `elastic2` permite estudiar cómo afectan las deformaciones elásticas a la tasa de error en escritura manuscrita hebrea.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Configuracion |
|---|---|---|---|
| CER | 0,3596 | HHD Option-B test | Greedy, sin LM |
| WER | 0,9876 | HHD Option-B test | Greedy, sin LM |

No se han publicado otros resultados de benchmarks en la información disponible, ni comparativas con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 22,4 M de parámetros (aproximadamente 90 MB en FP32), la inferencia cabe holgadamente en menos de 1 GB de VRAM junto con las activaciones, dependiendo del tamaño de imagen de entrada.
- GPU recomendadas: cualquier GPU con 4 GB o más, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere aceleradores de gran memoria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch/Hugging Face `transformers` como opción natural al estar en formato safetensors; vLLM y llama.cpp no están orientados a modelos TrOCR con CTC y no se ha documentado soporte.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrscratchreg-elastic2-s42` | 22,4 M | no disponible | TrOCR + CTC, HTR hebreo | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado modelos comparables en la información proporcionada; el autor no referencia alternativas y no se dispone de búsqueda web adicional.

## Limitaciones y advertencias

- El WER de 0,9876 es muy alto, lo que sugiere que la salida a nivel de palabra es prácticamente inutilizable sin corrección posterior; el CER de 0,3596 implica más de un tercio de caracteres erróneos.
- La licencia CC BY-NC-SA 4.0 prohíbe el uso comercial y obliga a compartir derivados con la misma licencia, lo que restringe su aplicación en productos.
- El modelo está entrenado y validado únicamente en hebreo; no hay evidencia de generalización a otros idiomas o alfabetos.
- La evaluación se hizo sin modelo de lenguaje, por lo que no se puede asumir que los resultados mejoren con decodificación lingüística sin volver a medir.
- No se dispone de información sobre sesgos, composición demográfica de los escritores del dataset ni datos de calibración; al ser un estudio con exclusión de escritores de desarrollo, puede existir sensibilidad al estilo de escritura.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres en texto manuscrito degradado o con ruido, propio de un modelo CTC sin LM.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha, por lo que carece de validación comunitaria.
- No se ha publicado `results.json` en la model card, lo que impide verificar experimentalmente los valores reportados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-elastic2-s42
- Dataset referenciado en la model card: `cyttic/hhd-optionb-split` (no se ha proporcionado URL directa)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
