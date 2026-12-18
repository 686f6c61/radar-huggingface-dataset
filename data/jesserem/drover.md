# jesserem/DROVER

## Resumen

DROVER (Diffusion-Based Routing with Verbal Preferences) es un conjunto de modelos de difusión condicionados por lenguaje para resolver problemas de optimización combinatoria sobre grafos, en concreto TSP (Traveling Salesman Problem), CVRP (Capacitated Vehicle Routing Problem) y MIS (Maximum Independent Set). Lo desarrolla Jesse van Remmerden junto con Yaoxin Wu, Yingqian Zhang y Zaharah Bukhsh, y se presenta en el paper AAAI-27 con identificador arXiv 2612.18348.

El modelo aborda la optimización de rutas y selección de nodos en grafos permitiendo que las preferencias del usuario se expresen en lenguaje natural ("verbal preferences") en lugar de mediante restricciones numéricas rígidas. Las condiciones textuales se codifican con un encoder de texto congelado (`google/gemma-4-E2B-it`) y guían un proceso de difusión que genera soluciones sobre el grafo.

El repositorio publica diez checkpoints en formato `safetensors` (3,7 GB en total), cubriendo instancias de 50 a 1000 nodos para TSP, de 50 a 500 para CVRP y grafos aleatorios RB de 200-300 y 800-1200 nodos para MIS. Es relevante porque combina difusión, modelado de grafos y condicionamiento por lenguaje en un mismo pipeline, y libera pesos y código bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion sobre grafos, condicionado por texto (encoder congelado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicion textual via encoder de texto congelado) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (un fichero por checkpoint; metadatos `config` en JSON) |

## Arquitectura y entrenamiento

DROVER es un modelo de difusión que opera sobre grafos y genera soluciones a problemas de optimización combinatoria. La condicion textual se introduce mediante un encoder de texto congelado, `google/gemma-4-E2B-it`, que no se incluye en el repositorio y se descarga desde el código de inferencia. Cada checkpoint almacena sus pesos y, en los metadatos `config`, la configuración de arquitectura (validada al cargar) y los ajustes de entrenamiento.

El repositorio cubre tres familias de problemas con configuraciones de entrenamiento documentadas: TSP (50, 100, 500 y 1000 nodos), CVRP (50, 100, 200 y 500 nodos) y MIS sobre grafos aleatorios RB (200-300 y 800-1200 nodos). El número de GPUs y el tamaño de batch usados en entrenamiento varían por checkpoint, desde 1 GPU × 256 en MIS 200-300 hasta 4 GPUs × 64 en CVRP 500. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Resolución de problemas de optimización combinatoria sobre grafos: TSP, CVRP y MIS.
- Condicionamiento por preferencias expresadas en lenguaje natural mediante un encoder de texto congelado.
- Generación de soluciones mediante un proceso de difusión sobre la estructura del grafo.
- Escalado a instancias de hasta 1000 nodos en TSP y 800-1200 nodos en MIS.
- Carga directa de checkpoints para evaluación o reanudación de entrenamiento (`--resume_weight_only`).
- Verificación de integridad de los ficheros mediante `MD5SUMS.txt`.
- No se documentan capacidades de generación de texto libre, tool calling, agentes ni visión.

## Casos de uso

- Planificación de rutas de reparto (CVRP): usar los checkpoints `cvrp_*.safetensors` para generar rutas de vehículos con capacidad limitada en instancias de 50 a 500 clientes, ajustando preferencias mediante texto.
- Optimización de rutas de servicio técnico o logística ligera (TSP): emplear `tsp_50` o `tsp_100` para instancias pequeñas y medianas, con condicionamiento verbal sobre restricciones o prioridades.
- Selección de subconjuntos en grafos (MIS): aplicar `mis_200_300` o `mis_800_1200` a problemas de selección de nodos no adyacentes en grafos aleatorios de tipo RB, útil en planificación de recursos o asignación.
- Investigación en optimización con modelos generativos: reproducir los resultados del paper AAAI-27 ejecutando `scripts/test.sh` con cada checkpoint.
- Ajuste fino sobre dominios propios: reanudar entrenamiento desde un checkpoint con `--resume_weight_only` para adaptar el modelo a distribuciones de instancias específicas.
- Evaluación comparativa de métodos de difusión frente a solvers clásicos o modelos de routing, usando los checkpoints como línea base reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 3,7 GB y cada checkpoint es un fichero safetensors independiente, por lo que la huella por modelo es una fracción de ese total.
- GPU recomendadas: no disponible; el entrenamiento documentado usó configuraciones de 1 a 4 GPUs con batches de 32 a 1024 según el checkpoint.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el código oficial (`github.com/jesserem/DROVER`) carga los checkpoints con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (optimización combinatoria con difusión condicionada por lenguaje).

## Limitaciones y advertencias

- Los checkpoints están especializados por problema y tamaño de instancia; no hay un modelo único que cubra todos los casos.
- El encoder de texto `google/gemma-4-E2B-it` no se incluye en el repositorio y debe descargarse aparte, lo que añade una dependencia externa y su propia licencia.
- No se documentan sesgos, tasas de alucinación ni cobertura multilingüe del condicionamiento verbal.
- La licencia MIT permite uso comercial, pero conviene revisar la licencia del encoder de texto asociado.
- El proyecto se presenta como investigación académica (AAAI-27); no hay evidencia de uso en producción ni de soporte a largo plazo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/jesserem/DROVER
- Paper (arXiv 2612.18348): https://huggingface.co/papers/2612.18348
- Código: https://github.com/jesserem/DROVER
- Dataset: https://huggingface.co/datasets/jesserem/DROVER
- Encoder de texto: https://huggingface.co/google/gemma-4-E2B-it
