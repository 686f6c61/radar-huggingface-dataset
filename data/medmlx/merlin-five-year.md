# MedMLX/merlin-five-year

## Resumen

Merlin five-year disease risk es un modelo de clasificacion de imagenes medicas derivado de Merlin, el modelo multimodal desarrollado por Louis Blankemeier, Ashwin Kumar y colegas en Stanford (MIMI Lab) y publicado en Nature en 2026. Concretamente, este repositorio contiene el codificador de imagenes de Merlin afinado para predecir, a partir de una tomografia computarizada (CT) abdominal en unidades Hounsfield, la probabilidad de que un paciente sea diagnosticado en los cinco anos siguientes con cada una de seis enfermedades crónicas: enfermedad cardiovascular, cardiopatia isquémica, hipertension, diabetes mellitus, enfermedad renal crónica y osteoporosis.

El modelo no genera texto ni conversa: es un clasificador de imagen 3D que produce seis probabilidades independientes. Su interes practico radica en que convierte una exploracion ya adquirida para otro proposito en una herramienta de estratificacion de riesgo poblacional, sin necesidad de pruebas adicionales.

La version distribuida aqui es una conversion a MLX del checkpoint original en FP32 de Stanford para ejecutarse en Apple Silicon. El repositorio pesa unos 0,5 GB, con 117.517.632 parametros, licencia MIT y mas de 97 descargas en el Hub en apenas dos semanas desde su publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolutional (tensores de convolucion y normalizacion por lotes congelada) con cabeza lineal de clasificacion; derivado del codificador de imagenes de Merlin (arquitectura con componente ResNet) |
| Parametros totales | 117.517.632 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje; entrada de imagen 3D de CT) |
| Tipos de cuantizacion | No disponible; el repo distribuye pesos FP32 |
| Idiomas soportados | No disponible (sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX): `model.safetensors` (470 MB FP32) y `classifier.safetensors` (cabeza lineal FP32); configuracion en `config.json` |
| Pipeline | image-classification |
| Modelo base | stanfordmimi/Merlin (`resnet_clinical_longformer_five_year_disease_prediction.pt`) |
| Entrada | CT 3D en Hounsfield (HU) y milimetros, con metadatos `{"Modality":"CT","IntensityUnits":"HU","SpatialUnits":"mm"}` |

## Arquitectura y entrenamiento

El modelo es el codificador de imagenes de Merlin (arquitectura ResNet, segun el nombre del checkpoint original `resnet_clinical_longformer_five_year_disease_prediction.pt`) al que se le ha acoplado una cabeza lineal con una salida por enfermedad. Para esta conversion a MLX se ha reordenado el layout de tensores y se ha mantenido el modelo en FP32, con las normalizaciones por lotes congeladas; el repo separa pesos del codificador y de la cabeza en dos ficheros safetensors.

El entrenamiento original lo realizo el equipo de Stanford: Merlin se introdujo en Nature (2026) y fue afinado para predecir el diagnostico de seis enfermedades cronicas en los cinco anos posteriores a una CT abdominal. Cada enfermedad se aprendio exclusivamente con pacientes que no tenian ese diagnostico en el momento de la adquisicion, de modo que la probabilidad predicha se refiere a una persona aun no diagnosticada. Las seis salidas son independientes. No se proporcionan en la informacion disponible detalles sobre numero de tokens, composicion del dataset de afinado ni uso de RLHF o DPO.

## Capacidades

- Prediccion de riesgo a cinco anos para seis enfermedades cronicas (cardiovascular, cardiopatia isquemica, hipertension, diabetes mellitus, enfermedad renal crónica y osteoporosis) a partir de una CT abdominal 3D en HU.
- Salida de probabilidades independientes por enfermedad (rango 0 a 1).
- Funcionamiento sobre pacientes no diagnosticados previamente de la enfermedad evaluada.
- Conversion y ejecucion nativa en Apple Silicon mediante MLX.
- Integracion con la CLI `medmlx` y el paquete `merlin-mlx` (Python >= 3.13; `medmlx[mcp]>=0.15.0`), con soporte de metadatos MCP en la herramienta.
- No presenta capacidades de generacion de texto, razonamiento conversacional, codigo, tool calling de agente ni vision multimodal general: es un clasificador especializado.

## Casos de uso

