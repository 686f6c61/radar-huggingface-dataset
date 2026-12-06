# gesh75/netops-intent2cli-qwen0.5b-lora

## Resumen

netops-intent2cli-qwen0.5b-lora es un adaptador LoRA (v2) sobre Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario gesh75. Su proposito es traducir intenciones de operador de red, expresadas en lenguaje natural, a comandos CLI exactos para 17 plataformas de red distintas (Cisco, Juniper, Arista, FRR, Huawei, SONiC, VyOS, PAN-OS, FortiOS, entre otras). El autor lo publica como experimento con limites medidos explicitamente y lo declara no apto para produccion.

El modelo base es un transformer decoder-only de 0,5 mil millones de parametros con contexto de 32.768 tokens, sobre el que se aplica un adaptador LoRA de rango 16 y alpha 32 en las proyecciones q/k/v/o. El adaptador se entrena en CPU con fp32, partiendo del adaptador v1, y anade 650 nuevas peticiones sinteticas de estilo operador sobre las 565 originales.

La relevancia es acotada pero concreta: demuestra un pipeline de generacion sintetica de datos para dominios tecnicos muy especificos y publica una evaluacion honesta con exact match y normalized match, incluyendo resultados del modelo base sin adaptador. Los numeros son bajos (11,1 % de exact match en el test original de 108 ejemplos y 10,2 % en el nuevo test de estilo operador de 88 ejemplos), lo que el propio autor subraya como evidencia de que el modelo no es fiable para automatizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (no reentrenado en el adaptador) |
| Tipos de cuantizacion | no disponible (el repositorio contiene solo pesos LoRA en safetensors; el modelo base admite cuantizacion GGUF/AWQ via sus propios repositorios) |
| Idiomas soportados | no disponible (la model card no declara idiomas; los ejemplos estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar. La configuracion LoRA es rango 16, alpha 32, dropout 0,05, sobre las proyecciones q/k/v/o. El entrenamiento continua desde el adaptador v1 (que ya llevaba 3 epocas), anadiendo 3 epocas mas con seleccion de checkpoint en la epoca adicional 1. Se uso AdamW con lr 1e-4, warmup y decaimiento lineal, loss solo sobre la completacion, fp32, en CPU con 7 hilos de torch y nice +15. El batch efectivo fue 8 (microbatch 2 x acumulacion 4) porque el intento con batch 8 agoto la memoria. Semilla 864, early stopping con paciencia 2 sobre validation loss (mejora minima 0,002). Tiempo total de entrenamiento: 1.460 segundos. Mejor validation loss: 1,118.

Los datos v2 suman 1.215 ejemplos de entrenamiento (565 de v1 + 650 nuevos sinteticos de estilo operador) distribuidos en 17 vendors y 541 etiquetas de comando distintas; 525 de las nuevas peticiones son reformulaciones de etiquetas ya presentes en v1 y 94 son etiquetas de comando genuinamente nuevas. Los comandos se copian literalmente del dataset multivendor-cli-commands (70.006 filas); las intenciones nuevas son sinteticas, generadas offline con reglas semanticas y gramatica de parafrasis, sin copiar prosa de documentacion de fabricantes. Se aplicaron controles de pertenencia exacta al corpus, coincidencia vendor/OS, fuga por split tras normalizar espacios, rechazo de casi-duplicados superficiales, comprobacion de polaridad de acciones de firewall y escaneo de terminos restringidos (cero hits). El autor advierte que esto no constituye validacion semantica exhaustiva. No se probaron configuraciones de rango 32 con todas las lineales ni el modelo de 1,5B por limitaciones de presupuesto CPU y memoria.

## Capacidades

- Generacion de comandos CLI para 17 plataformas de red: Arista EOS, Aruba, Cisco IOS-XE, Extreme, FRR, FortiOS, Huawei, Juniper Junos, Linux, Microsoft, Mikrotik, NVIDIA, Nokia, PAN-OS, SONiC, VyOS y Wireshark.
- Traduccion de intencion en lenguaje natural a comando exacto, con salida restringida al comando sin explicacion (segun el system prompt de los ejemplos).
- Cobertura de familias de configuracion y consulta: resumen de vecinos BGP, vision general de interfaces, estado de vecinos OSPF, entre otras presentes en el corpus.
- Generacion de texto general heredada del modelo base Qwen2.5-0.5B-Instruct, aunque el adaptador esta especializado y puede degradar el comportamiento general.
- Soporte de tool calling y function calling: no disponible de forma especifica en este adaptador (el modelo base lo soporta, pero el adaptador no fue entrenado para ello).
- Razonamiento multi-paso y agentes: no soportado de forma fiable; el modelo esta disenado para una unica respuesta de comando.
- Capacidades multilingues: no disponibles declaradas; los ejemplos y el dataset estan en ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente de documentacion interna para operadores de red: dado un vendor y una intencion, el modelo propone un comando candidato que el operador revisa antes de ejecutar. Es adecuado como recordatorio de sintaxis en entornos con muchos vendors, siempre con validacion humana.
- Generacion de borradores en runbooks y wikis: el modelo puede producir ejemplos de comandos para articulos de procedimiento, que luego se contrastan con la documentacion oficial del fabricante.
- Formacion de operadores junior: sirve como ejercicio de comparacion entre la propuesta del modelo y el comando correcto, evidenciando diferencias de sintaxis entre plataformas.
- Etiquetado asistido de datasets de red: sus salidas pueden usarse como candidatos para revision manual en la construccion de corpus de intencion-comando, acelerando la anotacion.
- Pruebas de concepto de pipelines intent-to-CLI: util para validar la viabilidad de un flujo de automatizacion antes de invertir en un modelo mayor o en datos curados, dado su bajo coste de inferencia (0,5B parametros en CPU).
- Filtrado previo en herramientas de busqueda de comandos: el modelo puede sugerir una lista corta de comandos que un motor de busqueda posterior verifica contra el corpus real, reduciendo el espacio de busqueda.
- Evaluacion de tecnicas de generacion sintetica de datos: el repositorio documenta el metodo y los controles de calidad, por lo que sirve como referencia metodologica para otros dominios tecnicos.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy, limite de 128 tokens nuevos, mismo system/user prompt que v1. Exact match (EM) elimina solo espacios circundantes; normalized match (NM) ademas normaliza mayusculas, colapsa espacios y elimina comillas y bloques de codigo. No es una medida de correccion semantica.

| Modelo | Test v1 EM | Test v1 NM | Test operador EM | Test operador NM |
|---|---:|---:|---:|---:|
| Base (sin adaptador) | 0/108 (0,0 %) | 0/108 (0,0 %) | 0/88 (0,0 %) | 0/88 (0,0 %) |
| v1 | 10/108 (9,3 %) | 10/108 (9,3 %) | 2/88 (2,3 %) | 3/88 (3,4 %) |
| v2 | 12/108 (11,1 %) | 12/108 (11,1 %) | 9/88 (10,2 %) | 9/88 (10,2 %) |

Resultados por vendor en el test original v1 (EM/NM, v2): Arista 0/0 (n=9), Aruba 1/1 (n=6), Cisco 1/1 (n=6), Extreme 1/1 (n=6), FRR 0/0 (n=5), FortiOS 0/0 (n=1), Huawei 1/1 (n=5), Juniper 0/0 (n=9), Linux 2/2 (n=8), Microsoft 2/2 (n=12), Mikrotik 0/0 (n=7), NVIDIA 1/1 (n=6), Nokia 0/0 (n=6), PAN-OS 0/0 (n=2), SONiC 0/0 (n=5), VyOS 0/0 (n=4), Wireshark 3/3 (n=11).

Resultados por vendor en el test sintetico de estilo operador (EM/NM, v2): Extreme 1/1 (n=5), Linux 1/1 (n=7), Microsoft 3/3 (n=11), NVIDIA 1/1 (n=6), Wireshark 3/3 (n=11); el resto de vendors con 0 aciertos. El autor senala que esta unica ejecucion no establece significancia estadistica ni rendimiento de estado del arte.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade un coste minimo; el modelo base de 0,5B ocupa aproximadamente 1 GB en fp16 y unos 0,4-0,6 GB en cuantizacion de 4 bits. Con el adaptador cargado, el total se mantiene por debajo de 1,5 GB en fp16.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, RTX 4090). Tambien es viable en CPU, como demuestra el propio entrenamiento del autor.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers + peft para cargar el adaptador, vLLM y TGI para servir el modelo base con el adaptador fusionado, llama.cpp y Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento en CPU con 7 hilos completo en 1.460 segundos, lo que sugiere inferencia en CPU del orden de decenas de milisegundos por comando de pocos tokens, aunque no se aportan mediciones formales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netops-intent2cli-qwen0.5b-lora (v2) | 0,5B + LoRA r16 | 32.768 (base) | Intencion a CLI de red, 17 vendors | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct | 0,5B | 32.768 | Codigo general | Apache 2.0 | Hugging Face |
| Modelos mayores tipo Qwen2.5-7B-Instruct | 7B | 32.768 | Instrucciones generales | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos especializados comparables en intent-to-CLI de red dentro de la informacion proporcionada, por lo que la comparativa de rendimiento se limita al contraste con el modelo base incluido en la propia model card (0 % de exact match del base frente a 11,1 % de v2 en el test v1).

