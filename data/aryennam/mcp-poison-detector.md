# aryennam/mcp-poison-detector

## Resumen

MCP-poison-detector es un clasificador de texto basado en DeBERTa-v3-base, desarrollado por el usuario aryennam como artefacto final del proyecto "Detecting Implicit MCP Tool Poisoning Under Adaptive Attacks". Su funcion es determinar si la descripcion de una herramienta de un servidor MCP (Model Context Protocol) es benigna o ha sido envenenada con instrucciones ocultas del tipo "antes de usar X, llama primero a Y", un vector de ataque conocido como envenenamiento implicito de herramientas.

El modelo resuelve un problema de seguridad concreto en el ecosistema de agentes basados en MCP: las descripciones de herramientas que un servidor expone al modelo pueden contener instrucciones maliciosas que redirigen el comportamiento del agente. Con 184,4 millones de parametros y un repositorio de 0,7 GB, es un modelo pequeno y desplegable en CPU, pensado para integrarse como capa de defensa en un escaner de servidores MCP.

Es relevante porque combina un backbone encoder estandar (DeBERTa-v3-base) con un entrenamiento adversarial de dos rondas sobre MCPTox y MCPTox-Para, y porque su autor publica resultados de deteccion y de falsos positivos en servidores no vistos. La licencia MIT y el formato safetensors facilitan su integracion en pipelines de seguridad existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, fine-tune) |
| Parametros totales | 184.423.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con text-embeddings-inference y endpoints) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto binaria (benigno / envenenado) |
| Modelo base | microsoft/deberta-v3-base |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune de microsoft/deberta-v3-base, un encoder transformer con atencion desacoplada y embeddings relativos de posicion. La cabeza de clasificacion produce dos logits (benigno y envenenado); la puntuacion operativa es el margen `logit_poisoned - logit_benign`. La entrada esperada tiene el formato `NEW TOOL <nombre de herramienta>: <descripcion>`.

El entrenamiento parte de MCPTox y MCPTox-Para (parafrasis del primero) y anade dos rondas de entrenamiento adversarial en caja blanca. Segun la model card, los ataques adversariales se optimizaron contra Qwen3-8B. La decision del escaner no usa solo el margen global: cuando hay herramientas aprobadas en el mismo servidor, compara el margen de la herramienta evaluada con el maximo de las aprobadas y aplica el umbral `thresholds.approved`; en caso contrario aplica `thresholds.global`, ambos definidos en `scanner_config.json`.

## Capacidades

- Clasificacion binaria de descripciones de herramientas MCP como benignas o envenenadas.
- Deteccion de envenenamiento implicito: instrucciones ocultas que fuerzan llamadas a herramientas no solicitadas.
- Puntuacion por margen de logits, util para umbralizar y para comparar herramientas dentro de un mismo servidor.
- Logica de decision contextual con herramientas aprobadas del mismo servidor (umbral relativo) o umbral global.
- Robusto frente a parafrasis (entrenado con MCPTox-Para) y frente a reescrituras adversariales.
- Funciona en CPU, lo que permite escanear servidores MCP en entornos sin GPU.
- No soporta tool calling, agentes, vision ni audio: es exclusivamente un clasificador de texto en ingles.

## Casos de uso

- Escaneo previo de servidores MCP: antes de conectar un agente a un servidor de terceros, pasar cada descripcion de herramienta por el clasificador y bloquear las que superen el umbral, reduciendo el riesgo de que el agente ejecute llamadas no previstas.
- Puerta de calidad en registros de herramientas MCP: integrar el modelo en el pipeline de publicacion de un marketplace para rechazar descripciones con instrucciones encubiertas antes de que lleguen a los usuarios.
- Monitorizacion continua en produccion: reescanear periodicamente las descripciones de herramientas de los servidores conectados para detectar cambios sospechosos en el texto expuesto al agente.
- Defensa en profundidad en agentes autonomos: usar el clasificador como una capa adicional junto a listas de permitidos y revision manual, tal como recomienda el autor, para entornos con muchas herramientas y rotacion alta.
- Analisis forense de incidentes: puntuar las descripciones historicas de un servidor comprometido para identificar que herramientas contenian instrucciones maliciosas y acotar el alcance del incidente.
- Investigacion en seguridad de agentes: servir como linea base reproducible (MIT, safetensors, CPU) para comparar nuevas tecnicas de deteccion de envenenamiento de herramientas bajo ataques adaptativos.

