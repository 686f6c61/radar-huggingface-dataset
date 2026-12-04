# ChrisR05/t4-semantic-clf-v2

## Resumen

ChrisR05/t4-semantic-clf-v2 es un checkpoint de investigación publicado en Hugging Face que combina un codificador semántico de tablas con el modelo de lenguaje LiquidAI/LFM2.5-1.2B-Base. El autor lo etiqueta como "tabular" y "classification", y lo describe como "Semantic table encoder + LFM", lo que sugiere un uso orientado a tareas de clasificación sobre datos tabulares enriquecidos con representaciones semánticas. Se trata de un modelo derivado (finetune) del modelo base de Liquid AI, no de un modelo entrenado desde cero.

La relevancia de esta ficha es limitada: se trata de un checkpoint de investigación con documentación mínima. La model card remite a archivos externos (TRAINING_README.md y release.zip) para obtener la arquitectura, los filtros de datos y el protocolo de evaluación, y advierte explícitamente de que no se publican las tablas de entrenamiento originales. El repositorio ocupa 221,4 GB, un tamaño desproporcionado para un modelo de 1,2B de parámetros, lo que apunta a que incluye estados de optimizador, RNG y otros artefactos de entrenamiento además de los pesos.

El modelo base, LFM2.5-1.2B-Base de Liquid AI, es un transformer de 1,2 mil millones de parámetros. No obstante, la información proporcionada no detalla la arquitectura exacta, el contexto, los idiomas ni la licencia del checkpoint derivado, por lo que muchos apartados de esta ficha quedan marcados como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: LiquidAI/LFM2.5-1.2B-Base; el autor lo describe como "semantic table encoder + LFM") |
| Parametros totales | no disponible (modelo base de 1,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el autor menciona latest/state.pt, formato PyTorch) |

## Arquitectura y entrenamiento

La información disponible no permite reconstruir la arquitectura con detalle. El autor indica que se trata de un "semantic table encoder" acoplado al modelo LFM2.5-1.2B-Base, y que la arquitectura, los filtros de datos y el protocolo de evaluación se documentan en TRAINING_README.md y release.zip, que no forman parte de la información proporcionada. El checkpoint latest/state.pt incluye estado del optimizador y del generador de números aleatorios (RNG), lo que confirma que se publica como estado de entrenamiento reanudable más que como pesos de inferencia limpios.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se detalla ninguna innovación técnica concreta (atención lineal, decodificación especulativa, etc.). El autor advierte que no se publican las tablas de entrenamiento en bruto, lo que impide auditar la composición de los datos.

## Capacidades

- Clasificación sobre datos tabulares: el nombre y las etiquetas del modelo ("tabular", "classification") indican que su propósito principal es clasificar registros tabulares, presumiblemente enriquecidos con un codificador semántico.
- Codificación semántica de tablas: el autor describe explícitamente un "semantic table encoder" como componente del sistema.
- Generación de texto subyacente: al estar construido sobre LFM2.5-1.2B-Base, podría heredar capacidades de generación del modelo base, aunque no se documenta su preservación tras el finetune.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación de registros tabulares en pipelines de datos: el modelo está etiquetado como "classification" y "tabular", por lo que su uso natural es asignar etiquetas a filas de una tabla (por ejemplo, categorización de productos o detección de fraude) aprovechando el codificador semántico de tablas.
- Enriquecimiento semántico de esquemas de bases de datos: el codificador de tablas podría emplearse para generar representaciones de columnas y facilitar tareas de matching de esquemas o integración de fuentes heterogéneas.
- Investigación sobre modelos de lenguaje aplicados a datos estructurados: al ser un checkpoint de investigación con estado de optimizador incluido, es adecuado para reproducir o continuar experimentos de entrenamiento.
- Prototipado de clasificadores semánticos sobre tablas: útil en entornos de I+D donde se quiera evaluar el enfoque "table encoder + LLM" frente a clasificadores tabulares clásicos (XGBoost, LightGBM).
- Base para experimentos de ablación: al derivar de un modelo base conocido (LFM2.5-1.2B-Base), permite comparar el efecto del acoplamiento con el codificador de tablas.
- Fine-tuning posterior en dominios específicos: el estado de entrenamiento reanudable facilita continuar el ajuste con datos propios, siempre que se disponga de la documentación de entrenamiento referenciada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el modelo base es de 1,2B de parámetros, lo que en fp16 supondría aproximadamente 2,4 GB de pesos, pero el checkpoint publicado (221,4 GB) incluye estado de optimizador y RNG, por lo que no es directamente desplegable como pesos de inferencia sin extraer y convertir.
- GPU recomendadas: no disponible para este checkpoint concreto; para un modelo de 1,2B en fp16 bastaría una GPU con 8-16 GB de VRAM, pero no se confirma que los pesos del finetune mantengan ese tamaño.
- ¿Cabe en GPU de consumo? No disponible para este checkpoint; el modelo base de 1,2B sí cabría en GPUs de consumo típicas (RTX 3060 en adelante) en cuantizaciones de 8 o 4 bits.
- Opciones de despliegue: no disponible; el autor no documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato .pt con estado de entrenamiento no es directamente compatible con esos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ChrisR05/t4-semantic-clf-v2 | no disponible (base 1,2B) | no disponible | no disponible | Hugging Face (140 descargas) | Checkpoint de investigación con estado de entrenamiento; documentación mínima |
| LiquidAI/LFM2.5-1.2B-Base | 1,2B | no disponible | no disponible | Hugging Face | Modelo base del que deriva; sin codificador de tablas |
| Clasificadores tabulares clásicos (XGBoost, LightGBM) | no aplica | no aplica | según implementación | Amplia | Alternativa madura para clasificación tabular, sin componente semántico |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Documentación insuficiente: la arquitectura, los datos y el protocolo de evaluación solo se referencian en archivos externos (TRAINING_README.md, release.zip) no incluidos en la información disponible.
- Licencia no especificada: no se indica la licencia del checkpoint, lo que impide determinar si el uso comercial está permitido; además, la licencia del modelo base LFM2.5-1.2B-Base condiciona cualquier uso derivado y no se detalla aquí.
- Checkpoint no listo para producción: latest/state.pt contiene estado del optimizador y del RNG; el autor advierte de que solo debe cargarse desde checkpoints propios de confianza, lo que implica riesgos de seguridad si se carga código o estados no verificados.
- Sin datos de entrenamiento publicados: el autor indica que no se publican las tablas de entrenamiento en bruto, lo que impide auditar sesgos y composición del dataset.
- Riesgo de alucinación: no evaluado; al incorporar un modelo de lenguaje, existe riesgo potencial en cualquier componente generativo, aunque la tarea principal sea de clasificación.
- Idiomas y contexto: no documentados, por lo que no puede garantizarse su comportamiento multilingüe ni con secuencias largas.
- Trazabilidad limitada: 140 descargas y 1 like indican una adopción muy baja; no hay evidencia de validación por terceros.
- Tamaño del repositorio (221,4 GB) desproporcionado para 1,2B de parámetros: requiere planificar el almacenamiento y la extracción de pesos antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChrisR05/t4-semantic-clf-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Documentación de entrenamiento referenciada por el autor (TRAINING_README.md y release.zip): no disponible como enlace directo en la información proporcionada.
