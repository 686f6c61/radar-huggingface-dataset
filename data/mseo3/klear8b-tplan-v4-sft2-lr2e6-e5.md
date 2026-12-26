# mseo3/klear8b-tplan-v4-sft2-lr2e6-e5

## Resumen
`klear8b-tplan-v4-sft2-lr2e6-e5` es un checkpoint de ajuste supervisado (SFT) del modelo `mseo3/klear8b-planswap-rl-v12-s40`, desarrollado por el usuario mseo3 dentro de un experimento de aprendizaje guiado por planes sobre problemas matematicos dificiles. El modelo parte de la familia Qwen3 (etiqueta `qwen3` y 8.190.735.360 parametros totales) y se distribuye en pesos bf16 en formato safetensors, con una licencia y unos idiomas no declarados en el Hub.

El ajuste se realizo sobre 3.139 problemas de DAPO-Math y DeepMath de dificultad >= 7, generando 2.972 filas de entrenamiento y 167 de validacion, con 32.517.577 tokens efectivos de entrenamiento. En cada punto de plan, el harness escribe los openers, el modelo estudiante (v12 s40) escribe la parte de estado (maximo 500 tokens), Qwen3.8-27B aporta las opciones y la linea de plan, y el estudiante completa el paso; la loss se aplica a la solucion completa salvo en 7.607 lineas de plan de "solo terminar" y 290 partes de opciones descartadas.

Es relevante como artefacto de investigacion reproducible: los resultados de evaluacion libre no muestran una mejora significativa frente al modelo base (0.6125 en la epoca 5 frente a 0.6208 del base; las diferencias caen dentro del intervalo de ruido), y la evaluacion en marco incluso empeora en epoca 4 (0.546 frente a 0.619). El autor proporciona los checkpoints de las epocas 1, 3, 4 y 5 y un `MANIFEST.md5` con todos los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia inferida de la etiqueta `qwen3`; no se detalla en la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No declarados; los pesos publicados estan en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16); tamano del repo 16.4 GB |

## Arquitectura y entrenamiento
El modelo parte de `mseo3/klear8b-planswap-rl-v12-s40` y conserva su tokenizador y plantilla de chat sin cambios. Se ejecuta un SFT sobre soluciones producidas por un profesor en el formato de analisis "v4" (brewster, 2026-12-26), con loss calculada sobre toda la solucion: la parte de razonamiento con sus segmentos de analisis y lineas de plan, la respuesta final y el token de fin. El dataset es el agregado v4 (`mseo3/klear-hard-dapo-screen`, carpeta `v4_final_1226`), compuesto por problemas de DAPO-Math y DeepMath con dificultad >= 7.

Hiperparametros: learning rate 2e-6 con 10 pasos de warm-up y coseno hasta 0.5x, AdamW con weight decay 0.01, clipping 1, batch de 24 filas, 5 epocas para un total de 615 pasos (checkpoint final en el paso global 615, held-out loss 0.1995). Cada problema aporta una solucion con respuesta final correcta. En cada punto de plan el harness inserta los openers, el estudiante escribe la parte de estado (maximo 500 tokens), Qwen3.8-27B genera las opciones y la linea de plan, y el estudiante escribe el paso. Quedan fuera de la loss 7.607 lineas de plan de "solo terminar" y 290 partes de opciones marcadas por dos controles de calidad.

## Capacidades
- Generacion de texto y razonamiento matematico en el formato de analisis "v4" con segmentos de estado, opciones y lineas de plan.
- Resolucion de problemas de competicion y de dificultad alta (DAPO-Math y DeepMath, dificultad >= 7).
- Seguimiento de planes externos: el modelo escribe la parte de estado y el paso dado un plan y unas opciones proporcionadas por el harness.
- Tokenizador y plantilla de chat heredados de `klear8b-planswap-rl-v12-s40` (compatibles con el ecosistema Qwen3).
- Soporte de tool calling, function calling, agentes y multilingue: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- **Investigacion en aprendizaje guiado por planes**: el checkpoint sirve para reproducir el experimento "teacher-plan" del autor, comparando las epocas 1, 3, 4 y 5 con el modelo base v12 s40 y con los resultados publicados.
- **Generacion de soluciones matematicas con traza estructurada**: el formato "v4" produce una traza con estado, opciones y linea de plan, util para entrenar o evaluar modelos de razonamiento sobre datos de matematicas de alta dificultad.
- **Destilacion de un profesor hacia un estudiante de 8B**: el pipeline de la model card describe como un profesor (Qwen3.8-27B) produce las opciones y el plan mientras el estudiante completa el paso; este checkpoint es el resultado de una vuelta de ese bucle.
- **Evaluacion de formatos de razonamiento**: permite comparar el rendimiento del modelo en evaluacion libre (90 problemas x 8, T 0.6) frente a la evaluacion en marco, donde el harness inserta los openers y el estudiante escribe todas las partes.
- **Ablacion de hiperparametros de SFT**: con cinco checkpoints por epoca y un learning rate de 2e-6 claramente conservador, sirve como base para barrer learning rates, longitudes de estado o inclusion de la loss en el plan.
- **Punto de partida para RL posterior**: al ser un SFT intermedio sobre el modelo v12 s40, se puede usar como inicializador para una nueva ronda de RL o DPO sobre problemas matematicos.

