# JannesMitt/Kopernikus-Qwen4-35B-A3B-Mixed-Q3-GGUF

## Resumen

Kopernikus Qwen4 35B-A3B Mixed-Q3 v1 es una publicacion derivada de Qwen4-35B-A3B, el modelo de tipo Mixture-of-Experts de Qwen, pasada por el proceso de "abliteration" de Huihui (que reduce los comportamientos de rechazo) y empaquetada en cuantizacion mixta Q3 para ejecucion local. La autoria del perfil corresponde a JannesMitt (repositorio JMittelbach/kopernikus) y no a Qwen: se trata de un perfil de desarrollo para un arnes local llamado Kopernikus, con dos fragmentos GGUF y dos adaptadores LoRA de rango 16 orientados a codigo y a tareas web.

El cambio tecnico principal frente al punto de partida (los ficheros UD-Q4_K_M de unsloth, ya abliterated) es la recuantizacion de 123 matrices de expertos a Q3_K en el primer fragmento, mientras que el segundo fragmento solo se renombra sin modificar sus bytes. El paquete completo ocupa 28.684.760.096 bytes. El objetivo es comprimir lo suficiente el modelo MoE para caber en hardware de consumo, aceptando una perdida de precision en una fraccion de los expertos, y anadir dos adaptadores entrenados especificamente: uno para codigo (Python, ripgrep, fmt, bats-core y cli) y otro para huecos de identificador en HTML, CSS, JavaScript y SQL.

Su relevancia es acotada: la ficha existe porque documenta un caso practico de recuantizacion selectiva de expertos en un MoE, y porque servira de referencia para quien quiera entender que implicaciones tiene usar adaptadores LoRA sobre GGUF con cargadores genericos. Conviene leerlo como perfil experimental de desarrollo, no como modelo listo para produccion: no hay benchmarks publicados y el autor avisa explicitamente de que las salidas pueden ser incorrectas o inseguras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Mixture-of-Experts (MoE), heredada de Qwen4-35B-A3B; detalle exacto de capas y expertos no disponible |
| Parametros totales | 35B segun la nomenclatura del modelo base (35B-A3B); recuento no verificado |
| Parametros activos | 3B segun la nomenclatura del modelo base; recuento no verificado |
| Longitud de contexto | No disponible en la model card (la prueba del autor se hizo a 8.192 tokens) |
| Tipos de cuantizacion | Cuantizacion mixta GGUF: 123 matrices de expertos en Q3_K, resto de tensores en formatos variados; el segundo fragmento mantiene los bytes del Q4_K_M de unsloth |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en dos fragmentos mas dos adaptadores LoRA de rango 16 (code.gguf como adaptador 0 y web.gguf como adaptador 1); tamano total del repo 28,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen4-35B-A3B: un transformer con mezcla de expertos, con 35B de parametros totales y aproximadamente 3B activos por token segun la convencion de nombres. Sobre esa base, huihui-ai publico una version abliterated (proceso de intervencion sobre los pesos para suprimir las direcciones asociadas al rechazo) y de ahi salen los ficheros GGUF UD-Q4_K_M de unsloth que Kopernikus toma como punto de partida. Kopernikus recuantiza a Q3_K 123 matrices de expertos en el primer fragmento; el segundo fragmento se renombra sin tocar sus bytes.

El ajuste propio de Kopernikus son dos adaptadores LoRA de rango 16. El adaptador de codigo se entreno con 808 tareas: tareas filtradas de Python procedentes de MBPP (Austin et al., Google Research, 2021, licencia CC BY 4.0), con identificadores 601-974 empleados para entrenamiento y validacion, lineas normalizadas, tests de ejemplo y posiciones de solucion seleccionadas; ademas, muestras de codigo enmascaradas de Kopernikus y de fuentes con licencia MIT (ripgrep 14.1.1, fmt 11.1.4, bats-core v1.11.1 y cli v3.6.3). El adaptador web uso identificadores enmascarados de Kopernikus y SQL de OriginRAG, y esta pensado para rellenar huecos de un solo identificador en HTML, CSS, JavaScript y SQL.

