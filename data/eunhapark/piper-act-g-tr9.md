# EunhaPark/piper-act-g-tr9

## Resumen

Piper multi-task policy (`g_tr9`) es una política de imitación condicionada por lenguaje para el brazo robótico Agilex Piper, entrenada y evaluada en el simulador MuJoCo. Un único modelo resuelve diez tareas de pick-and-place que se distinguen únicamente por la cadena de instrucción, sin usar el identificador de tarea como entrada. Lo desarrolla EunhaPark y se publica como parte de un repositorio de curso sobre aprendizaje por imitación.

La arquitectura es un transformer de tipo ACT con action chunking, pero sin el componente CVAE habitual en ACT. Emplea dos backbones ResNet18 preentrenados en ImageNet (cámara frontal y cámara de muñeca), un embedding de frase basado en GRU para el lenguaje y un transformer con d_model 384, 8 cabezas y 4 capas de encoder más 6 de decoder. El modelo tiene 45,16 millones de parámetros y genera trozos de 50 acciones de 7 dimensiones normalizadas.

Su relevancia radica en el proceso de generación de datos: combina demostraciones de un experto scriptado con ruido DART, aleatorización de dominio en tiempo de render y tres rondas de DAgger, alcanzando un 98,35 % de éxito medio en el harness oficial sobre 4 semillas de 500 episodios. Es un caso práctico de cómo la ampliación sintética de datos y el aprendizaje por imitación iterativo pueden llevar una política simulada a un rendimiento muy alto con un presupuesto de parámetros contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT con action chunking, sin CVAE; dos ResNet18 (frontal y muñeca) + embedding GRU de frase |
| Parametros totales | 45,16 M (límite 50 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de instrucción y observaciones por paso) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors, sin cuantización publicada) |
| Idiomas soportados | no disponible (instrucciones en inglés en el simulador, no declarado formalmente) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta de checkpoint de 173 MB, sin pickle) |

## Arquitectura y entrenamiento

El modelo sigue el esquema ACT (Action Chunking Transformer) pero elimina el latente CVAE. La visión se procesa con dos ResNet18 independientes preentrenadas en ImageNet, una para la cámara frontal y otra para la de muñeca, con entrada completa de 240×320 y 8×10 tokens por cámara, FrozenBatchNorm y tasa de aprendizaje del backbone multiplicada por 0,1. El lenguaje se codifica con un embedding de frase GRU más tokens por palabra, con vocabulario almacenado en el checkpoint. El transformer tiene d_model 384, 8 cabezas, 4 capas de encoder y 6 de decoder con pre-LN y dropout 0,1. La salida es un chunk de 50 pasos de acciones normalizadas de 7 dimensiones, entrenado con pérdida L1.

El entrenamiento usó 8.449 episodios en total: 500 del conjunto del curso (`mihyun1115/piper_data`) y el resto generados en el simulador por un experto scriptado propio. Los conjuntos adicionales incluyen demostraciones limpias (`g1`, 1.496), con ruido DART de 0,03 rad (`g2`, 1.493) y 0,02 rad (`g3`, 1.498), con aleatorización de dominio en render más ruido DART (`g5`, 1.000), y tres rondas de DAgger (`dag1` 1.098, `dag2` 631, `dag3` 733). El experto scriptado usa poses privilegiadas del simulador, planifica en espacio cartesiano y resuelve IK sobre el sitio de agarre; solo se guardan episodios que superan `env.task_success` durante 5 pasos consecutivos. El ruido DART se aplica al comando ejecutado mientras la acción registrada es la limpia, lo que introduce comportamiento de recuperación en los datos. La aleatorización de render varía dirección e intensidad de luz, color del suelo, posición y campo de visión de las cámaras, sin tocar la física. El entrenamiento se ejecutó con semilla 0 durante 8,05 horas en una NVIDIA B200.

En ejecución, `replan=25` se almacena en `config.json`, de modo que `ModelPolicy` replanifica cada 25 pasos con ensamblado temporal por defecto (`ensemble_tau=0.1`). La selección de checkpoint usa `val_k=10`, con la métrica `mae_k` calculada sobre los primeros 10 pasos del chunk. La aumentación de imagen en tiempo de entrenamiento incluye tono ±0,1 rad, saturación ±40 %, ganancia por canal ±12 %, brillo y contraste ±15 %, desenfoque (p 0,3), ruido gaussiano (σ ≤ 0,04), borrado aleatorio (p 0,15), desplazamiento ±8 px, escala ±6 % y rotación ±3°.

## Capacidades

