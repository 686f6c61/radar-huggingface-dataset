# dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched

## Resumen

El modelo `semsimula-ladder-ts-d384-gpt2-matched` es un transformer GPT-2 de referencia entrenado por el autor independiente dimitarpg13 (bajo el paraguas del proyecto de investigación SemSimula) sobre el corpus TinyStories. No es un modelo pensado para producción, sino una línea base científica: reproduce la misma arquitectura GPT-2 que el autor empleó como referencia en OpenWebText, pero entrenada con los mismos tokens y el mismo calendario de aprendizaje que sus modelos experimentales de "simulación semántica" de tercera generación, de modo que las perplejidades de estos últimos puedan leerse contra un transformer estándar.

La arquitectura es un decoder-only transformer clásico con dimensión de modelo d = 384 y 8 capas, sumando 33,7 millones de parámetros. Se entrenó sobre 315.392.000 tokens de TinyStories (aproximadamente 0,67 pasadas sobre el split de entrenamiento completo) en una única sesión de Colab con una A100 durante 1,6 horas. La relevancia del modelo es metodológica: sirve como punto de anclaje para comparar variantes físicamente informadas (modelos conservativos con potencial escalar, mecánica lagrangiana, pozos de modo Poisson) frente a un transformer convencional con idéntico presupuesto de cómputo y datos.

El modelo se publica con licencia CC-BY-4.0, solo soporta inglés y está etiquetado como investigación. Su perplejidad de validación asentada es 4,47 sobre los primeros 2 millones de tokens del split de validación de TinyStories con bloque de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 |
| Parametros totales | 33,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`checkpoints/gpt2_baseline_best.pt`, state dict con estado del optimizador eliminado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con dimension de modelo 384, siguiendo la familia GPT-2. Se entrenó sobre el corpus TinyStories con un presupuesto exacto de 315.392.000 tokens, calculado como 19.250 pasos × batch 32 × bloque 512. El calendario de aprendizaje es de tipo warmup-stable-decay (WSD): warmup lineal sobre el 5 % de 16.250 pasos (hasta el paso 812), tasa de aprendizaje maxima de 1,2e-03 mantenida hasta el 65 % (paso 10.562), decaimiento coseno hasta un suelo de 6e-05 en el paso 16.250 y 3.000 pasos adicionales al suelo. La ejecucion completa se realizó en una sola sesion ininterrumpida de Colab sobre una A100, con 0,30 s por paso y 38 evaluaciones intermedias sin picos de pérdida.

El entrenamiento utilizó la cache de TinyStories del "ladder" del autor, que tokeniza el split de entrenamiento completo (unos 0,47 mil millones de tokens GPT-2) con la funcion propia del proyecto. La evaluacion se hace sobre los primeros 2 millones de tokens del split de validacion, con los mismos lotes que usan los modelos SemSimula comparados. No se menciona uso de RLHF, DPO ni ajuste por instrucciones; es un modelo de lenguaje base orientado a modelado de lenguaje puro. La innovacion metodologica no esta en el modelo en si, sino en su papel como control experimental: permite aislar el efecto de las modificaciones fisicas (potencial escalar, pozos de modo Poisson, primer vs segundo orden) respecto a un transformer estandar con identico presupuesto de datos y pasos.

## Capacidades

- Generacion de texto autoregresiva en ingles, limitada a historias cortas y vocabulario sencillo propio de TinyStories.
- Modelado de lenguaje y calculo de perplejidad como linea base cientifica.
- Razonamiento y codigo: no disponible; no se ha entrenado ni evaluado para estas tareas.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ninguna (sin modo thinking, sin vision, sin audio). Es un GPT-2 de referencia sin ajuste instructivo.

## Casos de uso

