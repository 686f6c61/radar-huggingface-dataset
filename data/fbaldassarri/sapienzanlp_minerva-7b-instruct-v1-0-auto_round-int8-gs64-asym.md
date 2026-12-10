# fbaldassarri/sapienzanlp_Minerva-7B-instruct-v1.0-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe `fbaldassarri/sapienzanlp_Minerva-7B-instruct-v1.0-auto_round-int8-gs64-asym`, una cuantizacion INT8 del modelo `sapienzanlp/Minerva-7B-instruct-v1.0`, un modelo de lenguaje causal de tipo instruct/chat orientado principalmente al italiano y al ingles. La cuantizacion la ha realizado el usuario fbaldassarri mediante Intel AutoRound (algoritmo SignRound, WoQ) en su version 0.16.1, con 8 bits, tamano de grupo 64 y cuantizacion asimetrica. El objetivo es reducir el peso y el coste de inferencia del modelo original manteniendo la calidad, y habilitar su ejecucion en hardware Intel: CPU, iGPU Arc (via intel-extension-for-pytorch) y NPU AI Boost de la serie Core Ultra (via OpenVINO).

El modelo base es de arquitectura Mistral, con licencia Apache 2.0 y soporte declarado de italiano e ingles. La model card no detalla el numero de parametros del modelo original ni su longitud de contexto, y los datos de safetensors del repositorio cuantizado indican 2.301.366.272 parametros totales, una cifra que no cuadra con la denominacion "7B" del modelo base y que conviene verificar antes de usarlo en produccion.

Es relevante ahora porque ofrece una via practica de desplegar un modelo instruct en espanol de hardware de consumo y aceleradores Intel sin GPU dedicada, aunque la informacion publicada sobre calidad, benchmarks y contexto es muy limitada y el repositorio tiene un uso muy bajo (32 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parametros totales | 2.301.366.272 (segun safetensors del repo cuantizado); el modelo base se denomina "7B", discrepancia no aclarada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8, weights-only (WoQ), group size 64, asimetrica, metodo SignRound (AutoRound) |
| Idiomas soportados | italiano (it), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo Mistral, segun el campo `model_type` de la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; la model card del repositorio cuantizado no los detalla.

La innovacion tecnica de esta version es la cuantizacion: se aplico Intel AutoRound 0.16.1 con 8 bits, group size 64, esquema asimetrico y optimizacion SignSGD durante 200 iteraciones sobre 128 muestras de calibracion de 512 tokens, con batch de 4, partiendo de pesos en bfloat16 y calibrando en CPU. El proceso completo duro 24.210,9 segundos (unas 403,5 minutos). La telemetria de reconstruccion por bloque reporta una mejora media del factor 1,65 frente al redondeo simple (round-to-nearest), con el peor bloque en el indice 31 y una mejora de 1,19 en ese bloque. Los valores de perdida reportados son 0,0, lo que sugiere un fallo de registro en la telemetria y limita su utilidad como indicador de calidad.

## Capacidades

- Generacion de texto conversacional en italiano e ingles mediante plantilla de chat integrada (modelo instruct).
- Razonamiento y respuesta a instrucciones de proposito general, segun la naturaleza del modelo base.
- Inferencia en CPU Intel, iGPU Arc y NPU AI Boost de Core Ultra, gracias a la cuantizacion INT8 y a las rutas intel-extension-for-pytorch y OpenVINO.
- Compatibilidad con la libreria transformers y con text-generation-inference (tag declarado).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; es un modelo exclusivamente de texto.
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional en italiano para atencion al cliente: el modelo puede gestionar dialogos multi-turno mediante su plantilla de chat; la ventana de contexto no esta documentada, por lo que habria que medirla antes de fijar politicas de truncado.
- Despliegue en portatiles y equipos de sobremesa con CPU Intel: la cuantizacion INT8 permite ejecutar el modelo sin GPU dedicada, lo que encaja en entornos de desarrollo y pruebas locales.
- Inferencia en dispositivos con NPU Intel Core Ultra: la ruta OpenVINO permite aprovechar la NPU AI Boost para reducir consumo energetico en aplicaciones de escritorio.
- Generacion de borradores y resumenes de documentos en italiano e ingles dentro de herramientas ofimaticas, siempre con revision humana por el riesgo de alucinacion.
- Prototipado de chatbots y asistentes de soporte tecnico en entornos con hardware Intel, usando transformers y la plantilla de chat del modelo.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye la receta de replicacion completa (auto-round-pipeline), util para reproducir el proceso y medir el impacto de INT8 frente al modelo en bfloat16.
- Filtrado y clasificacion de texto en pipelines de datos en italiano, como paso previo a modelos mayores, aprovechando el menor coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de reconstruccion por bloque de AutoRound, no metricas de calidad (MMLU, HumanEval, GSM8K u otras), y los valores de perdida reportados son 0,0, por lo que no permiten extraer conclusiones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de ~7B en INT8 se puede estimar en torno a 7-8 GB de memoria para los pesos, mas overhead de activaciones y cache KV; la cifra exacta depende del contexto.
- GPU recomendadas: no especificadas por el autor. El modelo esta orientado a CPU Intel, iGPU Arc y NPU Core Ultra; para GPU dedicada no hay recomendacion publicada.
- Cabe en GPU de consumo: probablemente si, en GPUs con 8-12 GB de VRAM, aunque no esta verificado por el autor.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado), intel-extension-for-pytorch (CPU/iGPU), OpenVINO (NPU). Compatibilidad con vLLM, llama.cpp u Ollama no esta confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Minerva-7B-instruct INT8) | 2.301.366.272 segun safetensors; base "7B" | no disponible | Apache 2.0 | Hugging Face, 32 descargas | Cuantizacion INT8 para hardware Intel |
| sapienzanlp/Minerva-7B-instruct-v1.0 (base) | "7B" segun denominacion | no disponible | Apache 2.0 | Hugging Face | Modelo original en bfloat16; referencia de calidad |
| Mistral-7B-Instruct | ~7.000 millones | 32.768 tokens (segun Mistral) | Apache 2.0 | Hugging Face | Alternativa generalista en ingles; contexto y benchmarks publicos |

La comparacion con otros modelos de la misma categoria no esta documentada en la informacion disponible; los datos de Mistral-7B-Instruct se incluyen solo como referencia de categoria y deben verificarse en su model card oficial.

## Limitaciones y advertencias

- Idiomas limitados a italiano e ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- La cuantizacion INT8 puede degradar la calidad respecto al modelo en bfloat16; no se aportan metricas que lo midan y la telemetria de perdida reportada es 0,0, lo que impide validarla.
- Discrepancia entre la denominacion "7B" del modelo base y los 2.301.366.272 parametros de safetensors del repositorio cuantizado; conviene verificar el modelo real antes de dimensionar hardware.
- La model card del modelo base no esta incluida en la informacion proporcionada; se desconocen sesgos, datos de entrenamiento y limitaciones declaradas por el autor original.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias ni evaluaciones de calidad.
- El repositorio tiene un uso muy bajo (32 descargas, 0 likes) y la fecha de creacion indicada es futura (2026-12-06), lo que sugiere datos inconsistentes en el registro.
- La receta de replicacion apunta a un dominio externo (git.epicdynamic.com) no verificado; conviene tratarlo con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/sapienzanlp_Minerva-7B-instruct-v1.0-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/sapienzanlp/Minerva-7B-instruct-v1.0
- Intel AutoRound: https://github.com/intel/auto-round
- Receta de replicacion (auto-round-pipeline): https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
