# mradermacher/LFM3-1.7B-erpnext-sql-v1-merged-GGUF

## Resumen

LFM3-1.7B-erpnext-sql-v1-merged-GGUF es una coleccion de cuantizaciones GGUF estaticas generadas por mradermacher a partir del modelo antony-pk/LFM3-1.7B-erpnext-sql-v1-merged. Se trata de un ajuste fino con QLoRA orientado a text-to-SQL sobre el esquema de ERPNext, el sistema de gestion empresarial open source. El modelo resultante se ha fusionado (merged) con sus pesos base y posteriormente se ha convertido a formato GGUF para su uso en entornos de inferencia local.

El modelo parte de LFM3, la familia de modelos de Liquid AI, en su variante de 1.7 mil millones de parametros. Con 1.728.801.600 parametros reales en safetensors, es un modelo compacto pensado para ejecutarse en hardware modesto, incluso en CPU o GPUs de consumo. Su especializacion es muy concreta: traducir consultas en lenguaje natural a SQL valido contra la base de datos de ERPNext.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de uso vertical (text-to-SQL sobre un ERP concreto) que ilustra como los modelos pequenos pueden especializarse en dominios acotados. Por otro, advierte de que la informacion disponible es escasa: no hay benchmarks publicados, la licencia no esta declarada en el repo de cuantizaciones y el modelo tiene cero descargas y cero likes en el momento de redactar esta ficha, lo que sugiere que es un artefacto de investigacion personal mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; presumiblemente transformer, sin confirmar en la informacion) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM3. Se sabe que el modelo original antony-pk/LFM3-1.7B-erpnext-sql-v1-merged fue entrenado mediante QLoRA (cuantizacion de 4 bits con adaptadores de bajo rango) sobre el modelo LFM3 de 1.7B, y que posteriormente los adaptadores se fusionaron con los pesos base para producir un checkpoint unico. El objetivo del ajuste fino es el dominio text-to-SQL aplicado al esquema de ERPNext.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del ajuste. Las cuantizaciones GGUF han sido generadas por mradermacher con cuantizacion estatica (no imatrix/weighted), segun indica la propia model card, lo que implica que no se han optimizado con matrices de importancia para preservar calidad en tamanos bajos.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del repo.
- Traduccion de lenguaje natural a SQL (text-to-SQL) especializada en el esquema de ERPNext.
- Comprension de esquemas de bases de datos relacionales del dominio ERP (tablas, campos, relaciones).
- Generacion de consultas SQL para extraccion de datos de ERPNext (informes, listados, agregaciones).
- Capacidad multilingue limitada: solo se declara ingles.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo thinking.
- Compatible con endpoints (etiqueta `endpoints_compatible`), lo que sugiere uso via API de Hugging Face.

## Casos de uso

- Generacion de informes ad-hoc en ERPNext: un usuario de negocio escribe en ingles "muestrame las facturas impagadas del ultimo trimestre" y el modelo genera la consulta SQL contra las tablas de ERPNext, que se ejecuta en el backend para producir el informe.
- Asistente de consultas para equipos de soporte: integrado en un panel interno, permite a personal no tecnico extraer datos sin conocer el esquema de la base de datos, reduciendo la dependencia del equipo de TI.
- Automatizacion de extracciones recurrentes: el modelo puede generar plantillas SQL parametrizadas que se programan como tareas periodicas en ERPNext (por ejemplo, conciliaciones de stock o aging de clientes).
- Formacion y onboarding: sirve como herramienta didactica para que nuevos desarrolladores aprendan la estructura de ERPNext viendo como se traducen preguntas de negocio a SQL sobre el esquema real.
- Prototipado rapido de integraciones: al ser un modelo de 1.7B en GGUF, se puede desplegar en un portatil o en una Raspberry Pi con llama.cpp para validar una idea de producto text-to-SQL antes de invertir en infraestructura mayor.
- Filtrado y validacion de consultas: puede usarse como primer paso en un pipeline que genere SQL candidato y luego lo valide con un parser o un motor de base de datos antes de ejecutarlo, gracias a su bajo coste de inferencia.
- Educacion e investigacion: caso de estudio de ajuste fino QLoRA vertical sobre un modelo pequeno, util para quienes quieran replicar la receta en otros dominios (Odoo, Salesforce, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repo de cuantizaciones no incluye metricas de ningun tipo (ni MMLU, ni HumanEval, ni metricas especificas de text-to-SQL como Spider o BIRD), y el modelo base tampoco las aporta en la informacion proporcionada. No se deben asumir cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.9 GB en Q2_K, 1.2 GB en Q4_K_M, 1.5 GB en Q6_K y 1.9 GB en Q8_0; el f16 requiere unos 3.6 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060 (12 GB), RTX 4060, RTX 4090, e incluso en GPUs integradas con suficiente memoria compartida.
- Tambien es viable en CPU pura con llama.cpp, dado el reducido tamano de las cuantizaciones (inferiores a 2 GB en la mayoria de casos).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleracion CUDA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (1.7B) se espera una latencia baja en GPU de consumo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-erpnext-sql-v1-merged-GGUF (este) | 1.7B | no disponible | Text-to-SQL sobre ERPNext | no disponible | GGUF en HF |
| Modelos genericos text-to-SQL de 1-3B (p. ej. variantes de CodeLlama, Qwen-Coder) | 1-3B | variable | Text-to-SQL generico | variable | amplia |
| Modelos especializados en SQL de mayor tamano (p. ej. familias de 7B+) | 7B+ | variable | Text-to-SQL generico | variable | amplia |

No se dispone de datos de benchmarks para establecer una comparacion cuantitativa con alternativas. La comparacion cualitativa se limita a senalar que este modelo es un ajuste vertical muy especifico (ERPNext) sobre una base de 1.7B, mientras que las alternativas genericas cubren mas dominios pero requieren mas recursos o no estan especializadas en el esquema de ERPNext.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para el esquema de ERPNext; su rendimiento fuera de ese dominio sera previsiblemente pobre.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas, por lo que las consultas en espanol pueden degradar la calidad del SQL generado.
- Riesgo de alucinacion de esquema: como todo modelo text-to-SQL pequeno, puede inventar tablas o columnas inexistentes; es imprescindible validar el SQL generado contra el esquema real antes de ejecutarlo.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Antes de usarlo en produccion hay que verificar la licencia del modelo base (LFM3) y del ajuste fino original.
- Cero adopcion: el repo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validacion por parte de la comunidad.
- Cuantizaciones estaticas: no se han generado variantes imatrix/weighted, por lo que las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente el rendimiento en una tarea sensible a la precision como es la generacion de SQL.
- Sin benchmarks: no hay evidencia publica de calidad; cualquier uso en produccion requiere una evaluacion propia con un conjunto de preguntas y consultas de referencia.
- Fecha de creacion futura (2026-12-10) en los metadatos, lo que puede indicar un error de registro o un artefacto de pruebas; conviene verificar la procedencia antes de confiar en el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-1.7B-erpnext-sql-v1-merged-GGUF
- Modelo base (merged): https://huggingface.co/antony-pk/LFM3-1.7B-erpnext-sql-v1-merged
- Pagina de descargas del autor: https://hf.tst.eu/model#LFM3-1.7B-erpnext-sql-v1-merged-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
