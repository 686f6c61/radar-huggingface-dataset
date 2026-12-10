# FJ-Martinez/Kolibri-1.1-VortiaxFlow-GGUF

## Resumen

Kolibri 1.1 Vortiax Flow GGUF es un empaquetado del modelo Bienenelfe 1.1 de Aleph Alpha, un transformer de mezcla de expertos (MoE) de 75.100 millones de parametros totales con aproximadamente 3.500 millones activos por token. El autor del repositorio, FJ-Martinez, ha reordenado los tensores de la cuantizacion original IQ2_XXS GSQ-RCO de 2.00 bits por peso y ha anadido un predictor de expertos entrenado, sin recuantizar los pesos, para que el modelo pueda ejecutarse en un iPhone mediante Vortiax Flow, un fork de llama.cpp que transmite los expertos desde el SSD del telefono.

El objetivo es claro: ejecutar un modelo de 75B completamente offline en un dispositivo con 12 GB de RAM, tres veces por encima de la memoria que iOS concede a una aplicacion. El modelo base es de Aleph Alpha (Alemania) y esta publicado bajo licencia Apache 2.0, con soporte de aleman e ingles. La relevancia actual radica en la demostracion practica de streaming de expertos MoE desde almacenamiento secundario con prediccion anticipada, una tecnica que reduce la dependencia de VRAM y abre la puerta a inferencia de modelos grandes en hardware de consumo.

El repositorio incluye el GGUF de 18,94 GB, los ficheros del predictor en formatos VPR1 y safetensors, y documenta mediciones reales de velocidad en un iPhone 18 Pro Max. La arquitectura del modelo base tiene 50 capas, de las cuales las dos primeras son densas y las 48 restantes MoE, con 384 expertos por capa, 6 activos mas uno compartido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (50 capas: 0-1 densas, 2-49 MoE; 384 expertos, 6 activos + 1 compartido) |
| Parametros totales | 75.205.071.320 (75,1B) |
| Parametros activos | ~3,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS GSQ-RCO a 2.00 bpw (unica incluida en el repo) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (18,94 GB); predictor tambien en VPR1 f16 y safetensors F16 |

## Arquitectura y entrenamiento

El modelo base Bienenelfe 1.1 de Aleph Alpha es un transformer de mezcla de expertos con 50 capas, donde las capas 0 y 1 son densas y las capas 2 a 49 contienen 384 expertos enrutados con 6 activos por token mas un experto compartido. Los pesos del router se almacenan originalmente en F32, pero en este empaquetado se guardan como bf16 con valores identicos, ya que son exactamente representables en ese formato. La cuantizacion IQ2_XXS GSQ-RCO de 2.00 bpw procede de Aleph Alpha y no ha sido modificada: los tensores solo se han reordenado, colocando primero los residentes y al final los expertos enrutados (`*_exps`).

La innovacion principal de este repositorio es el predictor de expertos `vx.pred.n1` (88 MB dentro del GGUF), un modelo ridge por capa que adivina que expertos usara la siguiente capa para poder leerlos del SSD antes de que la GPU los solicite. Se entreno sobre 100 conversaciones de chat trazadas en este mismo modelo con la plantilla y el muestreo de la aplicacion. Alcanza una tasa de acierto top-6 del 85,2 % de media, frente al 72,2 % de reutilizar el router; en la transicion de la ultima capa densa a la primera MoE sube al 80,6 % frente al 53,8 %. En el iPhone supuso una mejora de generacion de aproximadamente el 2 % y una reduccion del 12 % en lecturas de SSD. El predictor se aplica tomando la entrada FFN de la capa anterior, normalizando con RMSNorm y `ffn_norm`, calculando logits, sumando el sesgo del router de la capa destino y tomando los 6 expertos con mayor puntuacion para prefetch. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento y generacion de texto en aleman e ingles.
- Ejecucion completamente offline en dispositivo, sin llamadas a servicios externos.
- Streaming de expertos MoE desde SSD con prediccion anticipada de expertos por capa.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.
- El modelo base es un MoE de proposito general, pero las capacidades especificas mas alla de la generacion de texto no estan detalladas en la model card.

## Casos de uso

