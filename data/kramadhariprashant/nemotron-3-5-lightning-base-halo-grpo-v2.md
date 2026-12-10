# kramadhariprashant/Nemotron-3.5-Lightning-Base-Halo-GRPO-v2

## Resumen

Nemotron-3.5-Lightning-Base-Halo-GRPO-v2 es un ajuste fino del modelo base de NVIDIA `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Base-BF16`, desarrollado por el usuario kramadhariprashant para la competicion White Circle Halo (pista `ft-nemotron`). Se trata de un post-entrenamiento en dos fases (SFT completo seguido de GRPO offline) orientado a mejorar el razonamiento matematico y el seguimiento de instrucciones sobre el modelo base. El resultado es un modelo de aproximadamente 31.580 millones de parametros totales, con arquitectura Nemotron-H (hibrida) y pesos en formato safetensors BF16.

El modelo parte de una arquitectura de tipo Mixture of Experts segun la nomenclatura "30B-A3B" del modelo base (30.000 millones totales, 3.000 millones activos), aunque la ficha no detalla la configuracion exacta de expertos. El entrenamiento combina datasets de NVIDIA para SFT (matematicas con cadena de pensamiento e instrucciones conversacionales) con prompts de DAPO-Math y RLVR-IFeval para la fase de refuerzo. La relevancia actual radica en que demuestra un pipeline reproducible de post-entrenamiento con GRPO sobre un modelo abierto de gran tamano, con verificacion automatica de respuestas y eliminacion de solapamientos con los conjuntos de evaluacion.

Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y su licencia figura como "other", lo que exige revisar los terminos del modelo base de NVIDIA antes de cualquier uso comercial. No se dispone de informacion sobre idiomas soportados ni sobre la longitud de contexto en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida, segun tag `nemotron_h`); nomenclatura del base: 30B-A3B (MoE) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible (el base se denomina 30B-A3B, lo que sugiere ~3B activos, sin confirmar en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Base-BF16`, etiquetada como `nemotron_h`, que corresponde a la familia hibrida de NVIDIA que combina capas transformer con mecanismos de estado (SSM/Mamba) y, en las variantes "A3B", un esquema de expertos con aproximadamente 3.000 millones de parametros activos sobre 30.000 millones totales. La ficha no proporciona el detalle de capas, numero de expertos ni composicion exacta de la arquitectura.

El post-entrenamiento se realizo en dos etapas con el toolkit Halo. La primera fue un ajuste fino completo (SFT) sobre 32.238 filas durante una epoca en 8 GPU H200, usando `nvidia/Nemotron-SFT-Math-v4` (subconjunto `cot`) y `nvidia/Nemotron-SFT-Instruction-Following-Chat-v4`; ese checkpoint intermedio se publica como `Nemotron-3.5-Lightning-Base-Halo-SFT`. La segunda etapa, que da lugar a este modelo, es un GRPO offline: 427 grupos de 4 respuestas muestreadas sobre prompts de matematicas e instrucciones con respuesta verificable (procedentes de `open-r1/DAPO-Math-17k-Processed` y `allenai/RLVR-IFeval`), recompensa binaria por correccion verificada, ventaja calculada como recompensa menos la media del grupo, 26 actualizaciones de 64 respuestas, tasa de aprendizaje 1e-6, `loss_type: grpo`, coeficiente KL beta 0,05 respecto al modelo SFT y `min_log_prob` de -1,0. Las respuestas se muestrearon del modelo base SFT y del modelo SFT respectivamente, y se calificaron de forma automatica. Todo el texto de entrenamiento se verifico contra los conjuntos de evaluacion (MATH-500, AIME24, AIME25, IFEval, GSM8K) para eliminar solapamientos exactos y de 13 palabras, de modo que los conjuntos de evaluacion nunca se usaron en entrenamiento. El modelo emplea la plantilla de chat de Lightning con el modo de razonamiento activado (etiquetas think).

## Capacidades

- Generacion de texto y razonamiento matematico con cadena de pensamiento (modo thinking activado por defecto en la plantilla de chat).
- Resolucion de problemas de competicion (AIME, MATH) con verificacion de respuesta final.
- Seguimiento de instrucciones estrictas (evaluado con IFEval en modo prompt strict).
- Razonamiento de multiples pasos y auto-reflexion durante la generacion.
- Capacidad de generar respuestas largas: la evaluacion permite hasta 28.000 tokens por respuesta.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el modelo base es de texto.

## Casos de uso

- Tutorizacion matematica automatizada: el modelo puede resolver problemas de nivel preuniversitario y competicion mostrando el razonamiento paso a paso, gracias al modo thinking y a su entrenamiento con cadenas de pensamiento verificadas.
- Generacion de soluciones verificables en pipelines de evaluacion: al producir respuestas con respuesta final comprobable, encaja en sistemas que validan automaticamente el resultado (por ejemplo, con math_verify) antes de aceptar la salida.
- Investigacion en aprendizaje por refuerzo: sirve como referencia reproducible de un pipeline SFT + GRPO offline con recompensa binaria, util para estudiar la estabilidad del entrenamiento y el colapso de politicas (el autor publica un intento fallido como resultado negativo etiquetado).
- Generacion de datos sinteticos de razonamiento: sus cadenas de pensamiento largas y de alta precision en MATH-500 (96,13) permiten usarlo para destilar trayectorias de razonamiento en modelos mas pequenos.
- Evaluacion de seguimiento de instrucciones: con un 83,18 en IFEval prompt strict, puede emplearse como generador en pruebas de robustez de instrucciones o como componente de sistemas que requieren adherencia estricta a formatos.
- Benchmarking interno de modelos abiertos: dado que el autor documenta configuracion exacta de evaluacion (vLLM + lm-evaluation-harness 0.4.13, temperatura 1.0, top_p 0.95), el modelo sirve como punto de comparacion controlado frente al base y al checkpoint SFT.
- Fine-tuning posterior sobre dominios especificos: al publicarse tambien el checkpoint SFT intermedio, es posible partir de cualquiera de las dos etapas para adaptaciones con menos coste computacional.

## Benchmarks y rendimiento

Resultados publicados por el autor. Configuracion comun: thinking on, temperatura 1.0, top_p 0.95, hasta 28.000 tokens por respuesta, evaluacion oficial con vLLM + lm-evaluation-harness 0.4.13.

| Benchmark | Base | SFT (1 semilla) | Este modelo (3 semillas) |
|---|---|---|---|
| MATH-500 (math_verify) | 85* | 95,8 | 96,13 (96,4 / 95,8 / 96,2) |
| AIME24 | 50,0 | 70,0 | 72,22 (70,0 / 73,3 / 73,3) |
| AIME25 | 33,3 | 60,0 | 52,22 (50,0 / 53,3 / 53,3) |
| IFEval, prompt strict | 37* | 78,0 | 83,18 (83,55 / 83,18 / 82,81) |

\* Solo los primeros 100 items.

Evaluacion de longitud (8 respuestas por pregunta de AIME, 2 por pregunta de MATH-500 e IFEval):

| Metrica | SFT | Este modelo |
|---|---|---|
| AIME24 exactitud / agotamiento de tokens | 61,25 / 37,5 % | 67,92 / 31,3 % |
| AIME25 exactitud / agotamiento de tokens | 54,17 / 43,3 % | 60,83 / 35,4 % |
| MATH-500 exactitud / tokens medios | 95,3 / 3.027 | 95,3 / 2.753 |
| IFEval exactitud / tokens medios | 79,67 / 3.449 | 80,68 / 3.387 |

El autor senala que la diferencia oficial en AIME25 frente al SFT esta dentro del ruido de una sola semilla (una pregunta equivale a 3,3 puntos) y que en la evaluacion de 8 muestras este modelo supera al SFT en ambos AIME.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31.580 millones de parametros a 2 bytes), mas memoria para cache KV y activaciones; en la practica requiere multiples GPU o cuantizacion.
- GPU recomendadas: el entrenamiento se realizo en 8×H200; para inferencia en BF16 se necesitan al menos dos GPU de 80 GB (A100/H100/H200) o una unica GPU de 80 GB con cuantizacion agresiva.
- Cabe en GPU de consumo: no en BF16; con cuantizacion de 4 bits podria aproximarse a 16-20 GB de pesos, lo que lo situaria al limite de una RTX 4090 (24 GB), aunque no se han publicado pesos cuantizados ni mediciones reales.
- Opciones de despliegue: vLLM es el backend usado en la evaluacion oficial; llama.cpp, Ollama, TGI u otros no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles. La evaluacion permite respuestas de hasta 28.000 tokens, lo que implica una latencia alta en tareas de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AIME24 | AIME25 | IFEval strict | Licencia |
|---|---|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-Base-Halo-GRPO-v2 (este) | 31,58 B totales | no disponible | 96,13 | 72,22 | 52,22 | 83,18 | other |
| Nemotron-3.5-Lightning-Base-Halo-SFT | 31,58 B totales | no disponible | 95,8 | 70,0 | 60,0 | 78,0 | other |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Base-BF16 | ~30 B totales / ~3 B activos | no disponible | 85* | 50,0 | 33,3 | 37* | other (NVIDIA) |

\* Solo los primeros 100 items. No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia "other" remite a los terminos del modelo base de NVIDIA; es imprescindible revisarlos antes de cualquier uso comercial.
- El modelo solo ha sido evaluado en matematicas e instrucciones; no hay datos de rendimiento en codigo, vision, multilingue ni tareas abiertas de conocimiento.
- El modo thinking esta activado por defecto y puede generar respuestas muy largas (hasta 28.000 tokens), con el coste de latencia asociado.
- Riesgo de agotamiento de tokens: en AIME24 el 31,3 % de las respuestas agotan el presupuesto de tokens y en AIME25 el 35,4 %, lo que indica problemas de verbosidad en problemas dificiles.
- El rendimiento en AIME25 es inferior al del checkpoint SFT en la evaluacion oficial (52,22 frente a 60,0), aunque el autor lo atribuye a ruido de una sola semilla; en la evaluacion de 8 muestras la tendencia se invierte.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de veracidad ni de sesgos.
- El modelo tiene cero descargas y cero likes, sin validacion independiente por parte de la comunidad.
- El autor documenta que un primer intento de GRPO colapso y se conserva como resultado negativo, lo que sugiere sensibilidad del pipeline a hiperparametros.
- No se dispone de informacion sobre idiomas soportados ni sobre la longitud de contexto real, lo que limita su uso en produccion sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kramadhariprashant/Nemotron-3.5-Lightning-Base-Halo-GRPO-v2
- Checkpoint SFT intermedio: https://huggingface.co/kramadhariprashant/Nemotron-3.5-Lightning-Base-Halo-SFT
- Intento GRPO fallido (resultado negativo): https://huggingface.co/kramadhariprashant/Nemotron-3.5-Lightning-Base-Halo-GRPO
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Base-BF16
- Dataset SFT de matematicas: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset SFT de instrucciones: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v4
- Prompts DAPO-Math: https://huggingface.co/datasets/open-r1/DAPO-Math-17k-Processed
- Prompts RLVR-IFeval: https://huggingface.co/datasets/allenai/RLVR-IFeval
