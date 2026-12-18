# AmirhosseinAbaskohi/PLAR-Qwen3-VL-4B-Thinking

## Resumen

PLAR (Qwen3-VL-4B-Thinking) es un adaptador LoRA de razonamiento latente desarrollado por AmirhosseinAbaskohi sobre el modelo base Qwen/Qwen3-VL-4B-Thinking. En lugar de generar cadenas de razonamiento en texto, el modelo "piensa" mediante 10 vectores latentes continuos por decision y emite unicamente la accion a ejecutar (por ejemplo `Action: LEFT`). El objetivo es resolver tareas visuales secuenciales (puzles tipo Sokoban, Tower of Hanoi, laberintos, Lights Out, sliding puzzle y juegos de memoria) como un agente visual con un pequeno world model implicito, sin gastar tokens de razonamiento.

La relevancia del trabajo radica en la eficiencia: segun la model card, el modelo base sin ajuste consume unos 4.000 tokens de pensamiento por movimiento y resuelve el 4,4% de los puzles mas dificiles, mientras que este checkpoint usa 10 latentes por movimiento y alcanza el 66,7% en el mismo conjunto. Ademas, generaliza a configuraciones mas grandes o largas que las vistas en entrenamiento (Tower of Hanoi de 7 discos, laberintos de 11x11, Sokoban con 11 a 18 movimientos optimos) y mantiene una memoria latente entre decisiones que permite resolver puzles donde la imagen completa solo se muestra una vez.