No hay informacion sobre el proceso de entrenamiento original de Qwen4-35B-A3B (numero de tokens, composicion del dataset, RLHF o DPO), ni sobre el porcentaje exacto de tensores afectados por la recuantizacion. La carga de los adaptadores requiere el perfil Kopernikus: para chat normal se fijan las escalas en 0,25 para el adaptador de codigo y 0 para el web; el adaptador web se usa solo a escala 1 para huecos cortos de identificador; las peticiones con el marcador `__MISSING__` se atienden con el adaptador de codigo a escala 1. Un cargador GGUF generico puede cargar solo el modelo base sin aplicar los adaptadores.

## Capacidades

- Generacion de texto en modo chat sobre el modelo base abliterated, con carga opcional de adaptadores LoRA segun el perfil Kopernikus.
- Relleno y generacion de codigo Python, con entrenamiento especifico del adaptador de codigo sobre tareas filtradas de MBPP y codigo enmascarado de proyectos reales (ripgrep, fmt, bats-core, cli).
- Reparacion de huecos de identificador en HTML, CSS, JavaScript y SQL mediante el adaptador web, restringido a huecos cortos de un identificador.
- Capacidad de contexto documentada solo hasta 8.192 tokens en la prueba del autor; la ventana maxima real del modelo base no figura en la informacion disponible.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito, vision o audio: no disponible; el perfil se describe como text-only.

## Casos de uso

- Asistencia de codigo en editor local: el adaptador de codigo (escala 0,25 en chat, 1 en tareas de codigo) se usaria para completar funciones Python y rellenar fragmentos enmascarados, con la ventaja de que el modelo cabe en hardware de consumo thanks a la cuantizacion Q3_K y a que los adaptadores no anaden sobrecoste de memoria apreciable.
- Relleno de huecos en plantillas web: el adaptador web a escala 1 sirve para completar un identificador ausente en HTML, CSS, JavaScript o SQL (por ejemplo `__MISSING__`), un caso de uso acotado que es exactamente el dominio de entrenamiento del adaptador.
- Pruebas de investigacion sobre abliteration y seguridad: el modelo permite estudiar como la supresion de direcciones de rechazo afecta a la calidad de codigo y a la tasa de respuestas problematicas, comparando la variante abliterated con el Qwen4-35B-A3B original.
- Prototipado de pipelines con LoRA sobre GGUF: sirve para validar flujos de carga de adaptadores con escalas configurables, utiles si se van a entrenar adaptadores propios en dominios cercanos (refactoring, migracion de SQL, scripts de shell).
- Revision estatica de fragmentos de codigo enmascarado: el entrenamiento con lineas normalizadas y tests de ejemplo hace que el adaptador de codigo pueda usarse en tareas de reconstruccion de lineas concretas dentro de proyectos existentes.
- Comparacion de precisiones de cuantizacion: el primer fragmento con 123 matrices Q3_K frente a los UD-Q4_K_M de origen permite medir la degradacion de calidad en una porcion reducida de los expertos y decidir si es aceptable para el despliegue previsto.
- Experimentacion docente o de laboratorio con modelos MoE comprimidos: util para ilustrar el compromiso entre memoria y fidelidad en MoE cuando solo una fraccion de los pesos se degrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de evaluacion que aporta la model card es una comprobacion local en un Mac con 8.192 tokens de contexto: 11 de 16 tareas de funciones Python resueltas con el perfil completo y 9 de 16 con el modelo base compacto sin adaptadores. El autor indica que es una comprobacion de desarrollo local y que el rendimiento depende del hardware y del runtime. No hay datos de MMLU, HumanEval, GSM8K ni de comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete completo ocupa 28.684.760.096 bytes (28,7 GB) en disco, repartidos entre dos fragmentos GGUF y dos adaptadores LoRA de rango 16; la memoria necesaria para inferencia es al menos del orden del tamano de los pesos mas la cache KV, aunque el dato no se documenta.
- GPU recomendadas: no disponible. Por el tamano del paquete, encaja en GPUs con 32-48 GB de VRAM o mas (A100 40/80 GB, H100, RTX A6000), pero la model card no especifica objetivos de hardware.
- GPUs de consumo: el autor solo reporta una prueba en un Mac a 8.192 tokens de contexto; no se aportan datos de que quepa en tarjetas de consumo concretas. El alojamiento parcial en RAM via llama.cpp es una opcion no documentada en la informacion disponible.
- Opciones de despliegue: el perfil esta disenado para Kopernikus (repositorio JMittelbach/kopernikus), con instrucciones en `docs/qwen4-gguf.md` y comprobacion de hashes. Un cargador GGUF generico puede ejecutar solo el modelo base, sin los adaptadores. Opciones como vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible; el autor senala que dependen del hardware y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Adaptadores | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kopernikus Qwen4 35B-A3B Mixed-Q3 v1 (este) | 35B totales / 3B activos (no verificado), 123 matrices de expertos en Q3_K | No disponible (prueba a 8.192 tokens) | Dos LoRA de rango 16 (codigo y web) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes; perfil Kopernikus |
| Qwen4-35B-A3B (Qwen) | 35B totales / 3B activos (no verificado) | No disponible | No | No disponible en la informacion | Hugging Face, repo Qwen/Qwen4-35B-A3B |
| Huihui Qwen4-35B-A3B abliterated GGUF | 35B totales / 3B activos (no verificado) | No disponible | No | No disponible en la informacion | Hugging Face, repo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF |
| unsloth UD-Q4_K_M (punto de partida de la recuantizacion) | 35B totales / 3B activos (no verificado) | No disponible | No | No disponible en la informacion | Ficheros GGUF referenciados por el autor |

