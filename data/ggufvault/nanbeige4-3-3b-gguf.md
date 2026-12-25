# ggufvault/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la distribucion cuantizada en formato GGUF del modelo Nanbeige4.3-3B, publicada por ggufvault. Se trata de un transformador causal de 4.169 millones de parametros totales (etiquetado comercialmente como "3B") con una ventana de contexto de 524.288 tokens, orientado a generacion de texto conversacional y uso como agente con llamadas a herramientas. El repositorio incluye conversiones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp.

El modelo base lo desarrolla el equipo Nanbeige, con licencia Apache 2.0, y declara soporte para ingles y chino. Su relevancia practica radica en la combinacion de contexto muy largo (512K tokens) con un tamano de pesos que permite despliegue local en GPU de consumo o incluso en CPU con cuantizaciones de 4 bits, lo que habilita pipelines de agentes con historial extenso sin necesidad de infraestructura de servidor.

Al ser una redistribucion cuantizada, el repositorio no aporta informacion sobre entrenamiento, datos de preentrenamiento ni resultados de evaluacion propios del modelo base; los datos disponibles se limitan a la configuracion de cuantizacion y al formato de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (clase `NanbeigeForCausalLM`, codigo personalizado) |
| Parametros totales | 4.169.800.704 (4.17B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (variantes IQ4_NL, IQ4_XS, IQ3_M en el repo hermano i1-GGUF) |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 14,4 GB; los pesos originales del base no se distribuyen aqui) |

Otros parametros de interes: plantilla de chat ChatML compatible con Qwen y preparada para modo razonamiento, con tokens de parada `<|im_end|>` y `<|im_start|>`; configuracion de muestreo por defecto temperature 0.6, top_p 0.95 y top_k 20; requiere `custom_code` activado en transformers para cargar la arquitectura original.

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformador causal denso implementado bajo la clase `NanbeigeForCausalLM`, con pesos nativos en un formato que exige `trust_remote_code` en transformers. Los metadatos de Hugging Face indican 4.17B de parametros, aunque el nombre comercial del modelo sea "3B". La ventana de contexto de 524.288 tokens es la caracteristica tecnica mas destacable y sugiere mecanismos de extension de contexto en el modelo base, si bien el repositorio cuantizado no documenta el metodo empleado.

En cuanto al entrenamiento, esta ficha no dispone de informacion: el repositorio es una cuantizacion de terceros y no publica numero de tokens, composicion del corpus, ni si hubo fases de RLHF o DPO. La cuantizacion si esta documentada: conversion estatica K-quant mediante llama.cpp con el corpus de calibracion `bartowski_v6`, una mezcla de Bartowski `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, pensada para cubrir chat multi-turno, llamadas a herramientas, razonamiento matematico y codigo. Se usaron los parametros `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibracion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Llamadas a herramientas y funciones: la plantilla admite bloques `<tools>` y respuestas en formato `<tool_call>`, con salida en XML (`<function=...>`) o en JSON segun la variable `tool_call_format`.
- Uso en flujos de agente con encadenamiento de varias llamadas a herramientas y resumen de resultados intermedios, segun el prompt de sistema incluido en la plantilla.
- Modo razonamiento: la plantilla se describe como "Thinking-Ready" y declara compatibilidad con etiquetas think, aunque el repositorio no detalla su comportamiento.
- Atencion a contexto muy largo de hasta 524.288 tokens, adecuada para documentos extensos o historiales largos.
- Capacidades multilingues limitadas a ingles y chino.
- No soporta entrada multimodal: la propia plantilla emite un mensaje de aviso cuando recibe elementos de imagen, video o audio.

## Casos de uso

