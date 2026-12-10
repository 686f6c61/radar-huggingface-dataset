# FJ-Martinez/LFM2.5-24B-A2B-VortiaxFlow-GGUF

## Resumen

LFM2.5-24B-A2B-VortiaxFlow-GGUF es un empaquetado especializado del modelo LFM2.5-24B-A2B de Liquid AI, preparado por FJ-Martinez para su uso con Vortiax Flow, un fork de llama.cpp que implementa streaming de expertos MoE desde el SSD del dispositivo. El objetivo es ejecutar un modelo MoE de aproximadamente 24.000 millones de parametros totales (unos 2.000 millones activos) en un iPhone de forma totalmente offline, superando la limitacion de memoria que iOS impone a las aplicaciones. Segun la model card, alcanza unos 58 tokens por segundo en un iPhone 18 Pro Max con 12 GB de RAM.

El modelo base emplea una arquitectura hibrida de 40 capas: 30 de convolucion corta y 10 de atencion, con las capas 0-1 densas y el resto MoE con 64 expertos y 4 activos por token (sin experto compartido). El repositorio no re-cuantiza los pesos: parte de la cuantizacion Unsloth Dynamic UD-IQ2_XXS, reordena los tensores (residentes primero, expertos enrutados al final) y anade tres predictores aprendidos que anticipan que expertos se necesitaran en las capas siguientes para precargarlos desde el SSD.

