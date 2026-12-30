# mradermacher/Eidos-GGUF

## Resumen

Eidos-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Eidos, publicado originalmente por Akahsizrr y convertido por mradermacher. El modelo base presenta 4.169.800.704 parametros (aproximadamente 4,17 mil millones) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La model card lo etiqueta como un transformer con arquitectura "looped" (looped transformer), orientado a tareas de codigo y con componentes relacionados con aprendizaje por refuerzo y kernels de GPU (CUDA, Triton).

La relevancia de esta ficha radica en que mradermacher ofrece el modelo en un rango amplio de cuantizaciones que va desde Q2_K (1,9 GB) hasta f16 (8,4 GB), lo que permite ejecutarlo en hardware de consumo. Al estar cuantizado en GGUF, es compatible con motores de inferencia como llama.cpp, Ollama y otros derivados, aunque el modelo base tambien se publica en formato transformers con pesos safetensors.

La informacion disponible sobre el modelo base es escasa: la model card de la cuantizacion no incluye detalles sobre datos de entrenamiento, longitud de contexto, benchmarks ni capacidades declaradas. Esta ficha recoge unicamente los datos verificables en los metadatos del Hub y en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (segun etiquetas de la model card) |
| Parametros totales | 4.169.800.704 (4,17 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; el modelo base se publica en formato transformers (safetensors) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como "looped-transformer", lo que sugiere que el modelo comparte pesos entre capas repetidas durante el calculo, una tecnica que permite aumentar la profundidad efectiva sin aumentar el numero de parametros. Tambien aparecen etiquetas relacionadas con "reinforcement-learning", "swarm", "cuda", "triton" y "gpu-kernels", que apuntan a un entrenamiento o ajuste con aprendizaje por refuerzo y a implementaciones optimizadas para GPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones concretas como decodificacion especulativa o atencion lineal. La model card de la cuantizacion es una plantilla generica de mradermacher que no aporta datos tecnicos del modelo base. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto y conversacion (la etiqueta "conversational" aparece en los metadatos y el pipeline es "reinforcement-learning").
- Generacion de codigo: la etiqueta "code" indica que el modelo esta orientado a tareas de programacion, aunque no se documentan lenguajes soportados ni calidad.
- Inferencia en ingles exclusivamente (idioma declarado: en).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking".
- No se documentan capacidades matematicas ni multilingues.

## Casos de uso

- Asistente de codigo en local: con 4,17 mil millones de parametros, el modelo puede ejecutarse en una GPU de consumo con la cuantizacion Q4_K_M (2,7 GB) y servir de asistente de autocompletado o explicacion de codigo en entornos sin conexion.
- Prototipado de aplicaciones conversacionales en ingles: el modelo puede usarse como chatbot de proposito general para pruebas internas, aprovechando la etiqueta conversational y su licencia Apache 2.0.
- Evaluacion de arquitecturas looped transformer: investigadores que quieran estudiar el comportamiento de transformers con pesos compartidos entre capas pueden cargar la version Q8_0 (4,5 GB) en una RTX 4090 y comparar con transformers clasicos del mismo tamano.
- Despliegue en dispositivos con poca VRAM: la cuantizacion Q2_K (1,9 GB) permite ejecutar el modelo en GPUs de 4 GB o incluso en CPU, util para demos y prototipos.
- Fine-tuning experimental sobre el modelo base: al publicarse el modelo original en transformers con pesos safetensors, es posible aplicar LoRA o ajuste completo sobre tareas especificas de codigo en ingles.
- Integracion en pipelines de investigacion sobre aprendizaje por refuerzo: la etiqueta reinforcement-learning sugiere que el modelo puede servir como politica o base para experimentos de RL, aunque no se documentan detalles.
- Comparativas de cuantizacion: el rango de cuantizaciones de mradermacher permite medir la degradacion de calidad entre Q2_K y Q8_0 en tareas de codigo, util para calibrar presupuestos de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,9 GB; Q3_K_S ~2,1 GB; Q3_K_M ~2,3 GB; Q3_K_L ~2,4 GB; IQ4_XS ~2,5 GB; Q4_K_S ~2,6 GB; Q4_K_M ~2,7 GB; Q5_K_S ~3,0 GB; Q5_K_M ~3,1 GB; Q6_K ~3,5 GB; Q8_0 ~4,5 GB; f16 ~8,4 GB. A estos valores hay que anadir el overhead de la ventana de contexto y del runtime (habitualmente 1-2 GB adicionales).
- GPU recomendadas: para las cuantizaciones Q4 a Q8, una RTX 4060 Ti, RTX 4070 o RTX 4090 son suficientes; para f16, una RTX 4090 o una A100/H100 si se requiere contexto largo. En CPU, el modelo es viable con la cuantizacion Q4_K_M usando llama.cpp.
- Cabe en GPU de consumo: si. Las cuantizaciones Q2_K a Q5_K_M caben en GPUs de 4-6 GB; Q6_K y Q8_0 en GPUs de 8 GB; f16 en GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El modelo base en transformers puede servirse con vLLM o TGI si la arquitectura looped transformer esta soportada por esas herramientas (no confirmado).
- Latencia y throughput estimados: no disponible. Dependen del hardware, la cuantizacion y la arquitectura looped, que puede tener coste computacional distinto al de un transformer clasico del mismo tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Eidos-GGUF (este modelo) | 4,17 mil millones | No disponible | Apache 2.0 | GGUF, safetensors (base) | Arquitectura looped transformer, orientado a codigo e ingles |
| Llama 3.2 3B Instruct | 3,2 mil millones | 128K tokens | Llama 3.2 Community License | GGUF, safetensors | Modelo generalista con contexto largo y soporte multilingue |
| Qwen2.5-Coder 3B | 3,1 mil millones | 32K tokens | Apache 2.0 | GGUF, safetensors | Especializado en codigo, multilingue |
| Phi-3 Mini 3,8B | 3,8 mil millones | 128K tokens | MIT | GGUF, safetensors | Generalista, buen rendimiento en razonamiento |

La comparativa se basa en el tamano y la orientacion declarada; no hay benchmarks publicados de Eidos que permitan comparar calidad real. Los modelos alternativos tienen documentacion mas completa y ecosistema mas maduro.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no se documentan datos de entrenamiento, contexto, benchmarks ni capacidades detalladas, lo que dificulta evaluar su calidad real.
- Riesgo de alucinacion: como todo modelo de lenguaje de 4B sin documentacion de alineamiento, puede generar contenido incorrecto, especialmente en codigo o datos factuales.
- Soporte de idiomas limitado al ingles; no se declara capacidad multilingue.
- La arquitectura looped transformer puede no estar soportada por todos los runtimes (vLLM, TGI) y puede requerir kernels especificos; el despliegue en produccion debe validarse.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de documentacion sobre el origen de los datos de entrenamiento impide verificar la trazabilidad de los mismos.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card; para tareas de codigo se recomienda Q4_K_M o superior.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de redactar esta ficha, lo que indica que su validacion por la comunidad es practicamente nula.
- No hay garantia de que las cuantizaciones estaticas (sin imatrix) preserven el rendimiento del modelo base en tareas de codigo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Eidos-GGUF
- Modelo base: https://huggingface.co/Akahsizrr/Eidos
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Eidos-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa patrocinadora de mradermacher: https://www.nethype.de/
