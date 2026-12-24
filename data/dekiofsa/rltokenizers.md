# Dekiofsa/RLtokenizers

## Resumen

RLtokenizers es un repositorio de checkpoints, diagnósticos y registros de ocho ejecuciones de entrenamiento del proyecto AnyTok, desarrollado por el usuario Dekiofsa. No es un modelo único en el sentido convencional: es un conjunto de pesos y artefactos de entrenamiento que cubren distintas variantes experimentales de un mismo modelo base, SmolLM2-1.7B, acoplado a una hiperred de embeddings de entrada. El objetivo de la investigación es aprender tokenizadores mediante refuerzo: en lugar de fijar un vocabulario, un chooser o política REINFORCE selecciona tokenizadores de un pool de 1.000 candidatos o propone nuevos tokenizadores generados al vuelo en cada actualización.

El interés actual del repositorio radica en que documenta con detalle experimental cómo distintas señales de recompensa (bits por byte transferidos, regret frente al tokenizador canónico, o regret de ajuste fino de la hiperred) afectan al entrenamiento conjunto del modelo y del tokenizador. El tamaño del repositorio, 3844,4 GB, refleja que contiene múltiples checkpoints completos con estado del optimizador, estado del entrenador, datos y registros, no un único artefacto de inferencia.

La información pública disponible es escasa en cuanto a uso práctico: no hay licencia declarada, ni idiomas, ni pipeline, ni datos de benchmarks. El repositorio está orientado a reproducibilidad de investigación más que a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SmolLM2-1.7B) con hiperred de embeddings de entrada y mecanismo AnyTok de selección/generación de tokenizadores |
| Parametros totales | 1,7 mil millones en el modelo de lenguaje base; parámetros de la hiperred y de la política no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (según tags del repositorio); también ficheros `.pt` para modelo, hiperred, política, optimizador y estado del entrenador |

## Arquitectura y entrenamiento

El modelo base es SmolLM2-1.7B, un transformer de 1,7 mil millones de parámetros, al que se añade una hiperred que genera los embeddings de entrada. Sobre esta base, AnyTok introduce un componente de selección de tokenizador entrenado con REINFORCE. En las dos primeras ejecuciones, una política elige uno de 1.000 tokenizadores de entrenamiento en cada actualización, con peso de entropía de la política igual a cero. En la tercera, la política propone los ajustes de un tokenizador nuevo que se construye al vuelo en cada actualización. La cuarta ejecución elimina el chooser y muestrea uniformemente uno de los 1.000 tokenizadores en cada actualización. Las ejecuciones quinta y sexta repiten la tercera con una política que nunca se actualiza, partiendo respectivamente de Uniform 20k y desde cero. La séptima repite la tercera desde cero, y la octava repite la tercera con una recompensa basada en el regret de ajuste fino de una copia desechable de la hiperred tras 10 a 25 pasos sobre texto retenido.

Todas las ejecuciones se realizaron en el clúster UW Hyak Tillicum con una GPU H200, con 20.000 actualizaciones por ejecución (la ejecución `uniform-40k/` continúa hasta 40.000). Las recompensas comparadas son: BPB transferido, BPB transferido menos BPB canónico, y regret de ajuste fino de la hiperred con tope de 0,001 BPB cuando el ajuste llega a 25 pasos. Se dispone de checkpoints cada 500 actualizaciones, además de reinicios completos con estado del optimizador y del entrenador en los pasos 0, 2.000, 4.000 hasta 20.000 y 16.409. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y modelado de lenguaje: el modelo base SmolLM2-1.7B soporta las tareas estándar de un LM causal.
- Aprendizaje y selección de tokenizadores: la hiperred y la política permiten evaluar y elegir tokenizadores, o generar tokenizadores nuevos al vuelo.
- Evaluación de bits por byte (BPB) transferidos y canónicos como métrica de entrenamiento.
- Registro exhaustivo de diagnósticos: rankings de los 1.000 tokenizadores, paneles de evaluación con 32 lotes de entrenamiento de 128 ejemplos, y logs por actualización.
- Reproducibilidad: checkpoints con estado completo de entrenador, datos y aleatoriedad, más ficheros de configuración y congelado de dependencias.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo específicas en la información disponible.

## Casos de uso