La relevancia de esta ficha es doble: por un lado ilustra una tecnica emergente de despliegue on-device para modelos MoE de gran tamano; por otro, es un artefacto muy especifico que requiere un motor propietario aun no publicado (Vortiax Flow) y la app Zion, tambien sin lanzar. No es compatible con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (30 capas de convolucion corta + 10 de atencion; capas 0-1 densas, resto MoE con 64 expertos) |
| Parametros totales | 23.999.899.792 (~24B) |
| Parametros activos | ~2B (4 expertos activos de 64, sin experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Unsloth Dynamic UD-IQ2_XXS (sin re-cuantizar); routers almacenados en bf16 con valores identicos al F32 original |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (fichero `LFM2.5-24B-A2B-UD-IQ2_XXS-VortiaxFlow.gguf`, 7,50 GB); predictores tambien en VPR1 f16 y safetensors F16 |

## Arquitectura y entrenamiento

La arquitectura del modelo base LFM2.5-24B-A2B combina capas de convolucion corta y de atencion en un esquema hibrido, con mezcla de expertos en la mayoria de las capas. Cada capa MoE dispone de 64 expertos enrutados de los que se activan 4 por token, lo que reduce el coste computacional por token a unos 2.000 millones de parametros efectivos. Esta modificacion de FJ-Martinez no altera los valores de los pesos: reordena los tensores para que los residentes queden al principio y los expertos enrutados al final, y convierte los routers de F32 a bf16 sin perdida de valor. Ademas incorpora tres predictores aprendidos almacenados como tensores `I8` (`vx.pred.n1`, `vx.pred.n2`, `vx.pred.n3`), de aproximadamente 9 MiB cada uno, que estiman los expertos de las capas siguiente, segunda y tercera a partir de la capa actual. Segun la model card, se entrenaron sobre 100 conversaciones trazadas con la plantilla de chat y el muestreo de la app, y el predictor de capa siguiente acierta el 86,7 % de los top-4 frente al 82,2 % de reutilizar el router.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de este empaquetado es el streaming de expertos desde SSD con precarga guiada por predictores: el telefono mantiene unos 0,5 GB de pesos residentes en memoria de GPU y una cache de unos 5,1 GB de expertos (50 de los 64 por capa); el resto se lee bajo demanda del almacenamiento. El motor afirma producir la misma salida token a token que la ruta de streaming simple.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base LFM2.5-24B-A2B, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card esta traducida a varios idiomas pero no declara idiomas soportados por el modelo.
- Capacidad especial: ejecucion on-device en iPhone totalmente offline con streaming de expertos MoE desde SSD y precarga mediante predictores aprendidos.
- Sin modo thinking, vision ni audio documentados en la informacion disponible.

## Casos de uso

- Asistente personal offline en iPhone: el modelo puede mantener conversaciones privadas sin conexion a red, manteniendo los pesos residentes en GPU y leyendo expertos del SSD, lo que resulta adecuado para escenarios de privacidad estricta.
- Prototipado de asistentes on-device para desarrolladores iOS: sirve para evaluar el rendimiento de un MoE de ~24B en hardware movil antes de decidir una arquitectura de producto.
- Investigacion sobre streaming de expertos MoE: los predictores publicados por separado (`predictors/`) permiten estudiar, reutilizar o reentrenar el mecanismo de precarga en otros modelos MoE.
- Demostraciones de inferencia local sin servidor: util para presentar capacidades de generacion de texto en dispositivos sin infraestructura cloud, con latencias de primera respuesta de 0,34 s para prompts de 46 tokens.
- Evaluacion de cuantizaciones agresivas en produccion: permite medir la perdida de calidad de UD-IQ2_XXS frente al modelo completo en tareas conversacionales reales.
- Pruebas de concepto de asistentes con memoria limitada: el esquema de cache de 50 de 64 expertos por capa sirve como referencia para disenar sistemas con presupuesto de VRAM/RAM ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de velocidad medidas en un iPhone 18 Pro Max (12 GB, A20 Pro) el 2026-12-10, con decodificacion greedy y generacion medida sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Time to first token | Generacion |
|---|---|---|---|
| 46 tokens | 135 tok/s | 0,34 s | 58,1 tok/s |
| 658 tokens | 446 tok/s | 1,47 s | 58,4 tok/s |
| 2.058 tokens | 623 tok/s | 3,31 s | 57,7 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: unos 0,5 GB de pesos residentes en memoria de GPU mas una cache de expertos de unos 5,1 GB (50 de 64 expertos por capa); el resto de los 7,50 GB del fichero permanece en SSD y se lee bajo demanda.
- GPU recomendadas: no aplica en el sentido tradicional; el unico entorno validado en la informacion disponible es un iPhone 18 Pro Max (12 GB, A20 Pro). Para escritorio o servidor, la model card remite al GGUF original de Unsloth.
- Cabe en GPU de consumo: no disponible; el formato esta disenado para memoria unificada de movil, no para GPUs de escritorio.
- Opciones de despliegue: exclusivamente Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD). llama.cpp estandar no lo soporta porque los tensores `vx.pred.*` no forman parte de la arquitectura `lfm2moe`. El motor Vortiax Flow y la app Zion no se han publicado aun.
- Latencia y throughput: prefill de 135 a 623 tok/s segun longitud del prompt; primera respuesta entre 0,34 s y 3,31 s; generacion estable en torno a 58 tok/s en el dispositivo medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-24B-A2B-VortiaxFlow-GGUF (este) | ~24B totales / ~2B activos | no disponible | LFM Open License v1.0 | Requiere Vortiax Flow (no publicado) |
| LFM2.5-24B-A2B (LiquidAI, original) | ~24B totales / ~2B activos | no disponible | LFM Open License v1.0 | Pesos completos en Hugging Face |
| LFM2.5-24B-A2B-GGUF (Unsloth) | ~24B totales / ~2B activos | no disponible | LFM Open License v1.0 | GGUF para llama.cpp en escritorio/servidor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion UD-IQ2_XXS es agresiva en bits bajos, por lo que cabe esperar perdida de calidad frente al modelo en precision completa.
- La velocidad depende de la longitud del prompt, los ajustes de muestreo y la temperatura del telefono; conversaciones largas seguidas rinden menos que un dispositivo frio.
- Requiere Vortiax Flow; no funciona con llama.cpp estandar ni con las herramientas habituales de despliegue (vLLM, Ollama, TGI) segun la informacion disponible.
- El motor Vortiax Flow y la app Zion no se han publicado, lo que limita la reproducibilidad practica del resultado.
- No se declaran idiomas soportados ni sesgos conocidos; el riesgo de alucinacion se hereda del modelo base y no se cuantifica.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial que deben revisarse en el fichero `LICENSE` antes de llevarlo a produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FJ-Martinez/LFM2.5-24B-A2B-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Cuantizacion original de Unsloth: https://huggingface.co/unsloth/LFM2.5-24B-A2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