## Benchmarks y rendimiento
Evaluacion libre sobre 90 problemas de test x 8 muestras con temperatura 0.6:

| Modelo / epoca | Acierto |
|---|---|
| Base `klear8b-planswap-rl-v12-s40` | 0.6208 |
| Epoca 1 | 0.6472 |
| Epoca 2 | 0.6500 |
| Epoca 3 | 0.6250 |
| Epoca 4 | 0.6417 |
| Epoca 5 (este checkpoint) | 0.6125 |
| Epoca 4, evaluacion en marco | 0.546 |
| Base, evaluacion en marco | 0.619 |

La diferencia de la epoca 1 frente al base es de +0.026 con un intervalo de confianza al 95% de -0.006 a +0.056, es decir, dentro del ruido del test. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible. La held-out loss del paso 615 es 0.1995.

## Requisitos de hardware
- Inferencia en bf16: con 8.190.735.360 parametros, el peso ocupa aproximadamente 16.4 GB, por lo que se necesita una GPU con al menos 16-24 GB de VRAM (RTX 4090, L4, A6000, A100). Alternativamente, la cuantizacion a 8 bits reduce a unos 8-9 GB y a 4 bits a unos 4-5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB o H100 para servir con vLLM o TGI y mayor throughput; RTX 4090 (24 GB) para bf16 en local; RTX 3090, 4070 Ti Super o GPUs con 8-12 GB solo con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF; el autor no publica configuraciones de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `klear8b-tplan-v4-sft2-lr2e6-e5` (este) | 8.19B | no disponible | 0.6125 evaluacion libre (epoca 5) | no disponible | Hugging Face, safetensors bf16 |
| `mseo3/klear8b-planswap-rl-v12-s40` (base) | 8B (familia Qwen3) | no disponible | 0.6208 evaluacion libre | no disponible | Hugging Face |
| Otros modelos de la familia Qwen3 de tamano 8B | ~8B | no disponible | no disponible en la informacion | no disponible | Hugging Face |

El autor publica tambien las epocas 1, 3, 4 y 5 del mismo barrido (`-e1`, `-e3`, `-e4`, `-e5`), que funcionan como comparadores directos dentro del mismo experimento. No se dispone de datos de benchmarks frente a modelos externos.

## Limitaciones y advertencias
- El rendimiento es inferior al del modelo base del que parte en evaluacion libre (0.6125 frente a 0.6208 en la epoca 5) y en evaluacion en marco (0.546 en epoca 4 frente a 0.619), por lo que este checkpoint no debe desplegarse en produccion sin validacion propia.
- La mejora de la epoca 1 frente al base cae dentro del ruido del test (-0.006 a +0.056 con 90 problemas); las conclusiones sobre efecto del SFT no son concluyentes.
- La licencia no esta declarada en el Hub: el uso comercial queda sin aclarar y debe consultarse al autor.
- No se declaran los idiomas soportados; el tokenizador y la plantilla de chat provienen de la base v12 s40 y no se documentan cambios.
- Los datos de entrenamiento son exclusivamente problemas matematicos de alta dificultad; el modelo puede degradarse en otras tareas como codigo, dialogo abierto o dominio multilingue.
- El modelo depende del harness externo para la evaluacion en marco: en despliegue autonomo sin los openers y sin las opciones generadas por el profesor, el formato "v4" puede no reproducirse.
- Riesgo de alucinacion no medido: no se publican datos de calibracion ni de sesgos.
- El repo ocupa 16.4 GB y no incluye cuantizaciones; `MANIFEST.md5` se subio en ultimo lugar y lista todos los ficheros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e5
- Modelo base: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s40
- Checkpoints por epoca: https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e1 , https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e3 , https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e4 , https://huggingface.co/mseo3/klear8b-tplan-v4-sft2-lr2e6-e5
- Dataset: https://huggingface.co/datasets/mseo3/klear-hard-dapo-screen (carpeta `v4_final_1226`)
- Paper, blog o demo: no disponibles
