# ANTRUhub/ANTRU-Air-Small

## Resumen

ANTRU Air Small es un ajuste fino de Ministral 3 3B Instruct (Mistral AI) desarrollado por ANTRUhub, orientado a tareas de agente de programacion con soporte de vision. El modelo parte de una base de aproximadamente 3,85B de parametros (3.429.006.336 pesos en los metadatos del Hub) con licencia Apache-2.0 y hereda una ventana de contexto de hasta 262K tokens. Se distribuye en formato GGUF para llama.cpp, LM Studio y herramientas compatibles.

El ajuste se realizo mediante LoRA (rango 16) sobre la parte de lenguaje del modelo base cuantizado a 4 bits, usando sesiones reales de correccion de bugs del dataset megabit-trajectories (29 sesiones, unos 550K tokens, de los cuales unos 85K corresponden a los propios pasos del agente). El objetivo es que el modelo aprenda el estilo de un agente que lee un ticket, explora un proyecto Python, edita archivos, ejecuta tests y reintenta hasta que pasan.

Es relevante ahora porque demuestra un flujo de ajuste muy accesible (una unica GPU T4 gratuita de Kaggle, unos 23 minutos de entrenamiento) para especializar un modelo pequeno en comportamiento agentico, aunque se publica como vista previa experimental: el entrenamiento se detuvo en el paso 11 de 30 previstos por limite de tiempo de GPU. La evaluacion, sobre 3 sesiones no vistas, muestra una perdida media de 0,721 frente a 0,982 del modelo base (27% menor), si bien el propio autor advierte que no es un benchmark de tasa de exito real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Ministral 3 3B Instruct), con modulo de vision separado via archivo mmproj |
| Parametros totales | 3.429.006.336 (3,85B segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; mmproj en F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj F16 para vision |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del transformer Ministral 3 3B Instruct de Mistral AI. El ajuste se aplico solo a la parte de lenguaje mediante LoRA de rango 16, alpha 16 y dropout 0, con el modelo base cuantizado a 4 bits y las capas de vision congeladas usando Unsloth. La tasa de aprendizaje fue 1e-4 con decaimiento coseno y 3 pasos de calentamiento, con batch efectivo de 8 (1 x 8 de acumulacion de gradientes). Cada sesion se dividio en fragmentos de hasta 8.192 tokens en fronteras de mensaje, repitiendo en cada fragmento el prompt de sistema, la lista de herramientas y el ticket. La perdida se calculo unicamente sobre los mensajes y llamadas a herramientas del agente, nunca sobre las salidas de las herramientas.

Los datos de entrenamiento provienen del dataset megabit-trajectories (MIT) de Sumama Jameel: 29 sesiones (de 72 disponibles) escritas por DeepSeek (deepseek-v4.1-flash), con tests pasados, cubriendo cinco librerias Python (attrs, click, httpie/cli, packaging, tenacity). Se excluyeron deliberadamente sesiones de un modelo "stealth" de terminos desconocidos y una sesion de Codestral. El entrenamiento se detuvo en el paso 11 de 30 por agotar el tiempo semanal de GPU. Tras ello, el adaptador LoRA se fusiono con el modelo base y se convirtio a GGUF con llama.cpp. No se aplicaron tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en ingles, con soporte conversacional multi-turno.
- Generacion y edicion de codigo orientada a tareas de agente de programacion (lectura de tickets, exploracion de repositorios, edicion de archivos, ejecucion de tests y reintentos).
- Soporte de tool calling y function calling a traves de la plantilla de chat (flag --jinja en llama-server).
- Capacidades agenticas y de razonamiento en varios pasos heredadas de la base, con el estilo de las sesiones de megabit-trajectories.
- Capacidad de vision (image-text-to-text): el modelo puede procesar imagenes al cargar el archivo mmproj, aunque las capas de vision no fueron entrenadas y rinden igual que el modelo base.
- Ventana de contexto larga de hasta 262K tokens (no entrenada en contexto largo; los fragmentos de entrenamiento fueron de 8.192 tokens como maximo).
- Multilingue limitado: solo ingles declarado.
- No dispone de capacidades de audio, vision entrenada especificamente ni modo de pensamiento.

## Casos de uso

- Agente de correccion automatica de bugs en proyectos Python: el modelo recibe un ticket, explora el repositorio, edita archivos y ejecuta tests siguiendo el estilo de las sesiones de entrenamiento; es adecuado porque fue ajustado sobre ese flujo concreto y con llamadas a herramientas.
- Integracion con llama-server como API compatible con OpenAI: permite desplegar un agente local con tool calling en http://localhost:8080/v1 usando --jinja y un contexto configurable hasta 32.768 tokens o mas, facilitando su conexion a pipelines de CI/CD existentes.
- Asistente de desarrollo en local sobre portatil o estacion de trabajo con GPU consumer: al existir variantes Q4_K_M y Q8_0 en GGUF, se puede ejecutar con LM Studio o llama.cpp sin infraestructura cloud.
- Revision asistida de codigo con capturas de pantalla: aprovecha la capacidad de vision (mmproj) para leer imagenes de errores, capturas de interfaz o trazas junto a fragmentos de codigo, aunque con la calidad del modelo base.
- Prototipado de agentes con contexto largo: la ventana de 262K tokens permite alimentar repositorios pequenos o medianos e historiales extensos de conversacion, aunque el rendimiento efectivo en contextos superiores a 8.192 tokens depende del modelo base.
- Experimentacion academica con LoRA sobre modelos pequenos: el repositorio incluye training_result.json con pasos, perdidas y test retenido, sirviendo como referencia reproducible para ajustes de bajo coste en una unica GPU T4.
- Generacion de comandos de shell en tareas de automatizacion: el modelo tiende a invocar bash con frecuencia, por lo que encaja en flujos donde se espera ejecucion de comandos, siempre con validacion humana.

## Benchmarks y rendimiento

Unico dato publicado: perdida media sobre 3 sesiones no vistas (11 fragmentos de hasta 8.192 tokens), evaluada solo sobre los pasos propios del agente.

| Modelo | Perdida en 3 sesiones no vistas |
|---|---|
| Ministral 3 3B (base) | 0,982 |
| ANTRU Air Small | 0,721 (27% menor) |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor advierte explicitamente que esta medicion muestra la captacion del estilo de las sesiones y no una tasa real de exito arreglando bugs.

## Requisitos de hardware

- VRAM estimada: entre 2 y 3 GB para Q4_K_M y entre 3,5 y 4,5 GB para Q8_0 (modelo), mas aproximadamente 1 GB adicional si se carga el mmproj F16 para vision; el repositorio ocupa 6,6 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para uso comodo con contexto extendido; una T4 (16 GB) fue suficiente para el entrenamiento.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server con --jinja y -c para contexto), LM Studio (colocando el GGUF y el mmproj en la misma carpeta), y herramientas compatibles con GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.
- Contexto practico: el ejemplo oficial usa -c 32768; contextos mayores requieren mas memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANTRU Air Small | 3,43B | 262K | Perdida 0,721 en 3 sesiones no vistas | Apache-2.0 | GGUF en Hugging Face |
| Ministral 3 3B Instruct (base) | 3,85B | 262K | Perdida 0,982 en las mismas sesiones | Apache-2.0 | Hugging Face, Mistral AI |
| Modelos entrenados por otros autores en megabit-trajectories | No disponible | No disponible | No disponible | Dataset MIT; licencias del modelo no disponibles | No disponible |

