# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j235s-biology-step100

## Resumen

`opd_rl-qwen3-8b-nothink-sdpo-judge-j235s-biology-step100` es un checkpoint de investigación publicado por el equipo de camel-ai dentro del proyecto opd_rl. Se trata de un ajuste fino del modelo base Qwen3-8B mediante SDPO (Self-Distillation Policy Optimization), una variante de aprendizaje por refuerzo que utiliza un modelo juez para enmascarar tokens durante el entrenamiento. El checkpoint corresponde al paso 100 de un entrenamiento sobre un conjunto de datos de biología del benchmark SciKnowEval.

El modelo está pensado exclusivamente para experimentación en investigación sobre métodos de RL y auto-destilación, no como un modelo listo para producción. El autor advierte explícitamente que este checkpoint no ha sido evaluado bajo el protocolo de evaluación cruzada del proyecto opd_rl, por lo que no existen métricas de rendimiento publicadas.

La relevancia de esta ficha es documental: permite a investigadores reproducir, convertir y comparar checkpoints intermedios del pipeline opd_rl, así como entender el formato de pesos raw de verl/FSDP que requiere un paso de conversión antes de poder usarse con herramientas estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa respuestas de hasta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (el repo contiene shards FSDP en punto flotante, no cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | raw verl FSDP shards (`model_world_size_4_rank_*.pt`), requieren conversion a formato Hugging Face |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-8B, un transformer decoder-only de 8 mil millones de parámetros, y se ajusta con SDPO (Self-Distillation Policy Optimization), una técnica de RL que combina auto-destilación con optimización de política. La variante concreta, marcada como `judge-*` en el nombre, aplica una máscara de tokens generada por un modelo juez durante el entrenamiento. El entrenamiento se ejecutó con un fork de verl del repositorio lasgroup/SDPO, con el modo de razonamiento (thinking) desactivado y respuestas de hasta 8.192 tokens. Cada paso utiliza 32 preguntas con 8 rollouts por pregunta.

El conjunto de datos de entrenamiento corresponde al dominio de biología de SciKnowEval, identificado en el nombre como `j235s-biology`. El checkpoint representa el paso global 100. Los pesos se distribuyen en shards FSDP con un world size de 4 rangos, sin convertir al formato estándar de Hugging Face. La conversión requiere aproximadamente 40 GB de RAM y se realiza con el comando `python -m verl.model_merger merge --backend fsdp --local_dir . --target_dir ./hf`. No se dispone de información sobre la composición exacta del dataset, el número total de tokens de entrenamiento ni la configuración precisa del juez, ya que los scripts de trabajo del autor no están incluidos en el repositorio.

## Capacidades

- Generación de texto y razonamiento en el dominio de biología, heredados del modelo base Qwen3-8B y ajustados sobre preguntas de SciKnowEval.
- Modo sin razonamiento explícito (thinking off): el checkpoint está entrenado para responder sin cadenas de pensamiento largas.
- Capacidades multilingües heredadas del modelo base (no verificadas en este checkpoint).
- No se ha confirmado soporte de tool calling, function calling ni comportamiento agéntico específico en este ajuste.
- No se ha confirmado soporte de visión ni audio.
- Capacidad de auto-destilización implícita en el método de entrenamiento, no como funcionalidad de inferencia.

## Casos de uso

- Investigación en métodos de RL: el checkpoint sirve como punto de comparación intermedio (paso 100) para estudiar la evolución del entrenamiento con SDPO frente a GRPO u otras variantes.
- Reproducción de experimentos: investigadores que trabajen con el pipeline opd_rl pueden convertir los shards FSDP y verificar la reproducibilidad del entrenamiento en el dominio de biología.
- Estudio de máscaras de juez: permite analizar el efecto del enmascaramiento de tokens por un modelo juez en la calidad de las respuestas generadas.
- Evaluación de dominio científico: útil para probar el comportamiento del modelo en preguntas de biología del benchmark SciKnowEval antes de aplicar una evaluación cruzada completa.
- Análisis de checkpoints intermedios: facilita el estudio de la dinámica de entrenamiento (convergencia, olvido catastrófico) en pasos tempranos del ajuste.
- Desarrollo de herramientas de conversión: sirve como caso de prueba para validar el conversor `verl.model_merger` con shards FSDP de world size 4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que estos checkpoints no han sido evaluados en el protocolo de evaluación cruzada de opd_rl.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint concreto; para un modelo de 8 mil millones de parámetros en precisión completa se requieren aproximadamente 16 GB solo para los pesos, más memoria para el contexto y el runtime.
- GPU recomendadas: no disponible. Para el modelo base Qwen3-8B se suelen emplear A100, H100 o RTX 4090, pero no hay confirmación para este checkpoint.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) tras conversión y cuantización, aunque no está verificado.
- Opciones de despliegue: requiere primero conversión con verl a formato Hugging Face; después podría usarse con vLLM, TGI o llama.cpp, pero no hay documentación específica.
- Latencia y throughput: no disponibles.
- Memoria para conversión: aproximadamente 40 GB de RAM según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-judge-j235s-biology-step100 | 8B | no disponible | No evaluado | apache-2.0 | Checkpoint raw FSDP |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Evaluado por el autor del base | apache-2.0 | Pesos Hugging Face estandar |
| Otros checkpoints opd_rl convertidos y evaluados (coleccion camel-ai) | 8B (presumiblemente) | no disponible | Evaluados en protocolo cruzado | apache-2.0 | Pesos convertidos |

La comparación directa con alternativas de la misma categoría no está disponible más allá del modelo base y de los checkpoints evaluados de la misma colección.

## Limitaciones y advertencias

- Checkpoint no evaluado: no hay métricas que permitan afirmar su calidad o superioridad frente a otras variantes.
- Formato no estándar: los pesos están en shards FSDP que requieren conversión con verl antes de poder cargarse con transformers, vLLM u otras herramientas.
- Configuración incompleta: los scripts de entrenamiento, la configuración del juez y los hiperparámetros exactos no están en el repositorio.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se ha medido en este checkpoint.
- Sesgos: no documentados; se heredan del modelo base y del dataset de biología utilizado.
- Limitaciones de idioma: no se especifican los idiomas soportados en este ajuste.
- Uso comercial: la licencia apache-2.0 lo permite, pero al ser un checkpoint de investigación sin evaluación, no se recomienda su uso en producción.
- Paso de entrenamiento temprano: el paso 100 puede no representar un estado convergido del modelo.
- El modo thinking está desactivado, lo que limita tareas que se beneficien de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j235s-biology-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio SDPO: https://github.com/lasgroup/SDPO
- Repositorio verl: https://github.com/volcengine/verl
- Colección opd_rl checkpoints (camel-ai): no disponible como URL directa en la informacion proporcionada
- Benchmark SciKnowEval: no disponible como URL directa en la informacion proporcionada
