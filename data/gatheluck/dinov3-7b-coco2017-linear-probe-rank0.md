# gatheluck/dinov3-7b-coco2017-linear-probe-rank0

## Resumen

DINOv3-7B en COCO 2017 para deteccion de objetos es un conjunto de sondas lineales (linear probes) entrenadas sobre el codificador congelado DINOv3 ViT-7B/16 de Meta. Lo publica el equipo Vision Model Baselines del usuario gatheluck como parte de una coleccion de baselines de referencia para modelos de vision. No es un modelo generativo ni un detector entrenado de extremo a extremo: son los pesos de las cabezas de deteccion (piramide de caracteristicas, red de propuestas de region y cabezas de region de interes) que se montan sobre el encoder congelado para evaluar la calidad de las representaciones aprendidas por DINOv3.

El interes practico es acotado pero claro: sirve como referencia reproducible para medir cuanto de la capacidad de deteccion de objetos reside ya en las representaciones de DINOv3 sin ajuste fino del backbone. Se publican tres semillas con resultados muy estables (Box AP entre 40,72 y 40,79 en escala 0-100), lo que da una idea de la varianza del procedimiento. El repositorio pesa solo 0,2 GB porque excluye el encoder, las imagenes y las anotaciones; el encoder debe descargarse por separado desde el repositorio oficial de Meta.

La relevancia es de evaluacion, no de producto: quien quiera desplegar deteccion en produccion necesitara el encoder completo de 7B parametros (un ViT de 16x16 de patch) mas estas cabezas, con el coste de inferencia asociado. La licencia DINOv3 impone condiciones adicionales que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-7B/16 (DINOv3) congelado + piramide de caracteristicas, RPN y cabezas ROI (sondas lineales) |
| Parametros totales | no disponible (el repo contiene solo las cabezas; el encoder ViT-7B/16 se carga aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagenes, resolucion no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3, license: other) |
| Formato de pesos | safetensors (un fichero por semilla: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El sistema combina un codificador ViT-7B/16 de DINOv3, cargado congelado desde facebook/dinov3-vit7b16-pretrain-lvd1689m, con un detector compuesto por piramide de caracteristicas, red de propuestas de region (RPN) y cabezas de region de interes. Las unicas partes entrenadas son las de la sonda lineal, y el repositorio guarda exclusivamente los parametros entrenados por el rango 0 de una ejecucion de ocho procesos. El entrenamiento se realizo durante 12 epocas sobre COCO 2017.

La metrica reportada es Box AP en escala 0-100 promediada sobre umbrales de IoU de 0,50 a 0,95. Los resultados por semilla son 40,792202 (semilla 0), 40,785998 (semilla 1) y 40,723076 (semilla 2), lo que indica una dispersion muy baja entre ejecuciones. La verificacion de exportacion se hizo con tres imagenes reales por semilla y no repitio el benchmark completo, segun advierte la propia model card. El fichero task_config.json recoge hashes del encoder base, claves entrenables y sumas de comprobacion de los ficheros.

## Capacidades

- Deteccion de objetos sobre imagenes mediante el encoder DINOv3 congelado y las cabezas entrenadas (cajas, puntuaciones y etiquetas).
- Evaluacion de representaciones: mide la calidad de las features de DINOv3 para deteccion sin ajuste fino del backbone.
- Reproducibilidad por semilla: tres conjuntos de pesos independientes con resultados casi identicos.
- Carga selectiva de parametros por nombre sobre el encoder cargado por separado, con verificacion de claves entrenables.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un componente puramente visual.
- No incluye modo thinking, vision generativa, audio ni ninguna capacidad conversacional.

## Casos de uso

- Benchmark interno de encoders de vision: usar estas sondas como referencia fija para comparar variantes de DINOv3 o de otros backbones en deteccion sobre COCO 2017, manteniendo constante la cabeza.
- Validacion de pipelines de evaluacion: comprobar que la infraestructura de deteccion propia reproduce el Box AP publicado (en torno a 40,7-40,8) antes de fiarse de resultados nuevos.
- Estudio de la transferibilidad de representaciones: analizar cuanto rendimiento de deteccion se obtiene solo con features congeladas frente a ajuste fino completo del ViT-7B.
- Prototipado de deteccion de objetos en investigacion: montar un detector funcional sobre el encoder DINOv3 sin entrenar el backbone, util cuando no hay presupuesto de computo para ajuste fino.
- Analisis de estabilidad entre semillas: usar las tres semillas para estimar la varianza del procedimiento de sonda lineal en un dataset estandar.
- Docencia y divulgacion: ejemplo concreto de evaluacion linear probe sobre un encoder de gran tamano, con configuracion, checksums y script de carga incluidos.
- Base para experimentos de destilacion o adaptacion: partir de estas cabezas como inicializacion en estudios de adaptacion a dominios distintos de COCO.

## Benchmarks y rendimiento

Resultados publicados en la model card (Box AP, escala 0-100, IoU 0,50-0,95, COCO 2017):

| Semilla | Box AP |
|---|---:|
| 0 | 40,792202 |
| 1 | 40,785998 |
| 2 | 40,723076 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el encoder ViT-7B/16 congelado domina el coste y debe cargarse aparte.
- GPU recomendadas: no disponibles; por el tamano del encoder (7B parametros) se situa en la gama de centros de datos, aunque no se confirma en la documentacion.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: carga con safetensors.torch (load_file) y el framework de deteccion correspondiente a la arquitectura; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3-7B COCO 2017 linear probe (este) | Cabezas sobre ViT-7B/16 | no aplica | Box AP 40,72-40,79 | DINOv3 License | Hugging Face, 0 descargas |
| Encoder DINOv3 ViT-7B/16 (facebook) | 7B | no aplica | no disponible en esta ficha | DINOv3 License | Hugging Face (oficial) |
| Otras sondas lineales del mismo equipo | no disponible | no aplica | no disponible | DINOv3 License | Proyecto Vision Model Baselines |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y cargar el encoder DINOv3 ViT-7B/16 por separado; el repositorio solo contiene las cabezas.
- Entrenado exclusivamente sobre COCO 2017; el rendimiento fuera de ese dominio no esta documentado y probablemente degrade.
- La verificacion de exportacion uso solo tres imagenes por semilla, no el benchmark completo, por lo que la validacion es parcial.
- Licencia DINOv3 (license: other): impone condiciones especificas; revisar LICENSE y NOTICE antes de cualquier uso comercial.
- Riesgo de sesgos heredados de COCO 2017 y de las representaciones de DINOv3; no se documentan analisis de sesgo.
- Sin informacion sobre cuantizacion, latencia ni requisitos de hardware, lo que dificulta planificar un despliegue en produccion.
- Modelo de vision sin capacidades de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier uso conversacional queda fuera de su alcance.
- Cero descargas y cero likes en el momento de la consulta: ecosistema de validacion practicamente nulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-coco2017-linear-probe-rank0
- Encoder base DINOv3 ViT-7B/16: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Pagina del proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Configuracion de la tarea (task_config.json): https://huggingface.co/gatheluck/dinov3-7b-coco2017-linear-probe-rank0/blob/main/task_config.json
- Licencia DINOv3: https://huggingface.co/gatheluck/dinov3-7b-coco2017-linear-probe-rank0/blob/main/LICENSE
- Aviso legal (NOTICE): https://huggingface.co/gatheluck/dinov3-7b-coco2017-linear-probe-rank0/blob/main/NOTICE
