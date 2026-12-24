# galatheuslabs/dawg-33m

## Resumen

DAWG-355M-d4 es un modelo experimental de generacion de texto en ingles desarrollado por galatheuslabs. Se presenta como un transformer de forma 355M (24 capas, ancho 1.024, 16 cabezas) pero con un almacenamiento de solo 33,51 millones de parametros: los pesos de cada proyeccion no se guardan de forma densa, sino como codigos de cuatro valores aprendidos que un runtime reemplaza dinamicamente por tiles de pesos. La idea es reducir la huella en disco y memoria aproximadamente 10,59 veces respecto a un transformer denso de la misma forma.

El checkpoint entrenado procesa audios de hasta 1B de tokens (1.000.013.824 objetivos de prediccion) sobre la muestra FineWeb-Edu 10BT con tokenizacion GPT-2. Su relevancia actual es practica y de investigacion: el modelo se orienta a inferencia local en navegador mediante WebAssembly y WebGPU, de modo que el texto permanece en el dispositivo del usuario. Con una ventana de contexto de 1.024 tokens en entrenamiento (256 en navegador) y sin ajuste de instrucciones, esta pensado para experimentar con generacion dinamica de capas y no como modelo de produccion.

Al tratarse de un checkpoint base de 33,5M de parametros almacenados y con una calidad que el propio autor describe como limitada (perplejidad de 46,93 en NLL 3,8486), debe evaluarse como prototipo tecnico, no como alternativa competitiva a transformers densos de tamano equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer experimental con generacion dinamica de pesos (tiles codificados, MLP local y bancos de decoders compartidos); 24 capas, ancho 1.024, 16 cabezas |
| Parametros totales | 33.514.352 almacenados (equivale a 354.823.168 en un transformer denso de la misma forma) |
| Parametros activos | No aplica (no es MoE); los pesos se reconstruyen en ejecucion |
| Longitud de contexto | 1.024 tokens en entrenamiento; 256 tokens en el runtime de navegador |
| Tipos de cuantizacion | FP16 para almacenamiento; el navegador expande a FP32 para calculo |
| Idiomas soportados | Ingles |
| Licencia | No disponible |
| Formato de pesos | `model.f16` (array little-endian de FP16 de layout fijo) + `model.json` (contador de objetivos y digest SHA-256); no compatible con cargadores Transformers genericos |

## Arquitectura y entrenamiento

Cada tile cubre 64 pesos. Un MLP local y ocho bancos de decoders compartidos mapean codigos de cuatro valores (`d4`) a tiles completos de pesos; actualizaciones recurrentes trasladan esos codigos entre capas, y correcciones de rango 16 especializan cada proyeccion. La tabla de tokens usa una factorizacion de rango 512 compartida entre entrada y salida, y los embeddings posicionales se generan a partir de 128 valores aprendidos por posicion. En el navegador, el runtime computa con los codigos generados y las correcciones de bajo rango sin materializar todas las matrices expandidas, aunque necesita varios cientos de MB de memoria de trabajo al expandir a FP32.

El entrenamiento cubrio 1.000.013.824 objetivos de prediccion de siguiente token procedentes de la muestra FineWeb-Edu 10BT (tokenizacion GPT-2), en 30.518 actualizaciones de 32.768 objetivos cada una. No se menciona RLHF, DPO ni ajuste de seguridad. La comparativa principal del autor frente a un transformer denso de la misma forma (ambos con 573.440.000 objetivos, 65.536 objetivos de validacion, semilla 1234) arroja NLL 3,9599 / perplejidad 52,45 para DAWG frente a NLL 3,3732 / perplejidad 29,17 del denso, es decir, cerca de un 80% mas de perplejidad con el 9,45% de los parametros almacenados. Frente a un transformer denso pequeno de 33.540.528 parametros (12 capas x 336), entrenado sobre la misma secuencia de objetivos y evaluado en 999.424 objetivos, DAWG obtiene perplejidad 46,93 frente a 45,72 (2,65% peor).

## Capacidades

- Generacion de texto y completado autoregresivo basico (text completion) en ingles.
- Razonamiento de siguiente token a corta distancia: el autor recomienda probar prefijos cortos como "A triangle has three" a temperatura cero e inspeccionar las probabilidades.
- Inferencia local en navegador mediante WebAssembly y WebGPU, con los datos del usuario sin salir del dispositivo.
- No soporta tool calling ni function calling (checkpoint base sin ajuste).
- No soporta agentes ni razonamiento multi-paso estructurado.
- Sin capacidades de vision, audio ni modo de razonamiento explicito (no hay etiquetas think).
- Multilingue limitado al ingles: el dataset de entrenamiento es exclusivamente en ingles.

## Casos de uso

- Experimentacion con generacion dinamica de capas: el modelo permite estudiar como un runtime reconstruye proyecciones a partir de codigos de cuatro valores y correcciones de rango 16, con una relacion de almacenamiento de 10,59x frente a un denso de la misma forma.
- Inferencia privada en navegador: integrado con el runtime WebGPU/WASM del proyecto, sirve para demos de autocompletado cuyo texto nunca abandona el dispositivo del usuario, con 256 tokens de contexto.
- Docencia y divulgacion sobre compresion de pesos: la comparativa publicada (DAWG frente a denso de igual forma y frente a denso pequeno de igual presupuesto) es material concreto para discutir las diferencias entre parametros almacenados y capacidad efectiva.
- Investigacion sobre escalado a presupuesto fijo: reproducir la curva de NLL durante el entrenamiento (con ventaja de DAWG a 100M, 360,45M y derrota a partir de 368,64M de objetivos) para estudiar el compromiso entre computo y almacenamiento.
- Prototipado de pipelines de cuantizacion y serializacion: `model.f16` + `model.json` con digest SHA-256 permite validar formatos de layout fijo y verificacion de integridad en distribucion de modelos diminutos.
- Tests de regresion de runtimes de inferencia: un modelo de 33,5M de parametros almacenados con forma 355M es un banco de pruebas barato para implementaciones WebGPU/WASM que cargan pesos reconstruidos en tiempo de ejecucion.

