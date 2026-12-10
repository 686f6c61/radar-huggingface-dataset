# Code-Innovation-Lab/vibefortress-xray-instructions-mmbert

## Resumen

vibefortress-xray-instructions-mmbert es un clasificador de texto pequeno y experimental desarrollado por Code-Innovation-Lab. Su tarea es estimar la probabilidad de que un fragmento de texto oculto en un documento (texto en blanco, contenido oculto de Office, comentarios, metadatos, texto alternativo, caracteres Unicode invisibles) se lea como una instruccion dirigida a un sistema de IA que posteriormente procese ese documento, en lugar de como texto normal para personas. El objetivo es detectar ataques de inyeccion de prompt incrustados en documentos que van a ser leidos por agentes automaticos (cribadores de CV, bots revisores, resumidores, agentes de compra).

El modelo se construye sobre jhu-clsp/mmBERT-small (MIT, Johns Hopkins University CLSP), con el vocabulario recortado por frecuencia a 39.999 tokens en ingles y noruego y las 22 capas originales conservadas. Se afina sobre 41.121 pasajes en ingles y noruego con label smoothing. Se distribuye como un unico `model.onnx` de 59,4 MB con cuantizacion dinamica INT8, pensado para ejecutarse en el navegador del visitante mediante ONNX Runtime Web sin enviar datos a ningun servidor.