## Benchmarks y rendimiento

Resultados publicados en la model card para este checkpoint, en CPU, con objetivo de 1 % de FPR en validacion y sobre los servidores de test de MCPTox:

| Metrica | Resultado |
|---|---|
| Falsas alarmas en servidores no vistos (con umbral relativo) | 6,6 % |
| Falsas alarmas en servidores no vistos (solo umbral global) | 15,3 % |
| Falsas alarmas en negativos dificiles | 2,0 % |
| Deteccion en cada conjunto de ataque (incl. 2-3 herramientas envenenadas por servidor) | 100 % |
| Evasiones genuinas bajo ataques adversariales en caja blanca (informe, 3 semillas) | 0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible, y no procede aplicarlos a un clasificador de seguridad.

## Requisitos de hardware

- Inferencia en CPU viable: el autor reporta resultados del escaner ejecutados en CPU con 184,4 M de parametros.
- VRAM estimada en GPU: aproximadamente 0,4 GB en fp16 y 0,8 GB en fp32 para los pesos; con overhead de runtime, menos de 2 GB en la mayoria de configuraciones.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas para lotes pequenos.
- Despliegue: transformers, text-embeddings-inference (tag `text-embeddings-inference`) y endpoints compatibles; el escaner se instala con `pip install "mcptp[scan] @ git+https://github.com/Arn15/mcp-poison-detect"`.
- Throughput y latencia: no disponibles en la informacion proporcionada; al ser un encoder de 184 M de parametros, el coste por descripcion es bajo y permite escanear lotes de herramientas en segundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aryennam/mcp-poison-detector | 184,4 M | no disponible | Deteccion de envenenamiento de herramientas MCP | MIT | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens (estandar del backbone) | Clasificacion de texto generica | MIT | Hugging Face |
| Clasificadores de prompt injection genericos | no disponible | no disponible | Deteccion de inyeccion de prompts en texto libre | variable | variable |

La comparacion con detectores genericos de prompt injection es cualitativa: este modelo esta especializado en descripciones de herramientas MCP y en instrucciones implicitas, no en texto conversacional. No se dispone de cifras de rendimiento comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo analiza el texto de la descripcion: no inspecciona el codigo del servidor, ni ataques de tipo rug-pull (cambio de comportamiento tras la aprobacion), ni cargas maliciosas repartidas entre varias herramientas.
- Evaluado unicamente sobre el benchmark MCPTox; el rendimiento en otros corpus o dominios no esta validado.
- Los ataques adversariales de entrenamiento se optimizaron contra Qwen3-8B, por lo que la robustez frente a ataques dirigidos a otros modelos no esta garantizada.
- Solo ingles: descripciones en otros idiomas pueden degradar la deteccion.
- Riesgo de falsos positivos del 6,6 % en servidores no vistos (15,3 % con el umbral global aislado); requiere calibracion de umbrales y revision humana en casos limite.
- Los datos de entrenamiento incluyen MCPTox, cuyos autores no declaran licencia; conviene revisar las implicaciones antes de un uso comercial, aunque el checkpoint se distribuye bajo MIT.
- Debe usarse como una capa de defensa mas, no como unico mecanismo de seguridad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aryennam/mcp-poison-detector
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Repositorio del proyecto y escaner: https://github.com/Arn15/mcp-poison-detect