- Control robótico de pick-and-place en simulación: resuelve 10 tareas distintas del brazo Agilex Piper en MuJoCo, diferenciadas solo por la instrucción en lenguaje.
- Condicionamiento por lenguaje: interpreta cadenas de instrucción mediante embedding GRU de frase más tokens por palabra, sin usar `task_id` como entrada.
- Action chunking: predice chunks de 50 acciones de 7 dimensiones y replanifica cada 25 pasos con ensamblado temporal.
- Percepción visual multi-cámara: procesa simultáneamente cámara frontal y cámara de muñeca con dos backbones ResNet18 independientes.
- Recuperación ante perturbaciones: el entrenamiento con ruido DART y DAgger le permite corregir agarres fallidos y estados fuera de distribución.
- Robustez a variaciones visuales: la aleatorización de dominio en render le da tolerancia a cambios de iluminación, color de suelo y pequeñas variaciones de pose de cámara.
- No soporta tool calling, function calling, agentes multi-paso genéricos, visión general, audio ni modo de razonamiento; es una política de imitación específica de tarea.

## Casos de uso

- Automatización de pick-and-place en simulación: el modelo resuelve las 10 tareas del entorno MuJoCo con una sola política, lo que permite evaluar variantes de instrucción sin reentrenar por tarea.
- Generación de datos sintéticos para DAgger: al desplegarse como learner en `gen_dagger.py`, sus rollouts fallidos sirven para que el experto etiquete segmentos de recuperación y ampliar el conjunto de entrenamiento.
- Estudio de robustez visual: la aleatorización de dominio en render y las perturbaciones DART permiten analizar la tolerancia del modelo a cambios de iluminación, color y posición de cámara sin tocar la física.
- Referencia para políticas de action chunking: sirve como baseline reproducible (semilla 0, 8,05 h en B200) para comparar variantes de arquitectura ACT sin CVAE.
- Evaluación de harness oficial: con `replan=25` y `ensemble_tau=0.1` almacenados en `config.json`, el modelo se integra directamente en `evaluate_multitask.py` para medir éxito sobre 4 semillas × 500 episodios.
- Docencia y experimentación en aprendizaje por imitación: el repositorio incluye los comandos de generación de datos (`gen_data.py`, `gen_dagger.py`), lo que facilita reproducir el pipeline completo en un curso.
- Transferencia a hardware: como política simulada con percepción visual y condicionamiento por lenguaje, puede servir de punto de partida para experimentos de sim-to-real en el brazo Agilex Piper, aunque no se han publicado resultados en robot real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Éxito en harness oficial (4 semillas × 500 episodios) | 98,35 % medio (98,8 / 98,8 / 97,4 / 98,4) |
| Parámetros | 45,16 M |
| Tamaño del checkpoint | 173 MB |
| Tiempo de entrenamiento | 8,05 h en 1× NVIDIA B200 |
| Semilla de entrenamiento | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de una política robótica y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 45,16 M de parámetros y dos ResNet18, el checkpoint en safetensors ocupa 173 MB, por lo que la inferencia en fp32 requiere del orden de 1-2 GB de VRAM incluyendo activaciones.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia basta una GPU consumer moderna, aunque no se especifican requisitos mínimos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090), aunque el dato no está publicado.
- Opciones de despliegue: el modelo se ejecuta a través de `policy:ModelPolicy` dentro del repositorio del curso, no mediante servidores de inferencia estándar como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; dependen del simulador MuJoCo y del harness de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piper multi-task policy (`g_tr9`) | 45,16 M | no aplica | 98,35 % éxito (4×500 episodios) | no disponible | Hugging Face |
| ACT original (Zhao et al.) | ~80 M típico | no aplica | no disponible en esta ficha | MIT (código) | Repositorio público |
| Diffusion Policy (Chi et al.) | variable | no aplica | no disponible en esta ficha | MIT (código) | Repositorio público |

No se dispone de datos comparativos directos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ámbito restringido: es una política de imitación para 10 tareas concretas de pick-and-place en MuJoCo; no generaliza a otras tareas, objetos o entornos sin reentrenamiento.
- Dependencia del simulador: todos los datos provienen de un experto scriptado en el simulador; no se usaron demostraciones de robot real ni de terceros, por lo que el rendimiento en hardware físico no está validado.
- Sesgos de datos: el experto scriptado usa poses privilegiadas y un conjunto fijo de tareas, lo que puede introducir sesgos hacia las condiciones del simulador.
- Riesgo de fallo fuera de distribución: aunque el entrenamiento con DART y DAgger mejora la recuperación, cambios grandes de iluminación, textura o física pueden degradar el éxito.
- Licencia no disponible: no se declara licencia, lo que impide confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: las instrucciones del simulador están en inglés y no se documenta soporte multilingüe.
- Dependencia del harness del curso: el código se ejecuta dentro de un repositorio no redistribuido (`train.py`, `policy.py`, `evaluate_multitask.py`, `env.py`), lo que limita la reproducibilidad fuera de ese entorno.
- Checkpoints intermedios no publicados: `g_tr1`, `g_tr2` y `g_tr3` no están subidos, solo los conjuntos DAgger que generaron, lo que dificulta reproducir exactamente el pipeline de entrenamiento iterativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EunhaPark/piper-act-g-tr9
- Dataset de demostraciones extra: https://huggingface.co/datasets/EunhaPark/piper-extra-demos
- Dataset del curso: https://huggingface.co/datasets/mihyun1115/piper_data
