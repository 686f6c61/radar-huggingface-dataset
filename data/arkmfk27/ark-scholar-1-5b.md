# arkmfk27/ARK-Scholar-1.5B

## Resumen

ARK-Scholar-1.5B es un ajuste fino de Qwen2.5-Coder-1.5B-Instruct desarrollado por Abdur Rahman Khan (usuario arkmfk27) y orientado a la ensenanza de informatica, matematicas y fisica. El modelo se presenta como un tutor conversacional que explica conceptos paso a paso, proporciona ejemplos verificables y cierra cada respuesta con una pregunta de seguimiento o un ejercicio practico, en lugar de limitarse a dar la solucion.

El ajuste se realizo mediante QLoRA en 4 bits con Unsloth sobre un dataset de 3.320 ejemplos en formato ChatML, cubriendo 780 temas (270 de informatica, 255 de fisica y 255 de matematicas). Con 1.543.714.304 parametros totales y un adaptador LoRA de solo 18,4 millones de parametros entrenables (1,18 % del total), el modelo mantiene la arquitectura transformer densa de la familia Qwen2 y hereda su tokenizador y plantilla de chat.

Su relevancia practica reside en el despliegue local: la version cuantizada Q4_K_M ocupa 986 MB y puede ejecutarse en un portatil con 8 GB de RAM sin conexion, lo que lo hace accesible para entornos educativos con recursos limitados. La licencia Apache 2.0 permite uso comercial, aunque el alcance real del modelo esta acotado por su tamano y por el diseno cerrado de su dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), ajuste QLoRA sobre Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de carga usa max_seq_length = 1024) |
| Tipos de cuantizacion | GGUF Q4_K_M (986 MB); entrenamiento y carga en 4 bits; safetensors del adaptador LoRA en precision nativa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, 73,9 MB), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer denso decodificador-only de la familia Qwen2, y se ajusta mediante QLoRA en 4 bits con la libreria Unsloth. La configuracion LoRA emplea rango r=16 y alpha=32, con 18.464.768 parametros entrenables sobre un total de 1.562.179.072 (1,18 %). El entrenamiento se ejecuto durante 1 epoca, 415 pasos, con batch de 2 por dispositivo y acumulacion de gradiente de 4 (batch efectivo de 8), sobre una unica GPU Tesla T4 en Google Colab.

El dataset consta de 3.320 ejemplos en formato ChatML distribuidos en 780 temas: 100 temas basicos con 6 ejemplos cada uno y 680 temas adicionales con 4 ejemplos cada uno. Cada ejemplo esta estructurado para ensenar explicacion, codigo o resolucion, errores comunes y practica. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el ajuste es exclusivamente supervisado sobre el corpus descrito.

## Capacidades

- Generacion de texto conversacional con un estilo pedagogico fijo: explicacion en una frase, desarrollo paso a paso, ejemplo verificable y pregunta de seguimiento o ejercicio.
- Explicacion de conceptos de informatica basica (CPU, RAM, almacenamiento, bits y bytes, puertas logicas, tablas de verdad, redes, IP y dominios) y avanzada (estructuras de datos, algoritmos, redes, bases de datos, APIs, ciberseguridad, sistemas operativos).
- Generacion y explicacion de codigo en C++, Java, Python, SQL, Rust, HTML/CSS, JavaScript y MIPS.
- Resolucion de problemas de matematicas con desarrollo paso a paso: aritmetica, algebra, geometria, calculo, algebra lineal, probabilidad, estadistica y matematicas discretas.
- Resolucion de problemas de fisica con unidades y un paso por linea: mecanica, electricidad, ondas, optica, termodinamica y temas de nivel universitario.
- Delimitacion de dominio: rechaza o redirige preguntas fuera de informatica, matematicas y fisica en lugar de responder con conjeturas.
- Formato conversacional ChatML compatible con endpoints y con la plantilla de chat incluida (chat_template.jinja).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso agentico, vision ni audio en la informacion disponible.

## Casos de uso

