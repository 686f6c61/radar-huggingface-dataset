# Jim-myoenk/FDS-UNeXT

## Resumen

FDS-UNeXT es un modelo de segmentación semántica de imágenes orientado a la teledetección, concretamente a la segmentación de materiales de cubierta en tejados (rooftop segmentation). Lo desarrolla un equipo académico liderado por Yuancheng Zhao y publicado como material suplementario del artículo "Boundary Fidelity in Frozen Foundation-Model Adaptation: When It Holds and When It Fails for Fine-Grained Rooftop Segmentation", enviado a la revista *Remote Sensing* en 2026. El modelo adapta dos modelos fundacionales congelados —el codificador SAM 2.1 Hiera-L y DINOv2 ViT-L/14— para una tarea de segmentación en cuatro clases.

La propuesta técnica es un ejercicio de adaptación eficiente de parámetros: de los 523,1 M de parámetros totales, solo 6,97 M (un 1,33 %) son entrenables, mientras que los troncales permanecen congelados e idénticos a los pesos públicos de SAM 2.1 y DINOv2. El repositorio distribuye únicamente los tensores entrenables (unos 28 MB por checkpoint), no los checkpoints completos de 2,0 GB, lo que reduce drásticamente el coste de almacenamiento y descarga.

El modelo es relevante para la comunidad de teledetección porque aborda explícitamente la fidelidad de fronteras (boundary fidelity) en la segmentación de tejados, un problema con aplicaciones directas en catastro, eficiencia energética urbana y planificación. Incluye checkpoints para tres conjuntos de datos con resoluciones espaciales distintas (LRMD a 0,14 m, ISPRS Potsdam a 0,05 m y E-GCS a 0,3 m), lo que permite evaluar la transferencia entre dominios de resolución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador SAM 2.1 Hiera-L + DINOv2 ViT-L/14 congelados, con cabecera UNeXT entrenable |
| Parametros totales | 523,1 M |
| Parametros activos | No aplica (no es MoE); 6,97 M entrenables (1,33 %) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (modelo y troncales upstream) |
| Formato de pesos | `.pth` (PyTorch); solo tensores entrenables, con script de fusión con los troncales públicos |
| Tarea | Segmentación semántica de imágenes (image-segmentation) |
| Clases | 4: background, high-albedo steel, low-albedo steel, tile |
| Librería | sam2 |
| Tamaño del repo | 0,3 GB |

## Arquitectura y entrenamiento

FDS-UNeXT combina dos troncales de modelos fundacionales de visión congelados: el codificador SAM 2.1 Hiera-L y DINOv2 ViT-L/14. Sobre las representaciones extraídas de ambos se entrena una cabecera de segmentación de tipo UNeXT con solo 6,97 M de parámetros. La estrategia se enmarca en la adaptación de modelos fundacionales con parámetros congelados (frozen foundation-model adaptation), donde el objetivo es aprovechar el conocimiento visual genérico de los troncales sin reentrenarlos.

El entrenamiento se realiza sobre tres conjuntos de datos de teledetección con resoluciones espaciales distintas: LRMD (0,14 m, cinco folds), ISPRS Potsdam (0,05 m, dos semillas) y E-GCS (0,3 m, tres semillas). La innovación técnica destacable es el énfasis en la fidelidad de fronteras: el modelo se evalúa no solo con mIoU sino también con un Boundary F-score a una tolerancia de 8 píxeles y con ponderación equitativa por clase (media por clase sobre imágenes, luego media sobre clases), omitiendo clases ausentes en la tesela de referencia. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF/DPO (no aplicable a un modelo de segmentación).

## Capacidades

- Segmentación semántica de imágenes de teledetección en cuatro clases de cubierta de tejado.
- Distinción entre acero recubierto de alto albedo, acero recubierto de bajo albedo y teja, además de la clase de fondo.
- Segmentación sensible a fronteras, con evaluación específica de Boundary F-score.
- Adaptación a múltiples resoluciones espaciales (0,05 m, 0,14 m y 0,3 m) mediante checkpoints específicos por conjunto de datos.
- Fusión exacta de tensores entrenables con los troncales públicos para reconstruir el checkpoint completo.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Catastro y actualización de bases de datos de cubiertas: el modelo clasifica materiales de tejado (acero de alto/bajo albedo, teja) a partir de ortofotos, lo que permite mantener actualizados los registros catastrales sin inspección manual.
- Eficiencia energética urbana: la distinción entre acero de alto y bajo albedo es directamente relevante para estimar el comportamiento térmico de cubiertas y priorizar rehabilitaciones.
- Planificación urbana y estudios de isla de calor: la segmentación por materiales permite cartografiar la reflectividad de cubiertas a escala de barrio.
- Evaluación de daños tras eventos meteorológicos: la segmentación de tejados facilita la identificación de cubiertas afectadas en imágenes aéreas de alta resolución (Potsdam a 0,05 m).
- Investigación en adaptación de modelos fundacionales: los checkpoints por fold y semilla permiten reproducir los experimentos del artículo y estudiar la transferencia entre dominios de resolución.
- Análisis multi-resolución: con checkpoints para 0,05 m, 0,14 m y 0,3 m, el modelo puede desplegarse sobre fuentes de imagen de distinta resolución según la disponibilidad de datos.
- Docencia y benchmarking: al distribuir solo los deltas entrenables (28 MB), es un recurso ligero para reproducir experimentos de segmentación con troncales congelados.

