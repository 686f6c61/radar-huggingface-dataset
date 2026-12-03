# fraQtl/Qwen3.5-2B-NPU-GGUF

## Resumen

Qwen3.5-2B-NPU-GGUF es una cuantización Q4_0 del modelo base Qwen/Qwen3.5-2B, publicada por el usuario fraQtl y optimizada específicamente para el backend Hexagon de llama.cpp, lo que permite ejecutar la inferencia sobre la NPU (unidad de procesamiento neuronal) de los SoC Snapdragon de Qualcomm. El modelo resuelve el problema de desplegar un LLM de 1.880 millones de parámetros en hardware móvil de bajo consumo, manteniendo al mismo tiempo una fidelidad alta respecto al modelo original en tareas de razonamiento y uso de herramientas.

La relevancia de esta ficha reside en que el autor no se limita a aplicar una cuantización estándar, sino que introduce una corrección de escalas ponderada por la matriz Hessiana (GPTQ rounding) y una corrección de escala orientada al modelo original, todo ello empaquetado en exactamente los mismos bytes y tipos de tensor que el fichero de referencia de unsloth. El resultado, medido sobre las 12.032 preguntas de MMLU-Pro y las 2.251 indicaciones de BFCL v4 live, es una mayor cercanía al modelo bf16 original que la cuantización Q4_0 convencional.

El modelo es de tipo texto, con licencia Apache 2.0, y está pensado para escenarios de despliegue en dispositivo (edge), no para servidores de alto rendimiento. Su tamaño de fichero (1,2 GB) y su naturaleza cuantizada lo hacen adecuado para aplicaciones móviles, asistentes locales y prototipos que requieran privacidad de datos sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 1.881.825.088 (1,88 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del fichero | 1.214.873.792 bytes (1,2 GB) |
| Modelo base | Qwen/Qwen3.5-2B |
| Backend objetivo | Hexagon NPU (llama.cpp Hexagon backend); tambien CPU/GPU |
| sha256 del fichero | 74e137217d9960a5f14b33ffe8290a852380d1ed49548f860c1fa8bd9807ccaa |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3.5-2B en la documentacion proporcionada; la model card de esta cuantizacion se centra en el proceso de cuantizacion, no en la arquitectura del transformer subyacente. Se trata de un modelo de texto (la model card indica explicitamente "Text model only"), con 1.880 millones de parametros totales.

El proceso de cuantizacion aplicado por fraQtl consta de tres pasos documentados. Primero, se emplea redondeo GPTQ ponderado por la matriz Hessiana (Frantar et al., 2022) en lugar del redondeo al vecino mas cercano, usando una matriz de importancia derivada de una mezcla de calibracion de conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat propia de Qwen. Segundo, todos los tensores se fijan al mapa de tipos Q4_0 de unsloth, garantizando que todos los tipos sean compatibles con Hexagon. Tercero, se aplica una correccion de escala hacia el modelo original, plegada en las escalas almacenadas sin alterar el numero de bytes ni los tipos. El resultado es un fichero con exactamente 64 bytes menos que el de unsloth, lo que evidencia que la mejora no proviene de un mayor presupuesto de almacenamiento.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado sobre MMLU-Pro).
- Uso de herramientas y function calling (evaluado sobre BFCL v4 live, con 2.251 indicaciones).
- Capacidad de decidir cuando no invocar una herramienta (refusals), medida en BFCL v4.
- Modo de razonamiento desactivable: las evaluaciones se realizaron con "thinking off"; la model card menciona etiquetas think en el modelo base.
- Ejecucion sobre NPU Hexagon de Snapdragon mediante el backend de llama.cpp, ademas de CPU y GPU.
- Modelo exclusivamente de texto: no se documentan capacidades de vision ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes locales en dispositivos moviles: al ejecutarse sobre la NPU Hexagon de Snapdragon, el modelo permite inferencia en el propio telefono sin enviar datos a la nube, lo que resulta adecuado para aplicaciones de privacidad sensible como diarios personales o gestion de salud.
- Automatizacion de atencion al cliente en el borde: con soporte de conversacion multi-turno y uso de herramientas, puede gestionar consultas y decidir cuando escalar a un humano o invocar una API, reduciendo costes de backend.
- Agentes de llamada a funciones en aplicaciones moviles: su rendimiento en BFCL v4 (1.546 puntos totales, 927 llamadas correctas de 1.351) lo hace viable para integrar acciones como reservas, consultas de estado o envio de mensajes dentro de una app.
- Prototipado rapido de pipelines de IA generativa: al ser un GGUF compatible con llama.cpp, se puede desplegar con Ollama o llama.cpp en portatiles y estaciones de trabajo sin GPU dedicada, acelerando la validacion de ideas antes de escalar a modelos mayores.
- Evaluacion de cuantizaciones y reproducibilidad: investigadores que comparan tecnicas de cuantizacion pueden usar este fichero como referencia de Q4_0 corregido frente al Q4_0 estandar de unsloth, con metricas publicadas y hash verificable.
- Sistemas empotrados y robótica de bajo consumo: el tamano de 1,2 GB y la compatibilidad con CPU/GPU/NPU permiten integrarlo en dispositivos con memoria limitada para tareas de clasificacion, extraccion de entidades o generacion de respuestas breves.
- Educacion y demos offline: al no requerir conexion, sirve para demostraciones de LLM en ferias, aulas o entornos sin red, con un coste de hardware minimo.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y comparan el fichero de fraQtl con el modelo bf16 original y con la cuantizacion Q4_0 de unsloth.

