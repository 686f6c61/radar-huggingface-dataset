# ayyoubsg/idara-gemma-4-e4b-lora

## Resumen

IDARA Gemma 4 E4B LoRA es un adaptador LoRA de nivel bajo (rango 16, alfa 16) entrenado sobre el modelo instructivo Gemma 4 E4B de Google DeepMind en su variante publicada por Unsloth (`unsloth/gemma-4-E4B-it`). El autor, `ayyoubsg`, lo ha diseñado para enseñar al modelo base a seleccionar correctamente cuál de las 107 herramientas del asistente de escritorio IDARA debe invocar —y con qué parámetros— ante peticiones escritas en árabe, dariya marroquí (en alfabeto árabe o latino), francés e inglés.

El problema que resuelve es concreto: el modelo base, sin la lista de herramientas en el prompt, apenas logra elegir la herramienta adecuada (0 de 107 aciertos en el conjunto de evaluación del autor), mientras que el adaptador alcanza 98 de 107 en detección de herramienta y 93 de 107 en selección conjunta de herramienta y parámetros. Con la lista de herramientas visible, pasa de 92 a 107 aciertos en selección.

Es relevante ahora porque demuestra un patrón de bajo coste y reproducible: QLoRA de 4 bits sobre una única GPU Tesla T4 durante 8 horas, con datos sintéticos generados por un modelo abierto y licencia Apache 2.0 heredada del modelo base. El repositorio ocupa 0,2 GB y se distribuye como adaptador PEFT separable, no como modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Transformer instructivo Gemma 4 E4B; no disponible el detalle interno de la arquitectura del base en la informacion proporcionada |
| Parametros totales | No disponible (arquitectura E4B segun el nombre del modelo base; no se detalla el numero exacto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4 bits durante el entrenamiento; inferencia en 4 bits soportada via Unsloth (`load_in_4bit=True`); no disponible el catalogo completo de cuantizaciones |
| Idiomas soportados | Arabe (`ar`), dariya marroquí (`ary`), frances (`fr`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-4-E4B-it`, un modelo de la familia Gemma 4 de Google DeepMind en su variante instructiva E4B. El entrenamiento se realizó con QLoRA en cuantización de 4 bits, rango 16 y alfa 16, usando Unsloth como framework, durante 1.933 pasos repartidos en 8 horas sobre una única GPU Tesla T4. La salida se serializa como adaptador LoRA en formato safetensors, sin modificar los pesos del modelo base.

Los datos de entrenamiento consisten en 5.582 ejemplos sintéticos inventados, generados por un modelo abierto (Gemma 4 26B-A4B, Apache 2.0) y depurados mediante un script. No se usaron conversaciones ni ficheros de personas reales. La evaluación se hizo con un conjunto propio de 107 peticiones (una por herramienta) más 8 mensajes que no requieren herramienta, tanto mostrando la lista de herramientas como sin mostrarla.

El adaptador induce al modelo a emitir llamadas en el formato nativo de Gemma 4: prefijo de apertura de llamada de herramienta con `call:nombre{...}` y etiqueta de cierre correspondiente.

## Capacidades

- Generación de llamadas a herramientas en formato nativo de Gemma 4 (`call:nombre{...}`).
- Selección de la herramienta adecuada entre un catálogo de 107 herramientas del asistente IDARA.
- Generación conjunta de nombre de herramienta y parámetros.
- Detección de ausencia de herramienta necesaria (no emitir llamada cuando no procede).
- Soporte multilingüe de peticiones en árabe, dariya marroquí en alfabeto árabe y latino, francés e inglés.
- Capacidad de funcionar tanto con listado explícito de herramientas en el prompt como sin él, con rendimiento notablemente mejor en el primer caso.
- No se documentan capacidades de visión, audio, ni razonamiento de cadena explícito en la información disponible.

## Casos de uso

- Asistentes de escritorio con catálogo cerrado de herramientas: el adaptador está entrenado específicamente para el catálogo de 107 herramientas de IDARA; integrarlo en un asistente que exponga esas mismas funciones permite delegar la tarea de enrutamiento de peticiones a función sin un prompt de sistema con ejemplos extensos ni reglas heurísticas.
- Aplicaciones multilingües en el Magreb y diáspora: gracias al soporte conjunto de árabe, dariya marroquí, francés e inglés, puede recibir una petición como "abre la calculadora" o "sifet l-mail" y mapearla a la herramienta correcta sin una capa de traducción previa.
- Automatización de tareas locales en el sistema operativo: con la lista de herramientas explícita en el prompt, el adaptador alcanza 106/107 en selección de herramienta y parámetros, lo que permite orquestar acciones como abrir aplicaciones, gestionar ficheros o consultar estado del sistema a partir de lenguaje natural.
- Integración con frameworks de agentes que consumen el formato nativo de Gemma 4: al emitir llamadas en la sintaxis propia del modelo, los parsers que ya esperan esta convención pueden desplegarlo sin cambios en el analizador.
- Aplicaciones de confirmación antes de acciones destructivas: el autor recomienda preguntar al usuario antes de operaciones de borrado o envío, dado que sin listado de herramientas el adaptador se equivoca en torno a 1 de cada 12 selecciones; sirve en flujos que requieren confirmación humana previa a la ejecución.
- Prototipos y pruebas con presupuesto de cómputo limitado: el adaptador se entrenó en una única T4 durante 8 horas y el repositorio pesa 0,2 GB, por lo que es viable iterar sobre el enrutamiento de herramientas en entornos de desarrollo modestos antes de invertir en un ajuste completo.
- Evaluación comparativa de LoRA como técnica para routing de herramientas: proporciona métricas reproducibles sobre 115 casos en cuatro idiomas y sirve como línea base interna para medir mejoras de otros enfoques de enrutamiento.

## Benchmarks y rendimiento

Datos publicados por el autor en su evaluación propia (107 peticiones con herramienta requerida, una por herramienta, más 8 consultas sin herramienta):

| Métrica | Antes (modelo base) | Después (adaptador) |
|---|---|---|
| Herramienta correcta, lista de herramientas visible | 92 / 107 | 107 / 107 |
| Herramienta y parámetros correctos, lista visible | 90 / 107 | 106 / 107 |
| Ninguna herramienta cuando no procede, lista visible | 8 / 8 | 8 / 8 |
| Herramienta correcta, sin lista visible | 0 / 107 | 98 / 107 |
| Herramienta y parámetros correctos, sin lista visible | 0 / 107 | 93 / 107 |
| Ninguna herramienta cuando no procede, sin lista visible | 8 / 8 | 7 / 8 |

No se han publicado resultados de benchmarks de uso general (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte además que la evaluación se limita al examen propio citado, no a conocimiento general ni a escritura.

## Requisitos de hardware

- Tamaño del repositorio: 0,2 GB (solo el adaptador LoRA, no el modelo base).
- El modelo base `unsloth/gemma-4-E4B-it` es necesario para inferencia; su huella de VRAM en 4 bits depende del número exacto de parámetros, no disponible en la información proporcionada.
- Entrenamiento del adaptador realizado en una única Tesla T4 durante 8 horas en QLoRA 4 bits; implica que el coste de cómputo para reproducir el ajuste es moderado.
- La inferencia en 4 bits con `FastModel.from_pretrained(..., load_in_4bit=True)` está soportada y documentada para modelos de tamaño E4B, habitualmente compatible con GPUs de consumo, aunque no se detallan modelos concretos ni cifras de VRAM.
- No disponible información sobre despliegue en vLLM, TGI, llama.cpp, Ollama u otros motores; el autor advierte explícitamente que el repositorio no es un fichero para Ollama.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No se han documentado en la información proporcionada otros adaptadores LoRA comparables para enrutamiento de herramientas en Gemma 4 E4B ni benchmarks cruzados con modelos alternativos. El único punto de comparación disponible es el propio modelo base `unsloth/gemma-4-E4B-it`:

| Modelo | Enrutamiento con lista visible (herramienta+params) | Enrutamiento sin lista visible | Licencia | Disponibilidad |
|---|---|---|---|---|
| unsloth/gemma-4-E4B-it (base) | 90 / 107 | 0 / 107 | Apache 2.0 (según indicación del autor) | Hugging Face |
| ayyoubsg/idara-gemma-4-e4b-lora | 106 / 107 | 93 / 107 | Apache 2.0 | Hugging Face |

Otras alternativas de la misma categoría: no disponible.

## Limitaciones y advertencias

- El adaptador solo nombra la herramienta; la aplicación que lo consume debe ejecutar la llamada. Sin las herramientas de IDARA disponibles, las llamadas no tienen efecto.
- Sin lista de herramientas en el prompt, el modelo sigue eligiendo la herramienta incorrecta aproximadamente 1 de cada 12 veces. El autor recomienda pedir confirmación al usuario antes de cualquier operación de borrado o envío.
- Es únicamente un adaptador LoRA, no un fichero listo para Ollama ni un modelo autocontenido.
- La evaluación se restringe al examen propio del autor (107+8 casos) y no cubre conocimiento general ni calidad de redacción.
- Tamaño del examen pequeño y generado por el propio autor, lo que limita la generalización estadística de las cifras reportadas.
- Los datos de entrenamiento son 5.582 ejemplos sintéticos generados por un modelo abierto y limpiados por script; su distribución puede no reflejar el uso real en producción ni cubrir peticiones fuera del catálogo de 107 herramientas.
- El autor no documenta análisis de sesgos; el conjunto de idiomas es limitado (árabe, dariya, francés, inglés) y no cubre el resto de idiomas que Gemma 4 soporta.
- Licencia Apache 2.0 declarada por el autor; no se acompañan ficheros de texto de licencia adicionales en el repositorio revisado.
- Riesgo de alucinación de nombres de herramientas o parámetros no presentes en el catálogo: no cuantificado en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; disponibilidad y mantenimiento futuro no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/ayyoubsg/idara-gemma-4-e4b-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos asociados adicionales.
