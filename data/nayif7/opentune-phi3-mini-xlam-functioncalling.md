# Nayif7/opentune-phi3-mini-xlam-functioncalling

## Resumen

opentune-phi3-mini-xlam-functioncalling es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base microsoft/Phi-3-mini-4k-instruct, un transformer decoder-only de 3.800 millones de parametros desarrollado originalmente por Microsoft. El adaptador lo publica el usuario Nayif7 y su unico proposito es convertir peticiones en lenguaje natural, junto con una lista de esquemas de herramientas, en llamadas a funcion estructuradas en JSON valido. Resuelve un fallo concreto y bien documentado de los modelos pequenos: cuando se les pide una llamada a herramienta, narran, envuelven el JSON en bloques markdown, inventan nombres de herramientas o emiten salidas que no parsean.

La relevancia practica esta en el coste: el adaptador pesa unos 100 MB sobre un base congelado cuantizado a 4 bits, de modo que todo el conjunto cabe en una GPU de consumo y permite montar bucles de agentes y enrutadores de herramientas en local sin depender de una API. Segun los datos declarados por el autor, la tasa de acierto exacto (herramienta y todos los argumentos) pasa del 0,0 % del base al 72,5 %, y la validez del JSON del 40,8 % al 98,3 % sobre un split de 120 ejemplos.

Conviene subrayar que no es un modelo de proposito general: el autor lo declara explicitamente fuera de alcance para chat abierto, razonamiento o seguimiento de instrucciones, y advierte que rinde peor que el base en esas tareas. Es una pieza de infraestructura para pipelines de extraccion estructurada, no un asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3-mini) con adaptador LoRA/QLoRA sobre base congelado |
| Parametros totales | 3.800 millones (modelo base); adaptador de aproximadamente 100 MB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Phi-3-mini-4k-instruct) |
| Tipos de cuantizacion | Base entrenado y evaluado en 4 bits NF4 con doble cuantizacion; no se publican pesos fusionados ni GGUF |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Phi-3-mini-4k-instruct, un transformer decoder-only denso de 3.800 millones de parametros con 4.096 tokens de contexto. El entrenamiento emplea QLoRA: el base se congela cuantizado a 4 bits NF4 con doble cuantizacion y solo se actualizan las matrices de bajo rango del adaptador. El presupuesto de entrenamiento es deliberadamente minimo: una sola epoca sobre 1.080 ejemplos del dataset Salesforce/xlam-function-calling-60k, es decir, alrededor del 2 % de los 60.000 ejemplos disponibles.

El formato de prompt es parte de la receta y debe respetarse en inferencia: una unica cadena con la lista de herramientas en JSON y, a continuacion, la peticion del usuario con el prefijo "User request:". El autor advierte de un sesgo real entre entrenamiento e inferencia: el adaptador se entreno contra un base cuantizado a NF4 y debe cargarse sobre un base cuantizado de la misma forma; adjuntarlo a un base con otra cuantizacion produce errores de rutas de claves y degradacion de la salida. No se documentan tecnicas adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de llamadas a funcion estructuradas en JSON a partir de una peticion en lenguaje natural y un conjunto de esquemas de herramientas.
- Seleccion de la herramienta correcta entre las ofrecidas, con una tasa declarada del 98,3 % sobre el split de evaluacion.
- Emision de JSON parseable sin envoltorios markdown, con una tasa declarada del 98,3 %.
- Relleno de argumentos de la llamada, con un 72,5 % de acierto exacto incluyendo todos los argumentos.
- Encaje en bucles de agente y enrutadores de herramientas como paso de generacion de la llamada.
- Soporte de extraccion estructurada en pipelines donde se prefiere un modelo local pequeno a una API.
- Capacidades multilingues: no disponibles; solo ingles.
- Modo de razonamiento o pensamiento: no disponible. Vision y audio: no disponibles.

## Casos de uso

- Enrutador de herramientas en un agente local: el adaptador recibe la peticion del usuario y el catalogo de herramientas disponibles y devuelve la llamada JSON que el orquestador ejecuta; su tamano permite mantenerlo cargado de forma permanente en una GPU de consumo.
- Extraccion estructurada en pipelines de datos: convertir texto libre en objetos JSON con campos fijos validos, aprovechando la tasa de validez JSON del 98,3 % declarada, con validacion posterior del esquema.
- Automatizacion de back office con herramientas internas: sobre un conjunto de herramientas conocido y estable (consulta de pedidos, estado de envio, modificacion de datos), el modelo traduce la solicitud a la llamada correspondiente sin salir a una API externa.
- Prototipado rapido de asistentes con tool calling: al ser un adaptador de 100 MB sobre un base de 3,8B, permite iterar en local sobre el diseno de herramientas y prompts antes de comprometerse con un modelo mayor.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en hardware propio, evita enviar peticiones de usuario y esquemas de herramientas a servicios de terceros.
- Paso de generacion de llamadas dentro de un pipeline mayor: usar este adaptador solo para producir la llamada y delegar la respuesta final al usuario en otro modelo, aprovechando que su alcance esta deliberadamente acotado a la generacion de la llamada.
- Evaluacion comparativa de estrategias de ajuste: sirve como referencia reproducible de cuanto aporta un QLoRA de una epoca sobre un base pequeno en una tarea estructurada concreta.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente) sobre un split reservado de 120 ejemplos del dataset xLAM Function Calling, con decodificacion greedy (temperature=0):

