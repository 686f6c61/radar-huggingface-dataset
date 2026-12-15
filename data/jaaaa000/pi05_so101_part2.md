# jaaaa000/pi05_so101_part2

## Resumen

`jaaaa000/pi05_so101_part2` es un fine-tune de π₀.₅ (Pi05), un modelo Vision-Language-Action (VLA) desarrollado originalmente por Physical Intelligence, adaptado aquí por el usuario `jaaaa000` para una tarea concreta de pick-and-place con un brazo robótico de bajo coste SO-101. El modelo recibe dos imágenes de cámara (`top` y `side`), el estado de las articulaciones y una instrucción en lenguaje natural, y predice una secuencia de acciones de 6 dimensiones (5 articulaciones más pinza).

El fine-tune se realizó con LeRobot 0.6.0 sobre 96 episodios (61.358 frames a 30 FPS) de un dataset propio con cuatro tareas: colocar una esponja azul o roja en la bandeja izquierda o derecha. Se congeló el backbone visión-lenguaje y solo se entrenaron el expert de acciones y cuatro capas pequeñas de entrada/salida (0,69 B de 4,1 B parámetros entrenables).

Es relevante como ejemplo reproducible de adaptación de un VLA a hardware asequible (SO-101) con un presupuesto de cómputo modesto (una A40 durante 19 horas) y como referencia de las limitaciones prácticas de estos modelos: la tasa de éxito en evaluación real fue del 46 % con instrucciones del conjunto de entrenamiento y del 17 % con peticiones nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (π₀.₅, Pi05) con action expert; backbone visión-lenguaje congelado en el fine-tune |
| Parametros totales | 4.143.404.816 (~4,1 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo se carga en 16 bits según LeRobot) |
| Idiomas soportados | no disponible (instrucciones en inglés en las tareas de entrenamiento) |
| Licencia | gemma |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `lerobot/pi05_base`, la implementación en LeRobot de π₀.₅ de Physical Intelligence (paper arXiv:2504.16054). π₀.₅ es un modelo Vision-Language-Action que combina un backbone de visión-lenguaje con un "action expert" que genera acciones motoras condicionadas por las observaciones visuales, el estado del robot y la instrucción textual. En esta adaptación, el backbone visión-lenguaje se mantuvo congelado y solo se entrenaron el action expert y cuatro capas pequeñas de entrada/salida: 0,69 B de los 4,1 B parámetros fueron entrenables, de los cuales 0,43 B reciben gradiente.

El entrenamiento usó 96 de los 99 episodios del dataset `jaaaa000/so101_part2` (se excluyeron los episodios 12, 15 y 25), con 61.358 frames a 30 FPS. Configuración: 11.500 pasos, batch size 32, optimizador AdamW con decaimiento coseno y warm-up, learning rate pico de 2,5e-5, semilla 1000, LeRobot 0.6.0, sobre una NVIDIA A40 alquilada durante 19 h 12 min. Tres desviaciones respecto a la receta estándar de LeRobot: (1) solo se entrenó el action expert y capas in/out; (2) el action expert se mantuvo en 32 bits durante el entrenamiento (la receta estándar guarda los parámetros en 16 bits, donde las tablas de pesos grandes del action expert no se mueven a ese learning rate); (3) los cuantiles de estado y acción se calcularon sobre todos los frames, no como media de rangos por episodio. Al cargar, LeRobot convierte el modelo a 16 bits; el autor no midió el efecto de esa conversión sobre las acciones.

## Capacidades

- Control robótico pick-and-place: recibe dos imágenes (480x640, cámaras `top` y `side`), estado de 6 dimensiones (5 articulaciones + pinza) y una instrucción en lenguaje natural, y predice una secuencia de acciones de 6 dimensiones.
- Comprensión de instrucciones en lenguaje natural limitada a cuatro frases de entrenamiento: "Put the blue sponge in the left tray", "Put the blue sponge in the right tray", "Put the red sponge in the left tray", "Put the red sponge in the right tray".
- Ejecución con chunking de acciones: genera chunks de 50 acciones (0,58 s por chunk en una RTX 3060 de 12 GB).
- No incluye el paso de generación de subtarea en texto que sí tiene el π₀.₅ publicado: en la versión de LeRobot el modelo actúa directamente sobre la frase.
- No dispone de tool calling, modo de razonamiento explícito, visión generalista fuera del dominio de las cámaras de entrenamiento, ni capacidades multilingües documentadas.

## Casos de uso