## Limitaciones y advertencias

- Rendimiento bajo: 11,1 % de exact match en el test original y 10,2 % en el test de estilo operador. El autor lo declara explicitamente experimental y no apto para produccion.
- Riesgo alto de alucinacion de comandos: la mayoria de las salidas no coinciden con el comando esperado, y algunas pueden ser sintacticamente plausibles pero incorrectas o peligrosas en un dispositivo real.
- Prohibicion de ejecucion autonoma: el autor exige tratar cada salida como sugerencia no confiable, revisar la documentacion del fabricante y probar en laboratorio antes de cualquier uso. Nunca ejecutar cambios generados de forma automatica.
- Sesgos de datos: el corpus esta dominado por ciertos vendors (Microsoft, Wireshark, Juniper, Arista) y algunos tienen muy pocos ejemplos (FortiOS con 1 en el test v1, PAN-OS con 2), lo que se refleja en cero aciertos en varios de ellos.
- Cobertura limitada de comandos: solo 541 etiquetas de comando en el corpus de entrenamiento v2; cualquier comando fuera de ese conjunto no puede generarse de forma fiable.
- Idiomas: no se declaran idiomas soportados; los datos estan en ingles y no hay evidencia de funcionamiento en castellano.
- Validacion incompleta: el autor reconoce que los controles de calidad de datos no constituyen validacion semantica exhaustiva y que la unica ejecucion no establece significancia estadistica.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen2.5-0.5B-Instruct tiene su propia licencia Apache 2.0 que debe respetarse; ademas, la exactitud de los comandos generados no esta garantizada y su uso en produccion de red conlleva riesgo operativo.
- Contexto del adaptador: aunque el modelo base soporta 32.768 tokens, el adaptador fue entrenado con prompts cortos (vendor + intencion) y no hay evidencia de buen comportamiento con contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gesh75/netops-intent2cli-qwen0.5b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/gesh75/netops-intent2cli
- Corpus de comandos multivendor: https://huggingface.co/datasets/gesh75/multivendor-cli-commands
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
