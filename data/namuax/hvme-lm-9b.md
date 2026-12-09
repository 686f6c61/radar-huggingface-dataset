# namuax/hvme-lm-9b

## Resumen

hvme-lm-9b es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9 mil millones) desarrollado por namuax como fine-tuning del modelo base Qwen/Qwen3.5-9B. Se trata de un ajuste mediante LoRA (r=16) fusionado con los pesos originales, especializado en razonamiento causal formal. El modelo no resuelve por sí mismo las cantidades causales: está entrenado para leer una pregunta causal y emitir una llamada a herramienta (tool call) que invoca el motor causal de hvme, que calcula la respuesta, y a partir del resultado genera la contestación final.

El modelo forma parte del toolkit hvme, una infraestructura de razonamiento causal que separa el cómputo (motor) de la interpretación del lenguaje (modelo). Esta separación busca eliminar el error aritmético y lógico en las respuestas causales delegando el cálculo en un motor determinista. La versión interna documentada es v2.19 (2026-11-18), que añade trayectorias con plantillas de superficie en coreano sobre la v2.18.

Es relevante porque aborda un nicho concreto (inferencia causal formal sobre SCM binarios, grafos causales y declaraciones de independencia) con resultados medidos en benchmarks específicos del dominio, y porque su enfoque de tool calling obligatorio establece una frontera clara entre lo que el modelo sabe hacer con y sin el bucle de herramientas. Soporta inglés y coreano, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B), ajuste LoRA r=16 fusionado |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de vLLM con `--max-model-len 8192`) |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3.5-9B (transformer decoder-only de tipo causal), sobre el que se aplicó un ajuste supervisado (SFT) con LoRA de rango 16. Los pesos LoRA se fusionaron posteriormente en el modelo base, por lo que el repositorio contiene un checkpoint completo de safetensors (17,9 GB) listo para cargar con transformers o servir con vLLM. La etiqueta `qwen3_5_text` en los tags indica la clase de modelo del text stack de Qwen3.5.

El entrenamiento se basa en trayectorias de uso de herramientas verificadas por el motor causal de hvme, generadas con los generadores de hvme Gym en formas de superficie en inglés y coreano. Las trayectorias se sometieron a rejection sampling: solo se conservaron aquellas cuyo resultado de herramienta y respuesta final coincidían con la salida del motor. No se utilizaron ítems de benchmark para el entrenamiento, según declara el autor. La v2.19 incorpora trayectorias de plantilla en coreano (Gym v3.10) sobre la v2.18. No se documentan datos de RLHF ni DPO, ni el número de tokens de entrenamiento, ni la composición completa del dataset más allá de la descripción de Gym.

## Capacidades

- Razonamiento causal formal: interpreta preguntas sobre variables, grafos causales, probabilidades, conjuntos de ajuste e independencias condicionales, y las traduce a argumentos de llamada de herramienta.
- Tool calling estructurado: emite llamadas a las herramientas `causal_engine`, `causal_graph` y `causal_discovery`, definidas en `hvme.lm.tools.TOOLS` y pasadas a través del chat template.
- Generación de respuesta a partir del resultado del motor: el modelo no calcula, lee la salida del motor y la verbaliza.
- Multilingüe limitado a inglés y coreano, incluyendo formas de superficie específicas de plantilla en coreano.
- Modo thinking desactivado por defecto (`enable_thinking=False`) en el flujo de uso documentado.
- Integración con vLLM mediante cliente HTTP compatible con la API de OpenAI (`endpoints_compatible`).
- No se documentan capacidades de visión, audio, matemáticas generales ni generación de código más allá del uso de herramientas.

## Casos de uso

- Análisis causal asistido en investigación: el modelo recibe la descripción de un experimento o conjunto de variables y emite la llamada al motor para calcular efectos causales, ajustes o independencias, devolviendo una explicación en lenguaje natural. Adecuado porque el cálculo queda delegado a un motor determinista y verificable.
- Construcción y consulta de grafos causales: a partir de una descripción textual de relaciones entre variables, el modelo invoca `causal_graph` para estructurar el grafo y responder consultas de identificabilidad o d-separación.
- Descubrimiento causal guiado: uso de `causal_discovery` sobre datos descritos por el usuario para proponer estructuras, con el modelo como capa de interpretación de los resultados del motor.
- Docencia y formación en inferencia causal: el modelo puede explicar paso a paso por qué un conjunto de ajuste es válido o por qué una condición está negada, apoyándose en la salida del motor para no inventar cálculos. Útil en entornos formativos donde se requiere trazabilidad del razonamiento.
- Evaluación de supuestos en pipelines de análisis: integrado en un flujo de CI o de revisión, el modelo puede verificar que las declaraciones de independencia y los grafos propuestos por un analista son coherentes con el modelo causal especificado, llamando al motor para cada comprobación.
- Asistencia bilingüe inglés-coreano en contextos analíticos: para equipos que trabajan en coreano y necesitan consultas causales formales, el modelo cubre formas de superficie en coreano aunque con rendimiento inferior al inglés (KoCLadder 0,787 frente a 0,913–0,922 en los mismos ítems en inglés).
- Prototipado de agentes con tool calling restringido: como ejemplo de agente que solo puede responder a través de una herramienta verificada, sirve para diseñar arquitecturas donde la alucinación numérica debe quedar acotada.

