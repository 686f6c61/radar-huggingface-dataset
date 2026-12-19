# mrwhoisthis/inkling-2-mini-corrected-lens

## Resumen

Inkling-2-mini-corrected-lens es un artefacto de interpretabilidad publicado por el usuario mrwhoisthis, no un modelo de lenguaje generativo completo. Consiste en un conjunto de pesos (`lens.safetensors`) que implementan una variante de logit lens de bajo rango corregida, ajustada sobre el modelo base thinkingmachines/Inkling-2-Mini. El objetivo es leer las representaciones intermedias del modelo base y proyectarlas al espacio de vocabulario para observar que predicciones se forman en cada capa.

El artefacto cubre nueve visitas de capa concretas (22, 24, 32, 34 y 42 a 46). Para cada visita se ajusta un mapa que transforma el estado oculto normalizado `x = h / rms(h)` en un estado corregido `y = x + (x A) B + c`, donde A y B son matrices de bajo rango y c es un sesgo. Tanto x como y pasan por la última normalización y el unembedding del modelo base, y la lectura final ordena palabras según `0.75 p(y) + 0.25 p(x)`. Un fichero `canon` asigna a cada token id un número de palabra para mostrar una sola forma por palabra.

Es relevante para investigadores en interpretabilidad mecanicista que quieran inspeccionar el flujo de información por capas en Inkling-2-Mini sin entrenar su propio lens. El repositorio tiene 0.0 GB de tamaño, 0 descargas y 0 likes en el momento de la consulta, y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; es un conjunto de mapas de proyección de bajo rango (logit lens corregido) para el modelo base |
| Parametros totales | No disponible (depende del rango de A y B, no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no indicada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (`lens.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo, sino que ajusta, para cada una de las nueve visitas de capa (22, 24, 32, 34, 42, 43, 44, 45, 46), un mapa de corrección de bajo rango sobre el estado oculto normalizado del modelo base. La transformación es `y = x + (x A) B + c`, con A y B matrices de bajo rango y c un vector de sesgo. La lectura combina la distribución del estado corregido y la del estado original mediante la mezcla `0.75 p(y) + 0.25 p(x)`, aplicando en ambos casos la última normalización y el unembedding del propio modelo base. El fichero `canon` agrupa formas flexivas de una misma palabra bajo un único número de palabra.

Los mapas se ajustaron con preguntas y frases propias del autor y con parches de imagen etiquetados a partir de Visual Genome (CC BY 4.0). La model card indica explícitamente que no se empleó ninguna pregunta del concurso. No se especifican el número de ejemplos de entrenamiento, la tasa de aprendizaje, el rango de las matrices A y B ni el procedimiento de optimización. El artefacto se presenta como una entrada al Looped Lens Challenge de NDIF.

## Capacidades

- Lectura de representaciones intermedias: proyecta estados ocultos de capas concretas al espacio de vocabulario mediante un logit lens corregido.
- Corrección de bajo rango: aplica una transformación `y = x + (x A) B + c` por visita de capa para mejorar la calidad de la lectura respecto a un logit lens estándar.
- Mezcla de lecturas: combina las distribuciones del estado corregido y del original con pesos fijos 0.75/0.25.
- Canonicalización de tokens: el fichero `canon` agrupa variantes de una misma palabra para evitar duplicados en la salida.
- Cobertura de nueve visitas de capa: 22, 24, 32, 34 y 42 a 46.
- No es un modelo generativo: no produce texto, no soporta tool calling, ni agentes, ni capacidades multilingües propias.

## Casos de uso

- Análisis de flujo de información por capas: inspeccionar qué predicciones de vocabulario emergen en las capas 22, 24, 32, 34 y 42-46 de Inkling-2-Mini para estudiar cuándo se forma la respuesta final.
- Investigación en interpretabilidad mecanicista: comparar la lectura corregida frente a un logit lens estándar y evaluar si la corrección de bajo rango reduce el sesgo de proyección.
- Depuración de comportamientos del modelo base: localizar en qué capa aparece una predicción errónea o sesgada antes de que se consolide en la salida final.
- Participación en el Looped Lens Challenge de NDIF: el artefacto está diseñado como entrada a ese concurso, por lo que sirve como baseline reproducible para otros participantes.
- Estudio de representaciones multimodales: dado que los mapas se ajustaron también con parches de imagen etiquetados de Visual Genome, permiten explorar cómo se alinean conceptos visuales en las capas del modelo base.
- Evaluación de canonicalización de tokens: usar el fichero `canon` para analizar cómo se agrupan formas flexivas y si la lectura por palabra mejora la interpretabilidad de la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto en sí es un conjunto de matrices de bajo rango de tamaño reducido (el repositorio ocupa 0.0 GB), pero su uso requiere cargar el modelo base thinkingmachines/Inkling-2-Mini, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponibles para el modelo base; el artefacto de lens es ligero y puede residir en CPU o en cualquier GPU junto al modelo base.
- Cabe en consumer GPU: no determinable sin conocer el tamaño del modelo base.
- Opciones de despliegue: carga directa de `lens.safetensors` con la librería safetensors y ejecución sobre el modelo base en PyTorch o el framework que lo soporte; no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Cobertura de capas | Tipo de corrección | Licencia |
|---|---|---|---|---|
| Inkling-2-mini-corrected-lens | thinkingmachines/Inkling-2-Mini | 9 visitas (22, 24, 32, 34, 42-46) | Bajo rango `x + (x A) B + c` con mezcla 0.75/0.25 | MIT |
| Logit lens estándar | Cualquiera | Todas las capas | Ninguna (proyección directa) | No aplica |
| Tuned lens | Cualquiera | Todas las capas | Afín por capa entrenada con KL | Variable |

No se dispone de información sobre otros artefactos comparables específicos para Inkling-2-Mini en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni debe usarse como sustituto del modelo base.
- Los mapas solo cubren nueve visitas de capa; las capas no incluidas no tienen lectura corregida.
- Los pesos de la mezcla 0.75/0.25 son fijos y no se justifica su elección en la model card.
- El rango de las matrices A y B no se especifica, por lo que no se puede evaluar el coste computacional exacto.
- Los datos de ajuste son propios del autor más Visual Genome; no se detalla su tamaño ni su distribución, lo que limita la reproducibilidad.
- La model card indica que no se usaron preguntas del concurso, pero no se documenta el protocolo de separación.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.
- La licencia MIT cubre el artefacto, pero el uso del modelo base queda sujeto a la licencia de thinkingmachines/Inkling-2-Mini, no indicada aquí.
- Riesgo de alucinación: no aplica directamente al artefacto, pero las lecturas del logit lens pueden reflejar predicciones espurias del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mrwhoisthis/inkling-2-mini-corrected-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Visual Genome (CC BY 4.0): https://homes.cs.washington.edu/~ranjay/visualgenome/
- NDIF Looped Lens Challenge: no disponible (no se proporciona URL en la información)
