# Aleph-Alpha/Bienenelfe-Mini-SFT

## Resumen

Bienenelfe-Mini-SFT es el checkpoint supervisado (SFT) de la familia Bienenelfe-Mini de Aleph-Alpha, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 11.924.513.024 parámetros totales y unos 23,9 GB de pesos en el repositorio. Se ha entrenado a partir de Bienenelfe-Mini Base y forma parte de una cadena de publicaciones por etapas (Base, SFT y RL) pensada para que investigadores puedan estudiar qué introduce cada fase de entrenamiento.

El modelo procesa texto en alemán e inglés y está empaquetado para servirse con vLLM mediante el plugin propietario `aleph-alpha-inference` (etiqueta `bienenelfe1`), que añade parsers de razonamiento y de tool calling. Su contexto nativo es de 262.144 tokens, ampliable a 1.048.576 tokens con posible degradación de calidad en tareas complejas; el autor recomienda no superar los 262.144 tokens.

Es relevante ahora porque Aleph-Alpha publica cada etapa por separado con licencia Apache 2.0, lo que permite reutilizar el checkpoint como punto de partida para SFT o RL propio y ejecutarlo en hardware modesto. No obstante, el propio autor advierte de que este checkpoint SFT no ha pasado por fase de RL y no debe integrarse en sistemas de IA en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 11.924.513.024 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens con posible pérdida de calidad |
| Tipos de cuantizacion | no disponible (el repo publica pesos safetensors; existe una variante GGUF de la etapa RL, no de este checkpoint) |
| Idiomas soportados | alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 23,9 GB) |

## Arquitectura y entrenamiento

Bienenelfe-Mini-SFT es un modelo de lenguaje de tipo Mixture-of-Experts, según la etiqueta `moe` de la model card y la comparativa publicada, que lo sitúa en la clase MoE con parámetros activos en el rango de 0,6-1B. El número exacto de parámetros activos, el número de expertos, la dimensión de las capas y la composición del dataset de entrenamiento no se detallan en la información disponible.

El entrenamiento se organiza en tres etapas publicadas de forma independiente: Bienenelfe-Mini Base (preentrenamiento), Bienenelfe-Mini SFT (ajuste supervisado, este checkpoint) y Bienenelfe-Mini (fase de RL). La model card indica explícitamente que este checkpoint SFT no ha recibido fase de refuerzo. Existe además una variante de la etapa RL con destilación on-policy desde Bienenelfe 1.1 (etiqueta `rl-opd-step2000-fp8`), que no corresponde a este repositorio. La innovación técnica destacable es la integración con vLLM a través del plugin `bienenelfe1`, que expone un parámetro `reasoning_effort` con cuatro niveles (`none`, `low`, `medium`, `high`) para controlar la longitud del razonamiento antes de responder, además de parsers específicos de razonamiento y de llamadas a herramientas.

## Capacidades

- Generación de texto conversacional en alemán e inglés, con plantilla de chat compatible con la API de chat completions de OpenAI.
- Modo de razonamiento configurable mediante `reasoning_effort` (`none`, `low`, `medium`, `high`), que ajusta cuánto "piensa" el modelo antes de contestar.
- Soporte de tool calling / function calling mediante el parser `bienenelfe1` y la opción `--enable-auto-tool-choice` de vLLM.
- Flujos agénticos y razonamiento multi-paso, según el uso previsto declarado por el autor (prototipado de asistentes, workflows agénticos y sistemas de recuperación).
- Procesamiento de contextos largos: 262.144 tokens nativos y hasta 1.048.576 tokens con calidad potencialmente reducida.
- Capacidad multilingüe limitada a alemán e inglés.
- No se declaran capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Investigación sobre modelos MoE: el checkpoint sirve como objeto de estudio para analizar el comportamiento de una arquitectura MoE de ~12B parámetros totales y comparar qué cambia entre las etapas Base, SFT y RL publicadas por el autor.
- Punto de partida para SFT propio: al liberarse el checkpoint intermedio con licencia Apache 2.0, un equipo puede continuar el ajuste supervisado con datos propios en alemán o inglés sin partir del modelo base.
- Entornos de RL e investigación de alineamiento: el autor lo destina explícitamente a pipelines de reinforcement learning y harnesses de evaluación, donde el checkpoint SFT actúa como inicialización antes de la fase de refuerzo.
- Evaluación y benchmarking: útil para montar comparativas reproducibles de modelos pequeños con contextos de hasta 262.144 tokens, aprovechando su integración con vLLM.
- Prototipado de asistentes con tool calling: gracias a los parsers `bienenelfe1` de razonamiento y llamadas a herramientas, permite probar flujos de function calling antes de migrar a un modelo mayor, con revisión humana obligatoria de las salidas.
- Sistemas de recuperación (RAG) experimentales: su ventana de 262.144 tokens permite incluir muchos documentos recuperados en el prompt para prototipos de búsqueda aumentada, siempre en fase de investigación y con supervisión humana.
- Herramientas de interpretabilidad y análisis: el autor lo señala como adecuado para inspeccionar comportamiento y salidas del modelo en herramientas de análisis.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de post-entrenamiento que enfrenta a Bienenelfe-Mini SFT, Bienenelfe-Mini y Bienenelfe-Mini (+OPD) con otros modelos pequeños recientes, separando MoE (parámetros activos 0,6-1B, 1,5B y 3-4B) y Dense, con etiquetas de idioma EN y DE. Sin embargo, en la información proporcionada la tabla aparece truncada antes de mostrar los valores numéricos por benchmark, por lo que no es posible reproducir cifras concretas.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11.924.513.024 parámetros totales y pesos safetensors de 23,9 GB, en precisión de 16 bits se necesita aproximadamente 24 GB de VRAM solo para pesos, más overhead de KV cache; en cuantizaciones de 8 bits rondaría 12-13 GB y en 4 bits unos 6-7 GB, aunque el repositorio no publica cuantizaciones GGUF de este checkpoint.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, encajan GPU de 24 GB o más (por ejemplo, clase RTX 4090 o A10G) en 16 bits, y GPU de datacenter (A100, H100) para contextos largos de 262.144 tokens, donde la KV cache domina el consumo.
- ¿Cabe en consumer GPU?: sí, previsiblemente en tarjetas de 24 GB en 16 bits y en tarjetas de 8-12 GB si se cuantiza, aunque el autor no publica cuantizaciones para este checkpoint SFT.
- Opciones de despliegue: vLLM con el paquete `aleph-alpha-inference>=3` (instala la versión de vLLM soportada) o la imagen de contenedor `ghcr.io/aleph-alpha/aleph-alpha-inference`; el autor no menciona llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

