# EndlessChasing/Mamb2_8B_Recall_SQ3.25

## Resumen

Mamb2_8B_Recall_SQ3.25 es un adaptador experimental publicado por el usuario EndlessChasing sobre el modelo base nvidia/mamba2-8b-3t-4k, un transformer de estado (state-space model) de 8.000 millones de parametros desarrollado por NVIDIA. No se trata de un checkpoint independiente: el repositorio distribuye un adaptador "Resurface", una tabla de calibracion, un runtime personalizado y la evidencia de evaluacion, mientras que los pesos del modelo base deben descargarse por separado desde NVIDIA y permanecen en FP16.

El objetivo tecnico del proyecto es la cuantizacion del estado recurrente (no de los pesos) a 3,25 bits por elemento, combinada con un adaptador entrenado para recuperar la capacidad de recall que se pierde al comprimir el estado. Segun la model card, el adaptador reduce la perplejidad en el split de test oficial de WikiText-2 de 8,11328914 a 7,77130287 (un 4,2151 % de mejora) y eleva la metrica sintetica de recall "normal MK" del 8,33 % al 70,57 % sobre 384 prompts.

Es relevante ahora porque explora una via poco habitual en la literatura de eficiencia: comprimir el estado recurrente de un SSM en lugar de los pesos, algo especialmente critico en modelos Mamba donde el estado crece con la longitud de contexto. El proyecto es de nicho, con 12 descargas y sin likes, y su licencia GPL-3.0 condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (state-space model) sobre nvidia/mamba2-8b-3t-4k; el adaptador Resurface se acopla al estado recurrente |
| Parametros totales | 8.000 millones (modelo base); el adaptador y la tabla de calibracion son adicionales y de tamano no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de evaluacion de hasta 2.048 tokens predichos; la longitud de contexto nativa del base no se detalla en la informacion disponible |
| Tipos de cuantizacion | estado recurrente empaquetado a 3,25 bits (codec StatePPLQuantV10 32/32/64); pesos del modelo en FP16 |
| Idiomas soportados | ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | adaptador y tabla en el repositorio (formato exacto no disponible); requiere runtime personalizado, no es un paquete `from_pretrained` de Transformers/PEFT |

## Arquitectura y entrenamiento

El modelo base es un Mamba2 de NVIDIA entrenado con 3 billones de tokens y contexto de 4.096 tokens (segun el identificador mamba2-8b-3t-4k). Mamba2 sustituye la atencion por un mecanismo de espacio de estados selectivo con estructura de matrices semiseparables, lo que da un coste lineal en la longitud de secuencia. Sobre ese base congelado, este repositorio aplica una cuantizacion del estado recurrente a 3,25 bits mediante el codec StatePPLQuantV10 con configuracion 32/32/64, que re-cuantiza el carry tras cada token y calcula en FP16 con logits en FP32.

El adaptador Resurface se entrena de forma especifica sobre el base ya cuantizado y congelado, con el proposito de compensar la perdida de informacion del estado comprimido. Segun la model card, el entrenamiento uso datos oficiales de TRAIN de WikiText-2, separados del test. No se documentan en la informacion disponible el numero de tokens de entrenamiento del adaptador, la composicion exacta del dataset ni si hubo RLHF o DPO. La evaluacion se realizo con el checkpoint fijado antes de medir el test, sin seleccion guiada por test, aunque el autor advierte que experimentos previos del proyecto (2.7B y E8/W5) si usaron texto de test de WT2, por lo que el test no es virgen para todo el proyecto.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre el base Mamba2-8B.
- Modelado de lenguaje con estado recurrente comprimido: mantiene calidad cercana al base sin adaptador y mejora la perplejidad con el adaptador activo.
- Recall de informacion en contexto: la metrica MK pasa de 32/384 a 271/384 con el adaptador, lo que indica mejor recuperacion de contenido previo en la ventana.
- Inferencia con estado persistente de bajo coste: 27,1797 MiB por secuencia a batch uno para estado y tablas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: cuantizacion de estado recurrente, adaptador de recall, runtime personalizado y auditoria CPU de la evaluacion.

## Casos de uso

- Investigacion en eficiencia de SSM: permite estudiar como afecta la compresion del estado recurrente a la perplejidad y al recall, comparando las dos ramas (con y sin adaptador) sobre el mismo base congelado.
- Despliegue con memoria de estado reducida: en escenarios de batch uno y secuencias largas, el estado comprimido de 27,1797 MiB por secuencia reduce la huella frente a un estado en FP16, util en entornos con VRAM ajustada.
- Evaluacion de tecnicas de recuperacion de recall: el adaptador sirve como referencia para medir cuanto recall se recupera tras cuantizar el estado, con protocolo reproducible y artefactos de auditoria.
- Reproduccion de resultados: los ficheros comparison.json, without_resurface.json, resurface.json y cpu_audit_v1.json permiten verificar cobertura de tokens, aritmetica de NLL/PPL y bindings de pesos sin recalcular logits en GPU.
- Prototipado de runtimes personalizados: el repositorio incluye runtime propio, util para integrar codecs de cuantizacion de estado en pipelines de inferencia no estandar.
- Analisis de degradacion por cuantizacion: comparar la rama sin adaptador (PPL 8,11328914) con la adaptada (7,77130287) ayuda a decidir si merece la pena el coste del adaptador en un producto concreto.
- Base para experimentos de memoria larga: aunque el contexto evaluado es de 2.048 tokens por ventana, el enfoque es aplicable a modelos de estado donde el coste de memoria crece con la secuencia.

