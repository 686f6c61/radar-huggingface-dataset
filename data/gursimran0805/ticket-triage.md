# gursimran0805/ticket-triage

## Resumen

Ticket triage es un clasificador de intenciones en ingles publicado por el usuario de Hugging Face gursimran0805, obtenido mediante ajuste fino de GPT-2 (124M parametros) sobre el conjunto de datos Banking77 de PolyAI. Su funcion es enrutar mensajes de banca (en ingles) hacia una de las 77 categorias de intencion definidas en Banking77, o derivarlos a un agente humano cuando la confianza del modelo cae por debajo de un umbral predefinido (0,6022). El problema que resuelve es el triaje automatico de bandejas de entrada de soporte: reducir el volumen de mensajes que llegan a una persona sin degradar la precision en los que se responden de forma automatica.

El modelo se distribuye como un unico fichero ONNX de 94 MB, con pesos mayoritariamente cuantizados a 4 bits (una escala cada 32 elementos) y la tabla de embeddings a 8 bits (una escala por palabra), lo que permite ejecutarlo en el navegador mediante onnxruntime-web. El repositorio completo ocupa 0,1 GB. La relevancia actual es doble: por un lado, demuestra que un transformer pequeno cuantizado agresivamente puede superar a una linea base clasica (TF-IDF con regresion logistica) en una tarea industrial de clasificacion de intenciones; por otro, ilustra el patron de distribucion "modelo + fichero de configuracion JSON con umbral y temperatura" para despliegues ligeros en cliente.

El alcance es deliberadamente limitado: ingles, dominio bancario, 77 clases cerradas y una unica ejecucion de entrenamiento. Es una pieza util como referencia tecnica o para prototipos, no un modelo listo para produccion sin validacion sobre datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) con cabeza de clasificacion de secuencia |
| Parametros totales | 124M (GPT-2 base, segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card solo indica un limite de tokens de entrada `maxTokens` en `triage.json`, sin valor publicado) |
| Tipos de cuantizacion | Pesos a 4 bits con una escala cada 32 elementos; tabla de embeddings a 8 bits con una escala por palabra; fichero ONNX de 94 MB |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | ONNX (`classifier.onnx`); tokenizador GPT-2 estandar de `openai-community/gpt2` |

## Arquitectura y entrenamiento

El modelo parte de los pesos de GPT-2 (124M parametros, decoder-only con atencion causal completa) y anade una cabeza de clasificacion sobre la representacion del ultimo token. La inferencia recibe dos entradas: `ids` (secuencia de tokens) y `last` (indice del ultimo token valido), de modo que la salida `logits` corresponde a las 77 categorias de Banking77. Sobre esos logits se aplica una temperatura (almacenada en `triage.json`) y una softmax para obtener la distribucion de confianza, y se compara la probabilidad maxima con un umbral de 0,6022: por debajo, el mensaje se marca como "needs a human".

El ajuste fino se realizo sobre el conjunto de datos PolyAI/banking77 (77 intenciones bancarias, 3.080 mensajes de test segun la model card). El autor indica que se entreno una sola vez, con una unica semilla, y que el umbral se selecciono a priori sobre 1.000 mensajes separados. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la duracion del entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, por lo que no hay datos publicados al respecto. La innovacion tecnica destacable es la cuantizacion mixta (4 bits en la mayoria de pesos y 8 bits en la tabla de embeddings) que reduce el modelo a 94 MB manteniendo, segun el autor, una precision del 93,0% en accuracy y macro F1 sobre el conjunto de test.

## Capacidades

- Clasificacion de texto en ingles en 77 categorias de intencion del dominio bancario (Banking77).
- Salida de distribucion de probabilidad sobre las 77 clases, con temperatura configurable y umbral de derivacion a humano.
- Enrutamiento con abstenccion: deriva a una persona los mensajes con confianza inferior a 0,6022 (5,5% del conjunto de test).
- Ejecucion en navegador mediante onnxruntime-web, sin dependencia de servidor.
- Integracion en Python con onnxruntime, tokenizers y huggingface_hub (el ejemplo de la model card usa esas tres librerias).
- Sin soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Sin capacidades multilingues: solo ingles.

## Casos de uso

- Triaje de bandeja de entrada de soporte bancario: el modelo clasifica cada mensaje entrante en una de las 77 intenciones y lo enruta a la cola o al agente adecuado; los mensajes con confianza inferior a 0,6022 se derivan a revision humana, lo que segun la model card reduce el volumen derivado al 5,5% en test.
- Preclasificacion en un formulario web o chat en cliente: al ejecutarse como ONNX en el navegador con onnxruntime-web, permite sugerir la categoria antes de enviar el mensaje al backend, reduciendo la latencia percibida.
- Clasificacion por lotes de historicos de tickets: se puede pasar el modelo sobre miles de mensajes en un proceso y obtener la etiqueta y la confianza por mensaje para alimentar informes de demanda o detectar intenciones en auge.
- Filtrado previo a un LLM generativo: usar el clasificador como primera etapa para decidir si un mensaje merece una respuesta generativa o una plantilla estatica segun su intencion, con un coste de inferencia muy bajo (94 MB, 4 bits).
- Prototipado de asistentes de banca: como punto de partida para equipos que quieran medir la utilidad de un clasificador ligero antes de invertir en un modelo mayor o en un servicio gestionado.
- Referencia tecnica para cuantizacion de modelos pequenos: el repositorio y el fichero `triage.json` (con temperatura, umbral, longitud maxima y SHA-256) sirven como plantilla reproducible para empaquetar clasificadores ONNX con capa de abstenccion.

