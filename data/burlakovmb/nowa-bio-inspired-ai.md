# burlakovmb/NOWA-Bio-Inspired-AI

## Resumen

NOWA (Neural Networks with Reward-Based Learning and Evolutionary Architecture Growth) es un proyecto de investigación sobre inteligencia artificial bioinspirada, desarrollado por Mikhail Burlakov. No es un modelo de lenguaje preentrenado ni un transformer: es una arquitectura cognitiva de agente que aprende exclusivamente durante fases de "sueño", sin retropropagación. La experiencia de vigilia deja una traza lábil que se desvanece, y es el sueño el que decide qué se consolida en memoria estable.

El comportamiento del agente está regulado por cinco neuromoduladores (dopamina, serotonina, noradrenalina, acetilcolina y cortisol) y por un espacio afectivo de ocho ejes (valencia, activación, dominancia, estrés, confianza, curiosidad, estabilidad y apego). La selección de acciones se realiza mediante un mecanismo Go/NoGo, y cada agente porta un genoma heredable de 39 genes junto con un epigenoma, lo que permite evolución entre generaciones en una colonia simulada de chinchillas.

Es relevante como propuesta alternativa a los paradigmas dominantes de entrenamiento (gradient descent + backpropagation) y como banco de pruebas para arquitecturas cognitivas y vida artificial. El repositorio de Hugging Face es únicamente un puntero al proyecto: no contiene pesos ni artefactos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arquitectura cognitiva bioinspirada basada en agentes; sin backpropagation; consolidación de memoria durante "sueño"; neuromodulación y selección Go/NoGo |
| Parametros totales | no disponible (no es un modelo neuronal con pesos publicados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés, según metadatos) |
| Licencia | PolyForm Strict 1.0.0 (código abierto disponible, uso no comercial e investigación) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

NOWA no emplea retropropagación. El aprendizaje se articula en dos fases: una fase de vigilia en la que la experiencia deja una traza lábil y transitoria, y una fase de sueño en la que se decide qué información se consolida en memoria estable. La arquitectura incorpora cinco neuromoduladores acoplados (DA, 5HT, NE, ACh y cortisol) que modulan el comportamiento, y un espacio afectivo de ocho dimensiones que condiciona la toma de decisiones. La selección de acciones se realiza mediante un mecanismo Go/NoGo.

Cada agente porta un genoma heredable de 39 genes y un epigenoma, lo que permite dinámicas evolutivas entre generaciones. En la simulación descrita, una colonia de chinchillas virtuales crece, se reproduce y genera nuevas generaciones. No se dispone de información sobre volumen de datos de entrenamiento, composición del dataset ni uso de RLHF o DPO, dado que el paradigma no se basa en esos métodos.

## Capacidades

- Aprendizaje por consolidación durante el sueño, sin retropropagación.
- Modulación del comportamiento mediante cinco neuromoduladores acoplados.
- Representación afectiva en ocho ejes (valencia, activación, dominancia, estrés, confianza, curiosidad, estabilidad, apego).
- Selección de acciones mediante mecanismo Go/NoGo.
- Herencia genética (39 genes) y epigenoma con dinámicas evolutivas entre generaciones.
- Simulación de colonias de agentes con reproducción y formación de nuevas generaciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible en el sentido de LLM; el proyecto es en sí mismo un agente.
- Capacidades multilingües: no disponibles (metadatos indican solo inglés).
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación en arquitecturas cognitivas alternativas: sirve como banco de pruebas para estudiar aprendizaje sin backpropagation y consolidación de memoria basada en sueño en entornos simulados.
- Estudio de dinámicas evolutivas: el genoma de 39 genes y el epigenoma permiten experimentar con herencia, selección y adaptación a lo largo de generaciones en la colonia simulada.
- Modelado de sistemas afectivos: el espacio de ocho ejes y los neuromoduladores permiten investigar cómo estados internos modulan la toma de decisiones en agentes autónomos.
- Simulación de vida artificial: la colonia de chinchillas virtuales que crece y se reproduce puede emplearse para estudiar dinámicas poblacionales y ecológicas.
- Docencia y divulgación: como ejemplo didáctico de IA bioinspirada frente a los paradigmas conexionistas dominantes.
- Experimentación con mecanismos Go/NoGo: útil para comparar estrategias de selección de acción en agentes con recursos computacionales limitados.
- Reproducción de resultados académicos: el paper asociado y el código en GitHub permiten replicar los experimentos descritos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos publicados; el proyecto es una simulación de agentes).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de una simulación de agentes sin pesos de modelo, los requisitos dependerían de la implementación del código en GitHub, no especificados en la información proporcionada.
- Opciones de despliegue: no disponible (no aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje con pesos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. NOWA no es comparable directamente con modelos de lenguaje; los paradigmas afines serían arquitecturas cognitivas bioinspiradas o simulaciones de vida artificial, pero no se dispone de información sobre alternativas concretas en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOWA | no disponible | no disponible | no disponible | PolyForm Strict 1.0.0 | Código en GitHub, sin pesos |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no puede usarse como un LLM convencional.
- El repositorio de Hugging Face no contiene pesos ni artefactos de inferencia; es solo un puntero al proyecto.
- La licencia PolyForm Strict 1.0.0 restringe el uso comercial; solo permite investigación y uso no comercial.
- El proyecto se encuentra en fase de investigación; no hay evidencia de validación en producción.
- Solo se declara soporte de inglés en los metadatos.
- No se dispone de información sobre sesgos, tasas de alucinación o robustez, dado que no es un modelo generativo de texto.
- Los resultados dependen de la simulación y del código del repositorio, no de un artefacto estandarizado y reproducible en Hugging Face.
- La fecha de creación del repositorio (2026) y la referencia al paper en alphaXiv deben verificarse de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/burlakovmb/NOWA-Bio-Inspired-AI
- GitHub: https://github.com/burlakovmb/NOWA-Bio-Inspired-AI
- Paper (alphaXiv): https://www.alphaxiv.org/abs/2611.nowa-reward-learning-evolutionary-growth
- Licencia: https://github.com/burlakovmb/NOWA-Bio-Inspired-AI/blob/main/LICENSE
