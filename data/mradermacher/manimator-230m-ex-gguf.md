# mradermacher/Manimator-230M-EX-GGUF

## Resumen

Manimator-230M-EX-GGUF es la version cuantizada en formato GGUF del modelo DireDreadlord/Manimator-230M-EX, un modelo de lenguaje pequeno (SLM) de aproximadamente 228,5 millones de parametros especializado en la generacion de codigo para Manim, la libreria de Python para crear animaciones y videos matematicos. La cuantizacion la ha realizado mradermacher, un autor conocido en el ecosistema de modelos cuantizados en GGUF, y publica una bateria de variantes que van desde Q2_K hasta f16.

El modelo base esta entrenado sobre el dataset DireDreadlord/cleaned-manim-instruct y esta etiquetado como modelo conversacional de generacion de texto, con soporte exclusivo para ingles. Su utilidad principal es asistir en la escritura y depuracion de escenas Manim a partir de instrucciones en lenguaje natural, un nicho muy especifico donde los modelos generalistas suelen producir codigo con API incorrecta o sintaxis obsoleta.

La relevancia de esta ficha radica en que los quants GGUF permiten ejecutar un modelo de 230M en hardware muy modesto, incluso en CPU, lo que facilita integrar asistencia de codigo Manim en entornos locales o pipelines de generacion de contenido educativo sin depender de APIs externas. La licencia es lfm1.0 (Liquid Foundation Model 1.0), lo que introduce restricciones que deben revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (family LFM, segun licencia lfm1.0; detalles no disponibles) |
| Parametros totales | 228.531.968 (aproximadamente 228,5M) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (derivado de safetensors del modelo base) |
| Tamano del repo | 2,2 GB |
| Libreria | transformers (modelo base); llama.cpp/GGUF para los quants |

## Arquitectura y entrenamiento

El modelo base Manimator-230M-EX es un transformer de aproximadamente 228,5 millones de parametros, etiquetado como SLM (small language model) y especializado en generacion de codigo Manim. La licencia lfm1.0 sugiere que deriva de la familia Liquid Foundation Models, aunque no se dispone de detalles oficiales sobre la arquitectura exacta, el numero de capas, la dimension de los embeddings ni la atencion utilizada.

El entrenamiento se realizo sobre el dataset DireDreadlord/cleaned-manim-instruct, un conjunto de instrucciones limpiadas orientadas a la generacion de escenas Manim. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Esta version GGUF es una cuantizacion estatica del modelo base, sin quants ponderados por imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de codigo Python especifico para Manim (escenas, animaciones, objetos matematicos).
- Generacion de texto conversacional en ingles.
- Seguimiento de instrucciones en formato instruct (dataset cleaned-manim-instruct).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de escenas Manim para docentes: el modelo puede convertir una descripcion en lenguaje natural ("animar una integral de Riemann") en codigo Manim ejecutable, reduciendo el tiempo de creacion de material didactico.
- Asistencia en entornos educativos locales: al pesar entre 0,2 y 0,6 GB en GGUF, puede ejecutarse en portatiles sin GPU y ofrecer autocompletado de codigo Manim en el aula o en entornos sin conexion.
- Integracion en pipelines de generacion de videos matematicos: el modelo puede alimentar un pipeline que recibe un guion, genera la escena Manim, la renderiza con el CLI de Manim y produce el video final de forma automatizada.
- Prototipado rapido de visualizaciones: investigadores y divulgadores pueden iterar sobre animaciones matematicas pidiendo variaciones al modelo sin escribir el codigo desde cero.
- Depuracion asistida de codigo Manim: el modelo puede recibir una escena con errores y proponer correcciones, gracias a su entrenamiento especifico sobre instrucciones de Manim.
- Generacion de ejemplos para datasets de codigo: el modelo puede producir pares instruccion-codigo Manim para aumentar datasets de entrenamiento de modelos mayores.
- Despliegue en entornos con recursos muy limitados: al caber en menos de 1 GB en cuantizaciones Q4, es viable en contenedores pequenos, Raspberry Pi o servicios serverless con CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 y 0,3 GB en cuantizaciones Q2 a Q8 (el f16 ocupa aproximadamente 0,6 GB). La VRAM real necesaria es ligeramente superior por el contexto y los buffers de inferencia, pero en cualquier caso por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere GPU dedicada, ya que el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer de los ultimos 10 anos, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), text-generation-inference (el modelo base es compatible con TGI segun los tags), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (230M) se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manimator-230M-EX-GGUF | 228,5M | no disponible | Codigo Manim | lfm1.0 | GGUF en HF |
| DireDreadlord/Manimator-230M-EX | 228,5M | no disponible | Codigo Manim | lfm1.0 | safetensors en HF |
| Qwen2.5-Coder-0.5B | 0,5B | 32K (segun modelo base) | Codigo general | Apache 2.0 | GGUF, safetensors |
| SmolLM2-360M-Instruct | 360M | 8K (segun modelo base) | Instrucciones generales | Apache 2.0 | GGUF, safetensors |

La comparativa con modelos generalistas de codigo como Qwen2.5-Coder-0.5B o SmolLM2-360M-Instruct es orientativa: Manimator esta especializado en Manim, por lo que deberia superar a los generalistas en esa tarea concreta, pero carece de sus capacidades generales de codigo, contexto amplio y soporte multilingue. No se dispone de benchmarks que permitan cuantificar la diferencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al estar entrenado solo en ingles y sobre un dataset especifico de Manim, puede presentar sesgos hacia patrones de ese dataset.
- Riesgo de alucinacion: alto en API de Manim, ya que Manim ha cambiado entre versiones (ManimCE, ManimGL) y el modelo puede generar codigo con metodos obsoletos o inexistentes.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: la licencia lfm1.0 (Liquid Foundation Model 1.0) es "other" y no es una licencia permisiva estandar; debe revisarse el texto completo antes de cualquier uso comercial o redistribucion.
- Caveats para produccion: el modelo es muy pequeno (230M), por lo que la calidad del codigo generado puede ser inferior a la de modelos de mayor tamano; se recomienda validar el codigo con pruebas automaticas antes de renderizar. No hay quants ponderados por imatrix, lo que puede afectar la calidad en cuantizaciones bajas (Q2, Q3).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Manimator-230M-EX-GGUF
- Modelo base: https://huggingface.co/DireDreadlord/Manimator-230M-EX
- Dataset de entrenamiento: https://huggingface.co/datasets/DireDreadlord/cleaned-manim-instruct
- Pagina de overview de quants: https://hf.tst.eu/model#Manimator-230M-EX-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
