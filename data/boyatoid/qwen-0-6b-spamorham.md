# boyatoid/Qwen-0.6b-spamOrHam

## Resumen

Qwen-0.6b-spamOrHam es un adaptador LoRA publicado por el desarrollador independiente boyatoid que convierte el modelo base Qwen/Qwen3-0.6B en un clasificador binario de spam/ham para mensajes SMS. No es un modelo conversacional: se trata de una cabeza de clasificación de secuencia que, en un único forward pass, devuelve la probabilidad de que un mensaje sea spam. El adaptador se distribuye como pesos PEFT sobre el modelo base de Qwen, con licencia Apache 2.0.

El proyecto nace como un ejercicio de seguridad en IA: el autor trata el clasificador como un control de seguridad y tanto sus datos de entrenamiento como sus entradas como superficies de ataque. Por eso la model card dedica tanto espacio a los resultados de clasificación como a los hallazgos sobre envenenamiento de datos (backdoors). El adaptador publicado corresponde a la ejecución limpia, no a las versiones envenenadas del experimento.

Con solo 10,1 millones de parámetros entrenables sobre un modelo base de 0,6 mil millones, el adaptador es extremadamente ligero (0,1 GB de repositorio) y puede ejecutarse en CPU. Su relevancia actual está en dos frentes: como ejemplo de ajuste fino eficiente con LoRA para una tarea de clasificación concreta, y como caso de estudio documentado sobre la fragilidad de los clasificadores ante ataques de data poisoning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabeza de clasificación de secuencia y adaptador LoRA |
| Parametros totales | Modelo base Qwen3-0.6B (0,6 mil millones) + 10,1 M entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado y truncado a 96 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only, al que se le añade una cabeza de clasificación de secuencia con dos etiquetas (0 = ham, 1 = spam). El ajuste se realiza mediante LoRA sobre todas las proyecciones de atención y MLP, con rank 16, alpha 32 y dropout 0,05. El pooling utiliza el último token no-pad, de ahí la necesidad de fijar `pad_token_id` en la configuración. La longitud máxima de secuencia es de 96 tokens, suficiente para mensajes SMS.

Los datos provienen del UCI SMS Spam Collection (CC BY 4.0), recibido como una copia de curso deliberadamente corrupta. La auditoría detectó una tercera etiqueta espuria `ram` en 1.090 filas, 1.556 filas duplicadas, 41 filas con campos ausentes y 486 caracteres de control mojibake. Tras limpieza y deduplicación se recuperan 5.171 mensajes (4.518 ham / 653 spam, 12,6% spam), con splits train/validation/test sin solapamiento y fijados por hash en `MANIFEST.json`. El entrenamiento usó 3 épocas, batch 32, learning rate 2e-4 con 3% de warm-up, pérdida de entropía cruzada con pesos de clase y selección por mejor F1 de validación (época 3: 0,9948). Se ejecutó en una única NVIDIA T4 (Kaggle) en 4,2 minutos y 339 pasos de optimizador.

La innovación destacable no está en la arquitectura sino en el análisis de seguridad: el autor documenta que con solo 18 filas envenenadas (0,5% del set de entrenamiento) un run de Qwen dejó pasar 96 de 96 mensajes spam con trigger como ham, sin falsos positivos colaterales y con un F1 de validación aparentemente normal (0,9948). El adaptador publicado es la ejecución limpia; la frase trigger del ataque no altera su salida.

## Capacidades

- Clasificación binaria de mensajes SMS en spam o ham con una probabilidad calibrada por forward pass.
- Detección semántica: identifica scams que no comparten vocabulario con el spam clásico (por ejemplo, un falso aviso de llamada perdida a número premium puntúa 1.000 frente a 0.023 de un TF-IDF).
- Umbral configurable: el punto de operación por defecto (0,9476) maximiza F1; existe un umbral alternativo (0,0254) para una tasa de falsos positivos ≤ 2%.
- Ejecución en CPU sin GPU, con latencia muy baja por ser un modelo de 0,6B y secuencias de 96 tokens.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al inglés; no se documenta soporte para otros idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Filtrado de spam en pasarelas SMS: el modelo puede puntuar cada mensaje entrante en una sola pasada y descartar o marcar los que superen el umbral, con la ventaja de que en la evaluación no generó falsos positivos sobre 678 mensajes legítimos.
- Moderación de campañas SMS masivas: integrado en un pipeline previo al envío, permite revisar lotes de mensajes y detectar plantillas que imitan scams de llamada perdida o premios, un patrón que el modelo detecta por significado y no por vocabulario.
- Clasificación por lotes en entornos sin GPU: al caber en CPU, puede desplegarse en funciones serverless o contenedores ligeros para procesar volúmenes moderados de SMS sin infraestructura de aceleradores.
- Investigación en seguridad de IA: sirve como banco de pruebas reproducible para estudiar data poisoning y backdoors en clasificadores, ya que el autor publica el código, la auditoría de datos y los informes de ataque en el repositorio de GitHub.
- Evaluación comparativa de baselines: útil para contrastar modelos clásicos (TF-IDF + regresión logística) frente a ajuste fino de un LLM pequeño en tareas de clasificación de texto corto, con métricas pareadas documentadas (McNemar p = 0,039).
- Prototipado rápido de clasificadores de texto corto: el mismo esquema LoRA (rank 16, 3 épocas, T4 en 4 minutos) puede replicarse para otras taxonomías de dos clases sobre mensajes cortos.
- Filtro de segunda opinión en sistemas antispam existentes: dado su umbral alternativo para baja tasa de falsos positivos (1,5%), puede actuar como capa de confirmación sobre un motor principal basado en reglas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test congelado (774 mensajes: 96 spam, 678 ham). Las métricas no están verificadas de forma independiente (`verified: false`).