- **Estratificacion de riesgo en estudios retrospectivos de imagen**: sobre cohortes ya escaneadas con CT abdominal, el modelo puntua a cada paciente en las seis enfermedades en una sola inferencia, permitiendo priorizar seguimiento sin nuevas adquisiciones.
- **Sistemas de alerta de salud poblacional**: enriquece registros de imagen existentes con probabilidades de riesgo a cinco anos para identificar subgrupos que se beneficiarian de cribados dirigidos (por ejemplo, diabetes o enfermedad renal crónica).
- **Investigacion clínica y seleccion de cohortes**: permite filtrar pacientes con alto riesgo predicho para ensayos o analisis secundarios, gracias a que el modelo es reproducible en local con licencia MIT.
- **Apoyo al radiologo en informes de hallazgos incidentales**: la CT abdominal suele adquirirse por otros motivos; las seis probabilidades pueden incorporarse como dato adicional en el informe junto a los hallazgos habituales.
- **Prototipado de pipelines de imagen medica en Mac**: es una de las pocas opciones de este tipo distribuidas en MLX, ideal para desarrolladores en Apple Silicon que quieran experimentar con modelos Stanford MIMI sin GPU NVIDIA.
- **Validacion de modelos de riesgo en entornos academicos**: sirve como referencia (baseline) para comparar nuevos modelos pronosticos sobre el mismo esquema de seis enfermedades a cinco anos.
- **Investigacion sanitaria poblacional con datos TCIA**: el ejemplo oficial del repo puntua CT del conjunto HCC-TACE-Seg de TCIA (CC BY 4.0), lo que ilustra su uso en datasets publicos sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye un ejemplo ilustrativo de salida (probabilidades para la CT HCC_063 de HCC-TACE-Seg: cardiovascular 0,40; cardiopatia isquemica 0,34; hipertension 0,59; diabetes 0,38; enfermedad renal crónica 0,37; osteoporosis 0,30), que no constituye un benchmark.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: ~0,5 GB de pesos FP32; con activaciones y buffer de entrada CT, unos 2-4 GB de memoria en inferencia (estimacion aproximada, no publicada por el autor).
- **GPU recomendadas**: hardware Apple Silicon con soporte MLX (M1 o posterior; el autor no especifica una configuracion minima).
- **Consumer GPU**: no aplica a CUDA; este repo es especificamente MLX/Apple. Para NVIDIA habria que usar el checkpoint original de Stanford (`stanfordmimi/Merlin`).
- **Opciones de despliegue**: `merlin-mlx` (paquete Python `>=0.2.2`), CLI `medmlx run` con soporte MCP (`medmlx[mcp]`), ejecucion en notebook/script via `merlin_mlx.five_year.run`. No se menciona vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- **Latencia y throughput**: no disponibles.
- **Descarga**: los pesos se descargan en el primer uso; el repo ocupa 0,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/merlin-five-year | 117,5 M | CT abdominal 3D en HU | 6 probabilidades de riesgo a cinco anos | MIT | Hugging Face (97 descargas) |
| stanfordmimi/Merlin (checkpoint original) | No disponible | CT abdominal 3D en HU | Las mismas 6 probabilidades (segun el fichero `resnet_clinical_longformer_five_year_disease_prediction.pt`) | MIT | Hugging Face |
| Merlin (modelo completo multimodal, Stanford) | No disponible | Imagenes y texto clinico | Descripciones e informes | MIT | Stanford MIMI |

No se dispone de mas modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Uso exclusivamente de investigacion**: los tags del repositorio incluyen `research`; no se documenta validacion regulatoria ni certificacion clinica. No debe usarse para decisiones asistenciales sin evaluacion externa.
- **Requisitos estrictos de entrada**: la CT debe estar en HU y en milimetros, con metadatos `Modality: CT`, `IntensityUnits: HU`, `SpatialUnits: mm`. Otras modalidades, unidades o escalas produciran salidas no validas.
- **Sesgos no cuantificados**: no se publica analisis de equidad por edad, sexo, etnia ni origen del dataset de afinado; el riesgo de que las probabilidades no generalicen entre hospitales o paises es real.
- **Probabilidades independientes**: cada enfermedad se predice por separado; no hay restricciones de coherencia entre ellas (por ejemplo, comorbilidades correlacionadas).
- **Paciente naive a diagnostico**: el modelo se entreno con pacientes sin diagnostico previo; aplicar las probabilidades a pacientes ya diagnosticados no es el uso previsto.
- **Sin componente de lenguaje**: no explica las probabilidades ni genera justificaciones clínicas; cualquier interpretacion debe venir del profesional.
- **Riesgo de alucinacion**: no aplica a generacion de texto, pero si a la interpretacion: una probabilidad alta no es un diagnostico.
- **Licencia MIT**: permite uso comercial; no obstante, hay que citar Blankemeier et al., Nature (2026) al usar Merlin.
- **Conversion MLX**: cambia el layout de tensores respecto al checkpoint original; validar paridad numerica si se compara con la version PyTorch.
- **Cobertura de idiomas**: sin aplicacion (modelo de vision).
- **Escasa trazabilidad**: 0 likes y 97 descargas; poca comunidad, issues y validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/merlin-five-year
- Ficheros del repo: https://huggingface.co/MedMLX/merlin-five-year/tree/main
- Modelo base (Stanford MIMI): https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Codigo original Stanford MIMI: https://github.com/StanfordMIMI/Merlin
- Guia del modelo MedMLX: https://medmlx.org/models/merlin-mlx/
- Get started MedMLX: https://medmlx.org/get-started/
- Repositorio merlin-mlx: https://github.com/MedMLX/merlin-mlx#five-year-disease-risk
- Paper MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Paper Nature 2026 (Merlin): https://doi.org/10.1038/s41586-026-10181-8
- Dataset HCC-TACE-Seg (TCIA, CC BY 4.0): https://doi.org/10.7937/TCIA.5FNA-0924
