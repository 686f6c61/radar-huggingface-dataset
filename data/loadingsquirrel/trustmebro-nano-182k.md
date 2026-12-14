# loadingsquirrel/TrustMeBro-Nano-182K

## Resumen

TrustMeBro-Nano-182K es un modelo de lenguaje minúsculo de tipo transformer decoder desarrollado por el usuario loadingsquirrel, pensado como experimento de entrenamiento desde cero y como generador de prosa absurda bilingüe (chino e inglés). No es un modelo de propósito general: su salida es deliberadamente poco fiable y su función es la escritura creativa de tono surrealista o el estudio de un decoder pequeño entrenado sin pesos preentrenados de terceros.

El modelo tiene 182.272 parámetros entrenables y 215.360 parámetros totales según los metadatos del Hub, con un vocabulario compartido de 784 entradas, dos bloques decoder, cuatro cabezas de atención y anchura oculta de 64. Emplea RoPE, RMSNorm con escalas unitarias fijas y SwiGLU. La ventana de contexto nativa del buffer de entrenamiento es de 44 posiciones, ampliada a 64 en la exportación GGUF por compatibilidad con el runtime.

Su relevancia es acotada pero clara para quien investiga modelos pequeños desde cero: documenta con detalle el pipeline de entrenamiento (3.600 actualizaciones iniciales más 6.600 actualizaciones de etapa 2 en CPU), incluye métricas de evaluación honestas sobre copia local y repetición, y ofrece pesos nativos en NumPy NPZ además de exportaciones GGUF. No es un modelo para producción ni para tareas de razonamiento, y el propio autor lo advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (2 bloques, 4 cabezas de atencion, anchura oculta 64, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 215.360 (182.272 entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 44 posiciones en el buffer de entrenamiento; 64 posiciones declaradas en la exportacion GGUF |
| Tipos de cuantizacion | F32 en la exportacion GGUF; pesos nativos en NumPy NPZ (sin cuantizacion adicional documentada) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | NumPy NPZ (nativo), GGUF (exportacion F32 y variante Ollama) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de dos bloques con cuatro cabezas de atencion y anchura oculta de 64, que suma 182.272 parametros entrenables. Usa RoPE para la codificacion posicional, RMSNorm con escalas unitarias fijas y activacion SwiGLU. No parte de pesos preentrenados de terceros: se entrena desde inicializacion aleatoria sobre frases sinteticas en chino e ingles escritas de forma independiente por el autor. El vocabulario es compartido entre ambos idiomas y consta de 784 entradas de un vocabulario de frases personalizado.

El entrenamiento se desarrollo en dos etapas. La primera consistio en 3.600 actualizaciones desde inicializacion aleatoria. La segunda anadio 6.600 actualizaciones en CPU sobre parrafos, con un peso de perdida adicional para forzar la referencia a un sintagma nominal mencionado previamente; en esta etapa se muestrearon 1.549.955 tokens objetivo en chino y 1.549.371 en ingles. El decodificador nativo estructura cada parrafo con una frase de apertura, una continuacion y una conclusion, separadas por tokens de control, y el renderizador puntua cinco candidatos muestreados por parrafo para seleccionar el de mayor variedad y continuidad. El modelo sustituye el tema proporcionado en una ranura generada, pero no razona sobre el significado de ese tema nuevo. La exportacion GGUF emplea la arquitectura llama con 64 posiciones declaradas; las prompts requieren sintaxis de control explicita con banderas binarias de absurdidad (A) y contradiccion (C).

## Capacidades

- Generacion de texto creativo absurdo en chino e ingles, con cinco estilos configurables y control de longitud, absurdidad y contradiccion.
- Insercion de tema en una ranura generada del parrafo, sin comprension semantica del tema.
- Generacion de parrafos estructurados en apertura, continuacion y conclusion mediante tokens de control.
- Renderizado con seleccion de candidatos (cinco muestras por parrafo) para mejorar variedad y continuidad.
- Soporte de sintaxis de control tipo `<zh><science><A1><C1>` y `<en><academic><A1><C0>` con banderas A y C.
- Inferencia nativa en Python con NumPy, sin dependencia de Transformers.
- Exportacion GGUF compatible con llama.cpp y variante para Ollama con entradas de fallback de bytes.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Estudio de transformers desde cero: el modelo sirve como caso practico completo de entrenamiento, evaluacion y exportacion de un decoder pequeno, con pipeline documentado y codigo fuente separado, util para cursos y laboratorios de aprendizaje automatico.
- Generacion de prosa surrealista para proyectos creativos: con control de absurdidad y contradiccion, se puede usar para producir textos de tono onirico o parodico en chino o ingles, por ejemplo en juegos narrativos o piezas de arte generativo.
- Pruebas de integracion de runtimes: su exportacion GGUF y su adaptador Ollama permiten verificar flujos de retokenizacion, carga de modelos minimos y comportamiento de llama.cpp en entornos de desarrollo sin coste de GPU.
- Docencia sobre limitaciones de modelos: sus metricas de copia local (13,17% en chino y 15,50% en ingles de frases generadas encontradas literalmente en entrenamiento) sirven para ilustrar sobreajuste y memorizacion en corpus pequenos.
- Prototipado de interfaces de escritura creativa: el renderizador con cinco candidatos por parrafo y la sustitucion de tema se pueden reutilizar como base para herramientas de generacion de variantes textuales.
- Experimentos de tokenizacion bilingue: el vocabulario compartido de 784 entradas y las entradas de fallback de bytes del adaptador Ollama permiten estudiar el comportamiento de tokenizadores minimos en dos idiomas.
- Benchmarking de infraestructura ligera: al ejecutarse en CPU con NumPy y ocupar un repositorio de 0,0 GB, sirve como prueba de humo para pipelines de despliegue antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Medida de etapa 2 | Chino | Ingles |
|---|---:|---:|
| Log-verosimilitud negativa por frase objetivo en held-out | 0,986 | 1,042 |
| Siguiente referencia correcta con prefijo intacto | 239/239 | 243/243 |
| Siguiente referencia correcta tras barajar la primera frase | 15/239 | 12/243 |
| Frases generadas encontradas literalmente en entrenamiento tras enmascarar el tema | 13,17% | 15,50% |

El test de referencia evalua copia local sobre un subconjunto sintetico restringido con el texto precedente correcto proporcionado; no mide razonamiento general ni fluidez. El test de coincidencia exacta usa 600 frases por idioma procedentes de 100 articulos de seis frases, cinco temas, cinco estilos y cuatro combinaciones de control. La repeticion de tres palabras en ingles subio del 13,03% en el modelo padre al 14,52% en la etapa 2. No hay puntuaciones independientes de gramaticalidad humana. Cuatro primeras frases greedy coincidieron con el modelo NumPy en llama.cpp b13170, prueba que no cubre el renderizador completo de parrafos en Python.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en F32 (215.360 parametros), despreciable en cualquier GPU.
- GPU recomendadas: cualquiera; el modelo se ejecuta en CPU sin problema y no requiere aceleracion.
- Cabe en cualquier GPU de consumo, e incluso en entornos sin GPU; el autor valido Ollama en CPU sobre Windows.
- Opciones de despliegue: Python con NumPy (nativo), llama.cpp (GGUF F32), Ollama con el Modelfile suministrado (probado con Ollama 0.40.22 en CPU Windows). No es compatible con pipelines estandar de Transformers.
- Latencia y throughput: no disponibles de forma cuantificada; el coste computacional es minimo por el tamano del modelo y la ventana de 44-64 posiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| TrustMeBro-Nano-182K | 215.360 (182.272 entrenables) | 44 (64 en GGUF) | MIT | Hugging Face, GGUF, Ollama |
| Modelos de juguete tipo nanoGPT | variable, del orden de 10^5-10^6 | variable | variable | repositorios de codigo |
| TinyStories (variantes pequenas) | del orden de 10^6-10^7 | variable | variable | Hugging Face |

No se dispone de comparaciones de rendimiento publicadas frente a alternativas concretas en la informacion disponible. La comparativa se limita a categoria y tamano; no hay datos de benchmarks cruzados.

## Limitaciones y advertencias

- La salida es deliberadamente poco fiable: el modelo no razona sobre el significado del tema y puede producir afirmaciones absurdas o contradictorias.
- Fuerte tendencia a la copia: entre el 13,17% y el 15,50% de las frases generadas aparecen literalmente en el entrenamiento tras enmascarar el tema.
- La prueba de referencia solo mide copia local con prefijo correcto; no evalua razonamiento ni fluidez general.
- Repeticion de tres palabras en ingles del 14,52% en la etapa 2, superior al 13,03% del modelo padre; los modificadores en chino pueden saturarse.
- Contexto muy corto (44 posiciones nativas, 64 en GGUF) que limita cualquier uso conversacional multi-turno.
- Solo chino e ingles; no hay soporte multilingue adicional.
- No compatible con pipelines estandar de Transformers ni con tool calling, agentes o vision.
- El runtime de Ollama no inserta el tema automaticamente; requiere usar el Modelfile suministrado.
- El adaptador Ollama incluye 256 entradas de fallback de bytes no entrenadas (copias de los vectores de padding) para retokenizacion del servidor.
- La licencia MIT cubre codigo, documentacion, ejemplos sinteticos, vocabulario y pesos de esta release; los runtimes de terceros conservan sus propias licencias.
- Sin puntuaciones independientes de gramaticalidad humana; no apto para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/loadingsquirrel/TrustMeBro-Nano-182K
- Codigo fuente, pipeline de entrenamiento y UI local: https://github.com/loadingsquirrel/TrustMeBro-LM
