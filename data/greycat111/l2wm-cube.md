# greycat111/L2WM-Cube

## Resumen

L2WM-Cube es un checkpoint de un modelo del mundo (world model) orientado a planificación visual, desarrollado por Yupu Yao y Lu Cheng (Pennsylvania State University) dentro del proyecto L2WM, descrito en el trabajo "The Geometry of Action-Induced Change in World Models". El modelo predice transiciones de estado visual para el entorno Cube, es decir, dado un estado latente y una acción, estima el siguiente estado visual latente.

Técnicamente, L2WM mantiene un estado latente de 192 dimensiones que actualiza mediante un operador de rango 32 dependiente del historial, con cuatro cabezas de salida. El predictor utiliza tres estados latentes y cinco controles de entorno por bloque de acción. Se distribuye como un state dictionary de PyTorch correspondiente a la época 10 de entrenamiento, acompañado de un fichero de configuración.

Su relevancia es acotada: se trata de un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta, sin model card completa sobre licencia, idiomas o benchmarks. Resulta útil únicamente para reproducir o extender el trabajo de L2WM en el entorno Cube, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model con estado latente de 192 dimensiones y operador dependiente del historial de rango 32, con cuatro cabezas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (el predictor usa tres estados latentes y cinco controles de entorno por bloque de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de predicción de estados visuales, no de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dictionary (`weights.pt`) más `config.json` |

## Arquitectura y entrenamiento

L2WM es un modelo del mundo que representa el estado del entorno como un vector latente de 192 dimensiones. La transición entre estados se modela con un operador de rango 32 que depende del historial, y el modelo dispone de cuatro cabezas de salida. Para cada bloque de acción, el predictor consume tres estados latentes y cinco controles de entorno. El checkpoint publicado corresponde al state dictionary de PyTorch de la época 10.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se detalla en la información proporcionada si la arquitectura subyacente es un transformer, un SSM u otra familia; solo se indica que es un modelo del mundo con actualización latente de rango bajo dependiente del historial.

## Capacidades

- Predicción de transiciones de estado visual en el entorno Cube.
- Actualización de estado latente de 192 dimensiones mediante un operador de rango 32 dependiente del historial.
- Soporte de planificación visual (visual planning) dentro del pipeline de L2WM.
- Cuatro cabezas de salida para la predicción.
- Consumo de tres estados latentes y cinco controles de entorno por bloque de acción.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de L2WM: cargar el checkpoint con `hf download greycat111/L2WM-Cube weights.pt config.json --local-dir weights/cube` y ejecutar `python eval.py --config-name=cube policy=weights/cube` para replicar los resultados del entorno Cube.
- Investigación en modelos del mundo: usar el checkpoint como línea base para estudiar la geometría del cambio inducido por acciones en representaciones latentes.
- Planificación visual en entornos de cubo: emplear el predictor de transiciones para evaluar secuencias de acciones antes de ejecutarlas en el entorno simulado.
- Comparación de arquitecturas de actualización latente: contrastar el operador de rango 32 dependiente del historial con alternativas (por ejemplo, actualizaciones de rango completo) en el mismo entorno.
- Extensión a otros entornos: reutilizar la configuración y el pipeline de evaluación como plantilla para entrenar checkpoints equivalentes en otros dominios del proyecto L2WM.
- Docencia y formación: ilustrar el funcionamiento de un world model latente con un caso concreto y reproducible en el entorno Cube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB en la información proporcionada, por lo que no se puede estimar a partir del peso de los ficheros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución mediante el script `eval.py` del repositorio de código de L2WM con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L2WM-Cube | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Otros checkpoints de L2WM | no disponible | no disponible | no disponible | no disponible | Colección en Hugging Face |
| Alternativas de world models para Cube | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- La información disponible no incluye licencia, por lo que no se puede confirmar si el uso comercial está permitido.
- No se documentan sesgos conocidos ni evaluación de riesgos de alucinación; al ser un modelo de predicción de estados visuales, el riesgo relevante es el error de predicción de transiciones, no la generación de texto.
- El modelo está especializado en el entorno Cube y no se documenta su generalización a otros entornos.
- No se especifican idiomas soportados ni capacidades de texto.
- El checkpoint corresponde a la época 10; no se indica si es el mejor checkpoint ni su rendimiento relativo frente a otras épocas.
- El repositorio presenta 0 descargas y 0 likes, sin pipeline definido, lo que sugiere un uso experimental y no validado en producción.
- No se dispone de información sobre cuantizaciones, requisitos de hardware ni latencia, lo que dificulta planificar un despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/greycat111/L2WM-Cube
- Colección de checkpoints L2WM: https://huggingface.co/collections/greycat111/l2wm-6b2c0234d4088ad35e103a13
- Código del proyecto L2WM: https://github.com/yupuyao/l2wm
