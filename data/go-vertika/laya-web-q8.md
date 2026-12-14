# go-vertika/laya-web-q8

## Resumen

Laya-web-q8 es una versión cuantizada a 8 bits del modelo de clasificación `convaiinnovations/laya` (checkpoint English ModernBERT-large), exportada a ONNX para ejecutarse íntegramente en el navegador mediante `onnxruntime-web` y WebAssembly. El modelo no es generativo: recibe un estado y una lista enumerada de opciones y devuelve una distribución de probabilidad calibrada por pregunta en un único forward pass, sin sampling ni texto libre. Esto elimina por diseño el riesgo de alucinación, ya que el espacio de respuestas es exactamente el que el usuario enumera.

La relevancia de esta conversión es técnica: la cuantización dinámica INT8 convencional destruye el modelo (la concordancia de argmax cae al 69,2 % con un desplazamiento máximo de probabilidad de 0,99), mientras que la estrategia de cuantización weight-only INT8 aplicada aquí mantiene el 100 % de concordancia de argmax (26/26) con un desplazamiento máximo de 0,0158 y una KL media de 1,8e-04. El repositorio reduce el peso de 1688 MB en fp32 a 524 MB, permitiendo cargar un encoder ModernBERT-large de 28 capas y dimensión 1024 en una pestaña del navegador sin enviar datos a ningún servidor.

El modelo soporta tres tipos de pregunta: `noul` (probabilidad de verdadero/falso), `choice` (selección entre opciones nombradas con distribución completa) y `score` (expectativa sobre niveles ordenados). Está pensado para decisiones calibradas, enrutamiento y guardrails en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer, 28 capas, d=1024) exportado a ONNX |
| Parámetros totales | no disponible (checkpoint base ModernBERT-large) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la configuración incluye `max_len` y `head_max_len` en `rl_agent_config.json`, sin valores publicados) |
| Tipos de cuantización | Weight-only INT8 (MatMulNBits, block size 64) para pesos de MatMul; fp16 en almacenamiento y fp32 en cómputo para embeddings y cabeza de decisión |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | ONNX (`encoder_q8.onnx` + `.data` de 471 MB; `head_q8.onnx` + `.data` de 53 MB) |
| Tamaño del repositorio | 0,5 GB |
| Librería | onnx |
| Pipeline | text-classification |
| Modelo base | convaiinnovations/laya |

## Arquitectura y entrenamiento

El modelo base es el checkpoint English de ModernBERT-large, un encoder transformer de 28 capas con dimensión oculta 1024. Sobre el encoder se añade una cabeza de decisión que incluye un type embedding, dos capas de cabeza, un marcador (`marker scorer`) y una cabeza de activación (`act head`). La secuencia de entrada sigue un formato fijo que debe reproducirse exactamente: `[CLS] <type> question: <instructions> [SEP] [MASK] opt0 [MASK] opt1 … [SEP] <state> [SEP]`. Cada opción se puntúa en su propia posición `[MASK]` y se aplica softmax sobre esas posiciones, con temperaturas ajustadas almacenadas en `rl_agent_config.json`.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La contribución de este repositorio es exclusivamente la cuantización y el runtime de navegador: los pesos de MatMul se cuantizan a INT8 por bloques de 64 mediante `MatMulNBits`, que descomprime dentro del kernel y evita materializar tensores fp32 de 1,6 GB; los embeddings de tokens y la cabeza de decisión se almacenan en fp16 con cómputo en fp32, lo que resulta bit-exacto porque el checkpoint original está en bf16 y sus 8 bits de mantisa caben en los 10 bits de fp16 (error de reconstrucción medido exactamente 0). La razón de evitar la cuantización dinámica es que ModernBERT presenta canales de activación con outliers que una escala dinámica por tensor no puede representar, el mismo fallo que motivó LLM.int8() y SmoothQuant.

## Capacidades

- Clasificación de texto con salida de distribución de probabilidad calibrada por pregunta, en un único forward pass.
- Tres tipos de pregunta: `noul` (probabilidad de verdadero/falso), `choice` (opción nombrada más distribución completa) y `score` (expectativa sobre niveles ordenados).
- Enrutamiento de decisiones: selección de cola, política o categoría entre opciones enumeradas.
- Guardrails y detección de phishing o escalado mediante preguntas `noul`.
- Evaluación de severidad o urgencia mediante preguntas `score`.
- Ejecución íntegra en navegador con `onnxruntime-web` y WebAssembly, sin envío de datos a servidores.
- Tokenización byte-idéntica a la del modelo base en el conjunto de paridad de 26 preguntas.
- No soporta generación de texto libre, tool calling, agentes ni capacidades multimodales (visión o audio).

## Casos de uso

