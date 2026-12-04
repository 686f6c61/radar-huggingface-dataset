# liyuyao1216/SemWM

## Resumen

SemWM (Semantic World Model) es un conjunto de pesos LoRA publicados por Yuyao Li y colaboradores que adaptan el modelo base MiniMaxAI/MiniMax-H3 para construir modelos del mundo ("world models") interactivos y en streaming. El modelo genera vídeo condicionado por acciones semánticas, es decir, traduce instrucciones de alto nivel (navegación, control de cámara o de personaje) en secuencias de vídeo coherentes y ejecutables en tiempo real, en lugar de depender únicamente de fotogramas previos.

Se distribuyen dos variantes: SemWM-FP, orientada a navegación en primera persona, y SemWM-TP, orientada al control de personaje y cámara en tercera persona. Ambas operan a resolución 720p (1280×736) y están diseñadas como modelos de cuatro pasos, lo que reduce el coste de inferencia frente a los pipelines de difusión de decenas de pasos habituales en generación de vídeo.

La relevancia del proyecto reside en su enfoque "data-efficient": el autor sostiene que el uso de priors de acción semánticos permite entrenar modelos del mundo con menos datos que los enfoques puramente de escalado. El repositorio pesa 0,6 GB, lo que confirma que se trata de adaptadores LoRA y no de pesos completos. No se han publicado resultados de benchmarks ni la ficha técnica completa en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MiniMax-H3 (modelo base de generación de vídeo); arquitectura interna del base no disponible |
| Parametros totales | no disponible (adaptadores LoRA; repo de 0,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la salida es vídeo; el condicionamiento textual depende del base) |
| Licencia | Apache-2.0 para el código y los adaptadores; el uso conjunto con el base queda sujeto al MiniMax H3 Community License Agreement |
| Formato de pesos | no disponible (repo de 0,6 GB; presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

SemWM se construye como un adaptador LoRA sobre MiniMaxAI/MiniMax-H3, un modelo base de generación de vídeo que no se redistribuye en este repositorio y debe obtenerse por separado bajo la MiniMax H3 Community License Agreement. La innovación declarada son los "priors de acción semánticos": representaciones de acciones de alto nivel (movimiento, rotación de cámara, control de personaje) que condicionan la generación para que el modelo actúe como un modelo del mundo interactivo y en streaming, en lugar de como un generador de vídeo pasivo.

Las dos variantes cubren perspectivas distintas: SemWM-FP para navegación en primera persona y SemWM-TP para control de personaje y cámara en tercera persona. Ambas se describen como modelos de cuatro pasos, lo que implica un esquema de destilación o muestreo acelerado respecto a los pipelines de difusión estándar. No se dispone del número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO; la model card únicamente remite al paper (referencia arXiv sin identificar) y al repositorio de GitHub para los detalles.

## Capacidades

- Generación de vídeo interactivo en streaming condicionado por acciones, con dos modos: primera persona (navegación) y tercera persona (control de personaje y cámara).
- Generación image-to-video: el pipeline declarado en Hugging Face es `image-to-video`, por lo que parte de una imagen inicial y genera la secuencia a partir de ella.
- Inferencia en cuatro pasos, pensada para reducir latencia y permitir interacción en tiempo real.
- Resolución de salida de 720p (1280×736) en ambas variantes.
- Control de cámara y de personaje en la variante TP; control de trayectoria y navegación en la variante FP.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Prototipado de entornos navegables: SemWM-FP permite generar recorridos en primera persona a partir de una imagen inicial y acciones de navegación, útil para previsualizar niveles o espacios antes de construirlos en un motor 3D.
- Simulación para robótica y conducción: un modelo del mundo en primera persona que responde a acciones permite entrenar y evaluar políticas en un entorno generado, reduciendo la dependencia de simuladores físicos costosos.
- Control de personajes para previsualización de animación: SemWM-TP acepta instrucciones de cámara y de personaje y genera vídeo en tercera persona, lo que sirve para iterar sobre blocking y puestas en escena sin render completo.
- Generación de vídeo interactivo para experiencias web: al ser un modelo de cuatro pasos y 720p, puede integrarse en demos interactivas donde el usuario controla la cámara o el avatar en tiempo real.
- Investigación en modelos del mundo: los adaptadores LoRA sobre un base abierto facilitan experimentar con priors de acción semánticos y comparar eficiencia de datos sin reentrenar desde cero.
- Aumento de datos para visión por computador: las secuencias generadas con control de trayectoria pueden servir como datos sintéticos etiquetados para tareas de odometría visual o segmentación.
- Creación de contenido para videojuegos: generación de cinemáticas o transiciones controladas por acciones a partir de una sola imagen de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base MiniMax-H3, que no se distribuye en este repositorio y cuyos requisitos no se detallan.
- GPU recomendadas: no disponible. Para un modelo de vídeo a 720p con generación en streaming se requiere previsiblemente una GPU de centro de datos (A100, H100) o una consumer de gama alta con suficiente VRAM, pero no hay datos confirmados.
- ¿Cabe en GPU consumer?: no disponible.
- Opciones de despliegue: los scripts de inferencia en streaming se encuentran en el repositorio de GitHub del proyecto; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vídeo).
- Latencia y throughput: no disponible, aunque el diseño de cuatro pasos está orientado a minimizar la latencia para interacción en tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SemWM (FP/TP) | LoRA sobre MiniMax-H3, modelo del mundo interactivo | 720p (1280×736) | 4 | Apache-2.0 (adaptadores) + licencia del base | Hugging Face, repo de 0,6 GB |
| MiniMax-H3 (base) | Modelo de generación de vídeo | no disponible | no disponible | MiniMax H3 Community License | Repositorio oficial de MiniMaxAI |
| Otros modelos del mundo interactivos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos publicados son adaptadores LoRA: no funcionan sin descargar MiniMaxAI/MiniMax-H3 por separado, lo que añade una dependencia y una licencia adicional.
- La licencia Apache-2.0 se aplica al código y a los adaptadores, pero el uso conjunto con el base queda sujeto al MiniMax H3 Community License Agreement; conviene revisar sus restricciones antes de un uso comercial.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni evaluación de calidad de las secuencias generadas.
- Riesgo de alucinación visual y de deriva temporal en secuencias largas: no se documenta la estabilidad del streaming más allá de los cuatro pasos de inferencia.
- No se especifican los idiomas ni el tipo de condicionamiento textual aceptado; la interacción se plantea mediante acciones semánticas, no mediante prompts libres.
- El repositorio tiene 0 descargas y 0 likes, y la referencia arXiv aparece sin identificar (XXXX.XXXXX), por lo que el soporte de la comunidad y la verificabilidad del paper son limitados.
- No se detallan requisitos de hardware ni latencias medidas, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liyuyao1216/SemWM
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Página del proyecto: https://liyuyao1216.github.io/SemWM/
- Repositorio de código: https://github.com/liyuyao1216/SemWM
- Paper (referencia sin identificar en la model card): https://arxiv.org/abs/XXXX.XXXXX