El repositorio contiene el checkpoint final tras tres fases de entrenamiento (latent lookahead, memoria latente entre pasos y RL con GRPO) y ocupa 0,6 GB. Esta pensado para investigacion en razonamiento latente y agentes visuales, no como modelo conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-4B-Thinking) con proyeccion de entrada latente, modulos de memoria y cabezas world-model; adaptador LoRA sobre el language model |
| Parametros totales | No disponible (modelo base de 4B; el repo contiene adaptador LoRA de 0,6 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento en bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0,6 GB con adaptador LoRA; formato exacto no especificado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Thinking y anade un mecanismo de razonamiento latente dentro del bloque de etiquetas think del modelo base. En cada decision, la entrada consiste en una captura de pantalla del puzle mas un prompt textual corto (reglas, contador de pasos y las ultimas 10 acciones con sus resultados). El forward pass tiene tres partes: primero se codifica el prompt y se anaden dos vectores de memoria producidos por la decision anterior (o una memoria inicial aprendida en el primer paso); despues el modelo ejecuta `(k + 1) * m = 10` pasos latentes (k = 4 grupos de lookahead tras el actual, m = 2 latentes por grupo), realimentando el ultimo estado oculto como embedding de entrada mediante una proyeccion aprendida con un slot embedding por posicion, sin generar tokens; finalmente la respuesta se produce a traves de un cuello de botella: los tokens de respuesta solo pueden atender a los latentes y a si mismos, de modo que toda la informacion necesaria para la accion pasa por los latentes. La salida es `Action: <accion>` con un maximo de 12 tokens.

Durante el entrenamiento (solo en entrenamiento) unas cabezas world-model leen cada grupo latente y predicen, para el grupo j, el tablero tras j movimientos del plan optimo, el siguiente movimiento de ese plan, la distancia al objetivo y si la posicion es un dead end. Estas etiquetas provienen del motor del puzle y de un solver exacto, y constituyen la informacion privilegiada que el agente nunca ve en test. Las cabezas se incluyen en el checkpoint para poder decodificar y analizar los latentes, pero no se usan para actuar.

El entrenamiento se realizo en tres fases con LoRA (rank 64, alpha 128, dropout 0,05, sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) junto con la proyeccion de entrada latente, los modulos de memoria y las cabezas; el vision tower permanece congelado y se entrena en bf16. La fase 1 (latent lookahead) es supervisada con la accion optima del solver y los objetivos world-model, con profundidad aleatoria 0..k para permitir mas pasos latentes en test. La fase 2 (memoria latente) anade ventanas de 4 decisiones consecutivas con gradientes a traves de la memoria y dos puzles de memoria (laberinto con ventana 3x3 y juego de cartas), durante 1 epoca inicializada desde la fase 1. La fase 3 aplica GRPO durante 60 iteraciones, jugando 32 puzles nuevos 8 veces cada uno, con recompensa 1 si se resuelve dentro del limite de pasos y 0 en caso contrario, ventajas normalizadas por grupo, policy gradient solo sobre los tokens de accion, sin termino KL y learning rate 5e-6; los tokens de accion se muestrean con temperatura 1,0 mientras los latentes permanecen deterministas. Los puzles de entrenamiento incluyen Sokoban 6x6 (2 a 10 movimientos optimos), sliding puzzle 3x3 y 4x4, Lights Out 3x3 a 5x5, Tower of Hanoi de 4 a 6 discos, laberintos 7x7 y 9x9, y los dos puzles de memoria; la mitad de los niveles de sliding y Lights Out usan una imagen objetivo aleatoria en lugar del objetivo estandar.

## Capacidades

- Razonamiento visual latente: ejecuta 10 pasos latentes por decision dentro del bloque de etiquetas think del modelo base, sin generar tokens de razonamiento en texto.
- Toma de decisiones secuenciales en puzles visuales: Sokoban, sliding puzzle, Lights Out, Tower of Hanoi, laberintos y juegos de memoria.
- Memoria latente entre decisiones: dos vectores de memoria transportan informacion de estados ya no visibles en pantalla (por ejemplo, laberintos mostrados en una ventana 3x3 o cartas giradas boca abajo).
- World model implicito: los latentes se supervisan durante el entrenamiento con predicciones del tablero futuro, siguiente movimiento optimo, distancia al objetivo y dead ends.
- Test-time scaling en espacio latente: aumentar el numero de pasos imaginados en test mejora el rendimiento en puzles dificiles, incluso por encima de la profundidad usada en entrenamiento.
- Salida restringida a acciones: emite `Action: <accion>` en un maximo de 12 tokens.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes genericos ni vision abierta fuera del dominio de puzles.

## Casos de uso

- Investigacion en razonamiento latente: el checkpoint permite reproducir y analizar el mecanismo de pensamiento en espacio latente, decodificando los latentes con las cabezas world-model incluidas en el repo para estudiar que informacion codifican.
- Evaluacion de agentes visuales en entornos tipo puzle: sirve como baseline para comparar politicas que razonan en texto frente a politicas que razonan en latentes en Sokoban, Tower of Hanoi o laberintos, usando los conjuntos de evaluacion descritos en el paper.
- Experimentos de test-time scaling en latentes: al permitir profundidades aleatorias en entrenamiento, se puede aumentar el numero de pasos latentes en inferencia para medir la mejora en puzles mas largos o grandes sin reentrenar.
- Estudio de memoria en agentes parcialmente observables: los puzles de memoria (laberinto con ventana 3x3 y juego de cartas) permiten evaluar como un agente retiene informacion que desaparece de la pantalla, con una mejora reportada de 75,8% frente a 21,0% de un modelo action-only con el mismo RL.
- Generacion de datos sinteticos de puzles para entrenamiento: el pipeline descrito (motor de puzles, solver exacto y renderizado a imagen) permite generar niveles y etiquetas privilegiadas para nuevas fases de entrenamiento o para otros modelos.
- Analisis de eficiencia computacional: comparar el coste de 10 latentes por movimiento frente a unos 4.000 tokens de pensamiento del modelo base es util para disenar agentes con presupuesto de inferencia reducido.
- Docencia y divulgacion: el modelo ilustra de forma concreta el concepto de world model implicito y de cuello de botella informacional en un agente multimodal.

## Benchmarks y rendimiento

Los resultados provienen del paper (100 niveles por conjunto de test, media de tres semillas); la model card advierte de que re-ejecutar este checkpoint concreto puede dar cifras ligeramente distintas.

| Modelo | Razonamiento por movimiento | Puzles dificiles (7 conjuntos) | Puzles de memoria (4 conjuntos) |
|---|---|---|---|
| Qwen3-VL-4B-Thinking sin fine-tuning | unos 4.000 tokens de pensamiento | 4,4% | no disponible |
| Action-only fine-tuning (mismo RL) | no disponible | no disponible | 21,0% |
| PLAR (este checkpoint) | 10 vectores latentes | 66,7% | 75,8% |

Datos adicionales de la model card: las mayores ganancias se observan en puzles mas largos o grandes que los de entrenamiento (Tower of Hanoi de 7 discos, laberintos de 11x11, Sokoban con 11 a 18 movimientos optimos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros y el repo del adaptador ocupa 0,6 GB. Como referencia general, un modelo de 4B en bf16 requiere del orden de 8-10 GB de VRAM solo para pesos, mas el coste del vision tower y del contexto; en cuantizacion de 4 bits podria situarse en torno a 3-4 GB, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, cabria esperar ejecucion en GPUs consumer de gama alta (por ejemplo RTX 4090) en bf16 o cuantizado, y en GPUs de datacenter (A100, H100) para entrenamiento o lotes grandes, pero son estimaciones no confirmadas por el autor.
- Cabe en consumer GPU: probable por el tamano del modelo base (4B), pero no confirmado en la model card.
- Opciones de despliegue: no disponible. El modelo se distribuye como adaptador LoRA sobre Qwen3-VL-4B-Thinking, por lo que el despliegue requeriria cargar el base y aplicar el adaptador; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. La model card solo indica que el modelo genera como maximo 12 tokens por decision y ejecuta 10 pasos latentes, lo que sugiere una latencia muy inferior a la del base con unos 4.000 tokens de pensamiento, pero sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en puzles dificiles | Memoria en puzles de memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PLAR-Qwen3-VL-4B-Thinking | Base 4B + LoRA | no disponible | 66,7% | 75,8% | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-VL-4B-Thinking (base sin ajuste) | 4B | no disponible | 4,4% | no disponible | Apache 2.0 | Hugging Face |
| Action-only fine-tuning con el mismo RL | Base 4B + LoRA | no disponible | no disponible | 21,0% | no disponible | No distribuido en este repo |

La comparativa se limita a las variantes reportadas en la model card; no se dispone de datos de otros modelos de razonamiento visual o agentes de puzles en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta entrenado y evaluado exclusivamente en puzles visuales (Sokoban, sliding puzzle, Lights Out, Tower of Hanoi, laberintos y juegos de memoria); no es un modelo conversacional ni un asistente general.
- Idioma: solo ingles segun la model card.
- Formato de salida fijo: emite `Action: <accion>` con un maximo de 12 tokens; no admite respuestas abiertas ni tool calling.
- Dependencia del modelo base: es un adaptador LoRA sobre Qwen3-VL-4B-Thinking; requiere cargar el base y aplicar el adaptador, y hereda las limitaciones y sesgos del base.
- Riesgo de alucinacion en la prediccion del tablero: las cabezas world-model solo se usan para analisis, pero los latentes que guian la accion se entrenaron con objetivos de tablero futuro; en estados fuera de distribucion la politica puede fallar sin aviso.
- Evaluacion limitada: los resultados del paper usan 100 niveles por conjunto y media de tres semillas, y la model card advierte de que re-ejecutar este checkpoint puede dar cifras ligeramente distintas.
- Sin datos de cuantizacion ni de despliegue en produccion: no se documentan versiones GGUF, cuantizaciones ni integraciones con servidores de inferencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto de investigacion reciente, sin validacion comunitaria extensa.
- Licencia Apache 2.0: permite uso comercial, pero el uso practico del modelo esta acotado a su dominio de puzles y a tareas de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/AmirhosseinAbaskohi/PLAR-Qwen3-VL-4B-Thinking
- Paper: https://arxiv.org/abs/2612.15943
- Codigo: https://github.com/AmirAbaskohi/PLAR
- Pagina del proyecto: https://amirabaskohi.github.io/PLAR/
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
