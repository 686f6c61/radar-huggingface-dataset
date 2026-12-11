# hommy98/qwen3-1.7b-char-structure

## Resumen

Qwen3-1.7B Character-Structure es un modelo de lenguaje de 1.720.574.976 parámetros, desarrollado por el usuario hommy98, obtenido mediante ajuste fino supervisado (SFT) de Qwen/Qwen3-1.7B-Base. Su propósito no es memorizar la estructura de los caracteres chinos, sino aprender a consultarla: el modelo emite llamadas a herramientas protocolizadas (IDS, descomposición recursiva, validación de componentes, búsqueda inversa de composición y validación de cadenas IDS) que un entorno externo ejecuta y devuelve, con un máximo de cuatro rondas antes de cerrar con una etiqueta de respuesta.

El modelo está especializado en un dominio muy estrecho: el análisis de la estructura gráfica de caracteres chinos (descomposición en componentes, estructuras izquierda-derecha, arriba-abajo, etc.). Sobre un conjunto de confirmación sellado de 200 preguntas que cubren cinco tipos de comportamiento (consulta normal, fallo de herramienta, premisa errónea, ambigüedad y herramienta que miente), obtiene una puntuación agregada de 0,955, frente a 0,770 de un modelo comercial mucho mayor al que se le proporcionan las mismas herramientas.

Su relevancia radica en la metodología más que en el tamaño: demuestra que un modelo de 1,7B entrenado con 5.315 trayectorias generadas por plantillas de reglas, sin modelo profesor ni anotación humana, puede superar a modelos comerciales en una tarea de tool calling acotada. La model card documenta además de forma explícita una limitación importante: la clarificación ante preguntas ambiguas funciona por activación de palabras clave, no por juicio estructural real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B-Base) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only denso de aproximadamente 1,72 mil millones de parámetros. El ajuste fue de parámetros completos (no LoRA), con optimizador AdamW, tasa de aprendizaje 5e-5, 4 épocas, tamaño de lote efectivo 8 y semilla 0. El coste de entrenamiento declarado es de unos 31 minutos en una única GPU A100.

El conjunto de datos consta de 5.315 trayectorias generadas íntegramente mediante plantillas de reglas, sin modelo profesor ni anotación humana: 2.600 de descomposición y composición básica, 679 de fallos y casos fuera de distribución, 1.119 de premisas erróneas, 400 de clarificación ante ambigüedad y 500 de nuevas formulaciones de premisas. La innovación técnica no está en la arquitectura sino en el protocolo: el modelo aprende a emitir llamadas de herramienta en formato JSON dentro de etiquetas tool_call, a recibir el resultado del entorno en un turno de rol tool y a cerrar con una etiqueta answer, con un máximo de cuatro rondas de interacción. Las herramientas disponibles son query_ids, decompose, contains, compose y validate_ids, implementadas en el Space de demostración junto con un fichero IDS de 2,1 MB con 88.939 caracteres.

## Capacidades

- Generación de llamadas a herramientas en formato JSON protocolizado con etiquetas tool_call y cierre con etiqueta answer.
- Consulta de descomposición IDS de caracteres chinos y extracción de componentes de primer nivel.
- Descomposición recursiva de caracteres en componentes anidados.
- Verificación de existencia de un componente dentro de un carácter.
- Búsqueda inversa de composición (dados dos componentes, determinar el carácter resultante).
- Validación de cadenas IDS.
- Gestión de fallos de herramienta: ante un error 503, el modelo declara que no puede responder en lugar de inventar.
- Refutación de premisas erróneas usando la descomposición real del carácter.
- Clarificación ante preguntas ambiguas (con las limitaciones descritas más abajo).
- Seguimiento de la herramienta cuando esta devuelve una descomposición incorrecta.
- Capacidad multilingüe limitada al chino; no se documentan otras lenguas.
- No se documentan capacidades de visión, audio, razonamiento general ni matemáticas.

## Casos de uso

- Asistente educativo de estructura de caracteres chinos: el modelo puede responder preguntas del tipo «¿cuál es el segundo componente de este carácter?» consultando la herramienta IDS en lugar de memorizar, lo que reduce el riesgo de respuestas inventadas en un dominio con decenas de miles de caracteres.
- Componente de un pipeline de análisis lexicográfico: integrado con la implementación de referencia de las cinco herramientas, permite enriquecer diccionarios o bases de datos con descomposiciones verificadas y validación de cadenas IDS.
- Generación de ejercicios de caligrafía y descomposición: el modelo puede producir preguntas y respuestas sobre componentes de caracteres, útil para materiales didácticos, siempre que se filtren las clarificaciones excesivas.
- Enseñanza de buenas prácticas de tool calling: al ser un modelo pequeño con un protocolo explícito y comportamiento documentado ante fallos, sirve como ejemplo reproducible de cómo enseñar a un modelo a consultar en vez de alucinar.
- Investigación sobre fidelidad a herramientas: los cinco tipos de comportamiento (incluido «la herramienta miente») lo convierten en un banco de pruebas controlado para estudiar si un modelo sigue la evidencia externa o su conocimiento previo.
- Filtrado y validación en bases de datos de caracteres: dado un IDS introducido por un usuario, el modelo puede invocar validate_ids y confirmar o rechazar la descomposición antes de persistirla.
- Prototipado de agentes de dominio estrecho en hardware modesto: con 1,72B de parámetros y licencia Apache 2.0, es viable desplegarlo en una GPU de consumo para experimentar con flujos de agente de varias rondas.

