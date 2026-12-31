# ElvanoSaputra12/PIHC-Decision-v1

## Resumen

PIHC Decision v1.0 (Math Fixed) es un modelo de decisión e intent routing híbrido entre neuronal y simbólico, desarrollado por ElvanoSaputra12 y publicado en Hugging Face. Con apenas 5.637 conexiones entrenables (~22 KB), está pensado como una compuerta de entrada ultrarrápida para pipelines de IA conversacional: evalúa el prompt del usuario en torno a 1 ms en CPU y lo asigna de forma determinista a una de 13 salidas cerradas, sin generación libre de texto.

El modelo combina un núcleo neuronal muy pequeño (clasificador de texto con embeddings de 160 tokens, detector de bigramas mediante `Conv1d` y pooling enmascarado) con una compuerta simbólica basada en AST para aritmética y comparaciones. El resultado es un router de bajas dimensiones que evita alucinaciones generativas porque no produce texto libre, sino etiquetas fijas: `Yes`, `No`, diez valores de confianza (`10%` a `100%`) y una salida de abstención (`Decision not found`).

Su relevancia actual reside en el nicho de edge AI y hybrid AI: ocupa decenas de kilobytes, no requiere GPU y se puede integrar como preprocesado determinista en sistemas conversacionales o agentes para filtrar, confiar o abstener decisiones antes de invocar un LLM más grande. Es un modelo muy experimental, con 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que debe tratarse como prueba de concepto más que como componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal híbrida: embedding de vocabulario de 160 tokens (dim=24), `Conv1d` de bigramas (`kernel_size=2`), masked mean pooling y cabeza clasificadora con GELU; complementada con compuerta simbólica AST |
| Parametros totales | 5.637 conexiones entrenables (aproximadamente 22 KB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32 tokens (optimizado para prompts cortos de un solo turno) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch, tamaño tan reducido que la cuantización no aporta) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`, checkpoint `pihc_decision_v1.0_math_fixed.pth`) |
| Clases de salida | 13: `Yes`, `No`, `10%`, `20%`, `30%`, `40%`, `50%`, `60%`, `70%`, `80%`, `90%`, `100%`, `Decision not found` |
| Tarea | `text-classification` |
| Libreria | PyTorch |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

PIHC Decision v1.0 es un clasificador de texto de escala microscópica. El flujo de inferencia es: tokenización en un vocabulario cerrado de 160 tokens, embeddings de dimensión 24, una convolución 1D de tamaño de kernel 2 para capturar contextos de dos palabras (bigramas), pooling medio enmascarado y una cabeza MLP con activación GELU que devuelve una distribución softmax sobre las 13 clases. Sobre esta red se añade una compuerta simbólica basada en árboles de sintaxis abstracta (AST) que verifica operaciones aritméticas y comparaciones con `+`, `-`, `*`, `/`, `=`, `>`, `<` y operadores en lenguaje natural (`plus`, `minus`, `equals`, `greater than`), con el objetivo declarado de obtener exactitud determinista en matemáticas.

El entrenamiento se ha realizado con más de 1.200 muestras sintéticas balanceadas, según la model card. En la iteración v0.5 se incorporaron dropout (0.25) y label smoothing (0.08), y se sustituyó el feature hashing por el vocabulario cerrado de 160 tokens sin colisiones. La versión v1.0 (Math Fixed) añadió tokens de dígitos y operadores al vocabulario, la compuerta simbólica AST y una guarda de fragmentos de una sola palabra. No hay información pública sobre uso de RLHF, DPO, SFT u otras etapas de alineamiento.

Como mecanismo de robustez, el modelo incorpora una guarda de fragmentos y confianza: si la entrada es una sola palabra distinta de `yes`/`no` o la probabilidad softmax máxima es inferior a 0,45, devuelve `Decision not found` en lugar de forzar una clase.

## Capacidades

- Clasificación de intención y decisión binaria (`Yes`/`No`) sobre prompts cortos.
- Estimación de confianza o probabilidad discretizada en diez niveles porcentuales (`10%` a `100%`).
- Verificación aritmética y de comparaciones mediante la compuerta simbólica AST, con operadores base y equivalentes en lenguaje natural.
- Abstención controlada (`Decision not found`) ante entradas ambiguas, fragmentarias o fuera de alcance.
- Enrutamiento determinista de bajo nivel como primera capa de un pipeline conversacional.
- Inferencia en CPU en torno a 1 ms por consulta.
- No soporta generación de texto libre, tool calling, function calling, agentes multi-paso, visión, audio ni razonamiento multilingüe.
- Alcance lingüístico limitado al inglés.

## Casos de uso

- Compuerta de seguridad previa a un LLM: antes de invocar un modelo generativo, el router decide `Yes`/`No` o devuelve `Decision not found` para consultas que deben bloquearse o escalarse, reduciendo coste y latencia en el pipeline.
- Verificación rápida de expresiones aritméticas en formularios: si el usuario envía una operación sencilla (`12 * 7 = 84`), la compuerta simbólica AST valida la igualdad de forma determinista sin generar texto.
- Enrutamiento de intenciones en un chatbot de dominio cerrado: el modelo clasifica el prompt en las 13 salidas y decide si la conversación sigue, se elimina o se envía a un modelo mayor.
- Filtro de abstención en asistentes de soporte: las entradas de una sola palabra o con baja confianza (<0,45) se marcan como `Decision not found` y se redirigen a un agente humano o a un flujo de clarificación.
- Componente embebido en dispositivos edge: con ~22 KB de pesos y ejecución en CPU, cabe en microcontroladores o dispositivos con recursos limitados para decidir si se despierta un asistente de voz o si se ignora la entrada.
- Pre-clasificador en pipelines de etiquetado y minería de datos: en lotes masivos (logs, encuestas, consultas cortas), asigna una etiqueta de confianza o abstención en milisegundos por elemento.
- Evaluación como línea base experimental en investigación de hybrid AI: sirve como referencia para medir cuánto de un problema de routing se resuelve con 5.637 parámetros frente a modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo declara la latencia orientativa de aproximadamente 1 ms por inferencia en CPU y la exactitud determinista de la compuerta simbólica AST en operaciones aritméticas y comparaciones simples; no aporta métricas sobre MMLU, HumanEval, GSM8K ni sobre exactitud del clasificador neuronal.

## Requisitos de hardware

- VRAM estimada: prácticamente ninguna; el modelo ocupa ~22 KB de pesos y se ejecuta en CPU. No requiere GPU.
- GPU recomendadas: innecesarias. Puede ejecutarse en cualquier CPU x86 o ARM moderna; si se fuerza GPU, cualquier tarjeta con PyTorch funcionaría, pero no aporta beneficio.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, e incluso en dispositivos sin GPU. También cabe en memoria de microcontroladores con entorno PyTorch o port a ONNX.
- Opciones de despliegue: PyTorch nativo (ejecución directa en CPU), exportación a ONNX o TorchScript para despliegue embebido. No se ha publicado soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: ~1 ms por consulta en CPU según la model card; el throughput en batch dependerá del hardware pero con volúmenes de 5.637 parámetros será del orden de miles de evaluaciones por segundo en un solo núcleo.

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor. Como referencias de la misma categoría (clasificación de texto ligera para enrutamiento de intenciones) se pueden considerar clasificadores pequeños de BERT o DistilBERT, aunque sus parámetros y contexto son órdenes de magnitud superiores.

| Modelo | Parametros | Contexto | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PIHC-Decision-v1 | 5.637 conexiones (~22 KB) | 32 tokens | 13 clases cerradas deterministas | MIT | Hugging Face, PyTorch |
| DistilBERT-base | ~66 M | 512 tokens | Clasificación configurable | Apache 2.0 | Hugging Face, múltiples runtimes |
| MiniLM-L6 | ~22,7 M | 512 tokens | Clasificación configurable | MIT | Hugging Face, ONNX disponible |
| Modelos setfit/ SetFit con MiniLM | ~22 M + cabeza | 512 tokens | Clasificación few-shot | MIT | Hugging Face |

La diferencia clave es que PIHC-Decision-v1 prioriza tamaño mínimo y determinismo (con compuerta simbólica) frente a la cobertura y el contexto de los clasificadores basados en BERT, pero con una capacidad de generalización mucho menor y un dominio muy restringido (prompts cortos en inglés y salidas fijas).

## Limitaciones y advertencias

- No generaliza bien fuera de su dominio: solo cubre prompts cortos (hasta 32 tokens) y un vocabulario cerrado de 160 tokens, lo que implica una cobertura léxica muy limitada.
- Solo inglés; no se ha entrenado para otros idiomas.
- El conjunto de entrenamiento es sintético y muy reducido (1.200 muestras), por lo que el sesgo y la distribución de los datos condicionan las predicciones; no se ha documentado una evaluación independiente del sesgo.
- La compuerta simbólica AST soluciona aritmética simple y comparaciones, pero no álgebra simbólica compleja ni problemas verbales multi-paso.
- Riesgo de alucinación muy bajo (las salidas son cerradas), pero la guarda de confianza puede fallar en entradas fuera de distribución si la softmax supera 0,45 con una clase incorrecta.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no impone más restricciones que las propias del MIT.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha y solo ha sido publicado hace minutos: debe considerarse una prueba de concepto sin validación de terceros y no apto todavía para producción sin una evaluación propia.
- No hay soporte documentado para tool calling, agentes, streaming ni integración con servidores de inferencia estándar como vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElvanoSaputra12/PIHC-Decision-v1
- Perfil del autor: https://huggingface.co/ElvanoSaputra12
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