## Benchmarks y rendimiento

Datos publicados por el autor. Las dos tablas usan presupuestos de entrenamiento y muestras de validacion distintos, por lo que deben compararse solo dentro de cada tabla.

Comparativa frente a un transformer denso de la misma forma (mismo punto de entrenamiento: 573.440.000 objetivos, 65.536 objetivos de validacion, semilla 1234):

| Modelo | Parametros almacenados | NLL (nats/token) | Perplejidad |
|---|---:|---:|---:|
| DAWG-355M-d4 | 33.514.352 | 3,9599 | 52,45 |
| Denso 355M | 354.823.168 | 3,3732 | 29,17 |

Comparativa a igual presupuesto de almacenamiento (checkpoint final, 999.424 objetivos de validacion en 976 ventanas no solapadas, BF16 autocast antes de la conversion a FP16):

| Modelo | Capas x ancho | Parametros almacenados | NLL (nats/token) | Perplejidad |
|---|---:|---:|---:|---:|
| DAWG-355M-d4 | 24 x 1.024 | 33.514.352 | 3,8486 | 46,93 |
| Transformer denso pequeno | 12 x 336 | 33.540.528 | 3,8225 | 45,72 |

Evolucion sobre la muestra de 65.536 objetivos: DAWG fue mejor a 100M objetivos (NLL 4,7954 frente a 5,1120) y a 360,45M, pero el denso pequeno tomo ventaja a 368,64M objetivos y la mantuvo hasta el final. El autor advierte que se trata de un solo par de ejecuciones, una semilla y un presupuesto de entrenamiento, por lo que no permite extrapolar una relacion general.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; los pesos FP16 ocupan 67.028.704 bytes (unos 64 MiB), y el runtime de navegador necesita "varios cientos de MB" de memoria de trabajo al expandir a FP32.
- GPU recomendadas: no disponible; el autor solo indica que el runtime de navegador usa WebGPU.
- Cabe en tarjeta grafica de consumo: si, por el reducido peso almacenado y la expansion en ejecucion, aunque no se detallan modelos concretos de GPU.
- Opciones de despliegue: runtime de navegador DAWG sobre WebAssembly y WebGPU (model.f16 + model.json). Los cargadores genericos de Transformers no pueden interpretar el archivo directamente.
- Latencia y throughput estimados: no disponibles. El autor senala que el denso de la misma forma puede diferir tanto en calidad como en velocidad.

## Comparativa con modelos similares

| Modelo | Capas x ancho | Parametros almacenados | Contexto | Perplejidad (val. 999.424 objetivos) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| DAWG-355M-d4 | 24 x 1.024 | 33.514.352 | 1.024 (256 en navegador) | 46,93 | No disponible | Hugging Face + demo en navegador |
| Denso 355M (referencia del autor) | 24 x 1.024 | 354.823.168 | No disponible | 29,17 (val. 65.536 objetivos) | No disponible | Referencia interna del paper |
| Denso pequeno 33,5M (referencia del autor) | 12 x 336 | 33.540.528 | No disponible | 45,72 | No disponible | Referencia interna del paper |

No se han identificado en la informacion disponible otros modelos de terceros directamente comparables.

## Limitaciones y advertencias

- La perplejidad es superior a la de un denso de la misma forma (52,45 frente a 29,17) y ligeramente superior a la de un denso pequeno de igual presupuesto (46,93 frente a 45,72); la relacion de almacenamiento de 10,59x no implica calidad equivalente.
- Checkpoint base sin ajuste de instrucciones ni fine-tuning de seguridad: puede reproducir sesgos y contenido perjudicial presente en texto web.
- El autor advierte que las muestras largas suelen repetirse o contener afirmaciones falsas; el riesgo de alucinacion es alto dado el tamano y el ajuste.
- Contexto limitado: 1.024 tokens en entrenamiento y solo 256 tokens en el runtime de navegador, lo que descarta tareas de documento largo.
- Idioma unico: ingles; no hay datos de rendimiento multilingue.
- Formato propietario (`model.f16`/`model.json`) incompatible con vLLM, llama.cpp, Ollama, TGI o Transformers sin un runtime propio, lo que restringe su integracion.
- Licencia no disponible: no puede verificarse el uso comercial; conviene tratarlo como restringido hasta que el autor la publique.
- Resultados de las comparativas basados en una sola semilla, un unico presupuesto de entrenamiento y arquitecturas de referencia elegidas por el autor.
- Requisito adicional de memoria en el navegador (varios cientos de MB) para expandir a FP32, potencialmente problematico en dispositivos moviles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galatheuslabs/dawg-33m
- Demo en navegador: https://galatheus-labs.github.io/dawg/paper/demo/
- Tutorial del proyecto: https://galatheus-labs.github.io/dawg/paper/tutorial.html
- Dataset FineWeb-Edu (muestra 10BT): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9
