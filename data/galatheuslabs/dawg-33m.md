# galatheuslabs/dawg-33m

## Resumen

DAWG-33M es un modelo experimental de generacion de texto en ingles desarrollado por galatheuslabs, disenado para ejecutarse integramente en el navegador mediante WebAssembly y WebGPU. Su propuesta central no es el rendimiento bruto, sino un esquema de compresion estructural: en lugar de almacenar las matrices completas de un transformer denso de 24 capas, el checkpoint guarda una representacion aprendida compacta de 33,5 millones de parametros a partir de la cual se generan los pesos de las capas en tiempo de inferencia.

El modelo tiene una anchura oculta de 1.024 y 16 cabezas de atencion, con una ventana de contexto de 1.024 tokens en entrenamiento y 256 tokens en el runtime de navegador. Se entreno sobre 409,6 millones de objetivos de prediccion de siguiente token procedentes de la muestra FineWeb-Edu 10BT con tokenizacion GPT-2. Es relevante como pieza de investigacion sobre generacion de pesos por capas, compresion de checkpoints y despliegue local sin servidor, no como alternativa a modelos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con generacion de pesos por capas (tiles de 64 pesos, MLP local y ocho bancos decodificadores compartidos) |
| Parametros totales | 33.514.352 almacenados (equivalente denso de la misma forma: 354.823.168) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens en entrenamiento; 256 tokens en el runtime de navegador |
| Tipos de cuantizacion | FP16 en almacenamiento; expansion a FP32 en computo |
| Idiomas soportados | Ingles |
| Licencia | no disponible |
| Formato de pesos | `model.f16` (array little-endian de valores FP16 de diseno fijo) y `model.json` con recuento de objetivos y digest SHA-256; no compatible con cargadores genericos de Transformers |

## Arquitectura y entrenamiento

DAWG-33M es un transformer de 24 capas con anchura oculta de 1.024 y 16 cabezas de atencion. Cada tile cubre 64 pesos; un MLP local junto con ocho bancos decodificadores compartidos mapean codigos de cuatro valores a esos tiles. Actualizaciones recurrentes propagan los codigos entre capas y correcciones de rango 16 especializan cada proyeccion. La tabla de tokens de entrada y salida es factorizada de rango 512, y los embeddings posicionales se generan a partir de 128 valores aprendidos por posicion.

El entrenamiento utilizo 409.600.000 objetivos de prediccion de siguiente token de la muestra FineWeb-Edu 10BT con tokenizacion GPT-2. En el paso 12.500 la evaluacion de entrenamiento midio 4,0627 nats por token sobre 65.536 objetivos de validacion muestreados; esa cifra es anterior a la exportacion a FP16. No se menciona RLHF, DPO ni ajuste por instrucciones. La innovacion tecnica destacable es el ratio de almacenamiento de 10,59x en parametros respecto a un transformer denso de la misma forma (67.028.704 bytes de carga FP16), a costa de expandir los pesos en tiempo de ejecucion.

## Capacidades

- Generacion de texto y completado de secuencias en ingles (modelo base, sin ajuste por instrucciones).
- Inferencia local en navegador mediante WebAssembly y WebGPU, con los datos de texto sin salir del dispositivo.
- Generacion de pesos de capas del transformer en tiempo de ejecucion desde una representacion compacta.
- Inspeccion de probabilidades de siguiente token (el autor propone probar "A triangle has three" a temperatura cero).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles.

## Casos de uso

- Demostracion educativa de generacion de pesos por capas: el modelo permite explorar en el navegador como un MLP local y bancos decodificadores compartidos reconstruyen las matrices de 24 capas, con un tutorial publicado por el autor.
- Inferencia privada en el cliente: aplicaciones web que necesitan completado de texto sin enviar datos a un servidor, aprovechando que el runtime de navegador mantiene el texto en el dispositivo.
- Investigacion sobre compresion de checkpoints: el ratio de 10,59x en recuento de parametros sirve como referencia reproducible para comparar tecnicas de representacion compacta de pesos frente a cuantizacion clasica.
- Prototipado de pipelines WebGPU: desarrolladores que quieran validar un runtime de inferencia en navegador con un modelo de 67 MB de carga FP16 y unos cientos de MB de memoria de trabajo.
- Experimentos de evaluacion de modelos base pequenos: util para medir perplejidad y comportamiento de repeticion en modelos entrenados con menos de 500 millones de objetivos, antes de escalar.
- Pruebas de tokenizacion GPT-2 en entornos restringidos: el checkpoint usa GPT-2 tokenization, lo que facilita integrarlo en herramientas que ya emplean ese vocabulario.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de evaluacion (paso 12.500, 65.536 objetivos de validacion) | 4,0627 nats por token |
| Objetivos de entrenamiento | 409.600.000 |
| Ratio de almacenamiento FP16 (parametros) | 10,59x |
| Carga de pesos FP16 | 67.028.704 bytes |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que el modelo denso equivalente puede diferir en calidad de prediccion y velocidad.

## Requisitos de hardware

- VRAM estimada: no aplica en el runtime de navegador; el autor indica que la expansion a FP32 requiere varios cientos de MB de memoria de trabajo.
- GPU recomendadas: no disponible; el runtime depende de WebGPU, por lo que se necesita un navegador con soporte WebGPU y una GPU compatible.
- Cabe en GPU de consumo: si, en el sentido de que el runtime de navegador esta pensado para equipos cliente; no se especifican modelos concretos.
- Opciones de despliegue: runtime de navegador DAWG (WebAssembly + WebGPU). vLLM, llama.cpp, Ollama y TGI no son compatibles, ya que los cargadores genericos de Transformers no interpretan `model.f16`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| DAWG-33M | 33,5 M almacenados (354,8 M densos equivalentes) | 1.024 entrenamiento / 256 navegador | no disponible | `model.f16` + runtime WebGPU propio |
| GPT-2 small | 124 M | 1.024 | MIT (segun publicacion original) | safetensors, GGUF; multiples runtimes |
| GPT-2 medium | 355 M | 1.024 | MIT (segun publicacion original) | safetensors, GGUF; multiples runtimes |
| Modelos comparables de generacion de pesos por capas | no disponible | no disponible | no disponible | no disponible |

La comparativa con GPT-2 es por forma y escala de parametros densos equivalentes, no por calidad: DAWG-33M se entreno con 409,6 millones de objetivos, muy por debajo de los volumenes habituales de modelos de ese tamano.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni fine-tuning de seguridad; no debe usarse como asistente conversacional.
- El autor advierte de que las muestras largas suelen repetirse o producir afirmaciones falsas.
- Riesgo de reproducir sesgos y contenido danino presente en texto web (FineWeb-Edu).
- Solo ingles; sin capacidades multilingues.
- Contexto efectivo de 256 tokens en el runtime de navegador, muy limitado para tareas de contexto largo.
- Licencia no disponible: no se puede confirmar el permiso de uso comercial.
- El formato de pesos es propietario y requiere el runtime DAWG; no hay integracion con ecosistemas estandar de inferencia.
- La perdida reportada (4,0627 nats por token) es anterior a la exportacion a FP16 y no refleja el comportamiento del checkpoint final.
- La propia model card indica que el modelo denso equivalente puede diferir en calidad y velocidad, por lo que el ratio de 10,59x no implica paridad funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galatheuslabs/dawg-33m
- Demo en navegador: https://galatheus-labs.github.io/dawg/paper/demo/
- Tutorial sobre generacion de capas: https://galatheus-labs.github.io/dawg/paper/tutorial.html
- Dataset FineWeb-Edu (muestra 10BT): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9