La model card sitúa a Bienenelfe-Mini SFT en la categoría de modelos MoE pequeños con parámetros activos de 0,6-1B, comparándolo con Gemma 4 E2B (cuyos parámetros activos son 2,3B efectivos) y otros modelos pequeños recientes de las clases MoE y Dense. Los modelos de mayor tamaño (Inkling 2 Mini, Bienenelfe 1.1 y Bienenelfe 1.0) quedan excluidos de esa comparativa por pertenecer a otra clase de peso.

| Modelo | Tipo | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini-SFT | MoE | no disponible (clase 0,6-1B) | 262.144 nativos / 1.048.576 máx. | Apache 2.0 | Hugging Face, vLLM con plugin |
| Bienenelfe-Mini (etapa RL) | MoE | no disponible | no disponible | Apache 2.0 | Hugging Face, con GGUF |
| Gemma 4 E2B | MoE | 2,3B efectivos | no disponible | no disponible | mencionado en la comparativa |
| Otros modelos pequeños MoE/Dense | MoE / Dense | 0,6-4B | no disponible | no disponible | mencionados en la comparativa |

Los valores numéricos de rendimiento de esta comparativa no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que este checkpoint SFT no ha pasado por una fase de RL y que, por ello y por su tamaño, puede producir salidas inadecuadas, inseguras, dañinas o inapropiadas.
- Uso prohibido por el autor en sistemas de IA en producción, comercializados o puestos en servicio, y como componente de sistemas de soporte a decisiones; su uso previsto es exclusivamente de investigación.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se cuantifica, pero el autor advierte de salidas potencialmente inadecuadas al no haber pasado por RL.
- Limitaciones de contexto: la calidad en tareas complejas puede degradarse por encima de los 262.144 tokens nativos, aunque técnicamente procese hasta 1.048.576.
- Limitaciones de idioma: solo alemán e inglés; no se declara soporte de otros idiomas, incluido el español.
- Restricciones de licencia: la licencia es Apache 2.0, pero la model card restringe el uso a investigación y prohíbe el despliegue en producción; conviene revisar la compatibilidad entre ambas condiciones antes de cualquier uso.
- Dependencia de infraestructura propietaria: requiere el paquete `aleph-alpha-inference` y su plugin de vLLM (`bienenelfe1`) para el razonamiento y el tool calling; sin él, las capacidades declaradas no están disponibles.
- En prototipos de asistentes, workflows agénticos o sistemas de recuperación, el autor exige revisión humana de las salidas antes de actuar sobre ellas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT
- Bienenelfe-Mini Base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base
- Bienenelfe-Mini (etapa RL): https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Bienenelfe-Mini GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- Variante RL con destilación on-policy: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini/tree/rl-opd-step2000-fp8
- Bienenelfe 1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Repositorio del paquete de inferencia: https://github.com/Aleph-Alpha/aleph-alpha-inference
- Imagen de contenedor: ghcr.io/aleph-alpha/aleph-alpha-inference
