# DANNY621/H3-World

## Resumen

H3-World es un modelo interactivo de mundo (interactive world model) construido sobre la base MiniMax-H3 de MiniMax, desarrollado por Danze Chen, Zeqing Wang, Ziyue Lin, Xingyi Yang y Yeying Jin, con publicación asociada en arXiv (2609.01560). Dado un fotograma inicial y entradas de teclado, genera vídeo controlado por acciones con movimiento coordinado de personaje y cámara, resolviendo el problema de convertir la comprensión del lenguaje de un modelo generativo en control jugable de un entorno virtual.

Su innovación central es convertir los estados del teclado en una instrucción de lenguaje por cada latente futuro del vídeo, usando un mecanismo de enrutamiento dirigido de atención (directed attention routing) que vincula cada instrucción con su intervalo latente correspondiente. Se entrena como un adaptador LoRA de rango 32 con solo 65,6 millones de parámetros entrenables (el 0,199 % del backbone de 33B de MiniMax-H3), sobre 8.000 clips de juego del conjunto de datos ABot-World-Explorer-500h.

Es relevante ahora porque representa una de las primeras aproximaciones que reutiliza un modelo de difusión de vídeo de gran escala como base para un world model interactivo con condicionamiento por acciones, en lugar de entrenar un modelo desde cero, reduciendo drásticamente el coste de entrenamiento. El checkpoint liberado es `step-10000.safetensors` y el código oficial está en el repositorio de YeyingLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión image-to-video (MiniMax-H3) con enrutamiento dirigido de atención |
| Parametros totales | Backbone de 33B (MiniMax-H3) + 65,6M del adaptador LoRA |
| Parametros activos | 65,6M entrenables (LoRA rank-32, 0,199 % del backbone) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (controles mediante teclas W, A, S, D, I, J, K, L y F) |
| Licencia | MiniMax H3 Community License Agreement (otra/other) |
| Formato de pesos | safetensors (`step-10000.safetensors`, delta LoRA) |

## Arquitectura y entrenamiento

H3-World no es un modelo independiente sino un adaptador LoRA de rango 32 sobre el backbone MiniMax-H3, un modelo de difusión para generación de vídeo a partir de imagen. La pieza clave es el parche de atención dirigida (directed-attention patch): los estados del teclado se traducen en una instrucción de lenguaje por cada latente futuro del vídeo, y el mecanismo de atención enruta cada instrucción hacia el intervalo latente que le corresponde. Esto permite que las acciones sucesivas del usuario controlen de forma coherente tanto al personaje como a la cámara a lo largo del vídeo generado.

El entrenamiento se realizó sobre 8.000 clips de gameplay procedentes del conjunto de datos ABot-World-Explorer-500h (500 horas de exploración de mundos de juego). Solo se entrenaron los 65,6 millones de parámetros del LoRA, congelando el backbone de 33B. El checkpoint publicado corresponde al paso 10.000 de entrenamiento. No hay información disponible sobre el optimizador, la precisión de entrenamiento ni detalles adicionales del plan de entrenamiento.

## Capacidades

- Generación de vídeo controlado por acciones (action-conditioned video) a partir de un fotograma inicial.
- Control de personaje mediante las teclas `W`, `A`, `S` y `D`.
- Control de cámara mediante las teclas `I`, `J`, `K` y `L`, con `F` para movimiento rápido de cámara.
- Movimiento coordinado y coherente de personaje y cámara a lo largo de la secuencia generada.
- Traducción implícita de entradas de control a instrucciones de lenguaje, aprovechando la comprensión lingüística del backbone.
- Adaptabilidad: al ser un LoRA, puede combinarse con el backbone MiniMax-H3 para heredar sus capacidades generativas de vídeo.

No hay información disponible sobre soporte de tool calling, capacidades de agentes, generación de texto, razonamiento, código ni procesamiento de audio.

## Casos de uso

