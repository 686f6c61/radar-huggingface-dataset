# Divi19/dream-crafter

## Resumen

Dream Crafter es un modelo del mundo (world model) generativo basado en difusion para el entorno Craftax-Classic, la version en JAX del popular benchmark Crafter. Lo desarrolla el usuario Divi19 como proyecto abierto bajo licencia MIT y supone una demostracion practica de que un modelo de apenas 8 millones de parametros puede simular un videojuego completo en tiempo real dentro de un navegador mediante WebGPU, sin ejecutar una sola linea del codigo original del juego.

El modelo recibe las ultimas 4 observaciones renderizadas, un mapa de memoria en pixeles que actua como memoria espacial persistente y la accion del jugador (tecla pulsada), y genera el siguiente fotograma de 63x63 pixeles mediante un denoiser de difusion con 3 pasos de denoising. Un cabezal auxiliar ("scoreboard") extrae de los fotogramas el inventario, la recompensa y el estado de fin de partida. La propuesta resulta relevante porque combina tres lineas de investigacion actuales: world models como sustituto de simuladores, difusion para generacion de observaciones condicionada por acciones y despliegue en el cliente via ONNX Runtime Web.

Junto al modelo principal se publican un "arbitro" (referee) que reconstruye el estado del juego desde pixeles con un 99,64 % de acierto en tiles, agentes PPO recurrentes entrenados con 1 millon de pasos reales y un agente Dyna que practica dentro del propio sueno del modelo. El repositorio ocupa 1,8 GB e incluye pesos en PyTorch y exportaciones ONNX listas para navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo generativo basado en difusion (denoiser condicionado por frames, mapa de memoria y accion) con cabezal auxiliar scoreboard y agente PPO recurrente asociado |
| Parametros totales | 8,0 M (modelo de difusion + scoreboard) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ultimos 4 fotogramas + mapa de memoria en pixeles + accion; no se especifica ventana en tokens |
| Tipos de cuantizacion | No disponible (exportacion ONNX; el autor indica que el export coincide con PyTorch salvo 1 nivel de 8 bits en 4 de 35.721 valores) |
| Idiomas soportados | No aplica (modelo de imagenes/videojuego, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dicts (.pt) y ONNX (.onnx) + model.json para navegador |

## Arquitectura y entrenamiento

Dream Crafter es un denoiser de difusion condicionado que predice el siguiente fotograma (63x63) a partir de los 4 fotogramas previos, un mapa de memoria en pixeles que almacena las zonas ya visitadas y la accion del jugador. La generacion se realiza con solo 3 pasos de denoising, lo que permite alcanzar 54 ms por fotograma (hasta 18,5 fps) en un navegador de portatil con WebGPU. Un cabezal scoreboard independiente lee el inventario, la recompensa y el estado de game over a partir de los pixeles generados. El agente asociado es un PPO recurrente que opera sobre pixeles.

El entrenamiento se apoya en el dataset `Divi19/dream-crafter-data`, generado en su mayor parte por un experto simbolico PPO entrenado con 1.000 millones de pasos y que logra una puntuacion de 87,5 en mundos reservados para evaluacion. El autor compara el modelo con variantes sin memoria (estilo DIAMOND) y con variantes de contexto de 16 fotogramas, mostrando que la memoria de mapa mejora la consistencia espacial al volver sobre zonas ya visitadas. No se detalla en la informacion disponible el numero exacto de tokens o fotogramas de entrenamiento, ni si hubo etapas de RLHF/DPO (no aplicables al dominio). La innovacion tecnica clave es la memoria de mapa en pixeles que permite "recordar" el mundo al alejarse y regresar, algo que las variantes de solo contexto no consiguen.

## Capacidades

- Generacion de fotogramas de videojuego condicionada por accion del jugador (world model generativo).
- Simulacion de la dinamica de Craftax-Classic sin ejecutar codigo del juego subyacente.
- Memoria espacial persistente mediante mapa de pixeles: el mundo se mantiene coherente al salir y volver a una zona.
- Extraccion de estado de juego (inventario, recompensa, fin de partida) mediante el cabezal scoreboard.
- Lectura del estado del juego desde pixeles con el modelo referee (99,64 % de tiles correctos).
- Ejecucion en navegador mediante ONNX Runtime Web (WebGPU o WASM), con inferencia de 54 ms por fotograma.
- Soporte para entrenamiento de agentes RL: agentes PPO recurrentes y agente Dyna que practica dentro del modelo.
- No incluye capacidades de lenguaje, vision general ni tool calling/function calling.

## Casos de uso

- Demostracion interactiva en navegador: jugar a Craftax-Classic directamente en una pagina web con WebGPU, usando los ONNX exportados y `model.json` para el layout de entradas, sin servidor ni codigo del juego.
- Investigacion en world models: comparar el efecto de la memoria de mapa frente a variantes sin memoria o de contexto fijo sobre PSNR, SSIM, LPIPS y precision de tiles en tareas de retorno.
- Entrenamiento de agentes RL con datos sinteticos: usar el modelo como simulador para practicar politicas (Dyna) y evaluar si el sueno mejora el rendimiento frente a la practica real.
- Evaluacion de coherencia espacial: emplear el modelo referee para medir cuanto se desvia el sueno generado respecto al estado real del juego en tareas de "salir y volver".
- Prototipado de simuladores generativos de bajo coste: con 8,0 M de parametros y 1,8 GB de repositorio, sirve como base ligera para probar arquitecturas de difusion aplicadas a entornos de juego discretos.
- Educacion y divulgacion: ilustrar conceptos de difusion, memoria espacial y despliegue ONNX/WebGPU con un caso reproducible y de codigo abierto.

## Benchmarks y rendimiento

**Velocidad en navegador (mismo portatil y navegador):**

| Modelo | Parametros | Velocidad |
|---|---|---|
| Dream Crafter (mem_v2) | 8,0 M | 54 ms/frame |
| Neural Drive (SuperTuxKart) | 130,8 M | 723-767 ms/frame |

**Memoria, salir y volver (mismos casos para cada fila):**

| Variante | PSNR | SSIM | LPIPS (menor mejor) | Precision de tiles |
|---|---|---|---|---|
| Copiar ultimo fotograma (sin modelo) | 22,73 | 0,719 | 0,107 | 0,789 |
| Sin memoria (estilo DIAMOND) | 16,74 | 0,667 | 0,145 | 0,711 |
| Contexto de 16 fotogramas | 16,49 | 0,615 | 0,153 | 0,712 |
| Memoria de mapa (mem_v2) | 19,43 | 0,708 | 0,109 | 0,807 |

Tiles correctos al volver tras caminar 2 / 4 / 8 / 12 pasos: 0,90 / 0,89 / 0,79 / 0,64 con memoria, frente a 0,81 / 0,78 / 0,68 / 0,56 sin memoria.

**Agentes en Craftax-Classic, 1 M de pasos sobre pixeles (evaluacion en mundos reservados, 256 episodios por semilla):**

| Metodo | Recompensa % | Puntuacion % |
|---|---|---|
| Dedieu et al. 2025, mejor (M5) | 69,66 +- 1,20 | 31,77 +- 1,43 |
| Ours, PPO recurrente sin modelo (5 semillas, en este repo) | 55,56 +- 2,14 | 21,31 +- 2,33 |
| Dedieu et al. 2025, mejor sin modelo | 55,49 +- 1,33 | 16,77 +- 1,11 |
| Ours, Dyna con este sueno (semilla 0) | 52,88 | 15,66 |

Evaluados sobre episodios de entrenamiento en lugar de reservados, los mismos agentes obtienen entre 11,9 y 16,7.

## Requisitos de hardware

- Inferencia en navegador: ejecutable con WebGPU o WASM via onnxruntime-web; en un portatil con WebGPU alcanza 54 ms por fotograma (18,5 fps). No se especifica VRAM minima para la ruta de navegador.
- Inferencia en PyTorch: con 8,0 M de parametros el modelo es muy ligero; cabe en cualquier GPU de consumo e incluso en CPU, aunque la informacion disponible no detalla VRAM exacta.
- Modelo referee (`referee/referee.pt`) y agentes PPO (`policy.pt`) son tambien ligeros; el repositorio completo ocupa 1,8 GB principalmente por pesos y exportaciones.
- Opciones de despliegue: ONNX Runtime Web (navegador), PyTorch (servidor o local via el paquete `dreamcrafter`), no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia: 54 ms por fotograma en navegador con WebGPU, 3 pasos de denoising, con memoria activada; el juego avanza a 8 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Velocidad | Contexto/memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream Crafter (mem_v2) | 8,0 M | 54 ms/frame (WebGPU) | Ultimos 4 frames + mapa de memoria | MIT | Hugging Face + GitHub |
| Neural Drive (SuperTuxKart) | 130,8 M | 723-767 ms/frame | No disponible | No disponible | No disponible |
| DIAMOND-style sin memoria | No disponible | No disponible | Sin memoria espacial | No disponible | Variante interna del autor |
| Copiar ultimo fotograma (baseline) | 0 | Inmediato | Sin memoria | No aplica | Baseline del autor |

En terminos de eficiencia, Dream Crafter es cerca de 16 veces mas pequeno y 13 veces mas rapido que Neural Drive en el mismo navegador. Frente a la variante sin memoria (estilo DIAMOND), mejora en precision de tiles (0,807 frente a 0,711) y en LPIPS (0,109 frente a 0,145). Solo el baseline trivial de copiar el ultimo fotograma supera a Dream Crafter en PSNR (22,73 frente a 19,43), efecto que el autor atribuye a que la vista de retorno se solapa con el ultimo fotograma.

## Limitaciones y advertencias

- Deriva en suenos largos: tras 1.000 pasos sonados, aproximadamente el 20 % de los tiles de terreno son correctos; la memoria ralentiza la deriva pero no la detiene.
- El modelo inventa objetos: aparecen entre 10 y 27 diamantes por cada 1.000 fotogramas sonados.
- Los agentes que solo practican dentro del sueno obtienen una puntuacion de aproximadamente 2; usarlo como practica extra (Dyna) iguala al juego real pero no lo supera.
- Riesgo de alucinacion en el sentido de generar contenido inexistente (objetos, terrenos) cuando se simulan secuencias largas.
- El alcance es extremadamente especifico: solo Craftax-Classic (entorno Crafter) en resolucion 63x63; no es un modelo general de video ni de lenguaje.
- No soporta idiomas ni capacidades conversacionales; los casos de uso se limitan a simulacion de juego, investigacion en world models y entrenamiento RL.
- Licencia MIT: permite uso comercial y modificacion sin restricciones relevantes, siempre que se conserve el aviso de copyright; no obstante, el modelo esta pensado para investigacion y demostracion, no para produccion.
- Uso practico del export ONNX: el autor reporta que coincide con PyTorch salvo una diferencia de 1 nivel de 8 bits en 4 de 35.721 valores; es un caveat menor de fidelidad numerica.
- No dispone de benchmarks estandarizados (MMLU, HumanEval, GSM8K) por no ser un modelo de lenguaje; las metricas publicadas se limitan a PSNR, SSIM, LPIPS, precision de tiles, velocidad y recompensa/puntuacion de agentes en Craftax.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Divi19/dream-crafter
- Demo en Spaces: https://huggingface.co/spaces/Divi19/dream-crafter
- Dataset: https://huggingface.co/datasets/Divi19/dream-crafter-data
- Repositorio de codigo: https://github.com/Divi19/dream-crafter
- Referencia a Dedieu et al. 2025 (citada en benchmarks): no disponible como enlace directo en la informacion proporcionada
