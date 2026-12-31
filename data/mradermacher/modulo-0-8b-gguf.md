# mradermacher/Modulo-0.8B-GGUF

## Resumen

Modulo-0.8B es un modelo de lenguaje de 772.845.888 parametros (aproximadamente 0,8 mil millones) desarrollado por pgs-lab y publicado bajo licencia Apache 2.0. Esta ficha documenta la version cuantizada en formato GGUF elaborada por mradermacher, que facilita la ejecucion local del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo esta orientado a tareas de agente, generacion de codigo y razonamiento, segun las etiquetas declaradas por el autor.

La model card lo etiqueta como un modelo entrenado con tecnicas de aprendizaje por refuerzo y destilacion, con soporte declarado para los idiomas italiano e ingles. El repositorio incluye, ademas de los pesos GGUF en diversos niveles de cuantizacion, dos ficheros `mmproj` (Q8_0 y f16) que actuan como suplemento multimodal, lo que sugiere capacidad de procesamiento de imagenes en el modelo original.

Su relevancia practica radica en el tamano reducido: con cuantizaciones de entre 0,5 GB y 0,9 GB, es viable ejecutarlo en CPU, en portatiles y en GPU de gama de entrada, lo que lo convierte en candidato para prototipado rapido de agentes y pipelines de codigo en entornos con recursos limitados. Sin embargo, la informacion publicada es escasa y no incluye datos de evaluacion comparativa ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no detalla la arquitectura; el repositorio usa la libreria transformers) |
| Parametros totales | 772.845.888 |
| Parametros activos | No aplica (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (mas mmproj-Q8_0 y mmproj-f16) |
| Idiomas soportados | Italiano (it) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio; el modelo base pgs-lab/Modulo-0.8B se distribuye en formato transformers) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo: la model card solo declara la libreria `transformers` y las etiquetas `agent`, `coding`, `reasoning`, `reinforcement-learning` y `distillation`. No se detalla si se trata de un transformer denso clasico, un hibrido ni si emplea atencion lineal u otras variantes. Tampoco se publican el numero de capas, dimensiones ocultas, cabezas de atencion ni el vocabulario.

En cuanto al entrenamiento, las etiquetas indican el uso de aprendizaje por refuerzo y destilacion, pero no se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La presencia de ficheros `mmproj` (proyeccion multimodal) en el repositorio cuantizado sugiere que el modelo base incorpora un adaptador de vision, aunque no se describe su arquitectura ni los datos de entrenamiento multimodal. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion eficiente.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento y resolucion de problemas, segun las etiquetas `reasoning` y `reinforcement-learning`.
- Generacion de codigo, segun la etiqueta `coding`.
- Uso como agente, segun la etiqueta `agent`; no se detalla de forma explicita el soporte de tool calling o function calling.
- Procesamiento multimodal: el repositorio incluye ficheros `mmproj-Q8_0` y `mmproj-f16`, lo que indica soporte de entrada de imagenes en el modelo base, aunque no se documentan las tareas concretas (VQA, OCR, descripcion).
- Multilingue limitado a italiano e ingles.
- No se documenta soporte de modo pensamiento (etiquetas think), audio ni otras modalidades adicionales.

## Casos de uso