- Automatización de pick-and-place en laboratorio con brazo SO-101: el modelo está entrenado específicamente para colocar esponjas en bandejas según una instrucción; es adecuado para prototipos de manipulación con hardware de bajo coste y dos webcams fijas.
- Base para fine-tunes adicionales: al ser un fine-tune de `lerobot/pi05_base` con solo el action expert entrenable, sirve como punto de partida para adaptar π₀.₅ a otras tareas de manipulación con SO-101 sin reentrenar el backbone visión-lenguaje.
- Investigación en VLA con presupuesto reducido: reproduce el flujo completo de LeRobot (dataset, entrenamiento, evaluación en robot real) en una sola GPU A40 durante menos de 20 horas, útil para estudiar recetas de fine-tune.
- Evaluación de robustez ante instrucciones nuevas: el modelo permite medir la brecha entre instrucciones vistas (46 % de éxito) y peticiones reformuladas o indirectas (17 %), un caso de estudio sobre generalización lingüística en políticas robóticas.
- Integración con un policy de alto nivel: el modelo funciona mejor cuando un VLM de alto nivel traduce la petición del usuario a una de las cuatro frases de entrenamiento (46 % frente a 17 %); es adecuado como capa de ejecución de un sistema jerárquico.
- Benchmark de referencia para comparar políticas entrenadas con LeRobot sobre el mismo dataset `jaaaa000/so101_part2`, ya que el autor documenta configuración, hardware y resultados de evaluación real.

## Benchmarks y rendimiento

Evaluación en robot real, una tarde, 30 s por ensayo, con chunking en tiempo real, objetos extra no vistos en entrenamiento y 24 peticiones nuevas (reformulaciones, adivinanzas, peticiones que señalan un objeto). Éxito = esponja correcta en bandeja correcta.

| Tarea | Ensayos | Éxitos | Tasa de éxito |
|---|---|---|---|
| Frase de entrenamiento elegida por un policy de alto nivel (VLM) para la petición | 24 | 11 | 46 % |
| Petición nueva dada directamente al modelo | 24 | 4 | 17 % |

Notas del autor: el policy de alto nivel respondió "not possible" a una petición, que no se ejecutó y cuenta como fallo en la primera fila. La mayoría de fallos fueron aproximaciones fallidas: la pinza se quedó suspendida o cerró al lado de la esponja. En una mesa vacía con las frases de entrenamiento el autor reporta éxito en todos los intentos informales, sin test contabilizado.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,7 GiB de pesos en una RTX 3060 (12 GB) según el autor; el modelo se carga en 16 bits.
- GPU recomendadas: NVIDIA A40 (usada para entrenamiento, 19 h 12 min); para inferencia, una RTX 3060 de 12 GB es suficiente según la medición del autor.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB (8,7 GiB de pesos); no hay datos para GPUs de 8 GB.
- Opciones de despliegue: LeRobot 0.6.0 (carga como política `pi05`); no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto generativo estándar.
- Latencia y throughput: un chunk de 50 acciones tarda 0,58 s en una RTX 3060 de 12 GB; evaluación real con chunking en tiempo real y 30 s por ensayo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jaaaa000/pi05_so101_part2` | ~4,1 B (0,69 B entrenables) | no disponible | 46 % / 17 % en robot real (24 ensayos cada uno) | gemma | Hugging Face (0 descargas, 0 likes) |
| `lerobot/pi05_base` | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face |
| π₀.₅ de Physical Intelligence (publicado) | no disponible en la información | no disponible | no disponible | no disponible | blog y paper de Physical Intelligence |

No se dispone de datos suficientes en la información proporcionada para comparar con otras políticas robóticas (por ejemplo, ACT o Diffusion Policy de LeRobot) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Dominio muy restringido: un brazo, una mesa, posiciones de cámara fijas y cuatro frases de entrenamiento. El propio autor lo describe como el registro de un experimento, no como una política general.
- Generalización lingüística pobre: 17 % de éxito con peticiones nuevas frente a 46 % con las frases de entrenamiento; el modelo no interpreta bien reformulaciones, adivinanzas ni referencias indirectas a objetos.
- Fallos frecuentes de aproximación: la pinza se queda suspendida o cierra al lado de la esponja, lo que sugiere precisión limitada en la fase de agarre.
- Evaluación estadísticamente débil: un solo entrenamiento, una tarde de pruebas y un ensayo por petición; no hay intervalos de confianza ni repeticiones.
- Objetos no vistos en entrenamiento degradan el rendimiento; no hay datos sobre robustez a cambios de iluminación, posición de cámara o mesa.
- Conversión a 16 bits al cargar: el action expert se entrenó en 32 bits y el autor no midió el efecto de la conversión sobre las acciones.
- Licencia `gemma`: el autor indica que es la etiqueta de licencia de la model card del modelo base en el momento de publicar; conviene revisar los términos de la licencia Gemma antes de uso comercial.
- Sin datos de sesgos, alucinación en texto ni soporte multilingüe; el modelo no es un generador de texto general.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaaaa000/pi05_so101_part2
- Dataset de entrenamiento: https://huggingface.co/datasets/jaaaa000/so101_part2
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Paper de π₀.₅: https://arxiv.org/abs/2504.16054
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
