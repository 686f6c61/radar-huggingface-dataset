# Me-Daniel/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash-GGUF es una cuantizacion GGUF de terceros del modelo Hy4.1-flash de Tencent, un modelo MoE de 218.938.353.741 parametros orientado a agentes, programacion e imagenes. El autor del espacio (Me-Daniel) publica dos ficheros de pesos: uno de 72 GB y otro de 64,5 GB, pensados para equipos consumer de gran memoria (un Mac de 96 GB o un PC con 16-24 GB de VRAM y 64 GB de RAM). El repositorio ocupa 173,8 GB y la libreria de inferencia es llama.cpp (GGUF).

La arquitectura subyacente tiene 41 capas con 512 expertos por capa y 16 expertos activos por token; una tabla de conocimiento adicional, Engram, ocupa 35,6 GB y se lee de SSD mientras el modelo se ejecuta. La cuantizacion se aparta de los IQ3_XXS habituales: en todos los expertos salvo dos, las matrices `gate` y `up` se volvieron a cuantizar desde los pesos originales de Tencent buscando los codigos de 3 bits que mejor reproducen la salida del experto en entradas reales.

Es relevante ahora porque permite ejecutar un modelo base de mas de 200.000 millones de parametros en hardware consumer de 64-96 GB, con una degradacion medida respecto a la version de 8 bits del 29% en divergencia KL media y con un 83-84,5% de tareas resueltas en la Berkeley Function Calling Leaderboard. La model card advierte de que las pruebas se hicieron en NVIDIA H100 bajo Linux y de que no hay mediciones de velocidad reportadas en Mac de 96 GB ni en PCs de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (41 capas, 512 expertos por capa, 16 activos por token), con modulo de vision y tabla de conocimiento Engram externa en SSD |
| Parametros totales | 218.938.353.741 (pesos completos, metadatos del Hub) |
| Parametros activos | 16 de 512 expertos por capa (cifra de parametros activos no disponible) |
| Longitud de contexto | 32.768 tokens (ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | GGUF IQ3/IQ4 en expertos (aprox. 3 bits, matrices `down` aprox. 4 bits en el fichero de 72 GB); red principal en 8 bits o mas; imatrix; dos variantes: `72G` y `64.5G` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Tencent Hy License 1.0 (Apache 2.0 con terminos adicionales para grandes empresas que ofrecen el modelo como servicio) |
| Formato de pesos | GGUF (llama.cpp, build b13681 o superior); vision en mmproj |

## Arquitectura y entrenamiento

Modelo base de Tencent de tipo Mixture of Experts: 41 capas, 512 expertos por capa y 16 expertos activos por token, lo que da 20.992 expertos en total. El modulo de vision permite entrada image-text-to-text. Ademas incorpora Engram, una tabla de conocimiento de 35,6 GB almacenada en SSD que se consulta en tiempo de inferencia. Tencent incluye un modelo draft (DFly2.1) para decodificacion especulativa, pero no esta incluido en esta cuantizacion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El proceso de cuantizacion parte de los GGUF de Xylolabs: la mayor parte de la red permanece a 8 bits o mas, mientras que los expertos, que concentran el tamano, se cuantizan a unos 3 bits (y hasta 4 en las matrices `down` del fichero de 72 GB). La innovacion principal es una segunda ronda de cuantizacion de las matrices `gate` y `up` de los expertos, desde los pesos originales de Tencent, mediante una busqueda por experto de los codigos de 3 bits que mejor reproducen la salida sobre entradas reales. El resultado es un GGUF estandar, ejecutable en llama.cpp sin cambios. En el fichero `64.5G`, dos de los 20.992 expertos no pasan por esta segunda ronda.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto, desactivable mediante `--chat-template-kwargs '{"reasoning_effort": "no_think"}'`.
- Programacion y uso de herramientas: soporte de tool calling y function calling; 84,5% de exito en 200 tareas de la Berkeley Function Calling Leaderboard con el fichero `72G` (83,0% con `64.5G`, 85,0% con la version de 8 bits).
- Capacidades de agente y razonamiento multi-paso (aunque las pruebas de tool calling realizadas cubren un solo turno).
- Entrada de imagenes (image-text-to-text) mediante el modulo de vision mmproj; puede desactivarse con `--no-mmproj` para uso solo de texto.
- Multilingue limitado a ingles y chino.
- Tabla de conocimiento Engram externa para recuperacion de conocimiento durante la inferencia.
- Decodificacion especulativa NO incluida (DFly2.1 omitido).

## Casos de uso

- Atender agentes con tool calling en produccion: el modelo resuelve el 83-84,5% de las 200 tareas BFCL evaluadas, lo que lo hace adecuado para agentes de API que necesitan decidir que funcion invocar y con que argumentos, con modo de pensamiento opcional para reducir latencia.
- Asistentes de programacion en local: con 32K tokens de contexto y entrada de imagenes, puede revisar capturas de errores, ficheros de codigo y ejecutar llamadas a herramientas de edicion en un IDE, sin depender de la nube.
- Procesamiento de imagenes y documentos visuales: la pipeline image-text-to-text permite extraer datos de capturas, diagramas o formularios y combinarlos con texto generado o llamadas a funciones.
- Razonamiento matematico y cientifico con baja degradacion por cuantizacion: la divergencia KL frente a Q8_0 es de 0,011 en matematicas y 0,051 en ciencia para el fichero `64.5G`, lo que lo hace util en entornos de analisis tecnico donde importa la fidelidad numerica.
- Despliegue en estaciones de trabajo Apple Silicon de 96 GB o en PCs con 16-24 GB de GPU y 64 GB de RAM: permite ejecutar un modelo de 219.000 millones de parametros sin servidor GPU dedicado, con la tabla Engram en SSD (36 GB).
- Evaluacion de agentes en investigacion: sirve como referencia cuantizada reproducible para comparar metodologias de cuantizacion MoE, gracias a los tests de KL y BFCL publicados con intervalos de confianza.
- Atencion al cliente con conocimiento recuperado: la tabla Engram y los 32K de contexto permiten mantener conversaciones relacionadas con documentacion extensa, aunque la ventaja frente a IQ3_XXS se reduce al 14% en contextos largos (frente al 28% general).

## Benchmarks y rendimiento

Evaluacion de tool calling sobre 200 tareas de la Berkeley Function Calling Leaderboard:

| Tareas resueltas | 8-bit | `72G` | `64.5G` |
|---|---:|---:|---:|
| Con pensamiento | 85,0% | 84,5% | 83,0% |
| Sin pensamiento | 85,5% | 88,0% | 84,0% |

Divergencia KL media frente a Q8_0 (mas bajo es mejor), en 100 respuestas generadas por la version de 8 bits a temperatura 0,9:

| Dominio | `72G` | `64.5G` | IQ3_XXS (Xylolabs) |
|---|---:|---:|---:|
| Herramientas | 0,008 | 0,014 | 0,022 |
| Codigo | 0,019 | 0,027 | 0,037 |
| Ciencia | 0,034 | 0,051 | 0,069 |
| Matematicas | 0,007 | 0,011 | 0,018 |
| Global | 0,020 | 0,029 | 0,041 |
| Memoria GPU | 71,8 GB | 64,5 GB | 64,5 GB |

Resumen comparativo: el fichero `64.5G` diverge un 28% menos que IQ3_XXS del mismo tamano; el `72G` diverge un 52% menos con 7,3 GB mas. En textos largos (8 preguntas tras unos 12.000 tokens de libros de dominio publico) las ventajas son del 42% (`72G`) y del 14% (`64.5G`) respectivamente.

No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: 74 GB de memoría combinada GPU+RAM para el fichero `72G` con 32K de contexto e imagenes en un Mac de 96 GB o en un PC con 24 GB de VRAM y 64 GB de RAM (un Mac de 96 GB asigna unos 77 GB a la GPU por defecto).
- Fichero `64.5G`: unos 67 GB GPU+RAM con 16 GB de VRAM y 64 GB de RAM; la model card advierte de que es un ajuste tenso y recomienda cerrar otros programas.
- Un Mac de 64 GB no puede cargar ninguno de los dos ficheros.
- La tabla Engram necesita 36 GB adicionales en SSD y se lee durante la ejecucion.
- GPUs recomendadas: NVIDIA H100 (entorno de prueba con llama.cpp bajo Linux). No hay datos de rendimiento en Mac de 96 GB ni en PCs de 64 GB.
- Despliegue: llama.cpp (servidor `llama-server`), build b13681 o posterior; comando de ejemplo: `llama-server -hf Me-Daniel/Hy4.1-flash-GGUF:72G -c 32768 --jinja --temp 0.9 --top-p 1.0`. Para texto solo, anadir `--no-mmproj`.
- Latencia y throughput: no disponibles; la model card indica que no se han medido en los equipos objetivo (Mac de 96 GB y PC de 64 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Me-Daniel/Hy4.1-flash-GGUF (`72G`) | 218,9 B (MoE) | 32K | GGUF, KL global 0,020 | BFCL 84,5% (84,0% sin think) | Tencent Hy License 1.0 |
| Me-Daniel/Hy4.1-flash-GGUF (`64.5G`) | 218,9 B (MoE) | 32K | GGUF, KL global 0,029 | BFCL 83,0% (84,0% sin think) | Tencent Hy License 1.0 |
| Xylolabs/Hy4.1-flash-GGUF (Q8_0) | 218,9 B (MoE) | 32K | GGUF 8 bits | BFCL 85,0% (85,5% sin think), referencia KL | Tencent Hy License 1.0 |
| Xylolabs/Hy4.1-flash-GGUF (IQ3_XXS) | 218,9 B (MoE) | 32K | GGUF IQ3_XXS, 64,5 GB | KL global 0,041 (28% peor que `64.5G`) | Tencent Hy License 1.0 |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no disponibles; la model card no documenta sesgos conocidos.
- Riesgo de alucinacion: no cuantificado de forma especifica; las pruebas miden divergencia KL frente a Q8_0, no fidelidad factual.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Contexto: 32K tokens en el ejemplo de ejecucion; el comportamiento en contextos mas largos no se detalla.
- Licencia: Tencent Hy License 1.0 impone terminos adicionales para grandes empresas que ofrezcan el modelo como servicio; es una version comunitaria no revisada por Tencent.
- Pruebas de tool calling limitadas a un solo turno, no a ejecuciones largas de agentes.
- La ventaja frente a IQ3_XXS cae del 28% al 14% en textos largos para el fichero `64.5G`.
- No se incluye el modelo draft DFly2.1 de Tencent para decodificacion especulativa, por lo que se pierde esa aceleracion.
- Rendimiento no medido en los equipos objetivo (Mac de 96 GB y PC de 64 GB con 16-24 GB de VRAM): las cifras provienen de H100 bajo Linux.
- El fichero `64.5G` deja un margen de memoria muy ajustado en PC de 16 GB de VRAM y 64 GB de RAM.
- La tabla Engram requiere 36 GB en SSD, lo que anade requisitos de almacenamiento y E/S.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- GGUF de referencia (Xylolabs): https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Licencia: https://huggingface.co/Me-Daniel/Hy4.1-flash-GGUF/blob/main/LICENSE
- NOTICE (cambios de la cuantizacion): https://huggingface.co/Me-Daniel/Hy4.1-flash-GGUF/blob/main/NOTICE
- Release de llama.cpp b13681: https://github.com/ggml-org/llama.cpp/releases/tag/b13681
