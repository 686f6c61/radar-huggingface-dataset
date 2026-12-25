# Chenyixin/PCNet

## Resumen

PCNet (Prior Category Network) es un modelo de segmentacion universal de tomografias computarizadas (CT) publicado en *IEEE Transactions on Medical Imaging* (vol. 43, no. 9, 2024) por Chen, Gao, Zhu, Shao, Lu, Han y Xie. Se distribuyen los pesos oficiales del articulo bajo licencia Apache 2.0 en el repositorio Hugging Face `Chenyixin/PCNet`, con un total de 7,6 GB en el repositorio.

El modelo resuelve la segmentacion volumetrica de estructuras anatomicas en CT de cuerpo completo mediante una red de categorias previas (PC): incorpora embeddings de categoria anatomica de 137 x 512 dimensiones obtenidos de un CLIP-ResNet101 congelado, que condicionan al backbone para segmentar distintas estructuras con un unico modelo en lugar de una red por organo. Emplea backbones STU-Net en dos variantes, STU-Net-Large (checkpoint `STUNetLwPC.pth`) y STU-Net-Huge (`STUNetHwPC.pth`), y se integra en el ecosistema TotalSegmentator.

Su relevancia practica reside en que ofrece una alternativa de un solo modelo y pesos abiertos a pipelines de segmentacion medica propietarios, con inferencia en PyTorch pura y preprocesado estandarizado (remuestreo a 1,5 x 1,5 x 1,5 mm en orientacion RAS, clipping a [-1000, 1000] HU y normalizacion lineal a [0, 1]).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 3D tipo STU-Net (variantes Large y Huge) con modulo de categoria previa (PC) basado en embeddings CLIP-ResNet101 congelados |
| Parametros totales | no disponible (no se indica el recuento exacto; el repo pesa 7,6 GB con dos checkpoints y el fichero de embeddings) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagenes/volumenes; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se documentan pesos en precision de PyTorch `.pth`) |
| Idiomas soportados | no disponible (modelo de imagen medica, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` de PyTorch: `STUNetLwPC.pth`, `STUNetHwPC.pth`, `clip_RN101_norm_137x512_HCS_large.pth` |

## Arquitectura y entrenamiento

PCNet se construye sobre STU-Net, un backbone 3D de segmentacion derivado de la familia nnU-Net/STU-Net, disponible en dos escalas: STU-Net-Large y STU-Net-Huge. La innovacion principal es el modulo Prior Category (PC): se toman embeddings de 137 categorias anatomicas con dimension 512 calculados con un CLIP-ResNet101 congelado (`clip_RN101_norm_137x512_HCS_large.pth`) y se inyectan en el backbone para guiar la segmentacion de cada estructura objetivo. El resultado es un modelo universal de segmentacion CT de cuerpo completo, en linea con el enfoque de TotalSegmentator.

En cuanto al entrenamiento, la model card no detalla el numero de tokens, el numero de volumenes CT utilizados, la composicion del dataset ni si se aplicaron tecnicas de refinamiento tipo RLHF o DPO (no aplicables en segmentacion). El pipeline de preprocesado documentado exige volumentes CT remuestreados a vanguardia isotropica de 1,5 x 1,5 x 1,5 mm en orientacion RAS, con intensidades recortadas a [-1000, 1000] HU y normalizadas linealmente a [0, 1]. El articulo de referencia (DOI 10.1109/TMI.2024.3395349) es la fuente donde deben consultarse los detalles de entrenamiento, que no estan reproducidos en la model card.

## Capacidades

- Segmentacion volumetrica 3D de estructuras anatomicas en CT de cuerpo completo con un unico modelo universal.
- Segmentacion guiada por categoria anatomica mediante embeddings CLIP-ResNet101 de 137 categorias (dimension 512).
- Dos escalas de backbone intercambiables: STU-Net-Large (mayor eficiencia) y STU-Net-Huge (mayor capacidad).
- Carga directa en PyTorch mediante las clases `PCNetSTUNetLarge` y `PCNetSTUNetHuge` del repositorio de codigo `stunet_model`.
- Compatibilidad conceptual con el formato de tareas de TotalSegmentator (tag `totalsegmentator`), si bien la model card no detalla la lista completa de etiquetas de salida.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision medica.
- No se documentan capacidades de vision general, audio, thinking mode ni generacion de texto.

## Casos de uso

- Segmentacion de organos en CT abdominales para investigacion clinica: el checkpoint `STUNetLwPC.pth` permite obtener mascaras de multiples estructuras con una sola pasada, reduciendo el coste de mantener una red por organo.
- Integracion en pipelines de TotalSegmentator: los tags del repositorio y el preprocesado estandarizado (1,5 mm isotropico, RAS, HU [-1000, 1000]) facilitan sustituir o comparar con los modelos de referencia de TotalSegmentator en flujos existentes.
- Planificacion de radioterapia: la segmentacion volumetrica de organos de riesgo y volumen tumoral sobre CT de planificacion es un uso tipico; el modelo Huge ofrece mayor capacidad cuando la precision del contorno es critica.
- Cuantificacion de volumen y analisis morfometrico: al producir mascaras 3D en espacio RAS isotropico, los volumenes resultantes se pueden medir directamente en milimetros cubicos sin reprocesado adicional.
- Generacion de datos etiquetados a escala para entrenar modelos aguas abajo: el modelo universal puede actuar como etiquetador automatico de grandes cohortes de CT, con revision humana posterior.
- Investigacion en segmentacion universal: el modulo PC con embeddings CLIP permite estudiar el efecto de la informacion semantica de categoria en el rendimiento de segmentacion, comparando STU-Net-Large frente a STU-Net-Huge.
- Prototipado academico con pesos abiertos: la licencia Apache 2.0 y los pesos en PyTorch puro permiten reproducir resultados del articulo sin dependencias propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo *PCNet: Prior Category Network for CT Universal Segmentation Model* (IEEE TMI, 2024) para las metricas, pero no incluye tablas de Dice, Hausdorff ni comparativas numericas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 7,6 GB e incluye dos checkpoints (STU-Net-Large y STU-Net-Huge) mas el fichero de embeddings; el checkpoint Huge es el de mayor huella, pero no se publica el desglose por fichero.
- GPU recomendadas: no especificadas por el autor. Por el tamano de los checkpoints, se requiere una GPU con suficiente memoria para cargar pesos de un backbone STU-Net Huge 3D; no hay datos para confirmar modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible; el autor no documenta requisitos minimos.
- Opciones de despliegue: carga en PyTorch mediante `torch.load` y las clases `PCNetSTUNetLarge` / `PCNetSTUNetHuge` del repositorio de codigo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentacion).
- Latencia y throughput: no disponibles.
- Nota de despliegue: la inferencia se documenta con `overlap 0.5` (solapamiento de ventanas deslizantes del 0,5), lo que implica ejecutar el backbone sobre parches solapados y fusionar las predicciones, con el coste computacional asociado.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone / tamano | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCNet (este modelo) | Segmentacion CT universal 3D | STU-Net-L y STU-Net-H + PC con CLIP-ResNet101 | Volumenes CT a 1,5 mm isotropico RAS | Apache 2.0 | Pesos en HF, codigo en GitHub |
| TotalSegmentator | Segmentacion CT universal 3D | nnU-Net (varios modelos) | Volumenes CT | Codigo y pesos publicados bajo licencia propia del proyecto | Ampliamente extendido |
| STU-Net (base) | Segmentacion medica 3D | STU-Net-S/B/L/H | Volumenes 3D | Ver repositorio original | Pesos publicados |
| nnU-Net | Framework de segmentacion medica | Configurable por tarea | Volumenes 3D | Apache 2.0 | Codigo abierto |

Nota: los datos de parametros exactos y metricas de los modelos comparados no estan disponibles en la informacion proporcionada; PCNet se posiciona como una variante de STU-Net que anade el modulo de categoria previa y sigue el esquema de tareas de TotalSegmentator.

## Limitaciones y advertencias

- No se publican metricas de rendimiento en la model card; cualquier evaluacion en produccion debe realizarse contra un conjunto de validacion propio o contra los resultados del articulo (DOI 10.1109/TMI.2024.3395349).
- No se detalla la lista completa de estructuras que el modelo segmenta ni el mapeo de las 137 categorias a etiquetas de salida.
- El preprocesado es estricto: fuera de volumentes CT remuestreados a 1,5 mm isotropico en orientacion RAS con intensidades en [-1000, 1000] HU normalizadas a [0, 1], el rendimiento no esta garantizado.
- Es un modelo de investigacion medica; no se documenta validacion regulatoria (CE, FDA) ni uso clinico aprobado. No debe usarse para decision clinica sin supervision de un profesional.
- Riesgo de sesgo: no se documenta la composicion demografica ni la procedencia de los datos de entrenamiento, por lo que se desconocen posibles sesgos por poblacion, equipo o protocolo de adquisicion.
- Riesgo de alucinacion anatomica: como todo modelo de segmentacion, puede generar mascaras plausibles pero incorrectas en anatomias atipicas, artefactos metalicos o patologias no representadas en entrenamiento.
- No hay soporte de cuantizacion documentado ni formatos GGUF/ONNX; el despliegue queda ligado a PyTorch y a la implementacion de `stunet_model`.
- No es un modelo multimodal ni de lenguaje: no acepta texto ni genera descripciones, pese a usar embeddings CLIP como condicionamiento interno de categoria.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la ficha y se actualizo por ultima vez en diciembre de 2026; el mantenimiento y la comunidad son inexistentes de momento.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el uso clinico queda sujeto a la normativa sanitaria aplicable, no cubierta por la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Chenyixin/PCNet
- Repositorio de codigo: https://github.com/ANMMILab-PKU/PCNet-Prior-Category-Network-for-CT-Universal-Segmentation-Model
- Articulo (DOI): https://doi.org/10.1109/TMI.2024.3395349
- Cita: Chen, Y.; Gao, Y.; Zhu, L.; Shao, W.; Lu, Y.; Han, H.; Xie, Z. "PCNet: Prior Category Network for CT Universal Segmentation Model". IEEE Transactions on Medical Imaging, vol. 43, no. 9, pp. 3319-3330, sept. 2024.
