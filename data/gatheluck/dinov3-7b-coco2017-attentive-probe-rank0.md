# gatheluck/dinov3-7b-coco2017-attentive-probe-rank0

## Resumen

DINOv3-7B on COCO 2017 object detection · Attentive probes es un conjunto de pesos de sondas atentivas (attentive probes) entrenadas sobre el codificador congelado DINOv3 ViT-7B/16 de Meta, orientadas a la tarea de detección de objetos sobre el conjunto de datos COCO 2017. Lo publica el equipo Vision Model Baselines bajo la cuenta de Hugging Face gatheluck, y forma parte de una iniciativa de referencia (baselines) para evaluar sistemáticamente codificadores visuales de gran escala en tareas densas de visión.

El artefacto no es un modelo completo listo para usar de extremo a extremo: contiene únicamente los parámetros entrenables de la sonda (feature pyramid, region proposal network, cabezas de región de interés y un adaptador espacial), que deben cargarse junto al codificador DINOv3 congelado, descargado por separado. El repositorio ocupa 0,3 GB y ofrece tres semillas de entrenamiento con métricas de Box AP muy consistentes (en torno a 43,7-43,9 en la escala 0-100 sobre umbrales IoU de 0,50 a 0,95).

Su relevancia es metodológica: proporciona un punto de comparación reproducible y con múltiples semillas para medir la calidad de las representaciones de DINOv3 en detección de objetos, sin reentrenar el backbone. La licencia es la DINOv3 License de Meta, con implicaciones comerciales que conviene revisar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda atentiva de deteccion (feature pyramid + region proposal network + cabezas ROI) sobre codificador ViT congelado DINOv3 ViT-7B/16 |
| Parametros totales | No disponible (el repositorio contiene solo los parametros entrenables de la sonda; el codificador se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; el codificador usa parches de 16x16 sobre imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, no linguistico) |
| Licencia | DINOv3 License (license_name: dinov3, license: other) |
| Formato de pesos | safetensors (un fichero por semilla en weights/) mas task_config.json con hashes y claves entrenables |

## Arquitectura y entrenamiento

La sonda se compone de un feature pyramid, una region proposal network y cabezas de region of interest, ademas de un adaptador espacial entrenable. Se entrena sobre las caracteristicas extraidas por el codificador DINOv3 ViT-7B/16 congelado (facebook/dinov3-vit7b16-pretrain-lvd1689m), de modo que el backbone no se ajusta y todo el aprendizaje se concentra en los modulos de deteccion. El entrenamiento se realizo durante 12 epocas en un entorno de ocho procesos, y cada fichero publicado corresponde a los parametros guardados por el rango 0 de la ejecucion.

Se publican tres semillas (0, 1 y 2) con Box AP de 43,731969, 43,740608 y 43,854646 respectivamente, lo que permite estimar la varianza entre ejecuciones. El autor indica que las metricas son las originales de la ejecucion y que la verificacion de exportacion uso tres imagenes reales por semilla, sin repetir el benchmark completo. El paquete excluye el codificador, las imagenes y las anotaciones; la carga se hace por nombre sobre la arquitectura correspondiente, preservando el encoder cargado por separado.

## Capacidades

- Deteccion de objetos sobre imagenes del dominio COCO 2017 (80 categorias) mediante cajas delimitadoras con puntuaciones y etiquetas.
- Aprovechamiento de representaciones visuales de gran escala: el codificador DINOv3 ViT-7B/16 aporta caracteristicas densas de alta calidad sin reentrenamiento.
- Prediccion de cajas a multiples escalas gracias al feature pyramid y a la region proposal network.
- Refinamiento por region de interes con cabezas ROI dedicadas.
- Adaptacion espacial entrenable que ajusta las caracteristicas del backbone congelado a la tarea de deteccion.
- Reproducibilidad multi-semilla: tres conjuntos de pesos independientes con metricas publicadas.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es exclusivamente un modulo de vision para deteccion.

## Casos de uso

