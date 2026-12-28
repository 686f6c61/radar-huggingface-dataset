# mradermacher/TreeVGR-7B-CI-GGUF

## Resumen

TreeVGR-7B-CI-GGUF es la distribucion cuantizada en formato GGUF del modelo TreeVGR-7B-CI, un modelo multimodal de 7.615.616.512 parametros orientado a respuesta visual a preguntas (VQA), grounding visual y razonamiento visual. La cuantizacion ha sido realizada por mradermacher a partir del modelo base de HaochenWang, que lo entrena sobre los datasets TreeBench, TreeVGR-RL-37K y TreeVGR-SFT-35K.

El modelo esta construido sobre una base de la familia Qwen (etiqueta "qwen" en los metadatos) y se distribuye bajo licencia Apache 2.0. Su interes practico reside en que ofrece una version GGUF lista para ejecucion local en entornos consumer, con un abanico de cuantizaciones desde Q2_K (3,1 GB) hasta f16 (15,3 GB) mas los ficheros mmproj necesarios para el proyectr multimodal. Para desarrolladores que quieran evaluar capacidades de razonamiento visual y grounding sin GPU de datacenter, esta es la via mas directa.

La informacion publica disponible en esta ficha se limita a los metadatos del Hub y a la model card de la cuantizacion; no hay detalles adicionales sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal sobre base etiquetada "qwen"; detalles internos no proporcionados) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ficheros mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion de HaochenWang/TreeVGR-7B-CI) |

## Arquitectura y entrenamiento

No se dispone de una descripcion arquitectonica detallada en la informacion proporcionada. El modelo se etiqueta como multimodal de tipo visual-question-answering y visual-grounding, con una base de la familia Qwen, y se acompaña de ficheros mmproj (multi-modal projector) en Q8_0 (1,0 GB) y f16 (1,5 GB), lo que confirma una arquitectura vision-lenguaje con proyector multimodal separado. El modelo original se denomina TreeVGR-7B-CI y el repositorio GGUF deriva de el mediante cuantizacion.

En cuanto a entrenamiento, la model card referencia tres datasets del autor original: TreeBench, TreeVGR-RL-37K y TreeVGR-SFT-35K. La nomenclatura sugiere una fase de supervision fina (SFT, 35K) y una fase de aprendizaje por refuerzo (RL, 37K), mas un conjunto de evaluacion (TreeBench), pero no se proporcionan detalles sobre numero de tokens, composicion, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas especificas. Tampoco se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Respuesta visual a preguntas (visual-question-answering): describir y responder preguntas sobre contenido de imagenes.
- Grounding visual: localizacion y referenciacion de regiones u objetos dentro de una imagen.
- Razonamiento visual multi-paso (visual-reasoning): el nombre y los datasets asociados indican capacidad de razonamiento sobre informacion visual estructurada.
- Formato conversacional: el modelo esta etiquetado como "conversational", lo que permite uso en chat multi-turno con imagenes.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades agenticas: no disponible en la informacion proporcionada.
- Multilingue: solo ingles (etiqueta "en").
- Modo "thinking": no disponible en la informacion proporcionada; no se mencionan etiquetas think.
- Otras capacidades especiales (vision adicional, audio): no disponible.

## Casos de uso

- Asistente de accesibilidad: el modelo puede describir el contenido de imagenes y responder preguntas en ingles sobre ellas, lo que permite construir aplicaciones de lectura de imagenes para usuarios con discapacidad visual mediante inferencia local en GGUF.
- Analisis de documentos con graficos: combinando VQA y razonamiento visual, se puede interrogar a tablas, capturas o diagramas en formato imagen para extraer valores concretos en flujos de revision documental.
- Moderacion y revision de imagen: grounding visual para localizar objetos o regiones concretas en imagenes enviadas por usuarios y aplicar politicas de contenido con un modelo desplegado localmente.
- Inspeccion industrial en el borde (edge): la cuantizacion Q4_K_M (4,8 GB) permite ejecutar el modelo en equipos con GPU consumer para revisar capturas de camaras y detectar anomalias descritas mediante preguntas.
- Prototipado academico de investigacion visual: el modelo facilita experimentos de grounding y razonamiento visual al estar disponible en GGUF, con coste de hardware reducido y licencia Apache 2.0.
- Automatizacion de QA sobre capturas de pantalla: integrado en pipelines de pruebas, puede responder preguntas sobre el estado de una interfaz capturada en imagen para verificar resultados esperados.
- E-commerce y catalogacion asistida: responder preguntas sobre productos a partir de fotos (atributos visibles, comparaciones) en un entorno on-premise sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso minimo del modelo mas el proyector):
  - Q2_K: aproximadamente 3,1 GB + 1,0 GB (mmproj Q8_0).
  - Q4_K_M: aproximadamente 4,8 GB + 1,0 GB.
  - Q8_0: aproximadamente 8,2 GB + 1,0 GB.
  - f16: aproximadamente 15,3 GB + 1,5 GB.