- Asistente personal privado en iPhone: el modelo se ejecuta integramente en el dispositivo con Vortiax Flow, manteniendo las conversaciones fuera de la nube. Es el escenario real para el que se construyo, ya que la aplicacion Zion lo utiliza como motor.
- Conversacion multi-turno offline: con un prefill de 251 tok/s y 29,7 tok/s de generacion tras un prompt de 2.702 tokens, es viable mantener sesiones de chat largas sin conexion.
- Procesamiento de texto sensible en entornos sin red: al no requerir conectividad, encaja en escenarios de confidencialidad donde no se permite enviar datos a servidores externos.
- Demostracion e investigacion de streaming de expertos MoE: sirve como referencia reproducible para estudiar el impacto del prefetch de expertos en latencia y lecturas de disco.
- Evaluacion de cuantizaciones de 2 bits en produccion: permite medir la perdida de calidad de IQ2_XXS GSQ-RCO frente al modelo completo en tareas reales de conversacion.
- Prototipado de asistentes en aleman e ingles en hardware movil: el soporte bilingue del modelo base permite construir interfaces conversacionales para ambos idiomas sin infraestructura de servidor.
- Integracion en pipelines de investigacion sobre inferencia en el borde: el predictor publicado por separado en `predictors/` permite reutilizar la tecnica con otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad en un iPhone 18 Pro Max (12 GB, A20 Pro), con decodificacion greedy y generacion medida sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Time to first token | Generacion |
|---|---|---|---|
| 56 tokens | 93 tok/s | 0,6 s | 32,0 tok/s |
| 860 tokens | 251 tok/s | 3,4 s | 30,1 tok/s |
| 2.702 tokens | 251 tok/s | 10,8 s | 29,7 tok/s |

En memoria, el telefono mantiene aproximadamente 1,9 GB de pesos residentes y una cache de unos 4,7 GB de expertos; el resto (unos 12 GB de los 17 GB) permanece en el SSD y se lee bajo demanda.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo completo en IQ2_XXS ocupa 18,94 GB en disco; en el iPhone se mantienen ~1,9 GB residentes mas ~4,7 GB de cache de expertos, con ~12 GB en SSD.
- GPU recomendadas: no se documentan para escritorio o servidor; el empaquetado esta pensado para Vortiax Flow en iOS.
- Cabe en GPU de consumo: no hay datos; en el iPhone 18 Pro Max (12 GB) funciona gracias al streaming desde SSD, no por caber en memoria.
- Opciones de despliegue: Vortiax Flow (obligatorio, fork de llama.cpp). llama.cpp estandar no esta soportado porque los tensores del predictor no forman parte de la arquitectura. Para escritorio o servidor se recomienda el GGUF original de Aleph Alpha.
- Latencia y throughput: prefill de 93-251 tok/s y generacion de 29,7-32,0 tok/s en iPhone 18 Pro Max; el TTFT varia de 0,6 s a 10,8 s segun la longitud del prompt.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos comparables de la misma categoria (MoE de ~75B con cuantizacion de 2 bits para dispositivo) ni resultados de benchmarks que permitan una comparacion rigurosa. El unico punto de referencia citado es el GGUF original de Aleph Alpha (mismo modelo, sin reordenacion ni predictor, no compatible con Vortiax Flow).

## Limitaciones y advertencias

- La cuantizacion de 2 bits pierde calidad respecto al modelo en precision completa; no se cuantifica el grado de perdida en la informacion disponible.
- Solo soporta aleman e ingles; no hay soporte multilingue adicional documentado.
- Requiere Vortiax Flow: no funciona en llama.cpp estandar ni en otras herramientas habituales (vLLM, Ollama, TGI) sin adaptacion.
- El motor Vortiax Flow y la aplicacion Zion no se han publicado todavia; el repositorio promete enlazarlos cuando esten disponibles.
- La velocidad depende de la longitud del prompt, los ajustes de muestreo y la temperatura del telefono; conversaciones largas seguidas rinden menos que un dispositivo frio.
- Riesgo de alucinacion: no se documenta en la model card, pero es inherente a los modelos generativos de este tamano y cuantizacion.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del predictor, cuyos ficheros se declaran obra propia del autor.
- El rendimiento medido corresponde a un unico dispositivo (iPhone 18 Pro Max); no hay datos para otros telefonos ni para escritorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/Kolibri-1.1-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- GGUF original de Aleph Alpha: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
