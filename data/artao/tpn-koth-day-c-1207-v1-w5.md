# artao/tpn-koth-day-c-1207-v1-w5

## Resumen

tpn-koth-day-c-1207-v1-w5 es un modelo de lenguaje de generacion de texto derivado de HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario artao bajo el paraguas de True Performance Network (TPN), una infraestructura de evaluacion y competicion de modelos. Se trata de la version ganadora de la competicion "koth-day-c-1207" (King of the TPN), generada automaticamente por la plataforma TPN Workbench a partir de un checkpoint fuente identificado como artao/c43-d8be-a.

El modelo conserva la arquitectura y el tamano del SmolLM2-135M-Instruct original: 134.515.008 parametros totales, lo que lo situa en la categoria de modelos ultra-ligeros orientados a inferencia en dispositivos con recursos muy limitados. No se trata de un modelo entrenado desde cero, sino de una variante optimizada o ajustada dentro del marco de competicion de TPN, cuyo principal valor anadido es su trazabilidad: la model card documenta mediciones de fidelidad (KL divergence) frente al modelo base y de rendimiento en un benchmark propio.

Su relevancia practica es limitada fuera del ecosistema TPN: el interes reside en que demuestra un flujo de evaluacion reproducible de modelos pequenos con cuantizacion GGUF, medicion de memoria GPU (550.912 KB) y verificacion de fidelidad token a token (94,4 % de retencion de predicciones respecto al original). Es util como caso de estudio de destilacion/optimizacion de modelos de 135M y como base conversacional de bajo coste, no como modelo de proposito general de alta capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M-Instruct soporta contexto nativo de 2.048 tokens, ampliable; dato no confirmado para esta variante) |
| Tipos de cuantizacion | GGUF (el repo incluye model.gguf; no se detallan los niveles de cuantizacion disponibles) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (model.gguf); no se indica safetensors en el repo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct, un transformer decoder-only de la familia SmolLM2 de Hugging Face, disenado para ejecucion en dispositivos de borde. No se dispone de informacion sobre el proceso de entrenamiento especifico de esta variante: la model card no documenta numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de derivacion: el modelo se genero a partir del checkpoint artao/c43-d8be-a (commit 323dff27) dentro de la competicion koth-day-c-1207 de True Performance Network.

La innovacion tecnica destacable no esta en la arquitectura sino en el marco de evaluacion. TPN Workbench mide la fidelidad del modelo derivado frente a su base mediante divergencia KL token a token: la comparacion con SmolLM2-135M-Instruct (commit 12fd25f) arroja un KL medio de 0,0573 nats, lo que equivale a una retencion ("Keeps") del 94,4 % de las predicciones del siguiente token del original, con un incremento de perplejidad del 4,6 %. Ademas, se reporta un KL de 0,309 nats en el percentil 99 sobre el corpus privado de la competicion, con una puntuacion KL de 0,7342. El modelo se distribuye en formato GGUF y se midio un consumo de memoria GPU de 550.912 KB durante la evaluacion.

## Capacidades

- Generacion de texto conversacional: pipeline declarado como text-generation y etiqueta "conversational", heredando el comportamiento de instrucciones del SmolLM2-135M-Instruct.
- Razonamiento basico y respuesta a instrucciones: limitado por el tamano de 135M parametros; adecuado para tareas simples y plantillas.
- Compatibilidad con endpoints: etiqueta "endpoints_compatible", lo que indica que puede servirse en infraestructuras de inferencia compatibles con la API de Hugging Face.
- Formato GGUF: listo para inferencia con llama.cpp y herramientas derivadas (Ollama, entre otras).
- Capacidades multilingues: no disponibles; el modelo base SmolLM2 esta entrenado mayoritariamente en ingles, pero no se confirma para esta variante.
- Tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Clasificacion y etiquetado de texto en el borde: con 135M parametros y pesos GGUF, el modelo cabe en CPU y en GPUs integradas, permitiendo clasificar o resumir textos cortos en dispositivos sin acelerador dedicado.
- Prototipado rapido de asistentes conversacionales: sirve para validar pipelines de chat multi-turno y plantillas de prompt antes de escalar a modelos mayores, gracias a su compatibilidad con endpoints y su bajo coste de inferencia.
- Generacion de texto en entornos con restricciones de memoria: los 550.912 KB de memoria GPU medidos permiten desplegarlo en GPUs de gama baja o en contenedores con limites estrictos de VRAM.
- Educacion e investigacion sobre destilacion y fidelidad: el modelo es un ejemplo documentado de como medir la deriva de un modelo derivado respecto a su base mediante KL por capa, util para cursos y papers sobre compresion de modelos.
- Reproducibilidad de competiciones de modelos: sirve como referencia para replicar el flujo de TPN Workbench (evaluacion con lm-eval, comparacion de fidelidad y benchmark propio) en otros modelos pequenos.
- Filtrado y preprocesado en pipelines de datos: por su tamano, puede usarse como primera etapa de filtrado o normalizacion de texto antes de pasar a un modelo mayor en arquitecturas en cascada.
- Pruebas de integracion en CI/CD para servicios de inferencia: al ser un GGUF pequeno, es idoneo para tests automatizados de despliegue con llama.cpp u Ollama sin consumir recursos significativos.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados en el benchmark propio de TPN:

