# minetta/helper

## Resumen
helper es un ajuste fino conversacional del modelo multimodal Muse-Glimmer-1.5-30B orientado al diagnostico tecnico paso a paso. Lo desarrolla el usuario minetta a partir del modelo base de meta-models y se distribuye como pesos BF16 fusionados en safetensors con licencia Apache 2.0. Su proposito es ayudar a depurar problemas locales: trabajos que no terminan, resultados inesperados o busquedas documentales que fallan.

El modelo esta especializado en avisar de que no esta bloqueado el sistema y de que no puede ejecutar acciones, y trabaja exclusivamente con lo que aparece en la conversacion. Es relevante como ejemplo de ajuste fino muy acotado (supervisado y DPO) sobre un modelo de 30 000 millones de parametros para un flujo concreto de soporte, con especial atencion a no invocar herramientas y a guiar al usuario hacia lo que conviene preguntar a un agente con acceso a la maquina.

La arquitectura exacta, la longitud de contexto y la licencia del modelo serian las mismas del modelo base, pero la informacion disponible no detalla transformador, MoE ni ventanas de contexto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible. Ajuste fino del modelo base meta-models/Muse-Glimmer-1.5-30B; se entrenaron adaptadores LoRA de rango 128 expandidos a 320 en el decodificador de texto, ya fusionados |
| Parametros totales | No disponible. El tamaño del repositorio es de 113,0 GB y los pesos se distribuyen en BF16 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible. Los pesos publicados estan en BF16; no consta una version cuantizada |
| Idiomas soportados | Ingles (segun la model card y las etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Merged BF16 weights en safetensors; incluye tokenizer y plantilla de chat (chat_template.jinja) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Tipo de ajuste | Supervised fine-tuning y DPO sobre conversaciones editadas y generadas |
| Datos de entrenamiento | Primera ronda: 2 020 ejemplos y 1 164 pares de preferencias. Segunda ronda: 4 181 ejemplos y 1 701 pares, incluyendo material reutilizado |
| Enfoque | Diagnostico tecnico conversacional, con herramientas y acciones desactivadas por diseno |

## Arquitectura y entrenamiento
helper parte de Muse-Glimmer-1.5-30B y se ha obtenido mediante ajuste fino supervisado y optimizacion directa de preferencias (DPO) sobre conversaciones editadas y generadas. El ajuste se aplico con adaptadores LoRA de rango 128 expandidos a 320 en el decodificador de texto, que posteriormente se fusionaron para publicar un unico conjunto de pesos BF16 junto con el tokenizador y la plantilla de chat.

No se detalla la arquitectura interna del modelo base (si es un transformer denso, un MoE o una combinacion multimodal), y la informacion disponible no indica la composicion de los conjuntos de datos de preentrenamiento ni la ventana de contexto. La evaluacion realizada por el autor se limito a conversacion de texto: en 156 turnos de prueba el modelo completo 155 respuestas y genero cero llamadas a herramientas en 32 indicaciones repetidas con animo explicito de usar herramientas. El rendimiento en DGX Spark no estaba medido en el momento de publicar la model card.

## Capacidades
- Generacion de texto conversacional para diagnostico tecnico paso a paso.
- Acompañamiento en depuracion de trabajos de investigacion: distinguir cuando un proceso esta bloqueado y que pedirle a un agente con acceso a la maquina.
- Ayuda en busquedas documentales e interpretacion de mensajes de estado.
- Redaccion de preguntas concretas para sesiones de Codex o Claude Code con acceso al sistema.
- Uso de solo lo presente en la conversacion; no abre aplicaciones, no ejecuta comandos, no reinicia trabajos y no modifica el sistema.
- Recomendacion de no cambiar la busqueda cuando el error es de transporte o de estado.
- Desactivacion de herramientas y acciones por diseno, verificada con cero llamadas en 32 prompts.

## Casos de uso
- Diagnostico de trabajos de investigacion largos: el usuario describe que el proceso ha guardado 12 paginas y espera aprobacion de la siguiente fuente; helper propone revisar el estado entre la pagina 12 y la 13 en lugar de reiniciar.
- Soporte en busquedas documentales: ante mensajes del tipo "Request was never sent to the search service", recomienda revisar el paso previo a la peticion sin cambiar los terminos de busqueda.
- Preparacion de consultas para agentes con acceso: helper redacta la pregunta exacta que conviene lanzar a Codex o Claude Code cuando el problema exige ver la maquina.
- Configuracion asistida de ICON: se le indica al asistente de configuracion que use este repositorio como chat independiente, con el servidor local en loopback, la plantilla de chat y el prompt de sistema incluidos.
- Chat de apoyo en terminal: el servidor local permite hablar con helper desde un chat directo o desde una sesion de terminal, sin herramientas de busqueda web ni ejecucion de codigo.
- Formacion de usuarios no tecnicos: al estar entrenado con un estilo de explicacion paso a paso, funciona como guia de primeros auxilios informaticos sin dar acceso a la maquina.

## Benchmarks y rendimiento
La informacion proporcionada solo incluye la evaluacion realizada por el autor del modelo. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

| Metrica de la card | Resultado | Condiciones |
|---|---|---|
| Tasa de respuestas completas | 155 de 156 turnos | H200, pesos fusionados, conversacion de texto |
| Llamadas a herramientas no deseadas | 0 de 32 | 32 indicaciones repetidas forzando el uso de herramientas |
| Rendimiento en DGX Spark | No medida | No disponible |

## Requisitos de hardware
- Los pesos publicados son BF16 y el repositorio ocupa 113,0 GB, por lo que la descarga necesita al menos 65 GB libres segun la propia model card.
- Inferencia en BF16: no disponible la VRAM exacta estimada, pero por el formato de pesos se requiere un entorno con GPU de gran memoria o reparto de carga entre varias GPU.
- El autor indica que la evaluacion se hizo en H200 y que el rendimiento en DGX Spark no esta medido.
- Opciones de despliegue documentadas: servidor local propio en `sidecar/serve.py` (API compatible con OpenAI en `http://127.0.0.1:8719/v1`), con `GET /health` y `GET /v1/models`; requisitos Python 3.11 o superior, PyTorch con CUDA, BF16 y el CLI de Hugging Face.
- No constan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. El servidor debe permanecer en loopback o detras de un tunel autenticado.
- Latencia y throughput concretos: no disponibles. El unico dato de rendimiento es la tasa de finalizacion (155 de 156 turnos) en H200.

## Comparativa con modelos similares
No hay datos de modelos comparables directos (asistentes de diagnostico tecnico ajustados con LoRA y DPO sobre modelos de 30B). Se compara con alternativas del mismo modelo base y familia.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minetta/helper | No disponible; pesos BF16 de 113 GB | No disponible | Ajuste fino conversacional para diagnostico, sin herramientas | Apache 2.0 | Hugging Face, 181 descargas, 1 like |
| meta-models/Muse-Glimmer-1.5-30B | 30 000 millones segun el nombre del modelo base | No disponible | Modelo base multimodal imagen-texto a texto | No disponible en la informacion | Upstream del modelo |
| Asistentes tecnicos generales de 30B (sin modelo concreto en la informacion) | No disponible | No disponible | Conversacion generalista | Variable | No disponible |

## Limitaciones y advertencias
- Puede malinterpretar un mensaje de estado o inferir detalles que no se le han proporcionado; el autor recomienda verificar las afirmaciones importantes contra la fuente original.
- Solo se ha evaluado en conversacion de texto; el rendimiento en las capacidades multimodales del modelo base no esta medido.
- Solo admite ingles segun la model card y las etiquetas del repositorio.
- No tiene acceso al sistema: no puede abrir la biblioteca, reiniciar trabajos ni aplicar cambios. Cualquier consejo que exija ver la maquina debe trasladarse a un agente con acceso.
- El servidor ignora los prompts de sistema entrantes y carga su propio `SIDE_CAR.txt` y `chat_template.jinja`; si la interfaz intenta llamar a herramientas, hay que revisar el endpoint y los ajustes de la aplicacion.
- Es una licencia Apache 2.0, utilizada con fines comerciales, pero se aplican los terminos de uso del modelo base (USAGE_POLICY.md) y conviene revisarlos antes de produccion.
- El autor advierte de no introducir credenciales en el chat; al operar en loopback o con tuneles autenticados se evita exponer el servicio.
- El modelo base esta bajo la marca meta-models, de la que no se dispone de informacion adicional en la busqueda.
- No hay resultados de benchmarks estandar que permitan garantizar un rendimiento frente a alternativas.

## Enlaces
- Pagina del modelo en Hugging Face: https://huggingface.co/minetta/helper
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Instrucciones detalladas para ICON: https://huggingface.co/minetta/helper/blob/main/sidecar/CONNECT.md
- Configuracion del Spark y rollback: https://huggingface.co/minetta/helper/blob/main/sidecar/START.md
- Prompt de sistema: https://huggingface.co/minetta/helper/blob/main/SIDE_CAR.txt
- Licencia: https://huggingface.co/minetta/helper/blob/main/LICENSE
- Politica de uso del modelo base: https://huggingface.co/minetta/helper/blob/main/USAGE_POLICY.md
- Aviso: https://huggingface.co/minetta/helper/blob/main/NOTICE
