# kindlingai/glm-5.4-dflash2-exlr8-k4

## Resumen

GLM-5.4 DFlash2 Drafter (EXLR8 K4) es un modelo borrador (drafter) de decodificación especulativa derivado de zai-org/GLM-5.4 y publicado por Kindling AI. No es un modelo generativo autonomo: se utiliza junto al modelo objetivo GLM-5.4 para proponer tokens candidatos que el objetivo verifica a vocabulario completo, acelerando la generacion sin alterar la distribucion de salida.

La contribucion principal es la cuantizacion EXLR8 K4 (trellis, mediante `pmcgx`) aplicada al drafter DFlash2 y alineada con los pesos objetivo de GLM-5.4 tambien cuantizados en EXLR8, empaquetados para el servidor de inferencia Tessera. El resultado ocupa 1,225 GB en disco frente a los 3,84 GB del drafter BF16 de origen (un 68,1 % menos) y ahorra 101 MB por GPU en configuraciones TP=4 respecto al drafter INT4 por defecto.

Es relevante porque reduce la huella del drafter sin sacrificar rendimiento: en pruebas ABBA de 4 arranques sobre 4x NVIDIA DGX Spark con TP=4, el modelo mejora el throughput extremo a extremo un 2,99 % (C=4 determinista) y un 3,01 % (C=8) respecto al drafter INT4 predeterminado. La arquitectura, el numero de parametros, la longitud de contexto y los idiomas del drafter no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DFlash2 con taps sobre 5 capas del objetivo ([82, 88, 94, 100, 106]) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXLR8 K4 (trellis, `pmcgx`); el drafter BF16 de origen ocupa 3,84 GB |
| Idiomas soportados | no disponible |
| Licencia | other (GLM-5.4 License, incluida en `LICENSE`) |
| Formato de pesos | safetensors (5 archivos dense + 1 vocab) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa DFlash2, con arquitectura de transformer y pesos en 5 capas dense mas una proyeccion de vocabulario. La configuracion (`config.json`, 2.028 bytes) define los taps del objetivo en las capas 82, 88, 94, 100 y 106 de GLM-5.4, de modo que el drafter consume estados intermedios del modelo objetivo para proponer tokens. El drafter BF16 de origen se entreno con la libreria vLLM Speculators; sobre esa inicializacion, Kindling AI aplica la cuantizacion trellis EXLR8 K4 y alinea los pesos con los taps y logits del objetivo GLM-5.4 tambien cuantizado en EXLR8.

La verificacion se realiza siempre contra el modelo objetivo GLM-5.4 a vocabulario completo, por lo que la cuantizacion del drafter no compromete la distribucion de salida. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se mencionan innovaciones adicionales aparte de la propia decodificacion especulativa DFlash2 y la cuantizacion trellis.

## Capacidades

- Generacion especulativa de tokens candidatos para acelerar la inferencia del objetivo GLM-5.4.
- Verificacion sin perdida a vocabulario completo contra el modelo objetivo.
- Alineacion directa con los taps y logits de GLM-5.4 cuantizado en EXLR8.
- Empaquetado para el servidor de inferencia Tessera.
- Compatible con configuraciones tensor-parallel (TP=4 probado).
- No es un modelo autonomo: no debe usarse para generacion directa sin el objetivo.
- Capacidades de tool calling, agentes, vision, audio o multilingues: no disponibles (dependen del modelo objetivo GLM-5.4).
- Verificacion de integridad mediante `SHA256SUMS`.

## Casos de uso

- Inferencia de baja latencia sobre GLM-5.4: desplegar el drafter junto al objetivo EXLR8 para reducir el tiempo por token en generacion interactiva, aprovechando la mejora del 2,99 % en throughput con C=4 determinista.
- Servicios con tensor-parallel TP=4: usar la version EXLR8 K4 en lugar del drafter INT4 para liberar 101 MB por GPU y mejorar el rendimiento extremo a extremo un 3,01 % a C=8.
- Despliegues con presupuesto de memoria ajustado: el drafter ocupa 1,225 GB en disco frente a 3,84 GB en BF16, lo que facilita su inclusion en nodos con memoria limitada.
- Pipelines de generacion determinista: con C=4 determinista y verificacion a vocabulario completo, es adecuado para tareas donde se requiere reproducibilidad de la salida.
- Evaluacion de infraestructura de decodificacion especulativa: sirve como punto de referencia para comparar configuraciones de drafter (BF16, INT4, EXLR8 K4) en nodos como 4x DGX Spark.
- Integracion en Tessera: el empaquetado ya esta preparado para este servidor, lo que simplifica el despliegue en entornos que ya lo utilizan con GLM-5.4 cuantizado.

## Benchmarks y rendimiento

| Metrica | EXLR8 K4 | Drafter INT4 por defecto |
|---|---|---|
| Throughput extremo a extremo, C=4 determinista | +2,99 % (referencia) | linea base |
| Throughput extremo a extremo, C=8 | +3,01 % (referencia) | linea base |
| Tamano en disco | 1,225 GB | no disponible |
| Ahorro por GPU (TP=4) | 101 MB | linea base |

Las cifras proceden de pruebas ABBA de 4 arranques sobre 4x NVIDIA DGX Spark con TP=4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El drafter requiere el modelo objetivo GLM-5.4 en ejecucion; la VRAM total depende del objetivo, no solo del drafter (1,225 GB en disco).
- Configuracion de referencia probada: 4x NVIDIA DGX Spark con TP=4.
- No se indica si cabe en GPU consumer ni en que modelos concretos.
- Opciones de despliegue: Tessera (empaquetado especifico) y entornos vLLM con soporte de especulacion; no se confirman otras rutas como llama.cpp, Ollama o TGI.
- Latencia y throughput: incremento del 2,99 % (C=4) y 3,01 % (C=8) frente al drafter INT4 en TP=4; no se proporcionan valores absolutos.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Cuantizacion | Licencia | Rendimiento relativo | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 DFlash2 EXLR8 K4 (este) | 1,225 GB | EXLR8 K4 trellis | other (GLM-5.4 License) | +2,99 % C=4 / +3,01 % C=8 vs INT4 | Hugging Face, 0 descargas |
| GLM-5.4 DFlash2 BF16 | 3,84 GB | BF16 | GLM-5.4 License | no disponible frente a INT4 | inicializacion upstream |
| Drafter INT4 por defecto | no disponible | INT4 | no disponible | linea base | no disponible |

No se dispone de datos de otros drafters compatibles con GLM-5.4 en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo especulativo: no puede usarse de forma autonoma y requiere GLM-5.4 como objetivo.
- Licencia "other" (GLM-5.4 License): existen restricciones especificas que deben revisarse en el archivo `LICENSE` antes de uso comercial.
- La cuantizacion trellis EXLR8 K4 solo es valida con el objetivo GLM-5.4 alineado en EXLR8; no se garantiza compatibilidad con otros pesos de GLM-5.4.
- Las metricas de rendimiento proceden de un unico entorno (4x DGX Spark, TP=4, ABBA) y no se han replicado en otras configuraciones.
- No hay informacion sobre longitud de contexto, idiomas, sesgos o riesgo de alucinacion del drafter; estas propiedades dependen del objetivo GLM-5.4.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que la validacion comunitaria es nula.
- Se recomienda ejecutar `sha256sum -c SHA256SUMS` tras la descarga para verificar la integridad.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/glm-5.4-dflash2-exlr8-k4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Kindling AI: https://huggingface.co/kindlingai