## Benchmarks y rendimiento

Los datos proceden de la model card y se midieron una sola vez sobre los 3.080 mensajes de test de Banking77 con el fichero exacto distribuido. El umbral de abstenccion se fijo previamente sobre 1.000 mensajes distintos.

| Metrica | Baseline (TF-IDF + regresion logistica) | Ticket triage |
|---|---|---|
| Accuracy | 90,4% | 93,0% |
| Macro F1 | 90,4% | 93,0% |
| Mensajes derivados a humano | 9,4% | 5,5% |
| Accuracy en mensajes gestionados en solitario | 95,3% | 95,6% |

No se publish datos de MMLU, HumanEval, GSM8K ni benchmarks generales: el modelo no esta disenado para esas tareas. La model card tampoco detalla los resultados por clase, salvo el caso concreto de `declined_transfer`, donde la tasa de acierto fue del 73%.

## Requisitos de hardware

- VRAM estimada: muy baja; el fichero ONNX ocupa 94 MB y la tokenizacion es de GPT-2 (vocabulario de ~50k tokens), por lo que el pico de memoria en inferencia es del orden de cientos de MB, no de GB. No se publica una cifra exacta en la informacion disponible.
- GPU recomendadas: no requiere GPU dedicada. Funciona en CPU y en el navegador (onnxruntime-web). Cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) es sobredimensionada para esta carga.
- Cabe en cualquier GPU consumer y en entornos sin GPU (portatiles, servidores pequenos, incluso navegador).
- Opciones de despliegue: onnxruntime en Python, onnxruntime-web en navegador, o cualquier runtime compatible con ONNX (ONNX Runtime, WebAssembly). No hay pesos GGUF ni safetensors publicados, por lo que no es directamente desplegable en llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles; la model card no publica mediciones de latencia ni de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ticket triage (este) | 124M (GPT-2) | no disponible | 93,0% accuracy y macro F1 en Banking77 test; 5,5% derivados | MIT | ONNX en Hugging Face, repo de 0,1 GB |
| Baseline TF-IDF + regresion logistica (referencia de la propia model card) | no aplica (modelo clasico) | no disponible | 90,4% accuracy y macro F1; 9,4% derivados | no disponible | no disponible |
| Modelos especificos de deteccion de intenciones sobre Banking77 (por ejemplo Dual Sentence Encoders de Casanueva et al., 2020) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | dataset Banking77 publicado bajo CC BY 4.0 |

La comparativa disponible es limitada: solo se ofrecen cifras frente a la linea base del propio autor. Para alternativas basadas en transformers pequenos o en clasificadores ONNX sobre Banking77 no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite ingles y dominio bancario; el autor indica que el modelo elige una de las 77 categorias aunque ninguna encaje. En una prueba de 40 mensajes fuera de dominio, 2 fueron enrutados incorrectamente.
- Las categorias semanticamente proximas se confunden: el caso mas dificil documentado es `declined_transfer`, con un 73% de acierto.
- Se entreno una sola vez con una unica semilla y se evaluo en un unico conjunto de datos; no hay evidencia de robustez mas alla de Banking77.
- Las entradas deben ser de una sola linea (reemplazar saltos de linea por espacios), segun las instrucciones de la model card.
- La cuantizacion a 4/8 bits puede introducir degradacion adicional en mensajes atipicos; no se publican analisis de sensibilidad por clase.
- Riesgo de alucinacion: no aplica en el sentido generativo (es un clasificador), pero existe riesgo de asignar una intencion plausible a un mensaje ambiguo o fuera de dominio; el umbral de confianza mitiga solo parcialmente este riesgo.
- Licencia MIT permisiva para uso comercial, pero el autor advierte expresamente de que no debe usarse con clientes reales sin probarlo antes con sus propios mensajes.
- No hay pesos en formatos GGUF o safetensors, lo que limita la integracion con ecosistemas de inferencia LLM habituales; el tokenizador debe obtenerse por separado de `openai-community/gpt2`.
- No se especifica el valor de `maxTokens` en la informacion disponible; los mensajes mas largos que ese limite se truncaran.

## Enlaces

- Hugging Face: https://huggingface.co/gursimran0805/ticket-triage
- Aplicacion de demostracion: https://ticket-triage-app.pages.dev
- Codigo, metodo y resultados completos: https://github.com/gursimran0880/ticket-triage
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Paper de referencia del dataset (Casanueva et al., 2020): no disponible como URL en la informacion proporcionada