## Benchmarks y rendimiento

| Configuracion | WikiText-2 test PPL | WikiText-2 validacion PPL | Normal MK | N=16 | N=64 |
|---|---:|---:|---:|---:|---:|
| S16 original (referencia archivada) | no disponible | 7,334322057221965 | 146/384 (38,02 %) | no disponible | no disponible |
| Q3.25 sin adaptador | 8,11328914 | 8,186186562837207 | 32/384 (8,33 %) | 30/192 | 2/192 |
| Q3.25 + Resurface | 7,77130287 | 7,855569605864836 | 271/384 (70,57 %) | 181/192 | 90/192 |
| Q3.25 tras retirar adaptador | no disponible | 8,186186562837207 | 32/384 (8,33 %) | 30/192 | 2/192 |

El test oficial cubre 300.963 objetivos next-token en 147 ventanas de reset, con la ultima ventana de 1.955 objetivos. El adaptador mejora la PPL agrupada un 4,2151 % en test y un 4,0387 % en validacion, y el cambio en MK tiene un intervalo bootstrap del 95 % de [+57,2917, +67,1875] puntos porcentuales, con 242 mejoras pareadas y tres regresiones. La PPL de validacion con adaptador sigue siendo un 7,11 % superior a la referencia S16 archivada, que no se reejecuto en este experimento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 8B en FP16 requiere del orden de 16 GB solo para pesos, mas el estado comprimido de 27,1797 MiB por secuencia a batch uno.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del base, cabria esperar A100, H100 o RTX 4090, pero no se confirma.
- Cabe en GPU consumer: no confirmado; depende del runtime personalizado y del soporte de Mamba2 en la pila elegida.
- Opciones de despliegue: runtime personalizado incluido en el repositorio; no es compatible con `from_pretrained` de Transformers/PEFT. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion se realizo en FP16 con logits FP32 y re-cuantizacion del carry tras cada token, lo que anade coste por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 test | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Mamb2_8B_Recall_SQ3.25 (con adaptador) | 8B + adaptador | ventanas de 2.048 tokens evaluadas | 7,77130287 | GPL-3.0 | adaptador en HF, base aparte |
| nvidia/mamba2-8b-3t-4k (base sin cuantizar) | 8B | 4.096 tokens (segun identificador) | no disponible | no disponible | Hugging Face |
| Mamb2_8B_Recall (adaptador original) | 8B + adaptador | no disponible | no disponible | no disponible | Hugging Face |

La comparacion con modelos de atencion de 7-8B (Llama, Mistral, Qwen) no resulta directa: la PPL de WikiText-2 no es comparable entre tokenizadores distintos, y no se aportan resultados de MMLU, HumanEval ni GSM8K. La referencia interna mas util es la S16 archivada, con PPL de validacion 7,3343 frente a 7,8556 del adaptador actual.

## Limitaciones y advertencias

- No es un checkpoint autonomo: requiere descargar nvidia/mamba2-8b-3t-4k por separado y usar el runtime personalizado; no funciona con `from_pretrained` estandar.
- La cuantizacion a 3,25 bits afecta al estado recurrente, no a los pesos; los pesos siguen en FP16, por lo que el ahorro de memoria es parcial.
- Solo soporta ingles segun la model card.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden impedir su integracion en productos propietarios; revisar con asesoria legal antes de uso comercial.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la metrica MK mide recall, no veracidad.
- El test de WikiText-2 no es virgen para todo el proyecto, ya que experimentos previos usaron texto de test; la contaminacion por preentrenamiento del modelo base y la duplicacion entre splits no se han auditado.
- La evaluacion MK historica no se reejecuto para la actualizacion de test; los resultados de recall y de PPL provienen de mediciones distintas.
- La PPL con adaptador sigue un 7,11 % por encima de la referencia S16, por lo que la compresion no es gratuita en calidad.
- Proyecto de muy baja adopcion (12 descargas, 0 likes) y sin resultados de benchmarks estandar de razonamiento o codigo.
- El estado persistente de 27,1797 MiB por secuencia se mide a batch uno; el comportamiento a batch mayor no se documenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EndlessChasing/Mamb2_8B_Recall_SQ3.25
- Modelo base: https://huggingface.co/nvidia/mamba2-8b-3t-4k
- Adaptador original de la familia: https://huggingface.co/EndlessChasing/Mamb2_8B_Recall
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
- Comparacion de evaluacion: evaluation/wt2_test_v1/comparison.json (en el repositorio del modelo)
- Rama sin adaptador: evaluation/wt2_test_v1/without_resurface.json (en el repositorio del modelo)
- Rama con adaptador: evaluation/wt2_test_v1/resurface.json (en el repositorio del modelo)
- Auditoria CPU: evaluation/wt2_test_v1/cpu_audit_v1.json (en el repositorio del modelo)
- Guia de reproduccion: evaluation/wt2_test_v1/README.md (en el repositorio del modelo)
- Protocolo de test congelado: docs/SQ325_V11_WT2_TEST_V1_PROTOCOL.md (en el repositorio del modelo)
- Inventario de evidencias: evaluation/wt2_test_v1/inventory.json (en el repositorio del modelo)
