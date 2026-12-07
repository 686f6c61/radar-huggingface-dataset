# cbarkinozer/LFM3-1.7B-Turkish-CPT

## Resumen

LFM3-1.7B-Turkish-CPT es un conjunto de adaptadores LoRA de investigación para continuación del preentrenamiento (continued pre-training, CPT) en turco sobre el modelo base LiquidAI/LFM3-1.7B. Lo desarrolla el usuario independiente cbarkinozer y se publica como material de estudio sobre adaptación lingüística en una única GPU, no como un asistente turco de propósito general listo para producción. La arquitectura subyacente es la de LFM3 de Liquid AI, un transformer de 1.700 millones de parámetros con contexto nativo de 32.000 tokens; los adaptadores son de rango bajo y se cargan directamente sobre el checkpoint post-entrenado del modelo base.

El interés del release es metodológico: documenta cuatro trayectorias de exposición creciente (2,2M, 10M, 50M y 100M tokens crudos) y mide el efecto sobre perplejidad y discriminación gramatical frente a la degradación del seguimiento de instrucciones. El resultado principal es que la predicción de texto turco y la gramática mejoran de forma monótona, mientras que las tareas generativas (QA, traducción, resumen) se deterioran gravemente. El adaptador por defecto es el de 100M, que solo terminó de forma normal en 136 de 500 preguntas de la evaluación de generación completa.

Es relevante ahora porque ejemplifica un patrón habitual en CPT: mejorar la modelización del idioma sin preservar las capacidades instruccionales, algo que obliga a un SFT posterior. Los pesos se distribuyen como safetensors PEFT (1,0 GB de repositorio) bajo licencia LFM Open License v1.0, y no se incluyen pesos fusionados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM3 (Liquid AI) con adaptadores LoRA PEFT |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B); adaptadores LoRA de rango bajo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens en el modelo base; evaluación realizada con contexto de 8.192 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los adaptadores se publican en safetensors; la evaluación usó BF16) |
| Idiomas soportados | turco (tr); el modelo base es multilingüe, pero este release solo declara turco |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); no se incluyen pesos fusionados del base |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B es un transformer de Liquid AI con 1.700 millones de parámetros y ventana de contexto de 32.000 tokens. Sobre él se aplican adaptadores LoRA mediante PEFT, entrenados con pérdida de lenguaje causal sobre todos los tokens (all-token causal LM loss) y texto crudo, sin supervisión de instrucciones, DPO, GRPO ni supervisión de razonamiento. El checkpoint de partida es la revisión `0dc4268b561499c648c7ba7c9466bf3d8d01517a` de LiquidAI/LFM3-1.7B, es decir, el checkpoint post-entrenado y no la variante Base.

Se publican cuatro checkpoints con exposición nominal distinta: 2.201.862 tokens (rama independiente solo con Wikipedia), 9.995.322 tokens (Wikipedia + FineWeb2), 49.995.738 tokens (continuación del adaptador de 10M) y 99.995.385 tokens (continuación del de 50M, en la raíz del repositorio). Los adaptadores de 50M y 100M contienen los parámetros acumulados, por lo que no deben apilarse con los anteriores al cargarlos; todos se cargan sobre el mismo modelo de partida fijado. La rama de 2,2M es independiente de la trayectoria 10M→50M→100M.

La evaluación de verosimilitud se hizo con el modelo LoRA sin fusionar, mientras que la generación usó una fusión en BF16, lo que puede alterar el redondeo. La evaluación de texto emplea 100 documentos de Wikipedia y 100 de FineWeb2, con ventanas de 2.048 tokens y 2.047 tokens objetivo, sin BOS/EOS y sin puntuar el primer token de cada documento. La evaluación gramatical usa un subconjunto limpio de 1.600 pares de TurBLiMP (100 por fenómeno, 16 fenómenos).

## Capacidades

- Modelización de lenguaje turco: reducción de NLL en Wikipedia y en texto web a lo largo de la trayectoria de CPT.
- Discriminación gramatical: mejora en TurBLiMP, que mide si la frase gramatical recibe mayor log-probabilidad que la agramatical, no corrección gramatical libre.
- Generación de texto condicionada por prompt, con plantilla de chat nativa del modelo base y etiquetas think desactivadas en la evaluación.
- Capacidades heredadas del modelo base LFM3-1.7B (no verificadas en este release): el modelo base soporta generación, razonamiento y tool calling, pero los adaptadores no han sido evaluados en esas tareas y el autor no las reclama.
- Multilingüismo: limitado al turco en la declaración del release; el comportamiento en otros idiomas no está documentado.
- Sin soporte verificado de function calling, agentes, visión, audio ni modo de razonamiento en este release.

## Casos de uso

- Investigación sobre CPT en lenguas de recursos medios: comparar las cuatro trayectorias (2,2M, 10M, 50M, 100M) para estudiar la relación entre exposición de tokens, perplejidad y degradación instruccional en un único modelo y una única GPU.
- Punto de partida para SFT en turco: el adaptador de 10M o 50M puede servir como inicialización para un ajuste supervisado posterior que recupere el seguimiento de instrucciones, dado que el release no incluye SFT.
- Evaluación de técnicas de mitigación de bucles: el checkpoint de 100M genera bucles en 24 de 500 preguntas y agota el límite de tokens en 340, lo que lo convierte en un banco de pruebas para guardas de repetición y decodificación restringida.
- Estudio de olvido catastrófico: la caída de F1 en TQUAD (0,1306 → 0,0053) y de chrF en traducción (32,27 → 2,69) entre el modelo de partida y el de 100M ofrece una curva cuantificada para analizar olvido en CPT.
- Análisis de morfología turca: usar TurBLiMP y las métricas de NLL para medir sensibilidad a fenómenos gramaticales concretos antes y después del CPT.
- Reproducibilidad de estudios con LoRA: los adaptadores se cargan sobre una revisión fijada del modelo base, lo que permite replicar exactamente las condiciones del experimento en entornos de investigación con una sola GPU.