MMLU-Pro (12.032 preguntas, thinking off, respuesta por primera letra):

| Fichero | Bytes | Respuestas cambiadas vs original | Respuestas correctas rotas | Correctas |
|---|---|---|---|---|
| Original bf16 (Qwen/Qwen3.5-2B) | — | — | — | 3.633 |
| unsloth Q4_0 | 1.214.873.856 | 4.315 | 871 | 3.391 |
| fraQtl NPU Q4_0 (este repo) | 1.214.873.792 | 3.663 | 752 | 3.401 |

BFCL v4 live (2.251 indicaciones, greedy, thinking off):

| Fichero | Total | Llamadas correctas /1.351 | Sabe no llamar /884 | Rotas vs original |
|---|---|---|---|---|
| Original bf16 | 1.577 | 955 | 608 | — |
| unsloth Q4_0 | 1.532 | 917 | 601 | 139 |
| fraQtl NPU Q4_0 (este repo) | 1.546 | 927 | 605 | 115 |

Comparacion pareada frente a unsloth Q4_0: respuestas cambiadas 1.322 solo-nuestras frente a 1.974 solo-suyas (McNemar exacto p = 5,5 × 10⁻³⁰; en la mitad de identificadores pares, 636 frente a 1.028, p = 6 × 10⁻²²); respuestas correctas rotas 266 frente a 385 (p = 3,5 × 10⁻⁶); correctas 697 frente a 687 (sin diferencia significativa). En BFCL v4, las diferencias pareadas frente a unsloth (total +14, llamadas +10, rechazos +4) no son significativas segun el autor, aunque el limite inferior unilateral del 95 % para los rechazos no alcanza el margen de guarda de −12,0 filas por 0,4 filas. No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para los pesos en Q4_0, mas overhead de contexto y cache KV; con contexto moderado, cabe holgadamente en 2-3 GB de memoria.
- GPU recomendadas: no se especifican en la model card; al ser un GGUF de 1,2 GB, cualquier GPU con 4 GB o mas puede ejecutarlo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, etc.), asi como en GPUs integradas.
- Opciones de despliegue: llama.cpp (incluido el backend Hexagon para NPU Snapdragon), Ollama, y cualquier runtime compatible con GGUF. El repositorio incluye la etiqueta "endpoints_compatible".
- Latencia y throughput: no disponibles. La model card indica explicitamente que no se ha medido en dispositivo para este tamano ("Not measured on device for this size").
- Hardware objetivo principal: SoC Snapdragon con NPU Hexagon; tambien funciona en CPU y GPU convencionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| fraQtl/Qwen3.5-2B-NPU-GGUF (este) | 1,88 mil millones | no disponible | Q4_0 corregido | Apache 2.0 | Optimizado para NPU Hexagon; MMLU-Pro 3.401 correctas |
| unsloth/Qwen3.5-2B-GGUF | 1,88 mil millones | no disponible | Q4_0 estandar | Apache 2.0 | Referencia de comparacion; MMLU-Pro 3.391 correctas |
| Qwen/Qwen3.5-2B (bf16) | 1,88 mil millones | no disponible | bf16 | Apache 2.0 | Modelo original; MMLU-Pro 3.633 correctas |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de texto: no procesa imagenes, audio ni video.
- Perdida de fidelidad respecto al bf16 original: incluso con la correccion, 3.663 respuestas de MMLU-Pro cambian y 752 respuestas correctas del original se rompen; en produccion esto puede traducirse en errores en tareas sensibles.
- La cuantizacion Q4_0 introduce ruido numerico; para tareas que requieran alta precision (calculo exacto, codigo critico) conviene validar contra el modelo bf16.
- No se ha medido el rendimiento en dispositivo para este tamano, por lo que las cifras de latencia y throughput en NPU Snapdragon son desconocidas.
- Riesgo de alucinacion inherente a los LLM de 1,88 mil millones de parametros; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; la ausencia de esta informacion impide garantizar un rendimiento multilingue adecuado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad del despliegue recae en el integrador.
- El fichero esta vinculado a un unico build y a una unica semilla de evaluacion; no se documenta variabilidad entre builds.
- Dependencia del backend Hexagon de llama.cpp para el maximo rendimiento en NPU; fuera de ese backend, se ejecuta como un GGUF Q4_0 convencional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/Qwen3.5-2B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizacion de referencia (unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- llama.cpp (formato GGUF y backend Hexagon): https://github.com/ggml-org/llama.cpp
- Paper de GPTQ (Frantar et al., 2022): https://arxiv.org/abs/2210.17323
- BFCL (Berkeley Function Calling Leaderboard): https://gorilla.cs.berkeley.edu/leaderboard.html
- MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
