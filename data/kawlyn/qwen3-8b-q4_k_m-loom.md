# Kawlyn/qwen3-8b-q4_k_m-loom

## Resumen

Kawlyn/qwen3-8b-q4_k_m-loom es un empaquetado (bundle) de Qwen3-8B en cuantizacion GGUF Q4_K_M preparado para HRX Loom v0.3.0, un runtime orientado a GPU AMD de consumo con soporte de las arquitecturas @rdna4 y @rdna3. El modelo base, Qwen/Qwen3-8B, es un transformer denso de 8.190.735.360 parametros (8,19 B) desarrollado por el equipo Qwen de Alibaba, distribuido bajo licencia Apache 2.0.

El bundle pesa 5,03 GB en disco (repositorio de 5,0 GB en el Hub) y ha sido verificado por el autor en una AMD Radeon RX 9060 XT de 8 GB (gfx1200) con dos configuraciones de contexto: chat a 16K con rows=4 y chat-8gb a 8K con rows=1. Esta orientado a desarrolladores que quieren ejecutar un modelo de razonamiento y conversacion de 8B en GPUs AMD de gama de consumo, sin depender de CUDA ni de hardware de NVIDIA.

Su relevancia es de nicho pero concreta: existe muy poco soporte pulido para inferencia local de LLM en RX 9060 XT y otras tarjetas RDNA3/RDNA4 con 8 GB, y este paquete cubre ese hueco con metricas publicadas, compatibilidad con endpoints y una integracion directa via el comando lemonade pull.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16K con preset chat (rows=4); 8K con preset chat-8gb (rows=1) |
| Tipos de cuantizacion | GGUF Q4_K_M (5,03 GB); cuantizacion con imatrix |
| Idiomas soportados | No disponible en los metadatos del bundle |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (bundle HRX Loom, libreria hrx-loom) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-8B, un transformer denso de aproximadamente 8,19 B de parametros desarrollado por Qwen (Alibaba). El bundle aplica una cuantizacion GGUF Q4_K_M generada con imatrix, sin informacion publicada en la model card del bundle sobre el proceso de calibracion ni sobre los datos usados. La model card del bundle tampoco detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF, DPO o post-entrenamiento similares: esa informacion corresponde a la model card del modelo original Qwen3-8B, no incluida en la informacion disponible.

La innovacion relevante de este artefacto no es arquitectonica sino de empaquetado y ejecucion: HRX Loom v0.3.0 compila el modelo para GPU AMD RDNA4 y RDNA3, con presets ajustados por memoria (rows es un parametro del runtime de Loom que controla el grado de paralelismo de decodificacion). El autor reporta verificacion en RX 9060 XT (8 GB, gfx1200) con los presets chat (16K, rows=4) y chat-8gb (8K, rows=1), asi como una evaluacion de usabilidad de 17/18 con 8/8 en JSON/Tools y 3/3 en NIAH a 8K.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational" del Hub y la naturaleza del modelo base Qwen3.
- Razonamiento y resolucion de problemas de dominio general (propio de la familia Qwen3).
- Generacion y manejo de salida en JSON y tool calling/function calling: 8/8 en la prueba JSON/Tools declarada por el autor.
- Capacidad de recuperacion sobre contexto largo: 3/3 en la prueba NIAH a 8K con el preset chat-8gb.
- Consistencia bajo contextos de hasta 16K con el preset chat (rows=4) en 8 GB de VRAM.
- Compilado para GPUs AMD RDNAB4 y RDNA3, con soporte para el stack Lemonade (tag lemonade).
- Compatibilidad con endpoints (tag endpoints_compatible del Hub).
- Capacidades multilingues: no detalladas en la model card del bundle; heredadas del modelo base Qwen3-8B.

## Casos de uso

- Asistente conversacional local en GPU AMD de consumo: en una RX 9060 XT de 8 GB el bundle ocupa 5,03 GB, dejando margen para KV cache y permitiendo 8K o 16K de contexto segun el preset. Adecuado para uso personal o prototipado sin GPU NVIDIA.
- Generacion de JSON estructurado y calling de herramientas en el edge: el autor reporta 8/8 en la suite JSON/Tools, lo que lo hace apto para pipelines locales que requieren salidas estructuradas y baja dependencia de la nube.
- Extraccion de informacion sobre documentos largos (hasta 16K tokens): la prueba NIAH a 8K con 3/3 respalda el uso para resumen o Q&A sobre contratos, informes o articulos en local.
- Integracion como backend compatible con endpoints: al estar marcado como endpoints_compatible, puede conectarse a clientes que hablen API OpenAI-like y servirse con hrx-loom / loom-serve.
- Desarrollo y pruebas de software en equipos con portatiles o estaciones AMD: generacion de codigo y explicaciones interactivas mediante la interfaz de chat del runtime Loom.
- Prototipos de agentes locales de un solo paso y multi-paso razonables dentro de 16K tokens: combinado con tool calling en JSON y baja latencia de prefill (3.434 tok/s en 1K segun el autor).
- Evaluacion de cuantizacion Q4_K_M con imatrix frente a cuantizaciones equivalentes de Qwen3-8B en hardware AMD, usando las metricas publicadas como referencia.