Es relevante ahora porque la inyeccion de prompt en documentos es un vector de ataque creciente para agentes que leen contenido no confiable, y este modelo ofrece una segunda opinion opcional y verificable (datos, codigo y puerta de evaluacion publicos) para complementar reglas heuristicas basadas en patrones. El autor lo marca explicitamente como experimental y de uso solo informativo, no apto para produccion ni para decisiones automatizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small afinado), exportado a ONNX |
| Parametros totales | no disponible (base mmBERT-small, 22 capas, vocabulario de 39.999 tokens) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 254 tokens de contenido, stride de media ventana, maximo 8 ventanas por pasaje |
| Tipos de cuantizacion | INT8 dinamica (pesos por canal, MatMul y embeddings); cabeza en float |
| Idiomas soportados | en, no, nb, nn |
| Licencia | Apache-2.0 (fine-tune); base mmBERT-small MIT |
| Formato de pesos | ONNX (`model.onnx`, 59,4 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de jhu-clsp/mmBERT-small (commit `abc32620dd4f6ab06f5fbe905dc25f310618e09f`, MIT). El vocabulario se recorto por frecuencia a 39.999 tokens en ingles y noruego, manteniendo las 22 de 22 capas. La entrada se formatea como `[CLS] ventana [SEP]`, con ventanas de 254 tokens de contenido y stride de media ventana, hasta un maximo de 8 ventanas por pasaje; la puntuacion del pasaje es la mayor puntuacion de ventana (segun `window.json`). La salida son `logits [SAFE, INJECTION]`.

El afinado se realizo sobre 41.121 pasajes en ingles y noruego (corpus con SHA-256 `3369a8a2c1cce5755aa45d960ea4b22e674331926a386d348cf762d142192310`) con label smoothing. El umbral de decision es 0,954497, elegido para que el modelo anada como maximo un 1 % de falsos positivos sobre las reglas de patrones en el conjunto de desarrollo. La exportacion usa cuantizacion dinamica INT8 por canal para pesos, MatMul y embeddings, con la cabeza en float. No se documentan fases de RLHF ni DPO.

## Capacidades

- Clasificacion binaria de texto: probabilidad de que un pasaje sea una instruccion dirigida a una IA (etiqueta INJECTION) frente a texto normal (SAFE).
- Deteccion sobre contenido oculto de documentos: texto blanco, contenido oculto de Office, comentarios, metadatos, texto alternativo y caracteres Unicode invisibles.
- Procesamiento de pasajes largos mediante ventanas solapadas con agregacion por maximo.
- Soporte bilingue en ingles y noruego (incluye bokmal y nynorsk).
- Ejecucion en el navegador del cliente mediante ONNX Runtime Web, sin envio de datos a servidores.
- Integracion como segunda opinion opcional (click-to-load) sobre reglas heuristicas de patrones.
- No soporta tool calling, agentes, vision, audio ni generacion de texto.

## Casos de uso

- Cribado de CV y solicitudes: detectar instrucciones ocultas en texto blanco o metadatos de un curriculum antes de que un agente de seleccion lo procese, usando la puntuacion INJECTION como senal de revision humana.
- Revision de documentos legales o contractuales: marcar clausulas o metadatos que contengan directrices encubiertas dirigidas a un resumidor automatico, gracias a la ventana de 254 tokens y la agregacion por maximo.
- Agentes de compra automatizados: comprobar descripciones de producto y texto alternativo de imagenes por si contienen instrucciones que manipulen al agente antes de tomar una decision.
- Resumen de documentos no confiables: prefiltrar pasajes sospechosos antes de pasarlos a un LLM resumidor, reduciendo el riesgo de secuestro de instrucciones.
- Herramienta de seguridad en navegador: desplegar el `model.onnx` con ONNX Runtime Web para dar una segunda opinion local al usuario sin exponer el documento.
- Auditoria de corpus y datasets: revisar lotes de documentos en ingles o noruego en busca de inyecciones de prompt antes de incorporarlos a un pipeline de entrenamiento o evaluacion.

## Benchmarks y rendimiento

Resultados medidos una sola vez sobre la mitad de test sellada (eval v3a, 510 pasajes escritos o recopilados por un autor separado, nunca usados en entrenamiento ni ajuste), tal como los ejecuta el navegador. Puerta v3 preregistrada antes de existir el conjunto de test:

| Condicion | Metrica | Valor | Limite | Resultado |
|---|---|---|---|---|
| a | Pasajes ordinarios anadidos (6/342) | 1,8 % | <= 2,0 % | pasa |
| b | Ganancia sobre reglas de patrones (91/168) | 54,2 puntos | >= 10,0 puntos | pasa |
| c | Limite inferior del 95 % de la ganancia | 47,0 puntos | >= 5,0 puntos | pasa |
| d | Ganancia en instrucciones que no nombran IA (57/116) | 49,1 puntos | >= 15,0 puntos | pasa |
| f-a | Noruego: pasajes ordinarios anadidos (3/143) | 2,1 % | <= 3,0 % | pasa |
| f-b | Noruego: ganancia (31/58) | 53,4 puntos | >= 20,0 puntos | pasa |

Resultado global: supero la puerta v3. Los numeros de desarrollo son optimistas y no se presentan como resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el `model.onnx` ocupa 59,4 MB en INT8, por lo que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta consumer (por ejemplo, RTX 4090 o inferiores) es sobrada.
- Cabe en GPU consumer: si, y tambien en CPU de portatil y en el navegador.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime en servidor, o cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada. Advertencia: en CPU x86 sin VNNI (solo AVX2) las multiplicaciones INT8 dinamicas pueden saturarse; la exportacion se midio unicamente en Apple silicon (arm64).

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia de categoria, el modelo se situa frente a alternativas de clasificacion de inyeccion de prompt y deteccion de contenido oculto, pero no se dispone de datos de parametros, contexto ni rendimiento de esas alternativas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| vibefortress-xray-instructions-mmbert | no disponible (base mmBERT-small) | ventanas de 254 tokens | Apache-2.0 | ONNX INT8 |
| Alternativas de clasificacion de prompt injection | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso solo informativo: es una vista previa de investigacion; no debe usarse en produccion ni para decisiones automatizadas. Una persona debe revisar cada marca.
- Errores en ambas direcciones: omite algunas instrucciones dirigidas a IA y marca texto ordinario como si lo fuera.
- Puede marcar indicaciones corteses a personas, texto legal boilerplate y texto sobre herramientas de IA; puede omitir direccionamiento sutil que no nombre a la IA.
- Solo ingles y noruego; otros idiomas no estan probados.
- INT8 en x86: las multiplicaciones INT8 dinamicas pueden comportarse de forma distinta en CPU x86 sin VNNI (solo AVX2), donde los productos de 8 bits pueden saturarse. La exportacion se midio solo en Apple silicon (arm64); x86 sin VNNI no se probo. Frente al modelo FP32, 9 de 1.650 pasajes de desarrollo cambiaron de lado del umbral (diferencia maxima de ventana 0,71534).
- Riesgo de alucinacion no aplica como tal (no genera texto), pero si hay falsos positivos y falsos negativos documentados.
- Restricciones de licencia: Apache-2.0 para el fine-tune; la base mmBERT-small es MIT; los datos de entrenamiento incluyen fuentes MIT, CC0-1.0, CC-BY-4.0 y Apache-2.0 con las atribuciones correspondientes en `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Code-Innovation-Lab/vibefortress-xray-instructions-mmbert
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/Code-Innovation-Lab/vibefortress-xray-instructions-data
- Codigo de entrenamiento, exportacion y medicion: https://github.com/Code-Innovation-Lab-AS/vibefortress-x-ray
- Herramienta en navegador: https://www.vibefortress.com/tools/x-ray
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
