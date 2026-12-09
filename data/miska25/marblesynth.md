# Miska25/MarbleSynth

## Resumen

MarbleSynth es un sistema neuronal de diseño inverso que, dada una melodia, genera automaticamente una escultura fisica 2D compuesta por barras estaticas y un unico lanzador. Una canica cae bajo gravedad real (g = -9,81 m/s²) y reproduce cada nota con afinacion y sincronizacion correctas al impactar sobre las barras. El modelo resuelve el problema de la sintesis musical mediante maquinas de canicas (marble machines), un dominio de diseño fisico combinatorialmente explosivo donde los metodos no neuronales apenas alcanzan tasas de exito del 56,7%.

El repositorio, publicado por el autor Miska25 bajo licencia MIT, contiene dos redes neuronales complementarias entrenadas con aprendizaje por refuerzo. La primera, MarblePilotRL (2,2 M de parametros), es un transformer de politica y valor que guia una busqueda por haces (sync-k beam search) seleccionando en cada paso la siguiente accion sobre las barras: crear una barra nueva, reutilizar una existente, rebotar hacia atras o construir una camara. La segunda, SharedBarSynth42M (48,8 M de parametros, entrenada con GRPO-RL), es un encoder-decoder que propone camaras compactas donde varias alturas comparten un numero reducido de barras, que despues se refinan mediante una pasada de fisica diferenciable.

La relevancia del modelo radica en su enfoque hibrido: combina busqueda guiada por politica neuronal con simulacion fisica de colisiones continuas (CCD) ciega como verificador, logrando un 96,7% de exito en 30 partituras retenidas de 16 a 149 notas, con un ahorro del 26,4% de barras gracias a la reutilizacion y un error temporal medio de 0,015 ms. Es un ejemplo poco comun de aplicacion de transformers y RL a un problema de diseño fisico con restricciones duras de simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: MarblePilotRL (transformer de politica y valor) y SharedBarSynth42M (encoder-decoder transformer) |
| Parametros totales | 2,2 M (MarblePilotRL) + 48,8 M (SharedBarSynth42M); 51 M en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; opera sobre eventos musicales MIDI) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32) + config.json por cada carpeta de modelo |

## Arquitectura y entrenamiento

MarblePilotRL es un transformer de politica y valor de 2,2 M de parametros que actua como guia de una busqueda por haces sincronizada (sync-k beam search). En cada paso de la busqueda selecciona la siguiente accion sobre el conjunto de barras: anadir una barra nueva, reutilizar una barra existente, rebotar hacia atras o construir una camara. El entrenamiento se realizo con aprendizaje por refuerzo, segun indican las etiquetas y la model card.

SharedBarSynth42M es un encoder-decoder de 48,8 M de parametros (denominado 49M en la model card) entrenado con GRPO-RL. Su funcion es proponer camaras compactas en las que varias alturas comparten un numero reducido de barras; posteriormente, una pasada de fisica diferenciable refina esas propuestas. Ambos modelos se publican en fp32 junto con su config.json, que incluye la configuracion de arquitectura y las metricas de entrenamiento. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como DPO.

La innovacion tecnica principal es el bucle de verificacion con simulacion CCD (deteccion continua de colisiones) ciega, que valida cada solucion generada y garantiza que la canica impacta las barras en el instante y la altura correctos.

## Capacidades

- Diseño inverso de maquinas de canicas: dada una melodia (eventos MIDI), genera una disposicion 2D de barras estaticas y un lanzador que reproduce la melodia con una sola canica.
- Sincronizacion temporal precisa: error temporal medio de 0,015 ms en las partituras evaluadas.
- Reutilizacion de barras: el modelo reutiliza barras existentes para multiples notas (hasta 4 impactos en una misma barra en el ejemplo del tema de Tetris).
- Generacion de camaras compactas: SharedBarSynth42M propone agrupaciones de alturas que comparten barras.
- Verificacion fisica integrada: simulador CCD ciego que comprueba cada solucion (exact_match=True en el ejemplo).
- Operacion sobre eventos musicales MIDI: incluye melodias integradas (BUILTIN_MELODIES) en el paquete marblesynth.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes; es un modelo de dominio especifico.

## Casos de uso