## Benchmarks y rendimiento

Metricas de rendimiento publicadas por el autor en **AMD Radeon RX 9060 XT (8 GB, Loom @rdna4)**:

| Metrica | Valor |
|---|---|
| Decodificacion en tarea de codigo | 61,5 tok/s |
| Eficiencia energetica | 0,44 tok/s/W |
| Prefill con 1K de contexto | 3.434 tok/s |
| Usabilidad global | 17/18 (8/8 JSON/Tools) |
| NIAH a 8K | 3/3 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Existe un informe interactivo citado por el autor en https://lemoncream.paniclab.org/ cuya existencia se recoge, pero cuyos datos concretos no forman parte de la informacion facilitada.

## Requisitos de hardware

- VRAM: el bundle Q4_K_M ocupa 5,03 GB en disco; con 8K de contexto (rows=1) y 16K (rows=4) se ejecuta en una GPU de 8 GB, caso verificado por el autor en RX 9060 XT (gfx1200).
- GPUs objetivo: AMD RDNA4 (por ejemplo, RX 9060 XT) y RDNA3; el runtime HRX Loom v0.3.0 compila para gfx1200 y generaciones equivalentes.
- GPUs NVIDIA (A100, H100, RTX 4090) u otras no estan declaradas como soportadas por este bundle; habria que usar otros runtimes con el mismo GGUF.
- Opciones de despliegue: HRX Loom v0.3.0 (libreria hrx-loom), loom-serve, presets chat y chat-8gb; integracion mediante Lemonade (`lemonade pull Kawlyn/qwen3-8b-q4_k_m-loom`). El artefacto es un GGUF, por lo que en principio es compatible con runtimes GGUF genericos (llama.cpp, Ollama), cuya verificacion no consta en la informacion disponible.
- Latencia y throughput: 61,5 tok/s de decodificacion y 3.434 tok/s de prefill a 1K en RX 9060 XT (8 GB); 0,44 tok/s/W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/qwen3-8b-q4_k_m-loom | 8,19 B denso | 8K-16K segun preset | 61,5 tok/s en RX 9060 XT (autor) | Apache 2.0 | Hub y Lemonade |
| Qwen/Qwen3-8B | 8,19 B denso | no disponible en esta ficha (consultar model card original) | No disponible | Apache 2.0 | Hub |
| Otras cuantizaciones GGUF Q4_K_M de Qwen3-8B | 8,19 B denso | segun cuantizacion | No disponible | Apache 2.0 | Hub |

No hay informacion suficiente en los datos proporcionados para una comparativa numerica con alternativas fuera de la familia Qwen3-8B. La diferenciacion del bundle es el soporte especifico para AMD RDNA3/RDNA4 con HRX Loom y las metricas de rendimiento publicadas en RX 9060 XT.

## Limitaciones y advertencias

- Al ser una compilacion especifica de HRX Loom v0.3.0, las metricas publicadas (61,5 tok/s, 3.434 tok/s de prefill, 17/18 usabilidad) solo aplican a esa combinacion de runtime y hardware; extrapolarlas a otros stacks o GPUs no es valido.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a pesos en BF16/FP16; el efecto en tareas sensibles (matematicas de precision, refactorizacion de codigo) ha de validarse por el usuario.
- El bundle limita el contexto a 8K o 16K segun preset, muy por debajo de ventanas mas amplias de otros modelos; contextos superiores producen degradacion o error de memoria en 8 GB de VRAM.
- No hay informacion sobre sesgos ni idiomas verificados en el bundle; los sesgos heredados del modelo base Qwen3-8B deben asumirse como no controlados por esta cuantizacion.
- Riesgo de alucinacion propio de un modelo de 8B (no cuantificado en la informacion disponible); uso en produccion requiere verificacion de salidas y pruebas anti-alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que las condiciones de Qwen3-8B y las del runtime HRX Loom (cuya licencia no consta en la informacion disponible) sean compatibles con el despliegue previsto.
- Soporte limitado a AMD RDNA3/RDNA4: no apto para despliegues sobre NVIDIA o CPU sin reempaquetar el GGUF.
- Repositorio joven (creado el 27-12-2026) y muy pocas descargas (386), con 0 likes; no hay garantias de mantenimiento ni de soporte a largo plazo.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Kawlyn/qwen3-8b-q4_k_m-loom
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Informe interactivo con benchmarks citado por el autor: https://lemoncream.paniclab.org/