## Benchmarks y rendimiento

Resultados de modelización de lenguaje y gramática (menor NLL es mejor; mayor exactitud es mejor):

| Checkpoint | Wikipedia NLL | Web NLL | TurBLiMP macro accuracy |
|---|---:|---:|---:|
| Modelo de partida | 3,2619 | 3,8894 | 71,75% |
| Wiki 2,2M | 2,4905 | 3,3101 | 73,19% |
| 10M | 2,3859 | 2,9850 | 80,31% |
| 50M | 2,3584 | 2,7299 | 85,12% |
| 100M | 2,3366 | 2,6178 | 86,81% |

A 100M, la exactitud macro de TurBLiMP sube 15,06 puntos porcentuales respecto al modelo de partida; la NLL de Wikipedia baja aproximadamente un 28,4% y la web un 32,7%.

Evaluación de generación con 100 preguntas emparejadas (20 por tarea):

| Checkpoint | TQUAD F1 | XQuAD F1 | Traducción chrF | Resumen ROUGE-L | EOS /100 | Longitud /100 | Guarda de bucle /100 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Modelo de partida | 0,1306 | 0,0891 | 32,27 | 0,1431 | 100 | 0 | 0 |
| 10M | 0,0157 | 0,0138 | 15,28 | 0,0226 | 53 | 44 | 3 |
| 50M | 0,0016 | 0,0019 | 6,29 | 0,0077 | 36 | 60 | 4 |
| 100M | 0,0053 | 0,0034 | 2,69 | 0,0131 | 26 | 65 | 9 |

Configuración de generación idéntica en todos los casos: temperatura 0,1, top_k 50, top_p 1,0, repetition_penalty 1,1, máximo 4.096 tokens nuevos, contexto de 8.192 tokens, semilla 3407, batch continuo de 4, BF16, plantilla de chat nativa y etiquetas think desactivadas. La guarda congela la generación ante bloques repetidos exactos de 8, 16 o 32 tokens que aparecen cuatro veces consecutivas tras al menos 128 tokens generados. El GECTurk exact match fue 0 en los cuatro modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.700 millones de parámetros ocupa aproximadamente 3,4 GB en BF16 y alrededor de 1,1 GB en cuantización de 4 bits; los adaptadores LoRA añaden una fracción pequeña sobre esa base.
- GPU recomendadas: una GPU consumer con 8-16 GB de VRAM es suficiente para el modelo base en BF16 o cuantizado; para la evaluación del autor se usó una única GPU con BF16 y batch continuo de 4, sin especificar modelo.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB, con margen para contexto largo.
- Opciones de despliegue: carga mediante PEFT y transformers sobre el checkpoint fijado del base; el modelo base puede servirse con vLLM o TGI, aunque la fusión de adaptadores LoRA debe verificarse en cada backend. No se documenta soporte GGUF ni Ollama para este release.
- Latencia y throughput: no disponibles en la información proporcionada; la evaluación impuso un límite de 180 segundos por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Turkish-CPT | 1,7B + LoRA | 32.000 (base); 8.192 en evaluación | CPT turco, solo adaptadores | LFM Open License v1.0 | Hugging Face, 64 descargas |
| LiquidAI/LFM3-1.7B | 1,7B | 32.000 | Modelo base post-entrenado, multilingüe | LFM Open License v1.0 | Hugging Face, oficial |
| LiquidAI/LFM3-1.7B-Base | 1,7B | 32.000 | Modelo base sin post-entrenamiento | LFM Open License v1.0 | Hugging Face, oficial |
| Otros adaptadores CPT turcos de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con modelos de la misma categoría en la información proporcionada; la comparación con el modelo de partida está recogida en las tablas de benchmarks.

## Limitaciones y advertencias

- No es un asistente turco de propósito general: el autor lo declara explícitamente como checkpoints intermedios para investigación y ajuste posterior.
- Degradación severa del seguimiento de instrucciones: el F1 de TQUAD cae de 0,1306 a 0,0053 y el chrF de traducción de 32,27 a 2,69 entre el modelo de partida y el de 100M.
- Problemas de terminación: el adaptador por defecto (100M) solo terminó normalmente en 136 de 500 preguntas; 340 alcanzaron el límite de 4.096 tokens y 24 activaron la guarda de repetición exacta.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenar sobre Wikipedia y FineWeb2, puede heredar los sesgos de esas fuentes.
- Riesgo de alucinación: no evaluado; las métricas de solapamiento con referencia no establecen factualidad ni fidelidad.
- Limitaciones de contexto e idioma: solo se declara turco; la evaluación usó contexto de 8.192 tokens aunque el base soporta 32.000, por lo que el comportamiento en ventanas mayores no está verificado.
- Restricciones de licencia: LFM Open License v1.0 (license: other); es necesario revisar los términos para uso comercial, ya que no es una licencia permisiva estándar.
- Los adaptadores de 50M y 100M contienen parámetros acumulados y no deben apilarse con los de 10M o 2,2M; la rama de 2,2M es independiente.
- La evaluación de verosimilitud usó el modelo sin fusionar y la de generación una fusión en BF16, lo que puede introducir diferencias de redondeo.
- La evaluación web es una muestra de conveniencia de un shard de test de FineWeb2, no una estimación poblacional de la calidad del turco en la web.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbarkinozer/LFM3-1.7B-Turkish-CPT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset TurBLiMP: https://huggingface.co/datasets/juletxara/turblimp
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Licencia LFM Open License v1.0: incluida en el repositorio como LICENSE
