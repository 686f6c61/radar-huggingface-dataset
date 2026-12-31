# bha6kar/Qwen3.5-0.8B-finance-decision

## Resumen

Qwen3.5-0.8B-finance-decision es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario bha6kar. Su proposito es convertir el modelo base en un clasificador de decisiones tipadas para cuatro flujos financieros concretos: transacciones con tarjeta, facturas de proveedor, notas de gastos y actualizaciones de resultados (earnings). En lugar de generar texto libre, el modelo responde con una letra que identifica una opcion dentro de una lista fija, y la prediccion se lee como una distribucion de probabilidad sobre esas opciones.

La relevancia del proyecto reside en el enfoque de calibracion: el adaptador se entrena con etiquetas suaves (soft labels) obtenidas de tres pasadas de anotacion independientes, de modo que la distribucion objetivo conserva el desacuerdo entre anotadores. Sobre un conjunto de test de 400 registros y 1.600 preguntas, el adaptador eleva la exactitud por pregunta del 45,5% del modelo base al 81,7%, reduce el error de calibracion esperado (ECE) de 0,096 a 0,026 y baja la perdida suave de 1,085 a 0,498.

El modelo se entrena en Apple Silicon con MLX y se distribuye como adaptador LoRA en formato MLX, con licencia Apache 2.0 y soporte exclusivo de ingles. El autor lo presenta explicitamente como una demostracion de modelos de decision pequenos y calibrados, no como base para decisiones financieras reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, con capas gated delta) con adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (modelo base de 0,8B; el adaptador LoRA usa rango 16 en 16 capas) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 para el modelo base (mlx-community/Qwen3.5-0.8B-bf16); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador LoRA en formato MLX (libreria mlx) |
| Tamano del repositorio | 0,0 GB (solo adaptador, sin pesos base) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer de la familia Qwen3.5 que incorpora capas gated delta. El autor senala que estas capas se entrenan mediante una ruta por token, por lo que en MLX resulta mucho mas rapido entrenar con batch 1 y acumulacion de gradiente que con lotes mayores; ademas, una tasa de aprendizaje de 1e-4 con ese tamano de lote degrada el resultado por debajo del modelo base (34,4% de exactitud).

Los datos son sinteticos. Un modelo profesor (gpt-6-luna) genero 2.000 registros variados repartidos entre los cuatro flujos; cada registro recibio tres pasadas de anotacion independientes que se agruparon en etiquetas suaves con un suavizado de 0,02. El reparto es de 1.600 registros para entrenamiento (con un 10% reservado para validacion) y 400 para test. El objetivo de entrenamiento es entropia cruzada sobre etiquetas suaves aplicada a la distribucion del siguiente token restringida a las letras de las opciones. La configuracion LoRA es rango 16, escala 20 y 16 capas, con tasa de aprendizaje 2e-5, 2 epocas, batch 1 y acumulacion de gradiente 8, conservando la mejor epoca segun la perdida de validacion.

## Capacidades

- Clasificacion de decisiones tipadas sobre registros financieros: devuelve una letra correspondiente a una opcion de una lista fija y expone la probabilidad de cada opcion mediante softmax sobre los logits de las letras.
- Flujos cubiertos: transacciones con tarjeta (categoria, riesgo de fraude, necesidad de revision, accion), facturas de proveedor (sospecha de duplicado, riesgo de cambio de banco, ruta de aprobacion, urgencia), notas de gastos (categoria, conformidad con politica, accion, riesgo) y actualizaciones de resultados (sentimiento, guidance, materialidad de partidas no recurrentes, riesgo de credito).
- Calibracion de probabilidades: ECE de 0,026 en el conjunto de test local y 0,016 en el despliegue en Microsoft Foundry.
- Generacion de texto habilitada por el modelo base, aunque el uso previsto es la lectura de probabilidades, no el muestreo.
- Soporte de plantilla de chat con el parametro enable_thinking desactivado en el ejemplo de uso.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Revision de transacciones con tarjeta: el modelo clasifica cada operacion en categoria, riesgo de fraude y necesidad de revision humana. Su calibracion (ECE 0,026) permite fijar umbrales de probabilidad para derivar solo los casos dudosos a un analista, en lugar de aplicar una regla binaria.
- Enrutado de facturas de proveedor: dada una factura con importe, referencia de pedido y estado de los datos bancarios, devuelve la ruta de aprobacion (auto_approve, budget_holder, finance_manager, reject) y una senal de riesgo por cambio de banco, util para priorizar colas de revision.
- Triage de notas de gastos: clasifica el gasto y evalua si cumple la politica de la empresa antes de pasar a un sistema de reembolso, reduciendo el volumen de revision manual.
- Analisis de actualizaciones de resultados: extrae sentimiento, cambios en guidance y materialidad de partidas no recurrentes de comunicados financieros, como primer filtro para un analista.
- Modelo de demostracion para investigacion en calibracion: el codigo, los datos y los resultados estan publicados, por lo que sirve como referencia reproducible para estudiar entrenamiento con etiquetas suaves en modelos pequenos.
- Despliegue en infraestructura gestionada: el autor lo registro en Microsoft Foundry con pesos propios sobre una A100 80GB y obtuvo 0,17 s de mediana por peticion sobre 1.600 preguntas, lo que ilustra un patron de servicio de baja latencia para clasificacion.

