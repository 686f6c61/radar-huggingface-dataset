# Aethra2007/Lumine2-SPX-Edition

## Resumen

Lumine2-SPX-Edition es una cuantización de precisión mixta del checkpoint oficial Lumine 2 desarrollado por Lumine Research, publicada por el usuario Aethra2007 bajo el sello Stellaria Studio. El modelo mantiene el pipeline image-text-to-text del original y está orientado a tareas de agente de juego y computer-use: interpretar la pantalla de un juego o aplicación de escritorio y ejecutar acciones sobre ella. La transformación aplicada se denomina SPX MP 3.5a y conserva el tokenizer y la configuración del modelo base.

El artefacto se distribuye como un paquete de pesos cuantizados (4,2 GB en el repositorio) acompañado de un manifiesto SPX y de un runtime propietario llamado BasicX for Lumine 2, que se suministra con la aplicación de escritorio para Windows. No se trata, por tanto, de un modelo pensado para servirse con vLLM o llama.cpp, sino de un componente que se ejecuta dentro de una aplicación portátil que descarga y verifica los pesos en el primer uso.

La relevancia del modelo es acotada: es una edición comunitaria de un modelo de investigación, con cero descargas en el momento de la consulta, licencia Apache 2.0 heredada del original y un rendimiento declarado de aproximadamente 792 ms de latencia P50 en caliente sobre una RTX 5070 para una repetición 720p con contexto de 128K generando 20 tokens. El propio autor reconoce que el objetivo de 500 ms y la finalización fiable de tareas largas siguen abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base LumineResearch/Lumine2; el autor no la detalla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (citado en la prueba de latencia del autor) |
| Tipos de cuantizacion | precisión mixta SPX MP 3.5a (transformación propietaria de pesos) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos cuantizados en archivo ZIP (`Lumine2-SPX-MP-3.5a.zip`) con manifiesto `archive.json`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Lumine 2 en la documentación proporcionada: no se especifica si es un transformer denso, un MoE, un modelo híbrido ni el número de parámetros. Lo único confirmado es que es un modelo multimodal image-text-to-text, es decir, acepta imágenes (capturas de pantalla) y texto como entrada y genera texto, lo que encaja con su uso como agente de computer-use.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La edición SPX no reentrena el modelo: aplica una transformación de pesos de precisión mixta sobre el checkpoint oficial, conservando el tokenizer y la configuración originales. El autor documenta el SHA-256 del índice del checkpoint fuente (`d5c7fee99574e9a05f901282aee04fc4fc3dccf094a659df48c6b8e9f39109c3`) como garantía de procedencia.

## Capacidades

- Generación de texto e interpretación de imágenes: el pipeline image-text-to-text permite procesar capturas de pantalla y producir descripciones o decisiones en texto.
- Agente de juego y computer-use: etiquetado explícitamente como `game-agent` y `computer-use`, orientado a leer HUD, objetivos y estado de pantalla para decidir acciones.
- Contexto largo: ventana de 128K tokens, útil para repeticiones o secuencias de frames extensas.
- Multilingüe limitado: solo inglés y chino.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y modo thinking: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: solo visión (image-text-to-text); audio no disponible.

## Casos de uso

- Automatización de tareas repetitivas en juegos: el modelo puede leer el HUD y los objetivos en pantalla y emitir acciones, integrándose en la app de escritorio de Stellaria Studio que gestiona la captura de ventana y la ejecución.
- Agentes de computer-use sobre Windows: seleccionar una ventana y enviar una tarea en lenguaje natural, con el modelo interpretando el estado visual de la aplicación para proponer el siguiente paso.
- Asistencia a jugadores noveles: analizar una captura de pantalla y explicar en inglés o chino qué objetivo está activo y qué acción conviene tomar.
- Pruebas de regresión de agentes visuales: usar la edición cuantizada como referencia ligera para comparar su reconocimiento visual frente al BF16 oficial, tal como hizo el autor con la muestra de HUD.
- Prototipado de pipelines de visión-lenguaje en local: al caber en una GPU de consumo como la RTX 5070, sirve para experimentar con contexto de 128K sin infraestructura de servidor.
- Investigación sobre cuantización: evaluar el impacto de la transformación SPX MP 3.5a en la fidelidad de reconocimiento visual y en la salida de lenguaje frente al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta una medición de latencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Latencia P50 en caliente | ~792 ms | RTX 5070, replay 720p, contexto 128K, 20 tokens generados |
| Objetivo de latencia | 500 ms | No alcanzado según el autor |
| Fidelidad de reconocimiento visual | Falla en 1 muestra de HUD emparejada | El BF16 oficial leyó el objetivo; esta edición no |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 4,2 GB, lo que sugiere que los pesos cuantizados caben en GPUs de consumo de gama media-alta, pero no se confirma el pico de VRAM en inferencia.
- GPU recomendadas: el autor valida una RTX 5070; no se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- GPU de consumo: sí, al menos la RTX 5070 según la prueba del autor.
- Opciones de despliegue: no se soportan vLLM, llama.cpp, Ollama ni TGI en la documentación; el único runtime indicado es BasicX for Lumine 2, incluido en la app de escritorio para Windows, con instalación offline extrayendo el ZIP en `Assets/Model/`.
- Latencia y throughput: ~792 ms P50 en caliente para 20 tokens en las condiciones descritas; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-SPX-Edition | no disponible | 128K | ~792 ms P50 en RTX 5070 (20 tokens) | Apache 2.0 | Hugging Face, 0 descargas |
| LumineResearch/Lumine2 (BF16) | no disponible | 128K (heredado) | Reconocimiento visual superior en la muestra de HUD del autor | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otras alternativas de computer-use | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos de la misma categoría (agentes visuales de computer-use) en parámetros, contexto o benchmarks.

## Limitaciones y advertencias

- La cuantización puede alterar la salida de lenguaje y el reconocimiento visual: el autor documenta un caso en el que el modelo oficial BF16 leyó un objetivo de HUD y esta edición no.
- El modelo no completa de forma fiable tareas largas de juego, según reconoce el propio autor.
- La latencia de ~792 ms supera el objetivo de 500 ms fijado por el desarrollador.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- Dependencia de un runtime propietario (BasicX for Lumine 2) y de una app de escritorio para Windows; no hay soporte documentado para servidores de inferencia estándar.
- Riesgo de alucinación: no cuantificado en la documentación; en tareas de agente visual, una lectura errónea de pantalla puede desencadenar acciones incorrectas.
- Sesgos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de los pesos y el runtime de terceros deben verificarse antes de integrarlo en producción.
- Modelo con nula tracción (0 descargas, 1 like) y publicado por un autor comunitario, no por el laboratorio original; no hay garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aethra2007/Lumine2-SPX-Edition
- Modelo base oficial: https://huggingface.co/LumineResearch/Lumine2
- Repositorio de la app de escritorio y adaptador: https://github.com/Stellaria-Studio/Lumine2-SPX-Edition
