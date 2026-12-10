# mradermacher/Karar-4B-GGUF

## Resumen

Karar-4B es un modelo de decisión y clasificación de texto de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), desarrollado originalmente por eschatialabs y cuantizado a formato GGUF por mradermacher. El modelo está etiquetado como "decision-model" y se orienta a tareas de calibración, predicción conforme, estimación de incertidumbre, enrutamiento (routing) y triaje, con soporte declarado para turco e inglés. Su base arquitectónica se asocia a la familia Qwen3.5 según las etiquetas del repositorio, aunque la model card no detalla la arquitectura interna.

El modelo resuelve el problema de tomar decisiones estructuradas con control de incertidumbre en entornos locales, algo relevante para sistemas de triaje, enrutamiento de consultas y clasificación con garantías estadísticas. Su tamaño compacto (4B) y su disponibilidad en cuantizaciones GGUF lo hacen apto para despliegue en hardware de consumo y en dispositivos (on-device), lo que encaja con las etiquetas "local-llm" y "on-device".

La relevancia actual del modelo radica en su enfoque en calibración y predicción conforme, capacidades poco habituales en modelos de propósito general, y en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. No obstante, la información pública disponible es limitada: la model card del repositorio GGUF es fundamentalmente una ficha de cuantización y no incluye detalles de entrenamiento, benchmarks ni arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3.5 en los tags del repo; sin detalle en la model card) |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj-f16 y mmproj-Q8_0 (suplemento multimodal) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base eschatialabs/Karar-4B esta en transformers |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura interna del modelo. Las etiquetas del repositorio incluyen "qwen3.5", lo que sugiere que el modelo base deriva de la familia Qwen3.5, pero no se confirma en el texto disponible. El modelo se presenta como un "decision-model" orientado a calibración, predicción conforme, estimación de incertidumbre, razonamiento, enrutamiento y triaje, y se clasifica en el pipeline de text-classification.

Respecto al entrenamiento, la unica informacion disponible es la referencia al dataset mertkayacs/jevalt-data en los metadatos. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atención lineal. La cuantizacion fue realizada por mradermacher con quantize_version 2 y output_tensor_quantised 1, y el autor indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de publicacion.

## Capacidades

- Clasificacion de texto: el pipeline declarado es text-classification, orientado a tareas de decision y triaje.
- Calibracion y prediccion conforme: el modelo esta etiquetado para producir estimaciones con garantias de incertidumbre (conformal-prediction, uncertainty).
- Razonamiento y enrutamiento: etiquetas de reasoning y routing, orientadas a decidir la ruta o accion adecuada ante una entrada.
- Soporte multimodal: el repositorio incluye ficheros mmproj (multi-modal supplement) en f16 y Q8_0, lo que indica capacidad de procesamiento de entradas multimodales, aunque no se detalla el tipo exacto (vision u otro).
- Multilingue limitado: soporte declarado para turco e ingles.
- Modelo conversacional: la etiqueta conversational sugiere uso en dialogos multi-turno.
- Orientado a despliegue local y on-device: etiquetas local-llm y on-device.
- Tipado seguro (typesafe) y sistema JEV: etiquetas jev y typesafe, sin mas detalle en la informacion disponible.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Triaje de consultas en atencion al cliente: el modelo puede clasificar y priorizar tickets entrantes segun su urgencia y categoria, usando sus capacidades de decision y calibracion para asignar niveles de confianza a cada clasificacion y derivar los casos dudosos a revision humana.
- Enrutamiento de peticiones en sistemas multi-modelo: dado que esta etiquetado para routing, puede decidir que modelo o servicio especializado debe atender cada consulta, reduciendo coste y latencia al evitar invocar modelos grandes innecesariamente.
- Clasificacion con garantias estadisticas en produccion: gracias a su enfoque en prediccion conforme, permite construir clasificadores que ofrecen conjuntos de prediccion con cobertura controlada, util en dominios regulados donde se exige cuantificar la incertidumbre.
- Procesamiento en dispositivo (on-device): con cuantizaciones de 2,0 a 2,8 GB (Q2_K a Q4_K_M), puede desplegarse en portatiles y dispositivos con recursos limitados para tareas de clasificacion y decision en local, sin enviar datos a la nube.
- Filtrado y moderacion de contenido en turco e ingles: el modelo puede clasificar textos en ambos idiomas para detectar categorias de riesgo o incumplimiento, aprovechando su soporte bilingue declarado.
- Extraccion de decisiones estructuradas en pipelines de datos: puede integrarse en procesos ETL para etiquetar registros, enrutar documentos o decidir la siguiente accion en flujos de trabajo automatizados.
- Asistente conversacional local bilingue: con la etiqueta conversational y su tamano compacto, puede emplearse como asistente de dialogo en turco e ingles en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 2,0 GB (Q2_K), 2,7-2,8 GB (Q4_K_S/Q4_K_M), 3,6 GB (Q6_K) y 4,6 GB (Q8_0). El f16 ocupa 8,5 GB.
- El suplemento multimodal anade 0,5 GB (mmproj-Q8_0) o 0,8 GB (mmproj-f16) si se usa la capacidad multimodal.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad y velocidad. Para f16 se recomienda al menos 10-12 GB de VRAM (RTX 3080/4080 o superior). En entornos de servidor, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6 GB o mas de VRAM usando cuantizaciones Q4 o inferiores; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; el modelo base eschatialabs/Karar-4B esta en transformers y podria servirse con vLLM o TGI, aunque no se confirma compatibilidad en la informacion disponible. El repositorio incluye la etiqueta endpoints_compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Karar-4B (este) | 4,2 B | no disponible | Apache 2.0 | GGUF, transformers | Orientado a decision, calibracion y routing; bilingue tr/en |
| Qwen2.5-3B / Qwen3-4B | 3-4 B | no disponible en esta ficha | Apache 2.0 (segun variante) | safetensors, GGUF | Modelos generalistas de tamano similar; no especializados en calibracion |
| Llama 3.2 3B | 3,2 B | 128k (segun model card publica) | Llama 3.2 Community License | safetensors, GGUF | Modelo generalista; licencia con restricciones para algunos usos |

La comparacion detallada con alternativas no esta disponible en la informacion proporcionada; los datos de las filas de Qwen y Llama son de caracter general y deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- La model card del repositorio GGUF no documenta sesgos conocidos; al estar entrenado con un dataset especifico (mertkayacs/jevalt-data) y centrado en turco e ingles, es probable que su comportamiento fuera de esos idiomas sea deficiente.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de decision y clasificacion, el riesgo principal es una clasificacion erronea con alta confianza, no la generacion de texto libre.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el soporte linguistico se limita a turco e ingles.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad de calibracion y las garantias de incertidumbre; para aplicaciones sensibles se recomienda Q6_K o Q8_0.
- El autor de la cuantizacion indica que las cuantizaciones ponderadas/imatrix no estaban disponibles, lo que puede afectar a la calidad relativa de las cuantizaciones IQ frente a las estandar.
- No se documentan resultados de benchmarks ni evaluaciones de robustez; no se recomienda su uso en produccion sin una evaluacion propia en el dominio objetivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Karar-4B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Karar-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Karar-4B-GGUF
- Dataset referenciado: https://huggingface.co/datasets/mertkayacs/jevalt-data
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
