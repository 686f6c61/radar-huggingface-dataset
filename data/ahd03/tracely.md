# ahd03/tracely

## Resumen

Masar es un adaptador LoRA sobre Qwen3-VL-8B-Instruct especializado en navegacion visual-linguistica (VLN) en entornos urbanos de exterior. Dado un par formado por una fotografia en primera persona y una instruccion en lenguaje natural del tipo "ve al banco de la izquierda", el modelo devuelve una trayectoria como una lista de puntos normalizados en coordenadas de imagen (x, y entre 0 y 1, origen en la esquina superior izquierda). Lo desarrolla el usuario ahd03 y se publica bajo licencia Apache 2.0.

La relevancia del modelo reside en su estrategia de entrenamiento: se ha ajustado exclusivamente con imagenes sinteticas renderizadas en Blender (8.392 muestras del split de entrenamiento de VLN Synthetic Scenes), sin datos reales, y aun asi mejora de forma sustancial la linea base en el benchmark NaviTrace (de -28,3 a 36,9 en la metrica global de la validacion). Es un ejemplo de transferencia de simulacion a evaluacion con escenas reales o realistas.

El adaptador congela el codificador visual del modelo base y entrena solo proyecciones de atencion y MLP del modelo de lenguaje con LoRA de rango 16. El repositorio ocupa 0,2 GB y requiere descargar el modelo base Qwen3-VL-8B-Instruct para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer vision-language Qwen3-VL-8B-Instruct (codificador visual congelado) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | No disponible (las instrucciones de entrenamiento provienen de los prompts de NaviTrace, en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Instruct, un modelo vision-language con codificador visual y modelo de lenguaje transformer. Durante el ajuste se congela el codificador visual y se insertan modulos LoRA de rango 16, alpha 32 y dropout 0,05 en las proyecciones de atencion y MLP del modelo de lenguaje. El entrenamiento usa 8.392 muestras sinteticas del split de entrenamiento de VLN Synthetic Scenes, imagenes renderizadas en Blender con personas simples y trafico estatico, a 896 px de resolucion.

La optimizacion se realizo durante 2 epocas con tasa de aprendizaje 1e-4, decaimiento coseno, batch de 16 y precision bf16. Se emplean los prompts de sistema y de usuario de NaviTrace, los mismos que en evaluacion, lo que alinea el formato de entrada y salida con el benchmark. La salida es una secuencia de coordenadas normalizadas serializada como lista de puntos, no texto libre descriptivo.

## Capacidades

- Navegacion visual-linguistica: genera trayectorias punto a punto a partir de una imagen en primera persona y una instruccion de destino.
- Razonamiento espacial sobre la escena: identifica obstaculos dinamicos y estaticos, terreno semantico y geometrico, accesibilidad y visibilidad.
- Salida estructurada: devuelve listas de coordenadas (x, y) normalizadas entre 0 y 1, aptas para postprocesado geometrico.
- Procesamiento de imagen unica: no mantiene memoria entre fotogramas ni soporta video.
- Soporte multilingue: no disponible; el entrenamiento usa prompts en ingles de NaviTrace.
- Tool calling y function calling: no disponible (no se documenta).
- Capacidades de agente multi-paso: no disponibles en el adaptador.
- Modo thinking o vision adicional: no disponible.

## Casos de uso

- Navegacion asistida para personas con discapacidad visual: el modelo traduce una instruccion verbal ("ve al banco de la izquierda") en una trayectoria sobre la imagen capturada por una camara corporal, que un modulo de guiado por voz puede convertir en indicaciones paso a paso.
- Robots de reparto de ultima milla en aceras: dado un objetivo semantico en la escena, el adaptador propone la ruta peatonal que evita obstaculos estaticos y dinamicos, util como capa de planificacion de alto nivel sobre el controlador local.
- Evaluacion de modelos VLN: sirve como referencia reproducible para medir la transferencia de datos sinteticos a escenarios de validacion de NaviTrace, con el codigo de puntuacion oficial.
- Prototipado rapido de interfaces de navegacion: al ser un adaptador de 0,2 GB sobre un modelo base abierto, permite iterar sobre prompts y escenas sin reentrenar el backbone.
- Investigacion en sim-to-real: el ajuste exclusivo con escenas de Blender permite estudiar hasta que punto la sintesis grafica cubre categorias como obstaculos dinamicos o terreno geometrico.
- Generacion de datos de entrenamiento para planificadores: las trayectorias producidas pueden usarse como pseudoetiquetas para entrenar o aumentar modelos de planificacion de movimiento en entornos peatonales.
- Analisis de accesibilidad urbana: la categoria de accesibilidad del benchmark permite comparar rutas propuestas frente a criterios de transitabilidad en aceras y cruces.

## Benchmarks y rendimiento

Resultados en los 500 escenarios Human del split de validacion de NaviTrace, con el codigo de puntuacion oficial (0 equivale a caminar recto, 100 a la trayectoria experta):

| Categoria | Qwen3-VL-8B antes | Masar |
|---|---:|---:|
| Global | -28,3 | 36,9 |
| Obstaculo dinamico | -25,0 | 50,5 |
| Obstaculo estatico | -23,7 | 41,1 |
| Terreno semantico | -24,0 | 39,7 |
| Terreno geometrico | -27,8 | 36,1 |
| Accesibilidad | -34,1 | 32,8 |
| Visibilidad | -27,6 | 30,3 |
| Normas sociales | -59,8 | 24,1 |

Referencia del leaderboard de NaviTrace (split de test oculto, no directamente comparable): experto humano 75,5; Gemini 2.5 Pro 35,4; GPT-5 21,1; Qwen3-VL-235B 19,3. Masar se ha medido en validacion y no se ha enviado al leaderboard.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB; el modelo base Qwen3-VL-8B-Instruct en bf16 requiere aproximadamente 16 GB de VRAM solo para pesos, mas memoria para activaciones y el codificador visual a 896 px.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bf16 con margen limitado.
- En GPU de consumo: cabe en RTX 4090 y, con cuantizacion del modelo base, en GPUs de 16-24 GB; no se documentan recetas de cuantizacion especificas para el adaptador.
- Despliegue: el ejemplo oficial usa transformers, peft y el procesador de Qwen3-VL. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI; la integracion de adaptadores LoRA en estos motores depende del soporte del modelo base.
- Latencia y throughput: no disponibles. La generacion esta limitada a 256 tokens nuevos con decodificacion greedy en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NaviTrace (Human) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Masar (adaptador) | 8B base + LoRA r16 | No disponible | 36,9 (validacion) | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct sin ajustar | 8B | No disponible | -28,3 (validacion) | No disponible en la informacion | Hugging Face |
| Gemini 2.5 Pro | No disponible | No disponible | 35,4 (test oculto) | Propietaria | API |
| GPT-5 | No disponible | No disponible | 21,1 (test oculto) | Propietaria | API |
| Qwen3-VL-235B | 235B | No disponible | 19,3 (test oculto) | No disponible en la informacion | Hugging Face |

Las cifras de Masar y de Qwen3-VL-8B sin ajustar corresponden a validacion; las del resto, al test oculto, por lo que la comparacion no es estrictamente homogenea.

## Limitaciones y advertencias

- Solo embodiment humano: no se ha entrenado ni evaluado para robots con otras morfologias o cinematica distinta.
- Entrenamiento exclusivamente sintetico con personas simples y trafico estatico; el dominio real puede diferir y las normas sociales son la categoria mas debil (24,1 frente a 50,5 en obstaculos dinamicos).
- Entrada de imagen unica sin memoria de fotogramas anteriores, lo que limita la navegacion continua y el seguimiento temporal.
- Riesgo de alucinacion de trayectorias plausibles pero no transitables en escenas fuera de distribucion.
- Idiomas: no se documenta soporte multilingue; los prompts de entrenamiento estan en ingles.
- Evaluacion solo en validacion, sin envio al leaderboard; la comparacion con modelos del test oculto no es directamente equivalente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-8B-Instruct y de los datasets empleados.
- El repositorio tiene pocas descargas (80) y ningun like; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahd03/tracely
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset de escenas sinteticas: https://huggingface.co/datasets/ahd03/vln-synthetic-scenes
- Dataset NaviTrace: https://huggingface.co/datasets/leggedrobotics/navitrace