- Referencia de evaluacion de codificadores visuales: usar las tres semillas como baseline para comparar DINOv3 ViT-7B/16 frente a otros backbones en deteccion sobre COCO, manteniendo fijo el protocolo de sonda.
- Investigacion en adaptadores visuales: estudiar como un adaptador espacial y una sonda atentiva extraen senal de deteccion de un encoder congelado, aislando el efecto del backbone.
- Prototipado de pipelines de deteccion sin ajuste fino: montar un detector funcional cargando el encoder congelado y la sonda, sin coste de entrenamiento del backbone.
- Analisis de robustez y varianza: comparar las predicciones entre las semillas 0, 1 y 2 para medir la estabilidad del detector en imagenes concretas.
- Docencia y divulgacion: ilustrar el paradigma de evaluacion lineal/atentiva sobre representaciones congeladas en cursos de vision por computador.
- Verificacion de exportacion y reproducibilidad: emplear task_config.json (hashes y claves entrenables) para validar que los pesos cargados coinciden con la ejecucion original.
- Base para experimentos de destilacion o adaptacion a dominios propios: partir de la sonda preentrenada y sustituir o reentrenar las cabezas sobre un dataset especifico.

## Benchmarks y rendimiento

| Semilla | Box AP (escala 0-100, IoU 0,50-0,95) |
|---|---:|
| 0 | 43,731969 |
| 1 | 43,740608 |
| 2 | 43,854646 |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, AP50, AP75, AP por tamano de objeto) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- El repositorio de la sonda ocupa 0,3 GB, pero la inferencia exige cargar ademas el codificador DINOv3 ViT-7B/16 congelado, cuyo peso en precision completa es del orden de decenas de GB; el requisito real de VRAM lo determina el backbone, no la sonda.
- GPU recomendadas: A100 o H100 de 80 GB para el codificador en precision completa; en consumer GPU solo es viable con cuantizacion o precision reducida del encoder, dato no disponible en la informacion proporcionada.
- No cabe en GPUs de consumo de gama media sin tecnicas de reduccion de memoria del backbone.
- Opciones de despliegue: carga directa con safetensors y PyTorch segun el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (sonda sobre DINOv3 ViT-7B/16) | Backbone 7B + sonda | No aplica | Box AP 43,73-43,85 (COCO 2017) | DINOv3 License | Hugging Face (gatheluck) |
| DINOv3 ViT-7B/16 (codificador base) | 7B | No aplica | No disponible como detector directo | DINOv3 License | Hugging Face (facebook) |
| Otras sondas del proyecto Vision Model Baselines | Variable segun backbone | No aplica | No disponible en la informacion proporcionada | Segun backbone | Pagina del proyecto |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y cargar por separado el codificador DINOv3 ViT-7B/16; sin el, los pesos no son utilizables.
- Entrenado exclusivamente sobre COCO 2017: el rendimiento fuera de ese dominio (clases no presentes, imagenes medicas, satelitales, etc.) no esta caracterizado.
- Metricas limitadas: solo se publica Box AP global; no hay desglose por clase, tamano de objeto ni umbrales AP50/AP75.
- La verificacion de exportacion se hizo con tres imagenes por semilla, no con el benchmark completo, por lo que la equivalencia exacta con la ejecucion original no esta garantizada a gran escala.
- Sesgos: al derivar de COCO, hereda los sesgos de anotacion y de distribucion de ese dataset (predominio de escenas cotidianas, posibles desequilibrios por categoria).
- Riesgo de falsos positivos y detecciones imprecisas en objetos pequenos u ocluidos, comun en detectores de una etapa de sonda sobre backbone congelado.
- Restricciones de licencia: la DINOv3 License de Meta puede imponer condiciones al uso comercial; es imprescindible revisar LICENSE y NOTICE antes de desplegar en produccion.
- No apto para tareas de lenguaje, razonamiento, codigo ni agentes; su alcance es unicamente la deteccion de objetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-coco2017-attentive-probe-rank0
- Codificador base DINOv3 ViT-7B/16: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Pagina del proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Configuracion de la tarea (task_config.json): https://huggingface.co/gatheluck/dinov3-7b-coco2017-attentive-probe-rank0/blob/main/task_config.json
- Licencia DINOv3: https://huggingface.co/gatheluck/dinov3-7b-coco2017-attentive-probe-rank0/blob/main/LICENSE
- Aviso legal (NOTICE): https://huggingface.co/gatheluck/dinov3-7b-coco2017-attentive-probe-rank0/blob/main/NOTICE