- Asistente de codigo en local para portatiles: con la cuantizacion Q4_K_M (0,6 GB) puede ejecutarse en CPU o GPU de gama de entrada y ofrecer autocompletado y explicacion de fragmentos de codigo sin conexion, util en entornos con requisitos de privacidad.
- Prototipado de agentes en fase de investigacion: su etiqueta `agent` y su tamano permiten iterar rapidamente sobre bucles de razonamiento multi-paso en entornos de desarrollo, aunque la ausencia de documentacion sobre tool calling obliga a validar su comportamiento antes de llevarlo a produccion.
- Chat conversacional en italiano: el modelo declara soporte nativo de italiano, lo que permite usarlo en asistentes de atencion al cliente o de soporte en ese idioma con despliegue local, sin depender de APIs externas.
- Integracion en pipelines de CI/CD para tareas de codigo: puede desplegarse con llama.cpp o Ollama para generar resumenes de diffs, sugerencias de correccion o etiquetado de issues, siempre que se valide su fiabilidad con pruebas propias.
- Educacion y experimentacion con RL y destilacion: por su tamano reducido y licencia Apache 2.0, es adecuado como base para experimentos academicos de ajuste fino o comparativas de tecnicas de alineamiento.
- Evaluacion de cuantizaciones GGUF: el repositorio ofrece doce variantes de cuantizacion, lo que lo convierte en un caso practico para medir el compromiso entre tamano, latencia y calidad en un modelo de 0,8B.
- Procesamiento de imagenes en local: los ficheros `mmproj` permiten, en herramientas compatibles con llama.cpp, anadir entrada visual a un modelo desplegado en un equipo personal, por ejemplo para describir capturas o extraer texto simple, aunque la falta de documentacion exige evaluar la calidad de forma empirica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB y 0,6 GB con cuantizaciones Q2_K a Q4_K_M; en torno a 0,7 GB con Q5_K y Q6_K; 0,9 GB con Q8_0; 1,7 GB con f16. Los ficheros `mmproj` anaden 0,2 GB (Q8_0) o 0,3 GB (f16) si se usa la modalidad multimodal.
- GPU recomendadas: al ser un modelo de 0,8B, cualquier GPU con 2 GB o mas de VRAM es suficiente; modelos como RTX 3060, RTX 4060 o superiores ofrecen margen sobrado. En entornos de servidor, A100, H100 o L40S resultan sobredimensionadas pero funcionales para lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer de los ultimos anos, y tambien en CPU con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui y cualquier runtime que soporte GGUF; vLLM y TGI no procesan GGUF de forma nativa salvo conversion previa a safetensors. La model card enlaza a las instrucciones de TheBloke para el uso de ficheros GGUF y multiparte.
- Latencia y throughput estimados: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Disponibilidad |
|---|---|---|---|---|---|
| Modulo-0.8B (este) | 772.845.888 | No disponible | Apache 2.0 | Si (12 variantes) | Hugging Face (pgs-lab/Modulo-0.8B y mradermacher/Modulo-0.8B-GGUF) |
| Qwen2.5-0.5B | 0,5B | No disponible en esta ficha | Apache 2.0 | Si | Hugging Face |
| Llama-3.2-1B | 1,2B | No disponible en esta ficha | Llama 3.2 Community License | Si | Hugging Face (gated) |
| Gemma-2-2B | 2,6B | No disponible en esta ficha | Gemma Terms of Use | Si | Hugging Face (gated) |

Los datos de los modelos comparables se indican solo a nivel de parametros y licencia; no se dispone de resultados de benchmarks de Modulo-0.8B que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Ausencia de datos de evaluacion: no hay benchmarks publicados (MMLU, HumanEval, GSM8K u otros), por lo que la calidad real del modelo no puede verificarse sin pruebas propias.
- Informacion de entrenamiento incompleta: no se especifican tokens de entrenamiento, composicion del dataset ni detalles de las fases de RL y destilacion, lo que dificulta evaluar riesgos de contaminacion o sesgos.
- Contexto desconocido: no se publica la longitud de contexto, un factor critico para casos de uso conversacionales o de agente.
- Soporte multilingue limitado: solo italiano e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como cualquier modelo de 0,8B, la probabilidad de generar contenido incorrecto es alta, especialmente en razonamiento complejo y matematicas; conviene validar las salidas en produccion.
- Tool calling no documentado: aunque la etiqueta `agent` sugiere capacidad de actuacion, no se describe el formato de llamadas a herramientas, lo que exige ingenieria de prompts y validacion empirica.
- Licencia permisiva: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales destacables; aun asi, deben cumplirse las obligaciones de incluir el aviso de licencia y el fichero NOTICE si existe.
- Fecha de creacion reciente (31 de diciembre de 2026) y cero descargas y likes en el momento de la consulta: el modelo no cuenta con validacion de la comunidad, por lo que debe tratarse como experimental.
- Las cuantizaciones muy bajas (Q2_K, Q3_K_S) degradan la calidad; para uso en produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Modulo-0.8B-GGUF
- Modelo base: https://huggingface.co/pgs-lab/Modulo-0.8B
- Pagina de descargas y vision general de cuantizaciones: https://hf.tst.eu/model#Modulo-0.8B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora: https://www.nethype.de/
