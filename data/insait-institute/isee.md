# INSAIT-Institute/iSEE

## Resumen

iSEE es un conjunto de checkpoints publicado por INSAIT-Institute para investigación en permanencia de objetos (object permanence) y aprendizaje centrado en objetos (object-centric learning) mediante mecanismos de slot attention. El repositorio no contiene un modelo de lenguaje, sino los pesos entrenados que respaldan las tablas y figuras del artículo iSEE: 35 ficheros que suman 2,15 GB, con un tamaño total de repositorio de 2,5 GB.

Los checkpoints cubren tres escenarios de evaluación: LA-CATER con cámara estática y con cámara en movimiento, KITTI tracking y MOVi-C. Para cada escenario se incluyen el encoder iSEE, los módulos walker (predictores de estado de objeto) por semilla, baselines SlotContrast, modelos de dinámica sobre slots y ablaciones específicas del artículo.

Su relevancia es de investigación reproducible: el autor libera todos los pesos intermedios y finales junto con las configuraciones de entrenamiento (`settings.yaml`, `args.json`, `cfg.json`, `config.py`) y un manifiesto `checkpoints.tsv` con md5, tamaño, ruta original en clúster y las tablas y figuras del paper que utilizan cada fichero. La licencia MIT facilita la reutilización y verificación de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de aprendizaje centrado en objetos con slot attention, más módulos walker y modelos de dinámica sobre slots (no disponible el detalle de capas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.ckpt`, `.pt`, `.pth` (PyTorch); sin safetensors ni GGUF publicados |

## Arquitectura y entrenamiento

El repositorio agrupa encoders basados en slot attention entrenados sobre los conjuntos LA-CATER, KITTI tracking y MOVi-C. Los ficheros principales son encoders de aproximadamente 122,9 MB (LA-CATER y KITTI) y 36,5 MB (MOVi-C), con variantes "live" de 98,5 MB. Sobre ellos se añaden módulos walker de 0,4 a 1,4 MB por semilla, que modelan el estado de permanencia de los objetos, y modelos de dinámica de 4,4 MB (OCVP-ACT y DynLoc) que operan sobre los slots producidos por el encoder.

El artículo incluye ablaciones entrenadas explícitamente: iSEE sobre DINOv2 estándar, iSEE sin el término sg(a), slot-slot contrast aplicado al slot completo, un encoder two-stream previo y el baseline SlotContrast. También se entrenaron con el código de sus autores los modelos RandSF.Q y Loci-Looped, que figuran como comparativas. No se dispone en la información proporcionada de número de tokens, composición de datasets, pasos de entrenamiento globales ni detalles de optimización; sí se conocen los pasos de algunos checkpoints (por ejemplo, step 100.000 para encoders de LA-CATER y KITTI, step 22.500 para las tablas de KITTI, step 900.000 y 170.000 para Loci-Looped).

## Capacidades

- Aprendizaje de representaciones centradas en objetos mediante slot attention.
- Evaluación de permanencia de objetos con cámara estática y con cámara en movimiento (LA-CATER).
- Seguimiento y modelado de objetos en secuencias de conducción (KITTI tracking).
- Descubrimiento y modelado de dinámicas de objetos en escenas sintéticas (MOVi-C).
- Predicción del estado de permanencia mediante módulos walker entrenados con pares de seed.
- Modelos de dinámica sobre slots (OCVP-ACT y DynLoc) para la tabla y figura de dinámicas de MOVi-C.
- Reproducción de las tablas y figuras del artículo con las configuraciones de ejecución incluidas.
- No soporta generación de texto, tool calling, razonamiento multi-paso, capacidades multilingües, visión generativa, audio ni modo de pensamiento.

## Casos de uso

- Reproducción de resultados de investigación: cargar los checkpoints exactos que referencian cada tabla del artículo mediante `checkpoints.tsv` y ejecutar el código del repositorio de GitHub para validar cifras y figuras.
- Estudio de permanencia de objetos en vídeo: usar los encoders de LA-CATER (estática y movimiento) junto con los walkers por semilla para analizar cuándo un objeto desaparecido sigue representado.
- Seguimiento de objetos en conducción: emplear los checkpoints de KITTI tracking (encoder step 22.500 y step 100.000) como base para experimentos de predicción de estado en escenas reales de tráfico.
- Investigación en dinámicas latentes: entrenar o evaluar modelos de dinámica sobre slots en MOVi-C con `ocvp_act_*` y `dynloc_*` (4,4 MB cada uno), útiles para estudiar evolución temporal de representaciones.
- Análisis de ablaciones: comparar directamente el encoder iSEE con las variantes sin sg(a), sin término de apariencia, con slot-slot contrast completo y sobre DINOv2 estándar para atribuir mejoras a cada componente.
- Desarrollo de nuevos módulos de lectura de slots: reutilizar los encoders iSEE como extractor congelado de representaciones por objeto y validar la contribución de nuevos cabezales frente a los baselines SlotContrast y RandSF.Q.
- Reentrenamiento con configuraciones originales: disponer de `settings.yaml`, `args.json`, `cfg.json` y `config.py` de cada ejecución facilita la reproducción exacta de los entrenamientos y la reutilización de hiperparámetros en otros datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente qué tablas y figuras del artículo consumen cada checkpoint, sin incluir métricas numéricas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: los encoders pesan 36,5 a 125,7 MB en disco (sin cuantización publicada); la inferencia en fp32 se mantiene muy por debajo de 2 GB de VRAM, aunque no se especifica el consumo por lotes ni la resolución de entrada.
- GPU recomendadas: cualquier GPU NVIDIA con al menos unos pocos GB de VRAM; modelos de este tamaño son habituales en tarjetas consumer como RTX 3060 o RTX 4090 para experimentos de vision.
- Cabe en GPU consumer: sí, dado el tamaño de los checkpoints (0,4 a 140 MB por fichero) y del repositorio completo (2,5 GB).
- Opciones de despliegue: inferencia con PyTorch mediante el código del repositorio de GitHub (iSEE); no se publican versiones GGUF, ONNX, vLLM ni Ollama, ni integración con TGI por tratarse de un modelo de visión centrado en objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de checkpoint | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iSEE (INSAIT-Institute) | Encoder con slot attention para permanencia de objetos | 36,5 a 125,7 MB (encoders); walkers 0,4 a 1,4 MB | No aplica | MIT | Hugging Face y GitHub |
| SlotContrast | Baseline de aprendizaje centrado en objetos | 36,8 a 125,7 MB | No aplica | no disponible | Incluido en el mismo repositorio |
| RandSF.Q | Baseline centrado en objetos entrenado por el autor | 139,7 MB | No aplica | no disponible | Incluido en el mismo repositorio |
| Loci-Looped | Baseline de slot attention con bucles | 33,5 a 44,1 MB | No aplica | no disponible | Incluido en el mismo repositorio |
| DINOv2 (stock) | Backbone visual de propósito general | No disponible en la información | No aplica | no disponible | Usado como ablación en el artículo |

La comparativa se limita a los modelos que aparecen en el propio repositorio; no hay información sobre otros modelos externos de permanencia de objetos que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Los resultados numéricos del artículo no están incluidos en la model card; cualquier comparación requiere recurrir al paper original o ejecutar los checkpoints.
- Los encoders están entrenados para conjuntos concretos (LA-CATER, KITTI tracking, MOVi-C); su generalización a dominios visuales distintos no está documentada.
- El repositorio incluye checkpoints intermedios y de ablaciones; es necesario comprobar en `checkpoints.tsv` qué fichero corresponde a cada tabla o figura para evitar usar pesos inadecuados.
- No se han publicado datos de sesgos, alucinación ni cobertura lingüística, porque el modelo no procesa lenguaje.
- La licencia MIT del repositorio permite uso comercial, pero las licencias de los datasets de evaluación y de los modelos base (por ejemplo DINOv2) deben verificarse por separado.
- Algunos ficheros son copias "live" del pipeline de dinámicas (`encoder_best.live.ckpt`, `best.live.ckpt`) y no deben confundirse con los pesos usados en las tablas del artículo.

## Enlaces

- Hugging Face: https://huggingface.co/INSAIT-Institute/iSEE
- Repositorio de código y pesos convertidos: https://github.com/insait-institute/iSEE
- Artículo (paper): no disponible en la información proporcionada
- Manifiesto de checkpoints (`checkpoints.tsv`): referenciado en la model card, sin URL directa disponible en la información proporcionada