- Tutoria offline en aulas con hardware modesto: el GGUF Q4_K_M de 986 MB se ejecuta en un portatil de 8 GB mediante Ollama o llama.cpp, lo que permite desplegar un tutor de informatica, matematicas y fisica sin conexion a internet en centros con recursos limitados.
- Apoyo a deberes con explicacion razonada: el modelo no solo entrega la respuesta, sino el desarrollo paso a paso y un ejercicio de practica posterior, lo que encaja en flujos de estudio guiado donde se busca comprension y no solo solucion.
- Aprendizaje de programacion por lenguajes: para un estudiante que practica C++, Java, Python, SQL, Rust, JavaScript o MIPS, el modelo puede explicar estructuras de control, estructuras de datos y algoritmos con ejemplos pequenos verificables a mano.
- Preparacion de material didactico: un docente puede usar el modelo para generar explicaciones de un tema concreto, ejemplos resueltos y problemas de practica, y luego revisar y adaptar el contenido antes de publicarlo.
- Asistente de refuerzo en plataformas educativas: integrado via la API compatible con endpoints, puede atender consultas de repaso dentro de un curso de introduccion a la informatica o de fisica basica, con la ventaja de que redirige consultas fuera de dominio.
- Prototipado rapido de asistentes conversacionales especializados: al ser un adaptador LoRA sobre Qwen2.5-Coder-1.5B-Instruct, sirve como base para experimentar con ajustes adicionales o para comparar el efecto del estilo pedagogico frente al modelo base en tareas de tutoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el GGUF Q4_K_M (986 MB de pesos mas overhead de contexto y runtime); en torno a 3-4 GB si se carga el modelo base en 4 bits con el adaptador via Transformers y Unsloth.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para la version cuantizada; el entrenamiento original se realizo en una Tesla T4. Para cargas en precision completa del modelo base se requeririan del orden de 6-8 GB de VRAM, aunque este dato no se detalla en la informacion proporcionada.
- Cabe en GPU consumer: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores para el GGUF Q4_K_M; tambien funciona en CPU con llama.cpp.
- Opciones de despliegue: Ollama (incluye Modelfile en la carpeta GGUF), llama.cpp (llama-cli), LM Studio, Jan y cualquier aplicacion de chat compatible con GGUF; via Transformers con Unsloth para cargar el adaptador LoRA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ARK-Scholar-1.5B | 1,54 B | No disponible | Apache 2.0 | Hugging Face (safetensors + GGUF) | Ajuste pedagogico sobre Qwen2.5-Coder-1.5B-Instruct, dominio cerrado a CS, matematicas y fisica |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face | Modelo base; cobertura general de codigo e instrucciones, sin estilo de tutoria ni delimitacion de dominio |
| Modelos de tutoria de 1-3 B (familia no especificada) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables para una comparacion cuantitativa |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; los datos de benchmarks del modelo base y de posibles rivales no se incluyen en la documentacion consultada.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo de 1,5 B: puede cometer errores en problemas dificiles y no debe usarse como fuente unica para examenes o decisiones criticas.
- El modelo esta disenado para permanecer dentro de informatica, matematicas y fisica; rechaza o redirige preguntas de otros dominios, lo que limita su uso como asistente general.
- No dispone de acceso a internet ni de conocimiento posterior a sus datos de entrenamiento.
- Solo soporta ingles segun la model card; no se documenta soporte multilingue, por lo que su uso en castellano no esta garantizado.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en temas avanzados o fuera del conjunto de 780 temas entrenados.
- La longitud de contexto no se especifica en la informacion disponible; el ejemplo de carga usa 1024 tokens, lo que sugiere un contexto efectivo reducido en el flujo recomendado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud ni idoneidad para produccion.
- El dataset de entrenamiento es pequeno (3.320 ejemplos, 1 epoca), lo que limita la profundidad del ajuste y puede producir respuestas estereotipadas en el estilo pedagogico.
- No se documentan evaluaciones de sesgo; al entrenarse solo en ingles y sobre un corpus educativo reducido, puede reflejar sesgos del modelo base y del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arkmfk27/ARK-Scholar-1.5B
- Perfil del autor: https://huggingface.co/arkmfk27
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio de Unsloth: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
