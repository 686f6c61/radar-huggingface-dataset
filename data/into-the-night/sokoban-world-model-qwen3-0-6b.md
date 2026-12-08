# into-the-night/sokoban-world-model-qwen3-0.6b

## Resumen

Sokoban World Model (Qwen3-0.6B, v4) es un ajuste fino completo del modelo base Qwen/Qwen3-0.6B-Base, desarrollado por el autor independiente into-the-night (Abhay Shukla), que convierte un modelo de lenguaje de 0,6 mil millones de parametros en un modelo de mundo para el juego Sokoban. Dado un tablero y una accion, el modelo escribe el estado resultante, es decir, predice las consecuencias fisicas de las acciones en lugar de elegir movimientos. No es un solucionador de Sokoban ni un agente de planificacion.

El modelo resuelve una pregunta de investigacion concreta: como aprende un modelo de lenguaje las consecuencias (la fisica de un entorno) frente a la estrategia (que movimiento es bueno), y que hace falta para que un modelo de mundo textual generalice fuera de sus datos de entrenamiento. Sokoban es un banco de pruebas ideal porque sus reglas son deterministas y un simulador exacto permite verificar cada prediccion. El proyecto se inspira en el Code World Model de Meta FAIR (arXiv 2510.02387).

La relevancia actual es metodologica: demuestra que un modelo de 0,6B, entrenado con 12.000 transcripciones generadas por simulador y aumentacion de coordenadas, mantiene una supervivencia del 98-100% a 32 pasos en tableros y numeros de cajas no vistos durante el entrenamiento. Es un artefacto de investigacion, no un producto: su formato de entrada es estricto y no tiene nocion de objetivos ni de valor de las jugadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea float16) |
| Idiomas soportados | no disponible (el modelo opera sobre un formato de transcripcion en ingles con simbolos de rejilla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de Qwen3 con 596 millones de parametros, ajustado completamente (full fine-tune) desde Qwen/Qwen3-0.6B-Base con pesos maestros en fp32 y autocast en fp16, sobre una unica GPU Kaggle T4. Los datos consisten en 12.000 transcripciones (aproximadamente 100.000 estados supervisados) generadas por un simulador exacto de Sokoban, con tableros de 6x6 a 8x8, entre 1 y 4 cajas y transcripciones de hasta 16 pasos, sesgando las acciones hacia interacciones con cajas.

La innovacion tecnica clave esta en la aumentacion: letras de caja aleatorias (A-H) y un desplazamiento aleatorio de 0 a 4 sumado a cada coordenada escrita, de modo que el modelo no puede aprender atajos como "7 significa muro". El objetivo de perdida se aplica solo a los tokens de estado, con teacher forcing durante 2 epocas, learning rate 5e-5 y tamano de lote 16. El formato de una linea por objeto con cabecera BOXES fue lo que permitio generalizar al numero de cajas, y el desplazamiento de coordenadas lo que permitio generalizar al tamano de tablero.

## Capacidades

- Prediccion de dinamica determinista: dado un estado de Sokoban y una accion (UP, DOWN, LEFT, RIGHT), genera el siguiente estado exacto en el formato de transcripcion.
- Prediccion autoregresiva multi-paso: lee sus propias predicciones y mantiene la coherencia durante 32 o mas pasos.
- Generalizacion a tamanos de tablero no vistos: funciona en tableros de 9x9 y 10x10 pese a entrenarse solo hasta 8x8.
- Generalizacion al numero de cajas: maneja 5 cajas (no vistas en entrenamiento) con 98% de supervivencia y 6 cajas con 80%.
- Generacion de texto en formato estructurado: cabecera con SIZE, filas de rejilla, WALLS, BOXES, bloques STATE y ACTION terminados en END.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso orientado a objetivos (solo simulacion de dinamica).
- Capacidades multilingues: no disponibles; el modelo esta especializado en un formato en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Verificacion de simuladores: usar el modelo como oraculo independiente que predice el siguiente estado y comparar con la salida de un simulador propio para detectar discrepancias en la implementacion de reglas de Sokoban.
- Planificacion con busqueda externa: combinar el modelo de mundo con un procedimiento de busqueda y un evaluador de estados para explorar secuencias de acciones sin necesidad del simulador original, tal como indica el autor.
- Investigacion sobre modelos de mundo: estudiar como un modelo de lenguaje aprende fisica determinista frente a estrategia, y analizar la generalizacion fuera de distribucion en tamano de tablero y numero de objetos.
- Generacion de datos sinteticos de Sokoban: producir trayectorias de estados coherentes para aumentar conjuntos de datos de entrenamiento o de evaluacion en tareas de razonamiento sobre entornos.
- Docencia y divulgacion: ilustrar de forma reproducible (una T4 de Kaggle) el ajuste fino completo de un modelo de 0,6B y la construccion de un modelo de mundo textual.
- Pruebas de robustez de modelos pequenos: evaluar la degradacion de coherencia autoregresiva a 32 pasos y el efecto de errores tempranos propagados, como hace el propio autor en sus versiones v5 y v6.
- Prototipado de entornos grid-world: adaptar el formato de transcripcion a otros dominios de rejilla deterministas para experimentar con modelos de mundo a pequena escala.

## Benchmarks y rendimiento

La metrica es la supervivencia a 32 pasos: proporcion de 40 transcripciones retenidas que siguen siendo exactas tras leer las propias salidas del modelo durante 32 pasos, el doble del horizonte de entrenamiento.

| Conjunto de prueba | Supervivencia |
|---|---|
| En rango (tableros 6-8, 1-3 cajas) | 98% |
| 8x8, 4 cajas | 100% |
| 8x8, 5 cajas (numero no visto) | 98% |
| Tableros 9x9 (tamano no visto) | 100% |
| Tableros 10x10 (tamano no visto) | 100% |
| 8x8, 6 cajas (dos mas que en entrenamiento) | 80% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16 para los 596 millones de parametros, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF, no publicados) cabria en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; el autor entreno en una unica T4 de Kaggle.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag text-generation-inference) y endpoints compatibles; llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles. La generacion usa decodificacion greedy (do_sample=False) con max_new_tokens=60 y parada en la cadena END.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sokoban World Model (Qwen3-0.6B, v4) | 596 M | no disponible | Modelo de mundo para Sokoban | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B-Base | 596 M | no disponible | Modelo de lenguaje general | Apache 2.0 | Hugging Face |
| Meta FAIR Code World Model | no disponible | no disponible | Modelo de mundo para codigo | no disponible | paper arXiv 2510.02387 |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se recupera de sus propios errores: casi todos los fallos son un desliz temprano arrastrado indefinidamente; el entrenamiento de recuperacion (v5 y v6) redujo la supervivencia al 25-57%, por lo que esta version no lo incorpora.
- Formato estrecho: solo entiende la transcripcion descrita, con tableros cuadrados de hasta aproximadamente 10x10 y hasta unas 6 cajas.
- Solo modela dinamica: no tiene nocion de objetivos, valores ni de cual es una buena jugada; no es un solucionador de Sokoban.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir estados sintacticamente validos pero fisicamente incorrectos, especialmente fuera de las condiciones de entrenamiento.
- Sesgos conocidos: no documentados; la aumentacion de coordenadas y letras de caja busca mitigar atajos espurios, pero no se han publicado analisis de sesgo.
- Limitaciones de idioma: el modelo esta especializado en un formato en ingles y no se han documentado capacidades multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de correccion en produccion.
- Caveat para produccion: requiere validacion externa de cada prediccion; no debe usarse como sustituto de un simulador exacto en sistemas criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/into-the-night/sokoban-world-model-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio de codigo y notebooks: https://github.com/into-the-night/sokoban-world-model
- Blog del autor: https://abhayshukla.substack.com/p/can-language-models-learn-consequences
- Paper inspirador (Code World Model, Meta FAIR): https://arxiv.org/abs/2510.02387
