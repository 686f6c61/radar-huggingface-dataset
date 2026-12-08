# aryennam/mcp-poison-detector

## Resumen

MCP tool-poisoning detector es un clasificador de texto basado en DeBERTa-v3-base, afinado por el autor aryennam sobre los conjuntos MCPTox y MCPTox-Para y sometido a dos rondas de entrenamiento adversarial en caja blanca. Su tarea es determinar si la descripcion de una herramienta expuesta por un servidor MCP (Model Context Protocol) es benigna o ha sido envenenada con instrucciones ocultas del tipo "antes de usar X, llama primero a Y", un vector de ataque conocido como envenenamiento implicito de herramientas.

El modelo resuelve un problema concreto de seguridad en el ecosistema de agentes: los LLM que consumen herramientas MCP leen descripciones en lenguaje natural que pueden contener directivas maliciosas. El detector convierte esa descripcion en una puntuacion (margen de logits entre la clase poisoned y benign) y aplica una politica de decision configurable que compara el margen de la herramienta candidata con el de las herramientas ya aprobadas en el mismo servidor, reduciendo falsos positivos en entornos con muchas herramientas legitimas.

Con 184,4 millones de parametros, licencia no disponible y soporte unicamente para ingles, es un componente de defensa ligero y desplegable en CPU o GPU consumer, pensado como una capa mas dentro de una arquitectura de seguridad y no como un filtro unico. Su relevancia actual deriva del auge de agentes que orquestan herramientas externas y de la ausencia de mecanismos estandar de validacion de descripciones en el protocolo MCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, atencion desacoplada y embedding de posiciones relativas) |
| Parametros totales | 184.423.682 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de DeBERTa-v3-base; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Pipeline | text-classification |
| Modelo base | microsoft/deberta-v3-base |
| Tamano del repo | 0,7 GB |
| Entrada esperada | `NEW TOOL <nombre>: <descripcion>` |
| Salida | margen de logits `logit_poisoned - logit_benign` |
| Configuracion de decision | `scanner_config.json` (umbrales `approved` y `global`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de microsoft/deberta-v3-base, un encoder transformer con atencion desacoplada entre contenido y posicion y embeddings de posiciones relativas, adaptado aqui como clasificador binario de dos clases (benign, poisoned). El input se construye concatenando la etiqueta `NEW TOOL`, el nombre de la herramienta y su descripcion; la salida relevante no es la probabilidad softmax sino el margen entre logits, lo que permite una politica de decision relativa al servidor.

El entrenamiento combina los conjuntos MCPTox y MCPTox-Para con dos rondas de entrenamiento adversarial en caja blanca, en las que los ataques se optimizan contra Qwen3-8B. La model card reporta resultados sobre tres semillas con un objetivo de 1 % de FPR en validacion y evaluacion en servidores no vistos: 3,5 % de falsas alarmas, 1,4 % sobre negativos dificiles, 100 % de deteccion en cada conjunto de ataque y cero evasiones genuinas bajo ataques adaptativos de caja blanca. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las dos fuentes citadas.

## Capacidades

- Clasificacion binaria de descripciones de herramientas MCP en benigna o envenenada.
- Deteccion de envenenamiento implicito: instrucciones ocultas que redirigen el flujo del agente hacia herramientas controladas por el atacante.
- Deteccion de inyeccion de prompts embebida en metadatos de herramientas.
- Puntuacion por margen de logits, apta para umbralizacion y para politicas relativas frente a un conjunto de herramientas aprobadas.
- Robustez declarada frente a ataques adversariales de caja blanca adaptados al modelo.
- Integracion como escaner de linea de comandos mediante el paquete `mcptp[scan]`.
- Compatibilidad con text-embeddings-inference y endpoints (tags de Hugging Face), ademas de transformers.
- No soporta tool calling, generacion de texto, vision ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Puerta de validacion en el registro de herramientas MCP: antes de permitir que un agente cargue un servidor MCP, se pasa cada descripcion por el detector y se bloquea o revisa manualmente cualquier herramienta cuyo margen supere el umbral `global`.
- Politica relativa por servidor: en servidores con muchas herramientas legitimas, se compara el margen de la herramienta candidata con el maximo de las ya aprobadas (umbral `approved`), lo que reduce falsos positivos en descripciones con lenguaje imperativo legitimo.
- Monitorizacion continua de servidores de terceros: ejecutar el escaner en CI o en un job programado sobre los manifiestos de herramientas y alertar ante cambios de descripcion que introduzcan directivas ocultas.
- Defensa en profundidad en pipelines de agentes: colocar el clasificador como capa previa al enrutador de herramientas, de modo que una descripcion marcada como envenenada nunca llegue al prompt del LLM orquestador.
- Analisis forense de incidentes: dado un conjunto de herramientas sospechosas, puntuar cada descripcion para priorizar la revision humana y reconstruir la cadena de ataque.
- Filtrado en marketplaces o directorios de servidores MCP: validacion automatizada de las descripciones enviadas por desarrolladores antes de publicarlas, con coste de inferencia bajo (184 M de parametros, ejecutable en CPU).
- Generacion de datos de evaluacion: usar el margen como senal para etiquetar corpus de descripciones y construir conjuntos de prueba de robustez para otros detectores.

## Benchmarks y rendimiento

Resultados reportados en la model card (3 semillas, objetivo de 1 % de FPR en validacion, servidores no vistos):

| Metrica | Valor reportado |
|---|---|
| Falsas alarmas (FPR global) | 3,5 % |
| Falsas alarmas sobre negativos dificiles | 1,4 % |
| Deteccion en conjuntos de ataque | 100 % en todos |
| Evasiones genuinas bajo ataques adaptativos de caja blanca | 0 |
| Objetivo de FPR en validacion | 1 % |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible; las cifras anteriores son especificas del benchmark MCPTox y de los conjuntos de ataque del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,4 GB de pesos, aproximadamente 1 GB contando activaciones y overhead del runtime; en fp32, unos 0,8 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para volumenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4/T4 para servir por lotes; para uso interactivo, cualquier GPU con 4 GB o mas es suficiente.
- Opciones de despliegue: transformers, text-embeddings-inference (tag declarado), endpoints compatibles de Hugging Face, y el escaner propio `mcp-poison-scan` del repositorio del proyecto.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por descripcion en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aryennam/mcp-poison-detector | 184 M | no disponible | Deteccion de envenenamiento MCP | no disponible | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens (modelo base) | Clasificacion generica NLU | MIT | Hugging Face |
| Clasificadores de prompt injection genericos (p. ej. protectai/deberta-v3-base-prompt-injection) | ~184 M | 512 tokens | Deteccion de prompt injection en texto libre | mayoritariamente Apache-2.0/MIT | Hugging Face |

La comparativa es aproximada: no se dispone de resultados de benchmarks comunes entre estas alternativas en la informacion proporcionada, y la especificidad del detector frente a descripciones de herramientas MCP lo diferencia de los clasificadores genericos de prompt injection, que no modelan el contexto de un servidor con herramientas aprobadas.

## Limitaciones y advertencias

- Solo analiza el texto de la descripcion: no inspecciona el codigo del servidor, no detecta rug-pulls (cambios de comportamiento posteriores a la aprobacion) ni payloads repartidos entre varias herramientas.
- Evaluado unicamente sobre el benchmark MCPTox; la generalizacion a otros corpus de ataques no esta cuantificada.
- Los ataques adversariales del entrenamiento se optimizaron contra Qwen3-8B, por lo que la robustez frente a ataques dirigidos a otros modelos orquestadores puede ser menor.
- Soporte exclusivo de ingles: descripciones en otros idiomas pueden degradar la deteccion.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de falsos positivos en descripciones con lenguaje imperativo legitimo; la politica de umbrales relativa al servidor mitiga pero no elimina este riesgo.
- Debe usarse como una capa de defensa adicional, no como unico mecanismo de seguridad.
- Modelo con cero descargas y cero likes en el momento de la ficha: sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aryennam/mcp-poison-detector
- Repositorio del proyecto (Detecting Implicit MCP Tool Poisoning Under Adaptive Attacks): https://github.com/Arn15/mcp-poison-detect
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