| Metrica | Base | Ajustado | Cambio |
|---|---|---|---|
| Exact match (herramienta y todos los argumentos) | 0,0 % | 72,5 % | +72,5 pts |
| Precision en seleccion de herramienta | 15,8 % | 98,3 % | +82,5 pts |
| Validez del JSON | 40,8 % | 98,3 % | +57,5 pts |
| ROUGE-L (secundaria) | 0,230 | 0,954 | +0,724 |

El autor advierte de que el solapamiento de esquemas de herramientas entre los splits de entrenamiento y evaluacion es alto (aproximadamente el 98,3 %), de modo que la afirmacion defendible es la llamada fiable sobre un conjunto de herramientas conocido con formulaciones nuevas, no la generalizacion a herramientas nunca vistas. Tampoco se ofrece una linea base zero-shot de un modelo frontera.

## Requisitos de hardware

- VRAM estimada: el base en 4 bits NF4 ocupa en torno a 2,5-3 GB, mas el adaptador (aproximadamente 100 MB) y el overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para inferencia con contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090, L4, A10, A100 y H100 son validas.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas; con 6 GB es ajustado pero viable para contextos cortos.
- Opciones de despliegue: transformers con peft, bitsandbytes y accelerate es la ruta documentada por el autor. No se proporcionan pesos fusionados ni exportacion GGUF, por lo que llama.cpp y Ollama no son utilizables sin fusionar y convertir el adaptador previamente. El uso con vLLM o TGI requeriria igualmente fusionar el adaptador con el base.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito adicional: el autor indica que se necesita una GPU CUDA y que el base debe cargarse cuantizado a 4 bits NF4, igual que en entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opentune-phi3-mini-xlam-functioncalling | 3,8B (base) + adaptador | 4.096 | Adaptador QLoRA especializado en function calling | MIT | Hugging Face, requiere base |
| microsoft/Phi-3-mini-4k-instruct | 3,8B | 4.096 | Modelo base de proposito general | MIT | Hugging Face |
| Salesforce/xLAM (familia de modelos) | no disponible en esta ficha | no disponible | Modelos ajustados especificamente para function calling | no disponible | Hugging Face |

La comparacion con modelos frontera queda fuera del alcance de los datos disponibles: el autor senala explicitamente que no ha establecido una linea base zero-shot con un modelo grande, por lo que no puede afirmarse como se situa este ajuste frente a ellos.

## Limitaciones y advertencias

- Solapamiento alto de herramientas entre entrenamiento y evaluacion (aproximadamente 98,3 %): los numeros miden llamada fiable sobre un conjunto conocido, no generalizacion a herramientas nuevas.
- Presupuesto de entrenamiento minimo: una epoca sobre 1.080 ejemplos, alrededor del 2 % del dataset disponible.
- Evaluacion sobre solo 120 ejemplos: suficiente para una diferencia de 72,5 puntos, pero con intervalos de confianza amplios para diferencias pequenas.
- Alcance acotado: el autor lo declara fuera de uso para chat general, razonamiento o seguimiento de instrucciones, tareas en las que rinde peor que el base.
- Sin validacion de las llamadas: una llamada sintacticamente valida puede ser semanticamente incorrecta; hay que validar los argumentos antes de ejecutarlos.
- No esta ajustado en seguridad.
- Solo ingles.
- Dependencia estricta de la cuantizacion: cargar el adaptador sobre un base con cuantizacion distinta de NF4 4 bits produce errores de claves y salida degradada.
- Sin pesos fusionados ni GGUF: no es directamente desplegable en llama.cpp u Ollama sin trabajo previo de fusion y conversion.
- Riesgo de alucinacion de nombres de herramienta no ofrecidos, mitigado pero no eliminado por el ajuste.
- Licencia MIT, permisiva para uso comercial, heredando las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nayif7/opentune-phi3-mini-xlam-functioncalling
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Codigo de entrenamiento y evaluacion (OpenTune): https://github.com/mohdnayif799/OpenTune-QLoRA-Fine-Tuning-Pipeline-for-LLM-Function-Calling