La comparativa se limita a la cadena de derivacion del propio modelo, porque no hay datos de rendimiento ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base ha pasado por un proceso de abliteration: el autor advierte de que se reduce el comportamiento de rechazo y de que las salidas pueden ser incorrectas o inseguras. No hay datos de taxas de rechazo ni de evaluaciones de seguridad.
- Riesgo de alucinacion y de codigo defectuoso en produccion: el autor recomienda revisar el codigo generado antes de usarlo, y el unico test reportado (11/16 en Python) es una comprobacion local a pequena escala.
- Cuantizacion mixta agresiva: 123 matrices de expertos se han rebajado a Q3_K; la degradacion de calidad no esta cuantificada y parte de tensores mantienen formatos heterogeneos.
- Los adaptadores no funcionan con cargadores GGUF genericos: solo se cargan con el perfil Kopernikus y con las escalas especificadas (0,25 codigo / 0 web para chat; 1 web para un hueco de identificador; 1 codigo para peticiones con `__MISSING__`). Comportamientos distintos no estan documentados.
- Contexto: la prueba se hizo a 8.192 tokens; no se documenta cual es la ventana maxima soportada ni su calidad a largas distancias.
- Idiomas: la model card no declara idiomas soportados, por lo que no hay garantia de cobertura multilingue con los adaptadores.
- Licencia Apache-2.0 con avisos adicionales: el autor remite a LICENSE y a las notas de fuentes acompañantes; los adaptadores se entrenaron con datos con licencia CC BY 4.0 (MBPP) y MIT (ripgrep, fmt, bats-core, cli), lo que puede exigir atribucion en redistribuciones.
- El perfil es texto-only y no incluye indice de recuperacion, articulos cientificos, corpus de entrenamiento ni binario de servidor; no debe interpretarse como un sistema completo.
- El recuento de parametros es el de la nomenclatura del modelo base y no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JannesMitt/Kopernikus-Qwen4-35B-A3B-Mixed-Q3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF abliterated de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Revision concreta del GGUF abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF/tree/cd4a6a66a2fa23be677e1fca1a415361aa894ecb
- Proyecto Kopernikus: https://github.com/JMittelbach/kopernikus
- Instrucciones de perfil Qwen4 GGUF: https://github.com/JMittelbach/kopernikus/blob/main/docs/qwen4-gguf.md
- MBPP (Google Research, 2021): https://github.com/google-research/google-research/tree/master/mbpp
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- ripgrep 14.1.1: https://github.com/BurntSushi/ripgrep/tree/14.1.1
- fmt 11.1.4: https://github.com/fmtlib/fmt/tree/11.1.4
- bats-core v1.11.1: https://github.com/bats-core/bats-core/tree/v1.11.1
- cli v3.6.3: https://github.com/r-lib/cli/tree/v3.6.3
