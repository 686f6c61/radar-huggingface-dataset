# mradermacher/GPT-OSS-120B-abliterated-v2-bf16-GGUF

## Resumen

GPT-OSS-120B-abliterated-v2-bf16-GGUF es un conjunto de cuantizaciones estáticas en formato GGUF del modelo GPT-OSS-120B-abliterated-v2-bf16, publicado por el usuario mradermacher. Se trata de una versión "abliterated" (es decir, con la dirección de rechazo eliminada mediante técnicas de abliteración) del modelo GPT-OSS de OpenAI, un transformer de tipo mezcla de expertos (MoE) con aproximadamente 116.800 millones de parámetros totales. El modelo base fue adaptado por ashwin-sreedhar y este repositorio se limita a ofrecer los pesos convertidos a GGUF para su uso con llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo de gran tamaño con arquitectura MoE, una modificación deliberada para eliminar los mecanismos de rechazo (lo que el autor etiqueta como "uncensored" y "dissident"), y una distribución en cuantizaciones que van desde Q2_K hasta Q8_0. El repositorio ocupa 943 GB e incluye únicamente pesos en GGUF; no se proporciona información sobre el proceso de entrenamiento original, los datos utilizados ni los resultados de evaluaciones.

El modelo está etiquetado para inglés, con licencia Apache 2.0, y declara compatibilidad con transformers. No obstante, la model card es extremadamente escueta y se limita a listar los ficheros de cuantización disponibles y a remitir a la página del modelo base. No se documentan parámetros activos, longitud de contexto, composición del dataset ni metodología de abliteración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según etiquetas del repositorio |
| Parametros totales | 116.829.156.672 (≈116,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (estáticas); existen cuantizaciones con imatrix en repositorio separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base está en bf16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas del repositorio, que indican que se trata de un modelo MoE con capacidades de razonamiento y formato Harmony (el formato de conversación empleado por los modelos GPT-OSS de OpenAI). El modelo base es GPT-OSS-120B-abliterated-v2-bf16, una variante del GPT-OSS-120B de OpenAI a la que se ha aplicado abliteración, una técnica que identifica y elimina la dirección en el espacio de activaciones asociada al rechazo de peticiones, con el objetivo de reducir las negativas del modelo. Las etiquetas mencionan también "biprojection" y "refusal-direction", lo que sugiere el uso de proyecciones para suprimir esa dirección.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Los datasets listados (JailbreakBench/JBB-Behaviors y openai/gsm8k) parecen corresponder a conjuntos de evaluación utilizados para medir el efecto de la abliteración y las capacidades de razonamiento matemático, pero no se aportan resultados. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con formato Harmony para interacción multi-turno.
- Razonamiento y capacidades matemáticas, presumiblemente evaluadas con GSM8K según el dataset declarado, aunque sin resultados publicados.
- Modo de razonamiento (etiquetas think) heredado del modelo GPT-OSS original, según las etiquetas "reasoning" y "harmony".
- Comportamiento "uncensored": la abliteración reduce la probabilidad de rechazar peticiones, lo que cambia el perfil de respuestas frente al modelo original.
- Soporte de tool calling y function calling: no confirmado en la información disponible, aunque el formato Harmony del modelo original lo contempla.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente en este repositorio.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a la tasa de rechazo y a la calidad de las respuestas, comparándolo con el GPT-OSS-120B original en tareas controladas.
- Evaluación de robustez frente a jailbreaks: al estar entrenado o modificado en relación con JailbreakBench/JBB-Behaviors, sirve para analizar la eficacia de técnicas de eliminación de rechazo en modelos de gran tamaño.
- Generación de texto creativo sin restricciones: para proyectos de escritura que requieren respuestas sin filtros de contenido, siempre que se asuma la responsabilidad legal y ética del uso.
- Despliegue local con llama.cpp: las cuantizaciones Q4_K_M (88 GB) y Q5_K_M (94 GB) permiten ejecutar el modelo en estaciones de trabajo con suficiente memoria RAM o VRAM, sin depender de APIs externas.
- Experimentación con modelos MoE de gran tamaño: útil para estudiar el comportamiento de arquitecturas MoE cuantizadas y comparar la degradación de calidad entre Q2_K y Q8_0.
- Investigación en razonamiento matemático: el dataset GSM8K declarado sugiere su uso en experimentos de razonamiento aritmético, aunque no se aportan métricas.
- Pruebas de formato Harmony: para desarrolladores que integran el formato de conversación de GPT-OSS en pipelines propios y necesitan una versión local sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de tasa de rechazo, a pesar de listar los datasets JailbreakBench/JBB-Behaviors y openai/gsm8k.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: Q2_K y Q3_K_S ≈66 GB; IQ4_XS ≈67 GB; Q4_K_S ≈81 GB; Q4_K_M ≈88 GB; Q5_K_M ≈94 GB; Q6_K ≈124 GB; Q8_0 ≈124 GB.
- Para Q4_K_M se necesita al menos 88 GB de memoria combinada (RAM + VRAM); no cabe en una única GPU de consumo.
- GPU recomendadas: A100 80 GB (insuficiente para Q4_K_M en una sola unidad, requiere dos o uso de RAM del sistema), H100 80 GB (igual limitación), configuraciones multi-GPU con 2×A100/H100 para Q4 y Q5.
- GPU de consumo: ninguna RTX (4090, 3090, etc.) dispone de VRAM suficiente para el modelo completo; sería necesario usar RAM del sistema con llama.cpp y aceptar latencias muy altas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio i1-GGUF ofrece cuantizaciones con imatrix para mayor calidad.
- Latencia y throughput: no disponibles; dependerán fuertemente del hardware y de si el modelo se ejecuta en VRAM o en RAM del sistema.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GPT-OSS-120B-abliterated-v2-bf16-GGUF (este) | ≈116,8 B (MoE) | no disponible | Apache 2.0 | GGUF en HF | Variante abliterated, solo inglés |
| GPT-OSS-120B (original, OpenAI) | ≈116,8 B (MoE) | no disponible | Apache 2.0 | Pesos en HF | Modelo base con rechazo estándar |
| ashwin-sreedhar/GPT-OSS-120B-abliterated-v2-bf16 | ≈116,8 B (MoE) | no disponible | Apache 2.0 | bf16 en HF | Modelo base de esta cuantización |
| Otras variantes abliterated de 70B-120B | variable | variable | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La abliteración elimina o reduce la dirección de rechazo, lo que puede provocar respuestas a peticiones dañinas, ilegales o éticamente problemáticas; el uso en producción requiere filtros externos.
- Riesgo elevado de alucinación, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S) y en tareas de razonamiento matemático.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto no documentada; no se puede asumir un valor concreto para aplicaciones que dependan de ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero la modificación abliterated puede entrar en conflicto con las políticas de uso de OpenAI para el modelo original; conviene revisar los términos del modelo base.
- El repositorio ocupa 943 GB; la descarga y el almacenamiento requieren planificación.
- No hay información sobre parámetros activos, por lo que no se puede estimar el coste computacional real por token.
- La model card no documenta el proceso de abliteración ni validación alguna; la calidad del modelo base no está verificada en este repositorio.
- Fecha de creación indicada como 2026-12-03, lo que puede ser un error de metadatos; conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/GPT-OSS-120B-abliterated-v2-bf16-GGUF
- Modelo base: https://huggingface.co/ashwin-sreedhar/GPT-OSS-120B-abliterated-v2-bf16
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/GPT-OSS-120B-abliterated-v2-bf16-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#GPT-OSS-120B-abliterated-v2-bf16-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