| Modelo | Spam F1 (IC 95%) | Precisión | Recall | Falsos positivos | Falsos negativos | ROC-AUC |
|---|---|---|---|---|---|---|
| TF-IDF + regresión logística (baseline) | 0,9405 [0,901; 0,973] | 0,978 | 0,906 | 2 | 9 | 0,9959 |
| Qwen-0.6b-spamOrHam | 0,9787 [0,957; 0,995] | 1,000 | 0,958 | 0 | 4 | 0,9987 |

Notas del autor: la mejora sobre el baseline es significativa en tests pareados (McNemar p = 0,039; ΔF1 por bootstrap pareado [+0,009; +0,074]); 3 de los 4 errores restantes parecen ruido de etiqueta, y con etiquetas re-adjudicadas el F1 sube a 0,9946. Puntos de operación según umbral:

| Punto de operación | Umbral | Precisión test | Recall test | Tasa de falsos positivos |
|---|---|---|---|---|
| Mejor F1 (por defecto) | 0,9476 | 1,000 | 0,958 | 0,0% |
| FPR ≤ 2% | 0,0254 | 0,904 | 0,979 | 1,5% |

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el modelo base Qwen3-0.6B en fp16 requiere aproximadamente 1,2 GB, y en cuantización de 8 bits o 4 bits cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: ninguna imprescindible; el autor entrenó en una NVIDIA T4 (Kaggle). Para inferencia basta CPU, y para lotes grandes cualquier RTX 3060 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM; también en CPU.
- Opciones de despliegue: transformers + PEFT (flujo documentado en la model card), y al ser un modelo de 0,6B puede servirse con vLLM o TGI si se exporta como modelo completo; para CPU, llama.cpp u Ollama requerirían conversión del adaptador a GGUF, no documentada por el autor.
- Latencia y throughput: no se publican mediciones de latencia; el entrenamiento completo tomó 4,2 minutos en una T4 con 339 pasos, lo que da una idea de la ligereza del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-0.6b-spamOrHam | 0,6B base + 10,1M adaptador | 96 tokens | Clasificador LoRA spam/ham | Apache 2.0 | Hugging Face (26 descargas) |
| TF-IDF + regresión logística (baseline del autor) | No aplica | No aplica | Clasificador clásico | No disponible | Reproducible en el repo del autor |
| Qwen/Qwen3-0.6B | 0,6B | Contexto largo de Qwen3 (no especificado aquí) | LLM generativo | Apache 2.0 | Hugging Face |

La comparación más directa y con datos es la del baseline TF-IDF del propio autor, que obtiene F1 0,9405 frente a 0,9787 del adaptador, a costa de necesitar 4 veces más veneno para un bypass del 82% en el experimento de backdoor. No se dispone de comparación con otros clasificadores neuronales de spam en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica texto en inglés; no se documenta comportamiento en otros idiomas.
- La ventana de 96 tokens está pensada para SMS; mensajes más largos se truncan y pueden perder señal.
- Es un clasificador, no un modelo generativo: no responde preguntas, no razona ni ejecuta herramientas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en dominios distintos al SMS (correo, chat) para los que no fue entrenado.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`); el test set está casi saturado, lo que limita la capacidad de distinguir mejoras futuras.
- El autor documenta que el modelo es vulnerable a backdoors por data poisoning: con un 0,5% de filas envenenadas se consiguió un bypass del 100% en un run de entrenamiento, con F1 de validación aparentemente normal. Cualquier reentrenamiento con datos no auditados debe tratarse como riesgo de seguridad.
- El adaptador publicado es la ejecución limpia, pero el repositorio incluye código y datos de ataque que no deben reutilizarse sin auditoría.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene sus propios términos que deben respetarse.
- Solo 26 descargas y 0 likes en el momento de la consulta: ecosistema muy pequeño, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/boyatoid/Qwen-0.6b-spamOrHam
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del proyecto (código, auditoría y informes): https://github.com/boyatoid/Qwen-0.6b-Projects/tree/Spam-Or-Ham
- Dataset UCI SMS Spam Collection: https://archive.ics.uci.edu/dataset/228/sms+spam+collection
- Dataset en Hugging Face: https://huggingface.co/datasets/ucirvine/sms_spam