- Atencion al cliente automatizada: con 524.288 tokens de contexto, el modelo puede mantener conversaciones con historial extenso y documentacion de producto adjunta sin truncar, gestionando varios turnos mediante ChatML.
- Agentes con acceso a herramientas: el soporte nativo de `<tool_call>` en XML o JSON permite conectar el modelo a APIs internas, busqueda o bases de datos y encadenar varias llamadas antes de responder.
- Asistentes de analisis de documentos largos en ingles o chino: informes, contratos o expedientes que no caben en ventanas de 8K o 32K se pueden procesar integros, con latencia menor que la de un modelo mayor.
- Despliegue local en estaciones de trabajo: al caber en cuantizacion Q4_K_M o Q5_K_M en GPU de consumo, sirve para prototipos de asistentes de codigo y resumen sin coste de API.
- Generacion de codigo y explicaciones tecnicas asistidas: la calibracion incluyo instrucciones de codigo Python, lo que favorece respuestas razonables en tareas de programacion, aunque sin resultados de benchmark publicados en este repositorio.
- Razonamiento matematico y problemas de varios pasos: la inclusion de `openai/gsm8k` en la calibracion busca preservar la precision en cadenas de pensamiento aritmeticas.
- Integracion en aplicaciones de escritorio: los GGUF se cargan directamente en LM Studio, Jan, Open WebUI, Ollama y llama.cpp, lo que simplifica su empaquetado junto a interfaces locales.
- Evaluacion comparativa en entornos aislados: util para investigadores que necesiten medir calidad en inferencia local antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results` y menciona un corpus de calibracion, pero no presenta tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada solo para pesos: alrededor de 4,5 GB en Q8_0, 3,5 GB en Q6_K, 3,0 GB en Q5_K_M y 2,5 GB en Q4_K_M; con cache KV para 512K de contexto la memoria puede crecer de forma sustancial, aunque el repositorio no indica cuantas capas usan atencion global ni el tamano exacto del KV cache.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM puede cargar las cuantizaciones de 4 y 5 bits; para Q8_0 con contexto muy largo se recomienda 16 GB o mas (RTX 4070 Ti Super, RTX 4080, RTX 4090). En entornos de servidor, A100, H100 o L40S permiten lotes mayores y contextos extensos.
- Cabe en GPU de consumo: si, en tarjetas de 6 a 8 GB para Q4_K_M y Q5_K_M con contextos moderados; en Q8_0 encaja en cualquier tarjeta de 8 GB o superior si se limita el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de OpenAI. En transformers se puede cargar el modelo base, no los GGUF.
- Latencia y throughput: no disponible; el repositorio no publica mediciones. De forma esperable, un modelo denso de 4.17B en Q4_K_M da decenas de tokens por segundo en GPU de consumo, pero se trata de una estimacion no documentada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF | 4,17B | 524.288 | Apache 2.0 | GGUF en este repo | Idiomas en y zh; soporte tool calling en plantilla |
| Nanbeige/Nanbeige4.3-3B (base) | 4,17B | 524.288 | Apache 2.0 | Pesos originales en HF | Necesita `trust_remote_code` |
| Nanbeige/Nanbeige4.2-3B | no disponible | no disponible | no disponible | HF | Linea anterior del modelo |
| ggufvault/Nanbeige4.3-3B-i1-GGUF | 4,17B | 524.288 | Apache 2.0 | GGUF | Variantes iQuant con iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

No hay en la informacion disponible datos de rendimiento que permitan comparar calidad con alternativas de la misma categoria (modelos de 3-4B con soporte de agentes); la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el repositorio no publica evaluaciones de sesgo ni de toxicidad.
- Riesgo de alucinacion: no cuantificado por el autor. En tareas de agente con llamadas a herramientas conviene validar argumentos antes de ejecutar acciones externas.
- Cobertura idiomatica: la model card solo declara ingles y chino; el comportamiento en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribucion y modificacion, sujeto a los requisitos de la licencia, que incluyen conservar avisos y declaracion de cambios.
- Codigo personalizado: el modelo base requiere cargar codigo remoto con `trust_remote_code`, lo que implica revisar el codigo de la arquitectura antes de usarlo en produccion.
- Contexto largo: los 524.288 tokens son el maximo declarado; la calidad efectiva de recuperacion de informacion en contextos muy largos no esta documentada y el coste de memoria del KV cache puede limitar el despliegue real.
- Cuantizacion: el repositorio no ofrece curvas de degradacion por nivel de cuantizacion; Q4_K_M y Q5_K_M deben validarse contra la version de origen antes de usarse en tareas sensibles.
- Modo razonamiento: la plantilla se declara "Thinking-Ready" con etiquetas think, pero no hay guia sobre su activacion ni sobre resultados comparativos.
- Compatibilidad: los GGUF estan pensados para llama.cpp y derivados; cargarlos en transformers no esta soportado.
- Fecha del repositorio: creado el 13 de diciembre de 2026 y actualizado el 24 de diciembre de 2026; el modelo base puede recibir una version posterior que no este reflejada aqui.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Linea anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Variantes iQuant: https://huggingface.co/ggufvault/Nanbeige4.3-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion Bartowski: https://huggingface.co/bartowski
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de codigo Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