- GPU recomendadas: se requiere GPU con al menos 8 GB de VRAM para Q4_K_M con comodidad (RTX 3060/4060 Ti, RTX 4070 o superiores). Para Q8_0 se recomienda RTX 4090 o GPU profesional A10/A100/H100. Para f16, A100 o H100 de 24 GB o superiores.
- Compatibilidad con GPU consumer: si, cabe en GPU consumer con 16 GB o mas usando cuantizaciones Q4_K_M o Q8_0; con 8 GB solo las cuantizaciones Q2_K a Q4_K_S.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) son la via natural por el formato GGUF. Tambien es posible convertirlo o usar el modelo base HaochenWang/TreeVGR-7B-CI con transformers. vLLM y TGI sobre GGUF: no documentado en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| TreeVGR-7B-CI-GGUF (este) | 7,6 mil millones | no disponible | Apache 2.0 | GGUF (12 cuantizaciones) | Especializado en VQA, grounding y razonamiento visual; solo ingles |
| HaochenWang/TreeVGR-7B-CI (original) | 7,6 mil millones | no disponible | Apache 2.0 | safetensors / transformers (no confirmado en la info) | Modelo base sin cuantizar del que deriva esta version |
| Alternativas multimodales de 7B (por ejemplo, la familia Qwen-VL) | no disponible en esta informacion | no disponible | varía | GGUF, safetensors | Mencionada solo por la etiqueta "qwen" del modelo; no hay comparativa proporcionada |

No hay datos de rendimiento comparativo en la informacion disponible; la comparativa se limita a tamano, licencia y formato.

## Limitaciones y advertencias

- Idioma: solo soporta ingles; el uso en castellano no esta garantizado.
- Sesgos: no se documentan sesgos conocidos, pero el modelo ha sido entrenado sobre datasets especificos (TreeBench, TreeVGR-RL-37K, TreeVGR-SFT-35K) cuya composicion no se detalla, por lo que el riesgo de sesgo de dominio existe.
- Alucinacion: como todo modelo generativo, puede alucinar contenido visual no presente; no hay evaluaciones de fiabilidad publicadas en la informacion disponible.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con imagenes grandes o multi-turno largo.
- Cuantizaciones de baja precision: Q2_K y Q3_K pueden degradar sustancialmente la calidad; el autor recomienda Q4_K_S/Q4_K_M como punto de partida.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones propias que no se detallan en la informacion proporcionada.
- Modelo en fase temprana: creado en julio de 2025 y con pocas interacciones en el Hub (1 like), lo que implica poca validacion comunitaria.
- Requiere mmproj: usar GGUF sin los ficheros mmproj (Q8_0 o f16) hace inservible la parte multimodal.
- No hay evidencia publica de benchmarks ni de soporte de tool calling, por lo que no se recomienda asumir capacidades agenticas sin pruebas previas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/TreeVGR-7B-CI-GGUF
- Modelo base: https://huggingface.co/HaochenWang/TreeVGR-7B-CI
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/TreeVGR-7B-CI-i1-GGUF
- Pagina de conveniencia del autor: https://hf.tst.eu/model#TreeVGR-7B-CI-GGUF
- Datasets: https://huggingface.co/datasets/HaochenWang/TreeBench, https://huggingface.co/datasets/HaochenWang/TreeVGR-RL-37K, https://huggingface.co/datasets/HaochenWang/TreeVGR-SFT-35K
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
