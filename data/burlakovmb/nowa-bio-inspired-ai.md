# burlakovmb/NOWA-Bio-Inspired-AI

## Resumen

NOWA (Neural Networks with Reward-Based Learning and Evolutionary Architecture Growth) es un proyecto de investigación de IA bioinspirada desarrollado por Mikhail Burlakov. No es un modelo de lenguaje preentrenado ni un modelo fundacional al uso: se trata de una arquitectura cognitiva de agente que aprende únicamente durante fases de "sueño", sin retropropagación, y cuyo comportamiento está regulado por cinco neuromoduladores (dopamina, serotonina, noradrenalina, acetilcolina y cortisol) y un espacio afectivo de ocho ejes.

El repositorio de Hugging Face actúa exclusivamente como puntero al proyecto: no contiene pesos, no tiene pipeline asignado y su tamaño es de 0.0 GB. El código y la documentación residen en GitHub, y la descripción técnica en un artículo publicado en alphaXiv con DOI 10.83249/bkz4-dp19.

Su relevancia es fundamentalmente académica: propone una alternativa radical a los paradigmas actuales de entrenamiento (backpropagation, RLHF, ajuste por instrucciones) mediante consolidación de memoria durante el sueño, selección de acción Go/NoGo, un genoma heredable de 39 genes con epigenoma y dinámica evolutiva en una colonia simulada de chinchillas. No está pensado para despliegue en producción como modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Arquitectura cognitiva bioinspirada con neuromodulación, memoria consolidada en sueño y genoma/epigenoma; no es un transformer |
| Parámetros totales | No disponible (el repositorio no contiene pesos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (según metadatos del repositorio) |
| Licencia | PolyForm Strict 1.0.0 (código disponible, uso libre solo para investigación y no comercial) |
| Formato de pesos | No disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

NOWA se describe como un agente de IA bioinspirado cuyo aprendizaje ocurre exclusivamente durante el sueño. La experiencia de vigilia deja una traza lábil que se desvanece, y es la fase de sueño la que decide qué se consolida en memoria estable. El proyecto declara explícitamente que no utiliza retropropagación, lo que lo sitúa fuera del paradigma estándar de entrenamiento de redes neuronales profundas.

El control del comportamiento se articula mediante cinco neuromoduladores acoplados (DA, 5HT, NE, ACh y cortisol) y un espacio afectivo de ocho ejes: valencia, activación, dominancia, estrés, confianza, curiosidad, estabilidad y apego. La selección de acciones se realiza mediante un mecanismo Go/NoGo. Cada agente porta un genoma heredable de 39 genes y un epigenoma, y en una colonia simulada de chinchillas los agentes crecen, se reproducen y generan nuevas generaciones. El título del artículo asociado, "Neural Networks with Reward-Based Learning and Evolutionary Architecture Growth", indica que combina aprendizaje por recompensa con crecimiento evolutivo de la arquitectura.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si existe algún tipo de ajuste por preferencias, ya que el proyecto no sigue el ciclo de vida habitual de un LLM.

## Capacidades

- Aprendizaje por consolidación durante el sueño, sin retropropagación.
- Regulación conductual mediante cinco neuromoduladores y un espacio afectivo de ocho ejes.
- Selección de acciones mediante mecanismos Go/NoGo.
- Herencia genética (39 genes) y regulación epigenética entre generaciones.
- Reproducción y evolución en colonias simuladas de agentes (chinchillas).
- Crecimiento evolutivo de la arquitectura de la red.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso en el sentido de los LLM actuales.
- El repositorio no incluye pesos ni pipeline de inferencia, por lo que no es directamente ejecutable como modelo.

## Casos de uso

- Investigación en arquitecturas cognitivas alternativas: el proyecto sirve como banco de pruebas para estudiar aprendizaje sin retropropagación y consolidación de memoria durante el sueño en entornos simulados.
- Simulación de vida artificial y evolución: la colonia de chinchillas permite experimentar con dinámicas poblacionales, herencia genética y epigenética en agentes con arquitecturas que crecen evolutivamente.
- Estudio de sistemas afectivos y neuromodulación: los cinco neuromoduladores y los ocho ejes afectivos ofrecen un marco para investigar cómo variables internas modulan la toma de decisiones en agentes.
- Experimentos de selección de acción Go/NoGo: útil para comparar mecanismos de decisión biológicamente inspirados frente a políticas entrenadas por refuerzo clásico.
- Docencia y divulgación: el código y el artículo permiten ilustrar conceptos de neurociencia computacional, plasticidad, sueño y evolución aplicados a IA.
- Reproducción de resultados académicos: al publicarse con DOI y artículo en alphaXiv, el proyecto está orientado a la replicación científica por parte de otros grupos.
- No se recomienda su uso en atención al cliente, generación de código, pipelines de producción ni ninguna tarea de NLP estándar, ya que no es un modelo de lenguaje y no incluye pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica en el sentido habitual: el repositorio de Hugging Face no contiene pesos (tamaño 0.0 GB) y no hay pipeline de inferencia definido.
- El proyecto se ejecuta a partir del código en GitHub, por lo que los requisitos reales dependen de la implementación de la simulación y no están documentados en la información disponible.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) ni si el proyecto cabe en GPU de consumo.
- No se documentan opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. NOWA no es un modelo de lenguaje preentrenado y no existen alternativas directamente comparables en la misma categoría dentro de la información proporcionada. Los proyectos de vida artificial o arquitecturas cognitivas bioinspiradas no se han listado en la información disponible para establecer una comparativa con parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El repositorio de Hugging Face es solo un puntero: no contiene pesos ni pipeline, por lo que no puede cargarse ni ejecutarse como modelo.
- La licencia PolyForm Strict 1.0.0 restringe el uso comercial; solo permite uso libre para investigación y fines no comerciales.
- Al no utilizar retropropagación ni entrenamiento supervisado clásico, el proyecto no ofrece las capacidades de un LLM (generación de texto, código, razonamiento, tool calling).
- No hay benchmarks publicados que permitan evaluar su rendimiento de forma objetiva.
- El idioma declarado es únicamente inglés; no se documenta soporte multilingüe.
- El proyecto se presenta como investigación en fase temprana (creado y actualizado en diciembre de 2026, con 0 descargas y 1 like en el momento de la consulta), por lo que la madurez y el soporte comunitario son limitados.
- Riesgo de alucinación y sesgos: no aplica en el sentido de un LLM, pero al tratarse de una simulación bioinspirada, los comportamientos emergentes de los agentes dependen de los parámetros de la colonia y no están validados para uso en producción.
- No se documentan garantías de reproducibilidad ni de estabilidad de los resultados de la simulación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/burlakovmb/NOWA-Bio-Inspired-AI
- Código en GitHub: https://github.com/burlakovmb/NOWA-Bio-Inspired-AI
- Licencia: https://github.com/burlakovmb/NOWA-Bio-Inspired-AI/blob/main/LICENSE
- Artículo en alphaXiv: https://www.alphaxiv.org/abs/2611.nowa-reward-learning-evolutionary-growth
- DOI: https://doi.org/10.83249/bkz4-dp19
