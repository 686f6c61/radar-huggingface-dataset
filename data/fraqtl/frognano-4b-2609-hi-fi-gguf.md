# fraQtl/FrogNano-4B-2609-Hi-Fi-GGUF

## Resumen

FrogNano-4B-2609-Hi-Fi-GGUF es una cuantización de 4 bits del modelo base microsoft/FrogNano-4B-2609, publicada por el usuario fraQtl. No se trata de un modelo original, sino de un fichero GGUF de 2,73 GB pensado para ejecutarse en llama.cpp estándar y en dispositivos con NPU Hexagon de Qualcomm. El autor presenta esta build como una alternativa de igual tamano a la cuantización Q4_K_M de bartowski, con menor divergencia KL respecto al modelo original bf16.

La propuesta tecnica se centra en la fidelidad de la cuantización: aplica redondeo GPTQ ponderado por Hessiano dentro de los bloques Q4_K, Q5_K y Q6_K nativos de llama.cpp, y reasigna siete tensores críticos a Q5_K sin superar el presupuesto de bytes de Q4_K_M. Segun las mediciones del autor, esto reduce la KL de tarea (instrucciones y tool calling) un 20,3 % y la KL general (conocimiento y razonamiento) un 6,5 % frente al Q4_K_M de referencia.

El modelo base FrogNano-4B-2609, de Microsoft, cuenta con 4.205.751.296 parametros y esta orientado a generacion de texto conversacional. Esta ficha cubre la build cuantizada de fraQtl; los detalles de entrenamiento, arquitectura interna y capacidades del modelo original no se detallan en la informacion disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | 4.205.751.296 (4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (build principal), con 7 tensores elevados a Q5_K y tensores Q6_K; el autor compara tambien Q4_K_M, IQ4_NL, Q4_K_S y Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico fichero: FrogNano-4B-2609-fraQtl-Q4_K.gguf, 2.727.809.824 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base microsoft/FrogNano-4B-2609 (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, uso de RLHF o DPO). Lo unico confirmado es que se trata de un modelo de generacion de texto con 4,2 mil millones de parametros y que el fichero cuantizado conserva el formato de bloques de llama.cpp.

El trabajo tecnico de esta build se centra en el proceso de cuantizacion. El autor aplica redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022) escrito dentro de los bloques Q4_K, Q5_K y Q6_K de llama.cpp, reutilizando las escalas y minimos por bloque de llama-quantize junto con estadisticas y una importance matrix propias. Ademas, mide el coste de compresion por tensor y eleva los siete tensores mas costosos a Q5_K dentro del presupuesto de bytes de Q4_K_M. Tambien elimina el bloque de prediccion del siguiente token (MTP), que llama.cpp no ejecuta, lo que reduce el tamano de descarga un 2,5 % respecto al Q4_K_M de bartowski. El desglose de mejoras que reporta el autor, frente a Q4_K_M, es: redondeo en tensores Q4_K, −15,3 % en tarea y −0,2 % en general; mas redondeo en Q6_K, −17,6 % y −3,1 %; mas siete tensores en Q5_K, −20,3 % y −6,5 %.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como text-generation y conversational.
- Seguimiento de instrucciones: evaluado con IFEval en el conjunto de 500 preguntas del autor.
- Razonamiento matematico basico: evaluado con GSM8K en el mismo conjunto.
- Tool calling / function calling: la metrica de "tarea" del autor agrupa instrucciones y tool calling.
- Ejecucion en llama.cpp estandar: compatible con llama-cli y el runtime oficial sin modificaciones.
- Compatibilidad con backend Hexagon NPU: el autor afirma que todos los tipos de tensor de esta build estan soportados por el backend Snapdragon Hexagon, aunque no se ha ejecutado un benchmark en dispositivo.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card menciona que las respuestas se midieron con "thinking off", lo que sugiere soporte de etiquetas think en el modelo base, pero no se detalla su funcionamiento.
- Vision, audio u otras modalidades: no disponible (modelo de texto).

## Casos de uso

- Asistente conversacional en local: el fichero de 2,73 GB cabe en equipos de consumo y puede ejecutarse con llama-cli o llama.cpp para conversaciones multi-turno sin conexion, manteniendo una fidelidad alta respecto al modelo original bf16.
- Tool calling en agentes ligeros: al conservar mejor el comportamiento de instrucciones y llamadas a funciones (KL de tarea 0,01853), es adecuado para pipelines de agentes que necesiten invocar APIs con esquemas JSON en entornos con recursos limitados.
- Inferencia en dispositivos Snapdragon con NPU Hexagon: el autor indica soporte de todos los tipos de tensor en el backend Hexagon, lo que lo hace candidato para prototipos en moviles o portatiles ARM con NPU Qualcomm, aunque sin benchmark en dispositivo publicado.
- Razonamiento matematico de nivel escolar: con 229/250 en GSM8K en el conjunto del autor, sirve para tutoria o resolucion de problemas aritmeticos en aplicaciones educativas embebidas.
- Despliegue en CI/CD o entornos de pruebas: al ser un unico GGUF compatible con llama.cpp estandar, se puede integrar en tests automatizados de generacion de texto o en pipelines de evaluacion de prompts sin infraestructura GPU dedicada.
- Prototipado rapido de aplicaciones de texto: su tamano reducido y licencia MIT permiten usarlo como modelo de referencia en demos, cuadernos y entornos de desarrollo con poca VRAM.
- Sustitucion de cuantizaciones Q4_K_M en produccion: para quienes ya usan el Q4_K_M de bartowski, esta build ofrece el mismo tamano con menor KL declarada, lo que simplifica la migracion sin cambiar el runtime.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre 500 preguntas fijas, decodificacion greedy, thinking off, llama.cpp b12079 y una GPU por fichero. Comparan unicamente las dos builds de 4 bits; el modelo bf16 original no se ejecuto en ese conjunto.