## Benchmarks y rendimiento

| Dataset | Setting | mIoU (%) | Boundary F-score (%) |
|---|---|---|---|
| LRMD | cinco folds, 0,14 m | 70,00 ± 6,58 | 68,58 ± 5,08 |
| Potsdam | dos semillas, 0,05 m | 75,56 ± 0,49 | 73,18 ± 0,65 |
| E-GCS | tres semillas, 0,3 m | 95,15 ± 0,37 | 73,05 ± 1,30 |

El Boundary F-score usa una tolerancia de 8 píxeles y ponderación equitativa por clase. El autor advierte que las versiones anteriores del repositorio usaban ponderación por elementos (Potsdam semilla 42: 73,14; E-GCS tres semillas: 76,17 ± 0,59) y que ambas convenciones no deben mezclarse ni restarse. No se han publicado en la información disponible resultados comparativos con otros modelos en una tabla de benchmarks estándar (MMLU, HumanEval, etc. no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 523,1 M de parámetros totales y pesos en FP32, el checkpoint completo ocupa 2,0 GB, por lo que se requiere al menos ~4 GB de VRAM para cargar troncales y cabecera.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una GPU con 8 GB o más debería ser suficiente para inferencia.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más (RTX 3060/4060 y superiores), aunque el autor no lo confirma.
- Opciones de despliegue: PyTorch con la librería `sam2`; el flujo de trabajo documentado usa `tools/merge_trainable.py` y `eval.py` del repositorio de código.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FDS-UNeXT | 523,1 M (6,97 M entrenables) | No aplica | Segmentación de tejados, 4 clases | Apache-2.0 | Hugging Face + GitHub |
| SAM 2.1 Hiera-L | No disponible en la información | No aplica | Segmentación promptable genérica | Apache-2.0 (según el autor) | Pesos públicos de Meta |
| DINOv2 ViT-L/14 | No disponible en la información | No aplica | Representaciones visuales auto-supervisadas | Apache-2.0 (según el autor) | Pesos públicos |

No se dispone en la información proporcionada de una comparativa con otros modelos de segmentación de tejados específicos. Los dos troncales citados no son alternativas directas (no hacen segmentación semántica de cuatro clases), sino los componentes que FDS-UNeXT adapta.

## Limitaciones y advertencias

- Modelo de nicho: solo segmenta cuatro clases de cubierta de tejado; no es un modelo generalista de segmentación.
- Dependencia de los troncales: requiere descargar por separado SAM 2.1 Hiera-L y DINOv2 ViT-L/14 desde los servidores de Meta; sin ellos los deltas de 28 MB no son utilizables.
- Riesgo de sobreajuste al dominio: los checkpoints están entrenados para LRMD, Potsdam y E-GCS; su rendimiento en otras regiones, sensores o condiciones de iluminación no está validado.
- Sensibilidad a la resolución: cada checkpoint está asociado a una resolución espacial concreta (0,05 m, 0,14 m o 0,3 m); usarlo con otra resolución puede degradar la precisión.
- Convenciones de métricas: el Boundary F-score con ponderación equitativa por clase no es comparable con el de versiones anteriores (ponderación por elementos); mezclarlos produce conclusiones erróneas.
- Sin datos de sesgo: no se documentan sesgos conocidos ni análisis de equidad; la clase de fondo agrupa categorías muy heterogéneas (hormigón, asfalto, suelo, vegetación, carreteras, agua, vehículos), lo que puede ocultar errores.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantías ni soporte; el artículo está aún en revisión.
- Sin benchmarks estándar de la comunidad: los resultados provienen solo de los tres conjuntos del artículo y no se han validado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Jim-myoenk/FDS-UNeXT
- Repositorio de código: https://github.com/Zhao-Yuancheng/fds-unext
- Pesos SAM 2.1 Hiera-L: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_large.pt
- Pesos DINOv2 ViT-L/14: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_pretrain.pth
- Artículo (en revisión en *Remote Sensing*, 2026): sin DOI disponible en la información proporcionada.