- Prototipado de mundos de juego generativos: un diseñador puede cargar un fotograma de escena y "jugar" el entorno con el teclado para explorar cómo se comportaría un nivel antes de construir la lógica real del juego.
- Generación de datos sintéticos para robótica o agentes: se pueden producir trayectorias de vídeo etiquetadas con acciones (teclas pulsadas) para entrenar políticas o modelos de mundo descendentes.
- Investigación en world models interactivos: base para experimentar con condicionamiento por acciones y enrutamiento de atención en modelos de difusión de vídeo.
- Creación de contenido para vídeo y streaming: generación de secuencias de vídeo con movimiento de cámara controlado (paneo, acercamiento rápido con `F`) para planos virtuales sin motor gráfico.
- Simulación de interacción humano-entorno para evaluación de agentes: dado un estado inicial, se pueden simular las consecuencias visuales de secuencias de acciones discretas.
- Demostraciones educativas e interactivas: aplicaciones web donde el usuario controla con el teclado la evolución de un vídeo generado en tiempo diferido, ilustrando el concepto de mundo jugable generado por IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FVD, SSIM, tasas de coherencia con acciones, etc.); el artículo arXiv 2609.01560 puede contener evaluaciones, pero no se han proporcionado sus datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint LoRA pesa unos pocos cientos de MB dentro de un repositorio de 2,8 GB, pero la inferencia requiere cargar el backbone completo de 33B de MiniMax-H3, por lo que se necesita hardware de gama alta (del orden de una GPU con 80 GB de VRAM o múltiples GPUs, según la precisión y el número de fotogramas).
- GPU recomendadas: no disponible explícitamente; por el tamaño del backbone (33B), GPUs tipo A100 u H100 son las candidatas razonables.
- Consumer GPU: no cabe el backbone completo en GPUs de consumo típicas (24 GB) sin cuantización, y no hay información disponible sobre cuantizaciones oficiales del backbone.
- Opciones de despliegue: el código oficial del repositorio H3-World (YeyingLab) es la vía soportada; la model card advierte que cargar el LoRA en un pipeline MiniMax-H3 sin modificar no reproduce el comportamiento reportado. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI (son librerías orientadas a LLM, no a difusión de vídeo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros entrenables | Condicionamiento | Licencia |
|---|---|---|---|---|---|
| H3-World | World model interactivo (LoRA image-to-video) | MiniMax-H3 (33B) | 65,6M (rank-32) | Teclado (WASD + cámara IJKL/F) vía instrucciones de lenguaje | MiniMax H3 Community License |
| Genie (DeepMind) | World model interactivo | Propietaria (entrenada desde cero) | no disponible | Acciones latentes | No liberado publicamente |
| Oasis (Decart/Etched) | World model de juego en tiempo real | Propietaria | no disponible | Teclado y ratón | Pesos liberados, codigo parcial |

Nota: los datos de Genie y Oasis son de conocimiento general y no provienen de la informacion proporcionada; se incluyen como referencia de categoria. Comparativas de rendimiento: no disponibles.

## Limitaciones y advertencias

- El checkpoint es solo un delta LoRA: requiere los pesos base de MiniMax-H3 y el parche de atención dirigida de H3-World; cargarlo en un pipeline MiniMax-H3 estándar no funcionará como se describe.
- El entrenamiento usa 8.000 clips de un único dataset de gameplay (ABot-World-Explorer-500h), por lo que la generalización a dominios visuales fuera de juegos es incierta.
- Los controles están limitados a un conjunto fijo de teclas (W, A, S, D, I, J, K, L, F); no hay soporte documentado para acciones continuas (ratón, joystick) ni para instrucciones de lenguaje libre del usuario.
- Riesgo de alucinación visual: como todo modelo de difusión de vídeo, puede generar artefactos, objetos incoherentes o desviaciones respecto a la acción indicada; no hay métricas publicadas en la model card para cuantificarlo.
- Licencia: el checkpoint se trata como derivado de MiniMax-H3 y está sujeto al MiniMax H3 Community License Agreement, que puede imponer restricciones de uso comercial (revisar los términos del enlace de licencia antes de desplegar en producción). El código fuente de H3-World está bajo Apache License 2.0, pero esa licencia no cubre el checkpoint.
- Sesgos conocidos: no documentados; cabe esperar sesgos del dataset de gameplay (estéticas y dinámicas de videojuegos presentes en ABot-World-Explorer-500h).
- Idiomas soportados, longitud de contexto y detalles de inferencia: no disponibles en la informacion proporcionada.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/DANNY621/H3-World
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/acvlab/ABot-World-Explorer-500h
- Repositorio de código oficial: https://github.com/YeyingLab/H3-World
- Licencia del código (Apache 2.0): https://github.com/YeyingLab/H3-World/blob/main/LICENSE
- Artículo arXiv: https://arxiv.org/abs/2609.01560
- DiffSynth-Studio (agradecimiento): https://github.com/modelscope/DiffSynth-Studio
