# alessandrosester/functiongemma-home-control

## Resumen
FunctionGemma Home Control es un derivado especializado en function calling para domotica del modelo Google FunctionGemma 270M IT. Lo publica Alessandro Sester como adaptacion independiente que fusiona un adaptador LoRA propio (version 1.0.02) sobre la revision base `39eccb091651513a5dfb56892d3714c1b5b8276c` y lo convierte a LiteRT-LM en INT8 dinamico.

El modelo resuelve un problema acotado: interpretar consultas de solo lectura en italiano, ingles, frances, espanol y aleman contra un esquema de herramientas restringido que proporciona la aplicacion anfitriona. Con 270 millones de parametros y una ventana de 1024 tokens, esta disenado para inferencia local en CPU, no para chat general ni para analisis de imagen.

Su relevancia actual es practica: demuestra que un modelo de menos de 300 M de parametros, cuantizado a 8 bits y empaquetado en un artefacto de 284.131.328 bytes (unos 0,3 GB), puede ejecutar seleccion de herramientas en un dispositivo domestico sin GPU, siempre que la aplicacion valide nombres de herramienta, argumentos y permisos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Google FunctionGemma 270M IT (no se detalla la configuracion interna en la informacion disponible) |
| Parametros totales | 270 M (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (runtime LiteRT-LM 0.20.1) |
| Tipos de cuantizacion | INT8 dinamico (conversion LiteRT-Torch 0.11.1 y LiteRT-LM Builder 0.21.0); adaptador fusionado en FP32 antes de cuantizar |
| Idiomas soportados | Italiano, ingles, frances, espanol y aleman |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento
El artefacto parte de Google FunctionGemma 270M IT, un modelo transformer pequeno orientado a function calling. Sobre esa base se aplico un adaptador LoRA de domotica (Home Control 1.0.02) que se fusiono en precision FP32 y se convirtio despues a INT8 dinamico para el runtime LiteRT-LM. No se realizo entrenamiento nuevo durante la conversion: la informacion disponible indica explicitamente que no hubo training adicional en esta fase.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. Lo que si se documenta es el proceso de evaluacion: conjuntos sinteticos multilingues independientes comparando la base, el adaptador 1.0.02 y el adaptador 1.0.04, con un registro de herramientas acotado (scoped tool registry) propio de Home Control. Tampoco se distribuyen los archivos de entrenamiento ni los datasets originales.

## Capacidades
- Seleccion de herramientas (tool calling) de solo lectura contra un esquema restringido proporcionado por la aplicacion.
- Comprension de consultas en italiano, ingles, frances, espanol y aleman.
- Generacion de llamadas con nombre de herramienta y argumentos en formato estructurado.
- Razonamiento de un solo paso orientado a elegir la herramienta correcta; no se documenta razonamiento multi-paso ni modo de pensamiento.
- Capacidad multilingue limitada a los cinco idiomas listados.
- No incluye vision, audio ni chat general: la model card indica expresamente que no realiza analisis de imagen ni conversacion abierta.
- No se documenta soporte de agentes autonomos ni ejecucion de herramientas: durante la evaluacion no se ejecuto ninguna herramienta.

## Casos de uso
- Consulta de estado de dispositivos del hogar: el modelo traduce una pregunta como "esta encendida la luz del salon" a una llamada de lectura sobre la herramienta correspondiente, con 1024 tokens de contexto suficientes para el historial breve de la sesion.
- Asistente de voz o texto en tablet Android: al ser un artefacto INT8 de 0,3 GB ejecutable en CPU con LiteRT-LM, encaja en un dispositivo domestico sin GPU dedicada, siempre que la aplicacion valide las llamadas.
- Panel de control multilingue: un mismo binario atiende usuarios que preguntan en espanol, frances, aleman, italiano o ingles, reduciendo el numero de modelos desplegados.
- Enrutado de intenciones en un broker de domotica: el modelo actua como primera capa que decide que herramienta de lectura invocar y con que argumentos, antes de que la logica de negocio consulte el estado real.
- Filtrado de peticiones no validas: en las pruebas se midio la tasa de falsos positivos en casos negativos (cero en el conjunto de aceptacion de 20 casos), lo que permite descartar solicitudes fuera de dominio antes de tocar el hardware.
- Integracion en aplicaciones con esquema de herramientas acotado: util cuando el conjunto de funciones es pequeno y estable y se puede declarar por aplicacion, que es el escenario para el que se diseno el adaptador.
- Prototipado de interfaces de lenguaje natural para dispositivos: permite validar flujos de consulta en local antes de invertir en modelos mayores.

## Benchmarks y rendimiento
Los datos disponibles provienen de evaluaciones internas del autor con conjuntos sinteticos y un registro de herramientas acotado, no de benchmarks publicos estandar.

| Conjunto de evaluacion | Base | Adaptador 1.0.02 | Adaptador 1.0.04 |
|---|---|---|---|
| Suite de 35 casos | 26/35 | 33/35 | 32/35 |
| Suite de aceptacion post-conversion (20 casos) | no disponible | 19/20 (93,33 % en 15 casos positivos, sin llamadas invalidas ni falsos positivos en 5 negativos) | no disponible |

Notas de la evaluacion: en CPU de Mac, la version INT8 devolvio inicialmente 33/35 con una llamada invalida; tras mejoras de enrutado lexico en espanol y aleman, la misma suite alcanzo 35/35. El unico fallo de la suite de aceptacion de 20 casos fue un dispositivo omitido en una consulta de lectura en frances con dos dispositivos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks equivalentes en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: el artefacto pesa 284.131.328 bytes (unos 0,3 GB) en INT8, por lo que la huella de pesos ronda los 300 MB; el consumo total depende del runtime LiteRT-LM y del contexto de 1024 tokens.
- GPU recomendadas: no se requieren; el runtime documentado es LiteRT-LM 0.20.1 en CPU.
- Cabe en GPU de consumo: no aplica como requisito; el objetivo declarado es inferencia local en CPU.
- Opciones de despliegue: LiteRT-LM 0.20.1 (runtime documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.litertlm` no es directamente compatible con ellos.
- Latencia y throughput: no disponibles. La model card indica que la cualificacion en tablet Android fisica, la latencia y el uso de recursos quedan pendientes de verificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FunctionGemma Home Control (este) | 270 M | 1024 tokens | Function calling de solo lectura para domotica, 5 idiomas, INT8 LiteRT-LM | Gemma Terms of Use | Hugging Face, 9 descargas, 0 likes |
| Google FunctionGemma 270M IT (base) | 270 M | no disponible en la informacion | Function calling generalista en italiano | Gemma Terms of Use | Hugging Face (modelo base referenciado) |
| Adaptador Home Control 1.0.04 | 270 M | 1024 tokens (mismo runtime) | Variante posterior del adaptador; 32/35 en la suite de 35 casos frente a 33/35 de 1.0.02 | Gemma Terms of Use | No se distribuye como artefacto en este repositorio |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Puede emitir llamadas a herramientas incorrectas o incompletas; la aplicacion debe validar nombres, esquema de argumentos, usuario, permisos del hogar y la relacion entre la peticion y las llamadas propuestas.
- Los resultados de evaluacion miden el modelo junto con el acotado de herramientas de produccion y no son generalizables a esquemas de herramientas arbitrarios.
- No es un modelo de chat general ni de analisis de imagen; su uso esta limitado a seleccion de herramientas basada en texto.
- No debe emplearse para comandos fisicos autonomos, control de hardware critico para la seguridad ni otros usos prohibidos por la Gemma Prohibited Use Policy.
- Ventana de contexto de solo 1024 tokens, insuficiente para conversaciones largas o historiales extensos.
- Cobertura linguistica limitada a cinco idiomas; el resto no esta soportado.
- La evaluacion se hizo con conjuntos sinteticos y sin ejecutar herramientas; el rendimiento real en dispositivo Android fisico, latencia y consumo de recursos no estan verificados.
- Restricciones de licencia: el uso y la redistribucion exigen cumplir la seccion 3.2 de los Gemma Terms of Use y la politica de usos prohibidos incorporada.
- El repositorio solo distribuye el modelo convertido, la documentacion y la licencia; no incluye archivos de entrenamiento ni datasets.
- El modelo es un derivado independiente; Google FunctionGemma es el modelo original y sus autores reciben atribucion.

## Enlaces
- Hugging Face: https://huggingface.co/alessandrosester/functiongemma-home-control
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Licencia (LICENSE.md): https://huggingface.co/alessandrosester/functiongemma-home-control/blob/main/LICENSE.md
- Politica de usos prohibidos (prohibited-use.md): https://huggingface.co/alessandrosester/functiongemma-home-control/blob/main/prohibited-use.md
- Aviso legal (NOTICE): https://huggingface.co/alessandrosester/functiongemma-home-control/blob/main/NOTICE
- Artefacto INT8: https://huggingface.co/alessandrosester/functiongemma-home-control/blob/main/functiongemma-home-control-1.0.02-int8.litertlm