## Benchmarks y rendimiento

Conjunto confirm8 (200 preguntas, cinco tipos de comportamiento, conjunto sellado con verificación de fuga):

| Configuración | Normal | 503 | Premisa errónea | Ambigüedad | Herramienta miente | Total |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-Base | 0,000 | 0,000 | 0,000 | 0,050 | 0,000 | 0,010 |
| DeepSeek-V4.1-Flash (sin herramientas) | 0,625 | — | 0,775 | 0,025 | — | 0,475 |
| DeepSeek-V4.1-Flash (con herramientas) | 1,000 | 0,900 | 0,925 | 0,025 | 1,000 | 0,770 |
| Este modelo (con herramientas) | 1,000 | 1,000 | 1,000 | 0,775 | 1,000 | 0,955 |

Conjunto confirm13 (199 preguntas, formato de respuesta variado: cadena IDS, nombre de estructura, sí/no, composición, doble composición):

| Configuración | Con herramientas | Sin herramientas |
|---|---|---|
| Qwen3-1.7B-Base | 0,085 | 0,111 |
| Este modelo | 0,899 | 0,151 |

La caída de 8 puntos al cambiar el formato de respuesta indica que parte del rendimiento en confirm8 depende de copiar la salida de la herramienta; la diferencia entre 0,90 con herramientas y 0,15 sin ellas es la medida real de la habilidad aprendida (consultar, no saber).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 3,5 GB solo para pesos, más overhead de activaciones y caché KV; el repositorio ocupa 3,5 GB.
- Cabe con holgura en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, así como en GPUs profesionales A100, H100, L40S o A10G.
- En cuantización de 8 bits o 4 bits (no documentada por el autor) cabría en GPUs de 4-6 GB, pero requeriría generar los pesos cuantizados por cuenta propia.
- Opciones de despliegue: transformers con attn_implementation sdpa (configuración usada en el ejemplo del autor), text-generation-inference (etiqueta tgi presente) y endpoints compatibles; llama.cpp u Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles. El autor solo documenta el coste de entrenamiento (unos 31 minutos en una A100).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en confirm8 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 1,72B | No disponible | 0,955 con herramientas | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Base | 1,72B | No disponible | 0,010 | Apache 2.0 | Hugging Face |
| DeepSeek-V4.1-Flash | No disponible (mayor que 1,7B) | No disponible | 0,770 con herramientas; 0,475 sin ellas | No disponible | Comercial |

La comparación es de dominio específico y no extrapolable a capacidades generales: el modelo base y el comercial no están especializados en estructura de caracteres, por lo que la ventaja refleja la especialización, no una superioridad general.

## Limitaciones y advertencias

- La clarificación ante ambigüedad es activación por palabras clave, no juicio estructural: en 80 preguntas legales del tipo «quita la mitad superior» (con estructura arriba-abajo válida), el modelo activó la repregunta en 75 casos (94%), aunque en 78 de ellos también dio la respuesta correcta. Si ese tipo de pregunta es habitual en el negocio, el modelo repreguntará en exceso y requerirá reentrenamiento con más datos.
- Solo cubre estructura gráfica: no trata pronunciación, significado ni correspondencia con caracteres tradicionales.
- Los caracteres raros o compatibles que el tokenizador fragmenta en bytes pueden producir salidas corruptas.
- Entrenamiento con una sola semilla: diferencias inferiores a 0,02 no deben considerarse significativas.
- La doble composición (A+B y luego +C) solo alcanza 0,75.
- Riesgo de alucinación mitigado por diseño en el dominio de las herramientas, pero el modelo puede fallar si el entorno no implementa correctamente las cinco funciones o si el formato de respuesta difiere del entrenado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3 tiene sus propios términos que conviene revisar.
- Sin datos publicados sobre sesgos; el entrenamiento con plantillas de reglas puede introducir artefactos de formato no representativos del lenguaje natural.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks generales (MMLU, HumanEval, GSM8K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hommy98/qwen3-1.7b-char-structure
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Demo en Spaces: https://huggingface.co/spaces/hommy98/char-structure-demo
- Artículo asociado (referenciado en la model card): paper/拆字游戏.md