- Diseño de instalaciones artisticas cineticas: el modelo genera la geometria de barras y lanzador para que una canica reproduzca una melodia concreta, util para esculturas musicales en museos o espacios publicos.
- Prototipado rapido de maquinas de canicas educativas: con 96,7% de exito en partituras de 16 a 149 notas, permite generar bocetos fisicos verificados para talleres de fisica o robotica.
- Generacion de contenido para videojuegos y experiencias interactivas: el tema de Tetris (74 notas, unos 26 s) resuelto con 55 barras demuestra la viabilidad de sincronizar musica con mecanicas fisicas.
- Investigacion en diseño fisico con RL: sirve como banco de pruebas para metodos de busqueda guiada por politica y verificacion por simulacion en dominios con restricciones duras.
- Optimizacion de material en esculturas musicales: el ahorro del 26,4% de barras mediante reutilizacion reduce coste y complejidad de construccion.
- Docencia en fisica computacional: el simulador CCD y las soluciones generadas permiten estudiar divergencia de Lyapunov y sensibilidad a errores de construccion en sistemas de rebotes.
- Generacion de demos musicales automaticas: a partir de una melodia MIDI se obtiene una representacion fisica reproducible para animacion o visualizacion.

## Benchmarks y rendimiento

| Metrica | MarblePilotRL + sync-k beam | Mejor beam no neuronal |
|---|---|---|
| Tasa de exito (30 partituras retenidas, 16-149 notas) | 96,7% | 56,7% |
| Ahorro de barras por reutilizacion | 26,4% | 13,9% |
| Error temporal medio | 0,015 ms | No disponible |

| Metrica | SharedBarSynth-49M-RL | Inicializacion aleatoria | Prior musical |
|---|---|---|---|
| Exactitud (32 bucles de camara retenidos, 1 barra por altura) | 78,1% | 37,5% | 46,9% |
| Exactitud de altura | 93,2% | No disponible | No disponible |
| Error temporal medio | 13,1 ms | No disponible | No disponible |

Ejemplo cualitativo: tema de Tetris (74 notas, unos 26 s) resuelto con 1 canica y 55 barras estaticas, 19 notas impactando en barras ya golpeadas (hasta 4 impactos en una barra), CCD exact_match=True y error temporal maximo de 0,14 ms. Las partituras de 90 o mas notas se resuelven el 90% de las veces dentro del presupuesto por defecto.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para ambos modelos en fp32 (51 M de parametros en total, unos 204 MB de pesos); el cuello de botella es la simulacion CCD y la busqueda, no la memoria.
- GPU recomendadas: cualquier GPU con CUDA es suficiente; el codigo usa torch.device("cuda" if torch.cuda.is_available() else "cpu"), por lo que tambien funciona en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: paquete Python `marblesynth` (clases MarblePilotRL, SharedBarSynth42M, simulate_ccd, synthesize_with_rl_sync_beam); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este dominio.
- Latencia y throughput: el ejemplo de uso fija time_budget_s=12.0 para resolver una melodia de 74 notas; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarbleSynth (MarblePilotRL + SharedBarSynth) | 51 M en total | No aplica | 96,7% (pilot) / 78,1% (shared) | MIT | Hugging Face |
| Beam no neuronal (baseline del autor) | 0 | No aplica | 56,7% | No aplica | Implementado en el paquete |
| Inicializacion aleatoria (baseline del autor) | 0 | No aplica | 37,5% | No aplica | Implementado en el paquete |
| Prior musical (baseline del autor) | 0 | No aplica | 46,9% | No aplica | Implementado en el paquete |

No se conocen otros modelos publicos de diseño inverso de maquinas de canicas con los que comparar; las alternativas disponibles son los baselines no neuronales incluidos por el propio autor.

## Limitaciones y advertencias

- Todas las soluciones se validan en un simulador 2D, no en el mundo real; los pequenos errores de construccion fisica se acumulan rebote a rebote.
- La divergencia de Lyapunov medida sugiere un horizonte en bucle abierto de aproximadamente 10 a 17 rebotes para montajes de sobremesa, salvo que se use el refinado robusto.
- Solo admite partituras de una sola voz (una canica).
- Las partituras muy largas (90 o mas notas) se resuelven el 90% de las veces dentro del presupuesto por defecto.
- Requiere el paquete `marblesynth` del codigo fuente; los pesos no son utilizables de forma autonoma.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias del paquete marblesynth.
- Riesgo de alucinacion en el sentido de soluciones fisicamente invalidas: mitigado por el verificador CCD, pero no eliminado en el mundo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Miska25/MarbleSynth
- Demo TikTok (assets/marblesynth_tiktok.mp4): https://huggingface.co/Miska25/MarbleSynth/resolve/main/assets/marblesynth_tiktok.mp4
- Explicador 16:9 (assets/marblesynth_demo.mp4): https://huggingface.co/Miska25/MarbleSynth/resolve/main/assets/marblesynth_demo.mp4
- Figura comparativa NN vs no-NN (assets/fig1_nn_vs_non_nn.png): https://huggingface.co/Miska25/MarbleSynth/resolve/main/assets/fig1_nn_vs_non_nn.png