| Metrica | Q4_K_M (bartowski) | Hi-Fi Q4_K (esta build) |
|---|---|---|
| GSM8K /250 | 229 | 229 |
| IFEval /250 | 190 | 191 |
| KL de tarea (menor es mejor) | 0,02327 | 0,01853 |
| KL general (menor es mejor) | 0,01404 | 0,01313 |
| Bytes (evaluados) | 2.729.642.880 | 2.727.809.824 |

Comparativa de KL dentro del mismo repositorio de referencia:

| Fichero | Bytes (evaluados) | KL tarea | KL general |
|---|---|---|---|
| Hi-Fi Q4_K (esta build) | 2.727.809.824 | 0,01853 | 0,01313 |
| Q4_K_M | 2.729.642.880 | 0,02327 | 0,01404 |
| IQ4_NL | 2.719.177.600 | 0,02573 | 0,01761 |
| Q4_K_S | 2.547.780.480 | 0,02802 | 0,01711 |
| Q4_0 | 2.647.856.000 | 0,04949 | 0,02928 |

El autor reporta que la diferencia frente a Q4_K_M es de −20,3 % [−27,4; −11,8] en KL de tarea y −6,5 % [−11,5; −1,9] en KL general, con intervalos del 95 % por bootstrap pareado (2.000 remuestreos) sobre 144 ventanas de texto congeladas. En las 500 preguntas, las diferencias en aciertos entre ambos ficheros no son significativas (p = 1,00 en GSM8K e IFEval). No se han publicado resultados de benchmarks del modelo base bf16 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 2,73 GB; con overhead de contexto y runtime, se puede estimar un uso de VRAM en torno a 3-4 GB en funcion de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para carga completa; el autor indica que las mediciones se hicieron con una GPU por fichero, sin especificar el modelo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo, RTX 3050, RTX 4060, RTX 4090) y en GPUs integradas con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp estandar (probado con b12079), llama-cli, y por extension del formato GGUF, otros frontends compatibles como Ollama o llama-cpp-python; no se mencionan vLLM ni TGI.
- Backend NPU: soporte declarado para Snapdragon Hexagon, sin benchmark en dispositivo publicado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| FrogNano-4B-2609 Hi-Fi Q4_K (esta build) | 4,2 mil millones | no disponible | Q4_K con 7 tensores Q5_K | MIT | GGUF | KL de tarea 0,01853; 2,73 GB |
| FrogNano-4B-2609 Q4_K_M (bartowski) | 4,2 mil millones | no disponible | Q4_K_M | MIT (heredada del base) | GGUF | KL de tarea 0,02327; 2,73 GB evaluados, 2,80 GB descargados |
| FrogNano-4B-2609 IQ4_NL (bartowski) | 4,2 mil millones | no disponible | IQ4_NL | MIT (heredada del base) | GGUF | KL de tarea 0,02573; 2,72 GB |
| FrogNano-4B-2609 Q4_K_S (bartowski) | 4,2 mil millones | no disponible | Q4_K_S | MIT (heredada del base) | GGUF | KL de tarea 0,02802; 2,55 GB |

No se dispone de datos para comparar con modelos de otros autores o familias de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de KL se basa en 144 ventanas de un unico build y mide cercania al modelo original, no precision en tareas; el propio autor lo advierte.
- Las comparaciones de aciertos en GSM8K e IFEval se hicieron solo entre las dos builds de 4 bits; el modelo bf16 original no se ejecuto en ese conjunto.
- No se midieron otras builds comunitarias del mismo tamano (por ejemplo, mradermacher i1 o roman220220 imatrix Q4_K_M), por lo que la ventaja frente a ellas no esta verificada.
- El soporte en NPU Hexagon es declarativo; no se ha ejecutado un benchmark en dispositivo.
- Los datos de calibracion, la importance matrix y la tabla de coste por tensor no se publican, lo que limita la reproducibilidad del proceso.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/FrogNano-4B-2609 antes de desplegarlo en produccion.
- El modelo es unicamente de texto; no soporta vision ni audio.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/fraQtl/FrogNano-4B-2609-Hi-Fi-GGUF
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- Repositorio de referencia Q4_K_M de bartowski: https://huggingface.co/bartowski/FrogNano-4B-2609-GGUF
- Perfil del autor: https://huggingface.co/fraQtl
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper de GPTQ (Frantar et al., 2022): https://arxiv.org/abs/2210.17323