Las alternativas cercanas de la misma categoria (modelos pequenos de ~3B con capacidad de tool calling y vision) no aparecen en la informacion proporcionada; la comparativa principal es contra el propio modelo base, del que hereda arquitectura, contexto y capacidades de vision.

## Limitaciones y advertencias

- Entrenamiento muy corto: 11 pasos de 30 previstos sobre 29 sesiones; la mayor parte del conocimiento procede de Ministral 3 3B.
- Sobreexposicion al shell: el dataset de origen advierte que un modelo entrenado sobre el tiende a ejecutar bash con mucha frecuencia.
- Dominio restringido: solo Python y solo cinco librerias (attrs, click, httpie/cli, packaging, tenacity); sin datos de web, sistemas ni frontend.
- Vision no entrenada: ve imagenes igual que el modelo base, sin mejora.
- Contexto largo no entrenado: los fragmentos de entrenamiento fueron de hasta 8.192 tokens; el comportamiento en contextos mayores depende del modelo base.
- Evaluacion muy pequena: el resultado se basa en 3 sesiones y 11 fragmentos.
- Sin prueba de ejecucion antes de publicar: los archivos GGUF se validaron (integridad, tokens especiales, contexto de 262K y plantilla de chat), pero ANTRUhub no ejecuto el modelo antes de la publicacion.
- Riesgo de alucinacion y de errores con seguridad aparente: conviene revisar codigo y comandos antes de ejecutarlos.
- Licencia Apache-2.0 permite uso comercial, pero los proyectos de los que provienen los datos (attrs, click, httpie/cli, packaging, tenacity) conservan sus propias licencias.
- Solo ingles declarado; sin soporte multilingue documentado.
- Riesgo de sesgos y alucinaciones propio de un modelo pequeno; no se documentan evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-Air-Small
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Dataset de entrenamiento: https://github.com/Sumama-Jameel/megabit-trajectories
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