## Benchmarks y rendimiento

Resultados publicados por el autor en modo herramienta (tool mode):

| Benchmark | hvme-lm-9b |
|---|---|
| CaLM-lite (45 tareas en inglés × 30) | 0,918 |
| CauGym (6 sets × 7 tipos × 15) | 0,757 |
| CLadder 150 | 0,90 |
| Gym (held-out) | 0,998 |
| Corr2Cause (muestra de monitorización) | 0,98 |
| KoCLadder (528, coreano, media de 3 ejecuciones) | 0,787 |
| KoCorr2Cause | 0,976 |
| KMMLU (muestra) | 0,666 |

Referencia del modelo base Qwen3.5-9B sin herramientas, según el autor: CaLM-lite 0,510 y CauGym 0,313. En KoCLadder, los mismos ítems evaluados en inglés alcanzan 0,913–0,922, lo que indica una brecha de rendimiento entre idiomas. El autor advierte que ejecuciones de entrenamiento únicas difieren hasta en unos 8 ítems en CLadder 150 y 2 puntos en KMMLU, y que las diferencias menores son ruido.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda un mínimo de 24 GB para contexto corto y 40 GB o más para contexto de 8192 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para servicio con vLLM y concurrencia; L40S o RTX 6000 Ada (48 GB) como alternativas de gama profesional.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto reducido y batch pequeño; para contexto completo de 8192 tokens conviene cuantización (no publicada en el repo) o GPUs de mayor VRAM.
- Opciones de despliegue: vLLM (`vllm serve namuax/hvme-lm-9b --served-model-name hvme-lm-9b --max-model-len 8192`) y carga directa con transformers mediante `HFProvider` del paquete hvme. No se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hvme-lm-9b | 8,95 B | 8192 | Razonamiento causal con tool calling obligatorio | Apache-2.0 | Hugging Face (35 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Modelos generalistas de ~9 B sin herramientas | ~9 B | variable | Razonamiento causal directo | variable | variable |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa homogénea; la única referencia directa es el modelo base sin herramientas (CaLM-lite 0,510, CauGym 0,313).

## Limitaciones y advertencias

- Dependencia crítica del bucle de herramientas: sin el motor causal de hvme, el modelo es un Qwen3.5 ajustado y los resultados de los benchmarks no aplican.
- Entrenamiento sobre preguntas sintéticas y formales (SCM binarios, grafos causales, declaraciones de independencia); la causalidad de sentido común y la causalidad de eventos son más débiles.
- Los conjuntos de evaluación en coreano son traducciones automáticas; una revisión de 74 ítems de KoCLadder fallados solo en coreano detectó 22 errores o ambigüedades de traducción y 52 fallos por mala lectura del coreano correcto (condiciones negadas, "~에 따라 각각" interpretado como conjunto de ajuste, paso de conclusión, bucles de repetición).
- Variabilidad entre ejecuciones de entrenamiento: hasta ~8 ítems en CLadder 150 y 2 puntos en KMMLU; diferencias menores son ruido.
- Riesgo de alucinación en la verbalización del resultado del motor si el modelo no recibe la salida de la herramienta o la malinterpreta.
- No apto para decisiones médicas, legales o de políticas sin revisión humana del grafo y de los supuestos.
- Idiomas limitados a inglés y coreano; no se documenta soporte de castellano.
- No se publican variantes cuantizadas, por lo que el despliegue en GPUs de consumo queda condicionado a cuantización manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namuax/hvme-lm-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del toolkit hvme: https://github.com/namuax/hvme
- Documentación de herramientas del LM: https://github.com/namuax/hvme/blob/main/docs/tools.md
- Paquete PyPI: `hvme[hf]` y `hvme[vllm]`