## Benchmarks y rendimiento

Conjunto de test reservado de 400 registros y 1.600 preguntas. ECE es el error de calibracion esperado en 10 bins.

| Modelo | Exactitud por pregunta | Exactitud por registro completo | ECE | Perdida suave |
|---|---|---|---|---|
| Qwen3.5-0.8B base | 45,5% | 2,0% | 0,096 | 1,085 |
| Este adaptador | 81,7% | 47,8% | 0,026 | 0,498 |
| Phi-4-mini-instruct (3,8B) afinado igual | 81,6% | 49,8% | 0,028 | 0,500 |

Desglose por flujo del adaptador: transacciones con tarjeta 87,3%, facturas de proveedor 77,3%, notas de gastos 82,3%, actualizaciones de resultados 80,0%.

Despliegue en Microsoft Foundry (adaptador fusionado con los pesos base, una A100 80GB, 1.600 preguntas): 81,6% de exactitud por pregunta (81,7% en local), 47,3% de exactitud por registro completo, ECE de 0,016 y mediana de 0,17 s por peticion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0,8B parametros; en bf16 ocupa aproximadamente 1,6 GB de pesos, mas el adaptador LoRA (rango 16 en 16 capas) y la memoria de activaciones y cache KV. El autor no publica una cifra de VRAM.
- GPU recomendadas: el ejemplo de despliegue en produccion uso una A100 80GB en Microsoft Foundry, aunque es un sobredimensionamiento evidente para un modelo de 0,8B. Cualquier GPU consumer moderna con al menos 4 GB de VRAM libre deberia ser suficiente.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 o Apple Silicon con memoria unificada, aunque el autor no publica mediciones en esos equipos.
- Opciones de despliegue: el ejemplo oficial usa la libreria mlx_lm con el adaptador cargado mediante adapter_path, sobre mlx-community/Qwen3.5-0.8B-bf16. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI; el adaptador esta en formato MLX, por lo que requeriria conversion para otros motores.
- Latencia y throughput: mediana de 0,17 s por peticion en la A100 80GB del despliegue en Foundry. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud por pregunta | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-finance-decision | Base 0,8B + LoRA r16 | No disponible | 81,7% | 0,026 | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.5-0.8B base | 0,8B | No disponible | 45,5% | 0,096 | Apache 2.0 | Hugging Face |
| Phi-4-mini-finance-decision | Base 3,8B + LoRA | No disponible | 81,6% | 0,028 | No disponible | Hugging Face |
| mrm8488/Qwen3.5-0.8B-ft-decision-8k | Base 0,8B | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparacion relevante es con Phi-4-mini afinado de la misma forma: con casi cinco veces menos parametros, el adaptador sobre Qwen3.5-0.8B iguala la exactitud por pregunta (81,7% frente a 81,6%) y obtiene un ECE ligeramente mejor (0,026 frente a 0,028), aunque queda por detras en exactitud por registro completo (47,8% frente a 49,8%). El proyecto se inspira en mrm8488/Qwen3.5-0.8B-ft-decision-8k, del que toma la idea del modelo de decision tipada, pero con datos, flujos y codigo de entrenamiento propios.

## Limitaciones y advertencias

- Los datos y las etiquetas son sinteticos y estan escritos desde una perspectiva del Reino Unido (importes en GBP, referencia de pedido, datos bancarios). El modelo no se ha probado con transacciones, facturas ni notas de gastos reales.
- El autor advierte explicitamente de que el modelo es una demostracion de modelos pequenos de decision calibrados y no debe usarse como base para decisiones financieras, de fraude o de credito reales.
- Riesgo de alucinacion: aunque la tarea restringe la salida a letras de una lista de opciones, el modelo no valida la coherencia de la probabilidad con el registro; la exactitud por registro completo es del 47,8%, lo que indica que encadenar varias respuestas empeora notablemente el resultado.
- Solo soporta ingles; no hay evaluacion en otros idiomas.
- La distribucion se limita al adaptador en formato MLX; no se proporcionan pesos fusionados ni conversiones a GGUF u otros formatos en la informacion disponible.
- No hay datos publicados sobre sesgos, toxicidad, contexto maximo ni comportamiento fuera de los cuatro flujos previstos.
- Licencia Apache 2.0, permisiva para uso comercial, pero las advertencias del autor sobre el caracter sintetico de los datos y la ausencia de validacion con datos reales siguen aplicando.

## Enlaces

- Hugging Face: https://huggingface.co/bha6kar/Qwen3.5-0.8B-finance-decision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version bf16 para MLX: mlx-community/Qwen3.5-0.8B-bf16
- Repositorio de codigo, datos y resultados: https://github.com/th3jarvis/finance-slm-foundry
- Configuracion de opciones por pregunta: https://github.com/th3jarvis/finance-slm-foundry/blob/main/config/decision.yaml
- Modelo comparable Phi-4-mini afinado igual: https://huggingface.co/bha6kar/Phi-4-mini-finance-decision
- Modelo que inspiro el enfoque: https://huggingface.co/mrm8488/Qwen3.5-0.8B-ft-decision-8k
- MLX: https://github.com/ml-explore/mlx
