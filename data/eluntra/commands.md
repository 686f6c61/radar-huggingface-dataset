# Eluntra/commands

## Resumen

Eluntra commands es un modelo de lenguaje de 270 millones de parametros afinado por Eluntra a partir de google/functiongemma-270m-it, disenado para ejecutarse unicamente en el dispositivo (on-device) dentro del lanzador de Android del mismo nombre. Su tarea es convertir una frase corta escrita en la barra de busqueda del lanzador en una de cuatro llamadas de funcion (`remind`, `add_note`, `switch_mode`, `schedule_mode`) o responder que la frase no es un comando. Soporta ruso, kazajo e ingles.

El modelo se distribuye en formato LiteRT-LM (`.litertlm`) con pesos cuantizados a int8 y una cache KV de 1280 tokens, pensado para ejecutarse en CPU del telefono con LiteRT-LM 0.20.1 sin enviar datos a servidores externos. Es relevante como ejemplo de function calling extremadamente compacto: demuestra que un modelo de 270M parametros puede resolver una tarea cerrada de enrutamiento de intenciones con alta precision (52/53 funciones correctas y 123/136 elementos correctos en un conjunto de 53 frases reales reservadas) frente a las 8/53 del modelo base.

El repositorio ocupa 0.6 GB e incluye un unico fichero de 284 118 752 bytes con SHA-256 verificado por el lanzador en la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/functiongemma-270m-it); detalles internos no disponibles |
| Parametros totales | 270 millones (segun el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Cache KV de 1280 tokens |
| Tipos de cuantizacion | int8 (pesos del fichero `.litertlm`); el modelo base no especifica otros formatos en la informacion disponible |
| Idiomas soportados | Ruso (ru), kazajo (kk), ingles (en) |
| Licencia | Gemma Terms of Use (derivado de Gemma) |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un modelo de 270 millones de parametros orientado a function calling. Eluntra realizo un ajuste fino completo (full fine-tune) con la tabla de embeddings congelada sobre 4 060 ejemplos generados, durante una epoca. Posteriormente convirtio los pesos con litert-torch al formato LiteRT-LM con cuantizacion int8 para ejecucion en CPU en Android.

No se indica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion, ni la composicion detallada del dataset de 4 060 ejemplos mas alla de que son ejemplos generados. La innovacion practica del modelo es su empaquetado para inferencia on-device en telefonos con LiteRT-LM 0.20.1 y una ventana de 1280 tokens de cache KV, suficiente para frases cortas de lanzador.

## Capacidades

- Enrutamiento de intenciones: clasifica una frase corta en `remind`, `add_note`, `switch_mode`, `schedule_mode` o "no es un comando" (clase de rechazo).
- Function calling restringido a esas cuatro funciones, con extraccion de argumentos (segun la descripcion de la model card).
- Soporte multilingue en ruso, kazajo e ingles.
- Ejecucion 100 % on-device en Android, sin llamadas de red; el lanzador verifica el SHA-256 tras la descarga.
- Inferencia en CPU mediante LiteRT-LM 0.20.1, sin necesidad de GPU.
- Precision reportada en un conjunto de 53 frases reales reservadas: 123/136 elementos completamente correctos, la funcion correcta en 52/53, frente a 8/53 del modelo base.

## Casos de uso

- Barra de busqueda del lanzador Android de Eluntra: interpretar frases como "recuerdame llamar a mama a las seis" y emitir la llamada `remind` con sus argumentos, todo localmente en el telefono.
- Gestion de notas rapidas: convertir "apunta comprar pan" en una llamada `add_note`, aprovechando que el modelo solo expone funciones acotadas y reduce el riesgo de ejecutar acciones no previstas.
- Control de modos del telefono: mapear "modo silencio hasta las 23:00" a `switch_mode` o "modo trabajo a partir de las 9" a `schedule_mode`, con la ventana de 1280 tokens suficiente para estas frases.
- Asistentes en dispositivos con privacidad estricta: al no enviar texto a terceros y verificar el SHA-256 en la descarga, encaja en escenarios donde la frase puede contener informacion personal sensible.
- Enrutamiento de comandos en apps con teclado de voz en ruso o kazajo: cubre tres idiomas con un unico modelo de 270M, util para usuarios de Kazajistan o regiones rusoparlantes.
- Prototipado de clasificadores de intenciones en dispositivos de gama baja: sirve como referencia de como afinar un modelo de 270M con 4 060 ejemplos y convertirlo a int8 LiteRT-LM para inferencia en CPU.
- Validacion de rechazo de comandos: el modelo devuelve que la frase no es un comando, util para filtrar entradas antes de mostrar el resultado de busqueda normal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de evaluacion reportado por el autor es sobre un conjunto reservado de 53 frases reales:

| Metrica | Eluntra commands | Modelo base (functiongemma-270m-it) |
|---|---|---|
| Elementos completamente correctos | 123/136 | no disponible |
| Funcion correcta | 52/53 | no disponible |
| Frases completamente correctas | no disponible | 8/53 |

## Requisitos de hardware

- VRAM: no aplica; el fichero pesa 284 118 752 bytes (int8) y se ejecuta en CPU. No se especifica RAM del dispositivo en la informacion disponible.
- GPU recomendadas: no aplica; el autor indica ejecucion con LiteRT-LM 0.20.1 en CPU.
- Compatibilidad con GPU de consumo: el modelo esta pensado para telefonos Android, no para GPU de escritorio.
- Opciones de despliegue: LiteRT-LM 0.20.1 (runtime indicado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan cifras de latencia ni tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Eluntra commands | 270M | 1280 tokens (KV) | ru, kk, en | Gemma | LiteRT-LM | Fine-tune de functiongemma-270m-it para 4 funciones en Android |
| google/functiongemma-270m-it | 270M | no disponible | no disponible | Gemma | no disponible | Modelo base; 8/53 frases correctas segun la model card de Eluntra |
| Alternativas de funcion calling del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- Dominio muy acotado: solo reconoce cuatro funciones (`remind`, `add_note`, `switch_mode`, `schedule_mode`) y la clase de rechazo; fuera de ese contrato puede devolver resultados incorrectos.
- Evaluacion limitada: el conjunto reservado tiene solo 53 frases, por lo que las cifras (123/136 y 52/53) tienen alta incertidumbre estadistica.
- Idiomas cubiertos: solo ruso, kazajo e ingles; no hay evidencia de rendimiento en castellano.
- Alucinacion: como todo modelo generativo, puede producir llamadas o argumentos plausibles pero incorrectos; conviene validar argumentos en la aplicacion.
- Licencia: es un derivado de Gemma sujeto a Gemma Terms of Use y Gemma Prohibited Use Policy; el uso comercial debe comprobarse contra esos terminos.
- Integracion: depende de LiteRT-LM 0.20.1 y del formato `.litertlm`; no hay pesos safetensors ni GGUF disponibles en la informacion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Contexto corto: 1280 tokens de cache KV limita entradas largas; el modelo esta disenado para frases cortas.

## Enlaces

- Hugging Face: https://huggingface.co/Eluntra/commands
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
