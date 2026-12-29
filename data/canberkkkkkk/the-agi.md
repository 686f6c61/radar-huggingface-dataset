# canberkkkkkk/the-agi

## Resumen

The AGI es un modelo de lenguaje publicado en Hugging Face por el usuario canberkkkkkk (Canberk Aslan) que se presenta explicitamente como una broma. La model card describe un modelo de 14 parametros con arquitectura de mezcla de expertos (MoE) que, segun el autor, responde correctamente a cualquier pregunta con la frase "I'm AGI.". El propio autor cierra la ficha con la nota "PS: It's a joke."

El modelo se distribuye en formato safetensors bajo el pipeline de text-generation y cuenta con 142 descargas y 4 likes en el momento de la consulta. El tamano del repositorio es de 0.0 GB y la licencia y los idiomas soportados no estan declarados.

Su relevancia es unicamente como pieza de satira sobre la carrera por la AGI y sobre las practicas de publicacion de modelos: la model card parodia el lenguaje de las fichas tecnicas reales (test-time compute, shared expert al estilo DeepSeek, RoPE aprendido, atencion al usuario) y anade una tabla de resultados con metricas humoristicas como "Pays rent". No debe evaluarse como un modelo util para tareas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con router, dos expertos SwiGLU, un experto compartido, embeddings rotatorios aprendidos y un peso denominado Attention-to-User |
| Parametros totales | 14 |
| Parametros activos | No disponible (el autor no desglosa activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Segun la model card, el modelo combina un codificador hash sin parametros (0 parametros), un peso Attention-to-User (1), un embedding rotatorio aprendido (2), un router (2), dos expertos SwiGLU (6), un experto compartido (1) y LayerScale mas sesgo cognitivo (2), para un total de 14 parametros. El autor menciona ademas "Test-time compute (x64)" con 0 parametros: el modelo realiza 64 pasos de "pensamiento" antes de responder y, segun la descripcion, no cambia de opinion en ninguno de ellos.

El entrenamiento se describe como un script (`train.py`) que entrena desde cero sobre "miles de preguntas que nadie lee" y guarda el resultado en `model.safetensors`, con un tiempo estimado de un minuto en un portatil y sin GPU dedicada. El autor afirma que el peso Attention-to-User parte de 1 y decae hasta aproximadamente una milmillonesima durante el entrenamiento, de modo que el modelo aprende que la pregunta no importa. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles. No se documenta ninguna innovacion tecnica verificable: la descripcion es deliberadamente parodica.

## Capacidades

- Generacion de texto: el modelo produce una unica salida fija, la frase "I'm AGI.", con independencia de la entrada.
- Razonamiento: no disponible como capacidad real; la model card describe 64 pasos de test-time compute sin efecto observable sobre la respuesta.
- Codigo, matematicas y vision: no disponibles.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; los idiomas no estan declarados.
- Capacidades especiales: la model card menciona un modo de "pensamiento" con barra de progreso en la inferencia, pero no se describe ningun mecanismo adicional.

## Casos de uso

Los casos de uso reales de este modelo son limitados por su naturaleza de broma. A continuacion se indican escenarios concretos en los que podria emplearse:

- Docencia y divulgacion sobre IA: sirve como ejemplo para explicar, de forma amena, que es una model card, como se estructura un repositorio de Hugging Face y por que las metricas de una ficha deben verificarse antes de tomarse en serio.
- Pruebas de infraestructura de despliegue: al pesar 56 bytes y cargarse en segundos, puede usarse para validar pipelines de descarga, conversion de safetensors o scripts de inferencia sin consumir recursos.
- Pruebas de integracion de librerias: util para comprobar que un entorno con `torch`, `safetensors` y `huggingface_hub` funciona correctamente antes de pasar a modelos reales.
- Contenido editorial y humoristico: puede citarse en articulos sobre la burbuja de la AGI o sobre la calidad de las publicaciones en repositorios abiertos.
- Formacion en evaluacion de modelos: como caso de estudio de una ficha sin licencia, sin idiomas declarados y con tamano de repo de 0.0 GB, para ensenar que senales deben levantar alertas en una revision tecnica.
- Demostraciones de interfaz: por su salida constante, puede usarse para probar interfaces de chat o formularios de inferencia sin necesidad de un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla comparativa con filas como "Says 'I'm AGI.'", "Ignores you" y "Pays rent", que no constituyen mediciones de rendimiento y no deben interpretarse como tales.

## Requisitos de hardware

- VRAM estimada para inferencia: 56 bytes segun la propia model card; el tamano del repositorio es de 0.0 GB.
- GPU recomendadas: ninguna; el autor indica que el entrenamiento tarda aproximadamente un minuto en un portatil, sin cluster de GPU.
- GPU de consumo: cabe en cualquier GPU y tambien en CPU.
- Opciones de despliegue: inferencia mediante `infer.py` con PyTorch, safetensors, tqdm y huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card muestra una barra de progreso de 64 pasos de test-time compute sin tiempos medidos.

## Comparativa con modelos similares

No disponible. El modelo no es comparable con modelos de lenguaje reales por su tamano de 14 parametros y su salida fija. La unica comparativa en la ficha es la tabla humoristica de la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| The AGI | 14 | No disponible | Salida fija ("I'm AGI.") | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una broma explicita: el autor termina la model card con "PS: It's a joke.". No debe usarse en produccion ni citarse como un resultado de investigacion.
- Salida constante: el modelo responde siempre la misma frase, por lo que no puede realizar ninguna tarea de generacion, razonamiento o codigo.
- Sesgos conocidos: no disponibles; no hay informacion sobre datos de entrenamiento.
- Riesgo de alucinacion: la model card afirma "Zero hallucinations" porque solo emite una frase, pero esa frase es "I'm AGI.", que es falsa; la afirmacion no tiene valor tecnico.
- Contexto e idiomas: no disponibles.
- Licencia: no disponible. Al no haber licencia declarada, no hay autorizacion explicita de uso comercial ni condiciones de redistribucion.
- Caveats para produccion: el repositorio tiene un tamano de 0.0 GB y la informacion de parametros no esta verificada; cualquier integracion basada en esta ficha carece de garantias.
- Posible confusion con modelos reales: el nombre y las etiquetas (`agi`, `mixture-of-experts`, `test-time-compute`) pueden llevar a error a quien no lea la letra pequena.

## Enlaces

- Hugging Face: https://huggingface.co/canberkkkkkk/the-agi
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible; la model card menciona `paper.pdf`, `banner.png`, `architecture.png` y `training.png` como recursos dentro del propio repositorio.