- Guardrails en aplicaciones web: el modelo evalúa preguntas `noul` como "¿es este mensaje phishing?" o "¿debe escalarse?" directamente en el cliente, sin que el contenido sensible salga del navegador, gracias a su ejecución en WebAssembly.
- Enrutamiento de tickets o consultas: con preguntas `choice`, el modelo asigna cada entrada a una cola o política concreta y devuelve la distribución completa, lo que permite aplicar umbrales de confianza y derivar a revisión humana los casos ambiguos.
- Clasificación de severidad o urgencia: las preguntas `score` devuelven la expectativa sobre niveles ordenados, adecuadas para priorizar incidencias con una escala numérica calibrada.
- Filtrado de formularios y comentarios en el navegador: al no requerir backend, el modelo puede puntuar entradas de usuario en tiempo real en una página web y bloquear o marcar contenido antes de enviarlo.
- Decisiones calibradas en pipelines de moderación: la salida de probabilidad calibrada permite fijar umbrales explícitos y auditar el comportamiento, algo que un modelo generativo no ofrece.
- Prototipado y demos interactivas: el playground público (`laya-web.pages.dev`) permite editar una petición JSON y observar las distribuciones de probabilidad, útil para validar preguntas y opciones antes de integrarlas en producción.
- Evaluación offline de políticas: al ser determinista y no generar texto, el modelo puede ejecutarse sobre lotes de estados para comparar políticas de enrutamiento sin riesgo de alucinación.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la paridad de cuantización frente al modelo fp32 en PyTorch, medida sobre 26 preguntas que cubren los tres tipos, cardinalidades de 2 a 14, ambas ramas de truncamiento, escritura no latina y entradas degeneradas:

| Métrica | Resultado |
|---|---|
| Concordancia de argmax | 100 % (26/26) |
| Desplazamiento absoluto máximo de probabilidad (Δp) | 0,0158 |
| KL media (fp32 ‖ int8) | 1,8e-04 |
| Tokenización | ids byte-idénticos en las 26 preguntas |

Ablación de estrategias de cuantización:

| Variante | Concordancia de argmax | Δp máximo | KL media |
|---|---|---|---|
| Referencia fp32 | — | — | — |
| INT8 dinámico por tensor | 69,2 % | 0,990 | 5,6e-01 |
| INT8 dinámico por canal | 76,9 % | 0,995 | 4,6e-01 |
| INT8 dinámico solo MatMuls | 65,4 % | 0,996 | 7,3e-01 |
| INT8 dinámico solo embeddings | 100 % | 0,216 | 8,0e-03 |
| Weight-only INT8 (versión publicada) | 100 % | 0,0158 | 1,8e-04 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario principal, ya que el modelo está diseñado para ejecutarse en CPU del navegador mediante WebAssembly; el peso descargado es de 524 MB (471 MB de encoder más 53 MB de cabeza).
- GPU recomendadas: no disponible; el runtime objetivo es `onnxruntime-web` con execution provider `wasm`, sin requisito de GPU.
- Cabe en GPU de consumo: no disponible; el diseño apunta a ejecución en navegador sobre CPU.
- Opciones de despliegue: `onnxruntime-web` (WebAssembly) en navegador; los ficheros ONNX también pueden ejecutarse con ONNX Runtime en servidor, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| go-vertika/laya-web-q8 | Clasificador ONNX cuantizado INT8 (base ModernBERT-large) | 524 MB en disco | no disponible | Apache 2.0 | Hugging Face, ejecución en navegador |
| convaiinnovations/laya | Clasificador original (English ModernBERT-large) | 1688 MB en fp32 | no disponible | Apache 2.0 | Hugging Face |
| nvkudva/laya-web-q8 | Copia sin cambios del mismo modelo cuantizado | 524 MB | no disponible | Apache 2.0 | Hugging Face |

El repositorio se declara como copia sin cambios de `nvkudva/laya-web-q8` en el commit `a1f49ac`, utilizada por `command.vertika.io`. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- No es un modelo generativo: no produce texto libre ni admite tool calling, agentes o razonamiento multi-paso.
- El espacio de respuestas está limitado a las opciones enumeradas por el usuario; preguntas mal formuladas u opciones incompletas producen resultados poco útiles.
- El desplazamiento de probabilidad de la cuantización se concentra en preguntas donde el modelo ya es incierto (cerca de p=0,5); conviene revisar umbrales en esos rangos.
- La secuencia de entrada debe reproducirse exactamente (`[CLS] <type> question: <instructions> [SEP] [MASK] opt0 [MASK] opt1 … [SEP] <state> [SEP]`); cualquier desviación en el formato o en la tokenización invalida la paridad medida.
- El repositorio no incluye el código de tokenización ni el escalado de temperaturas: la implementación TypeScript de referencia está en `nvkudva/laya-web` bajo `app/src/laya/`.
- La licencia Apache 2.0 se hereda del modelo base; no se indican restricciones adicionales para uso comercial en la información disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se han publicado sesgos conocidos ni datos de evaluación fuera del conjunto de paridad de 26 preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/go-vertika/laya-web-q8
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Copia original cuantizada: https://huggingface.co/nvkudva/laya-web-q8
- Código original de Laya: https://github.com/NandhaKishorM/laya
- Conversión y runtime web: https://github.com/nvkudva/laya-web
- Demo en navegador: https://laya-web.pages.dev
- Autor del modelo base: https://github.com/NandhaKishorM
- Paquete onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