| Benchmark | Puntuacion | ± stderr | Setting | Fecha de medicion |
|---|---:|---|---|---|
| Fluid Knowledge | 8,5 | – | 0-shot | 2026-12-02 |

Mediciones de fidelidad frente al modelo base:

| Check | Comparado con | KL medio | Keeps | Perplejidad | Fecha |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ 12fd25f | 0,0573 | 94,4 % | +4,6 % | 2026-10-23 |

KL en P99 sobre el corpus privado de la competicion: 0,309 nats (puntuacion KL 0,7342). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 550 MB de memoria GPU medidos durante la evaluacion con el fichero GGUF incluido.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo cabe en GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060 y superiores, asi como en iGPUs modernas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de los ultimos diez anos, e incluso en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, servidores compatibles con endpoints de Hugging Face; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de decenas de milisegundos por token en GPU de consumo, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| tpn-koth-day-c-1207-v1-w5 | 134,5M | no disponible | no disponible | GGUF | Variante de competicion de SmolLM2-135M-Instruct; 94,4 % de fidelidad respecto al base |
| SmolLM2-135M-Instruct | 135M | 2.048 tokens (nativo) | Apache 2.0 (segun el modelo base) | safetensors, GGUF | Modelo base original de Hugging Face; referencia de fidelidad |
| SmolLM2-360M-Instruct | 362M | 2.048 tokens (nativo) | Apache 2.0 (segun el modelo base) | safetensors, GGUF | Alternativa de mayor capacidad dentro de la misma familia |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa mas capaz y con contexto mucho mayor, a costa de mas recursos |

La licencia de SmolLM2-135M-Instruct y SmolLM2-360M-Instruct se indica como Apache 2.0 segun la informacion publica del modelo base; no se confirma que esta variante conserve dicha licencia, ya que la model card no la especifica.

## Limitaciones y advertencias

- Licencia no declarada: la model card no especifica licencia, lo que impide confirmar el uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- Capacidad muy limitada: con 135M parametros, el modelo tiene un conocimiento factual escaso y una alta propension a la alucinacion en tareas de razonamiento, matematicas o codigo.
- Idioma no confirmado: no se documentan los idiomas soportados; el modelo base esta orientado principalmente al ingles, por lo que el rendimiento en castellano es incierto.
- Contexto no documentado: no se indica la longitud de contexto efectiva de esta variante; asumir la del modelo base (2.048 tokens) es una suposicion no verificada.
- Origen automatizado: el modelo se genero dentro de una competicion con un pipeline automatico, sin documentacion sobre el dataset de ajuste ni sobre posibles sesgos introducidos.
- Fidelidad no perfecta: retiene el 94,4 % de las predicciones del modelo base, con un 5,6 % de divergencia; en tareas sensibles esto puede traducirse en comportamientos distintos a los del original.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse ninguna capacidad de function calling pese a la etiqueta "endpoints_compatible".
- Repositorio de 0,1 GB y sin descargas ni likes: no hay evidencia de uso en produccion ni de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-day-c-1207-v1-w5
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Checkpoint fuente: https://huggingface.co/artao/c43-d8be-a
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
- Grafico de benchmark (claro): https://bench.trueperformancenetwork.com/api/coordinator/charts/ac4f5e296d3bff184712eb37e4301a38ceef6835ab50d66b9e0a57b750b14507.png
- Grafico de benchmark (oscuro): https://bench.trueperformancenetwork.com/api/coordinator/charts/af391ffe6c01daeb6eb26f0135f49044c3400f5251469f66c8dd5191cff7aa17.png
- Grafico de fidelidad (claro): https://bench.trueperformancenetwork.com/api/coordinator/charts/9d6a81a48f94e20eb92c6661c4da0a2502424477c6869114d00e558516cbd411.png
- Grafico de fidelidad (oscuro): https://bench.trueperformancenetwork.com/api/coordinator/charts/174338e6e43cb82d9c2aeca0088b6cea66dfb963ec45b10503bd7c36d26147a2.png