- Linea base para investigación en arquitecturas alternativas: sirve para comparar perplejidad de modelos fisicamente informados (SemSimula) contra un transformer convencional entrenado con los mismos 315 M tokens y el mismo calendario, aislando el efecto de la modificacion arquitectonica.
- Reproduccion de experimentos de modelado de lenguaje a pequeña escala: el notebook es autocontenido y se ejecuta en una sola A100 en 1,6 horas, lo que lo hace util para validar pipelines de entrenamiento y tokenizacion.
- Estudio de calendarios de aprendizaje: la curva de entrenamiento documentada paso a paso (de PPL 20,81 en el paso 500 a 4,46 en el 19.000) permite analizar el efecto de warmup, fase constante, decaimiento coseno y suelo en modelos pequeños.
- Docencia y formacion: ejemplo reproducible de un GPT-2 entrenado desde cero sobre un corpus controlado, con registro completo de entrenamiento y pesos publicados.
- Evaluacion de tecnicas de evaluacion: al fijar los mismos lotes de validacion que los modelos comparados, sirve para estudiar la varianza de la estimacion de perplejidad.
- Generacion de historias cortas muy simples en ingles: uso marginal, dado el tamaño y el dominio restringido, pero funcional para demos de generacion de texto a pequeña escala.
- Auditoria de salud de entrenamiento: el log por paso y por evaluacion permite estudiar deteccion de picos de pérdida y estabilidad en runs largos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Modelo (TinyStories, 315 M tokens) | Perplejidad asentada | Diferencia vs este modelo |
|---|---:|---:|
| Este modelo (GPT-2, d = 384, L = 8, 33,7 M) | 4,47 | — |
| SO-TS (SemSimula, segundo orden, sin pozos, L = 2, 76,6 M) | 5,16 | +15,4 % |
| FO-TS (el mismo, primer orden entre capas) | 5,13 | +14,8 % |
| PM2-TS (segundo orden, 2 pozos de modo Poisson, L = 2, 76,6 M) | 4,99 | +11,6 % |
| FO-b-PM2-TS (el mismo, como flujo de gradiente de primer orden) | 4,96 | +11,0 % |

La perplejidad asentada se define como la media de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (4,47, 4,47, 4,46), sobre bloque de 512 y los primeros 2 M tokens de validacion. El mejor valor y el final es 4,46 en el paso 19.000. Como orientacion, en OpenWebText el mismo setup GPT-2 se asienta en 48,37 y el nucleo de segundo orden sin pozos en 58,32 (+21 %).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,7 M parametros ≈ 135 MB de pesos) y del orden de 200-300 MB en fp16; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien CPU.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: el modelo se distribuye como state dict de PyTorch (`.pt`), no como safetensors ni GGUF. Para usarlo con vLLM, llama.cpp, Ollama o TGI habria que convertirlo previamente; el notebook del autor define el modelo en su Celda 3 y es la via de uso prevista.
- Latencia y throughput: no disponibles de forma oficial; el autor reporta 0,30 s por paso de entrenamiento en una A100 con batch 32 × 512, lo que da una idea del orden de magnitud, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (TinyStories) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (GPT-2 matched) | 33,7 M | 512 | 4,47 | CC-BY-4.0 | Hugging Face |
| SO-TS (SemSimula segundo orden) | 76,6 M | no disponible | 5,16 | no disponible | Hugging Face |
| PM2-TS (SemSimula con 2 pozos) | 76,6 M | no disponible | 4,99 | no disponible | Hugging Face |
| FO-b-PM2-TS (flujo de primer orden) | 76,6 M | no disponible | 4,96 | no disponible | Hugging Face |

La comparacion natural es con los otros modelos de la coleccion SemSimula del mismo autor, que comparten corpus, tokenizador y ventana de evaluacion. Frente a GPT-2 estandar de OpenAI (124 M, 355 M, etc.) no hay comparacion directa publicada en la informacion disponible, ya que el presupuesto de tokens y el corpus difieren.

## Limitaciones y advertencias

- Modelo de investigación, no ajustado por instrucciones: no sigue instrucciones ni mantiene conversaciones utiles.
- Dominio muy restringido: TinyStories contiene cuentos infantiles con vocabulario y sintaxis simples; el modelo no generaliza a texto tecnico, codigo ni prosa compleja.
- Solo ingles.
- Contexto de 512 tokens, insuficiente para la mayoria de aplicaciones reales.
- Entrenado con una sola semilla: el autor lo advierte explicitamente, por lo que no hay estimacion de varianza entre inicializaciones.
- No es un transformer afinado: la tasa de aprendizaje pico es la validada en OpenWebText, no una busqueda especifica para TinyStories; el autor lo describe como referencia, no como modelo optimizado.
- Riesgo de alucinacion alto en cualquier uso fuera del dominio de entrenamiento, dado el tamaño y el corpus.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo no es adecuado para producción por sus limitaciones de dominio y tamano.
- El formato de pesos es un `.pt` de PyTorch sin estado del optimizador; no hay versiones GGUF, safetensors ni ONNX publicadas.
- La perplejidad declarada (4,47) no esta verificada de forma independiente (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Referencia GPT-2 en OpenWebText del mismo autor: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3 first vs second order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- SO-TS (SemSimula segundo orden, sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- FO-TS (primer orden entre capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- PM2-TS (dos pozos de modo Poisson): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b-PM2-TS (flujo de gradiente de primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Notas complementarias (First_vs_Second_Order_Series.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