- Investigación en tokenización aprendida: el repositorio permite reproducir y comparar ocho variantes de entrenamiento conjunto de modelo y tokenizador, útil para estudiar cómo distintas señales de recompensa afectan al vocabulario aprendido.
- Análisis de políticas REINFORCE: los checkpoints de política junto con los rankings de los 1.000 tokenizadores en el paso 20.000 permiten estudiar la convergencia y el sesgo de la política hacia ciertos tokenizadores.
- Estudio de regret de ajuste fino: la ejecución `online-tuning-regret-20k/` sirve para analizar cómo una recompensa basada en el ajuste de la hiperred tras 10 a 25 pasos cambia el comportamiento del entrenamiento.
- Reproducción de experimentos a gran escala: los ficheros `requirements-freeze.txt`, `run_config.json` y los registros de trabajos Slurm permiten reconstruir el entorno de ejecución en un clúster con GPU H200.
- Auditoría de artefactos de entrenamiento: los manifiestos con tamaños y SHA-256 de cada fichero, junto con los logs de subida y redescarga byte a byte, permiten verificar la integridad de los checkpoints en procesos de archivado o migración.
- Línea base para experimentos comparativos: los checkpoints cada 500 actualizaciones y los reinicios completos con estado del optimizador facilitan continuar entrenamientos desde puntos intermedios o comparar curvas de aprendizaje entre variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye evaluaciones internas de BPB (transferred, canonical y tuning regret) y rankings de los 1.000 tokenizadores, pero no se proporcionan valores numéricos de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Para un transformer de 1,7 mil millones de parámetros en precisión completa (~3,4 GB en fp16) podría requerir del orden de 3 a 4 GB, pero este cálculo no está confirmado en la documentación del repositorio.
- GPU recomendadas para entrenamiento: la información indica que todas las ejecuciones se realizaron en una GPU NVIDIA H200.
- Cabe en GPU consumer: no confirmado en la información disponible; el tamaño del modelo base (1,7B) sugiere viabilidad en GPUs consumer con suficiente memoria, pero no hay datos específicos.
- Opciones de despliegue: no disponibles. El repositorio contiene ficheros `.pt` y safetensors, pero no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLtokenizers (Dekiofsa) | 1,7B base + hiperred + política | No disponible | Entrenamiento conjunto de tokenizador con REINFORCE | No disponible | Hugging Face, 0 descargas, 1 like |
| SmolLM2-1.7B (HuggingFaceTB) | 1,7B | 8.192 tokens (según documentación pública del modelo base) | LM causal estándar | Licencia declarada en su repositorio | Ampliamente disponible |
| qingy2024/anytok-pool-smollm2-20k | SmolLM2-1.7B + AnyTok | No disponible | Variante AnyTok con pool de tokenizadores | No disponible | Hugging Face, referenciado en el README |
| cminst/anytok-regret-rl-20k | SmolLM2-1.7B + AnyTok | No disponible | Variante AnyTok con recompensa de regret | No disponible | Hugging Face, referenciado en el README |

La comparativa se limita a los modelos directamente relacionados por el propio repositorio. No se dispone de datos de rendimiento ni de contexto verificados para RLtokenizers frente a estos.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita, el uso comercial queda en situación jurídica indeterminada.
- Idiomas no declarados: no se confirma qué idiomas soporta el modelo entrenado.
- Pipeline no definido: el repositorio no está configurado como un modelo de inferencia estándar; faltan datos de contexto, cuantización y formatos de despliegue.
- Sesgos conocidos: no documentados; al tratarse de un SmolLM2-1.7B entrenado con un esquema experimental de tokenización, los sesgos del modelo base y del corpus de entrenamiento no caracterizado en la información disponible permanecen sin evaluar.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitación de uso práctico inmediato: con 0 descargas, 1 like y 3844,4 GB de tamaño, el repositorio es un archivo de investigación más que un modelo listo para producción.
- Estado del repositorio: las ejecuciones presentan incidencias documentadas (un crash en el paso 5.000 de `raw-bpb-rl-20k/`, un límite de tiempo en el paso 19.187 de `online-regret-20k/`), lo que debe tenerse en cuenta al reproducir o continuar los entrenamientos.
- Datos de entrenamiento no caracterizados: no se especifica el corpus, su tamaño ni su composición, lo que impide evaluar riesgos de contaminación o sesgo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dekiofsa/RLtokenizers
- Rama de informes del proyecto AnyTok: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port
- Informe de la ejecución raw-BPB: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port/reports/raw-bpb-rl-20k-tillicum
- Ranking de los 1.000 tokenizadores en el paso 20.000: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port/reports/rawbpb-pool-ranking-20000
- Informe de la continuación de la ejecución de regret: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port/reports/regret-rl-20k-continuation
- Informe de la ejecución con tokenizador al vuelo: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port/reports/online-tokenizer-regret-20k
- Repositorio relacionado (regret RL): https://huggingface.co/cminst/anytok-regret-rl-20k
- Repositorio relacionado (pool SmolLM2): https://huggingface.co/qingy2024/anytok-pool-smollm2-20k
