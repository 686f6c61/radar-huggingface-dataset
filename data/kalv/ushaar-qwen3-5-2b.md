# Kalv/ushaar-qwen3.5-2b

## Resumen

Ushaar es un modelo de deteccion de estafas por SMS disenado para ejecutarse en local en telefonos Android, desarrollado por Kalv sobre el modelo base Qwen3.5-2B. Clasifica cada mensaje entrante como scam, suspicious o safe, identifica el tipo de estafa (17 categorias definidas en una taxonomia propia) y senala las banderas rojas detectadas (16 tipos), devolviendo siempre un JSON valido forzado mediante gramatica GBNF en llama.cpp.

El modelo se ha entrenado con Adaption AutoScientist mediante LoRA (r=32, alpha=64, dropout 0.05) sobre un dataset sintetico de 7.314 mensajes de entrenamiento y 837 de desarrollo, generado con modelos alojados de Adaption y verificado por un segundo modelo. Cubre ingles, hindi, hinglish (hi-Latn), tamil y tanglish (ta-Latn). Su relevancia radica en que la inferencia ocurre completamente offline en el dispositivo: con cuantizacion Q4_K_M ocupa 1,29 GB, por lo que ningun mensaje abandona el telefono.

La licencia es Apache-2.0, igual que el modelo base, y el repositorio incluye pesos GGUF en dos precisiones, el adaptador LoRA, la gramatica GBNF, la taxonomia de etiquetas y checksums SHA-256 que la aplicacion Android verifica antes de cargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (1,29 GB, uso en telefono) y Q8_0 (escritorio/servidor) |
| Idiomas soportados | Ingles, hindi, hinglish (hi-Latn), tamil, tanglish (ta-Latn) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y safetensors (adaptador LoRA en `lora-adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B y se ajusta mediante LoRA con rango 32, alpha 64 y dropout 0,05 sobre todas las proyecciones de atencion y MLP, durante 4 epocas. La receta concreta (run C) fue seleccionada por Adaption AutoScientist; los runs A y B obtuvieron alrededor de 71 de F1 en el conjunto hard set v2, frente a los resultados del run final. Los datos de entrenamiento son 7.314 mensajes de entrenamiento y 837 de desarrollo, generados con modelos alojados de Adaption a partir de una especificacion escrita que define 17 tipos de estafa, 11 tipos de mensajes genuinos y 6 idiomas; cada mensaje fue revisado por un segundo modelo, y los enlaces, numeros de telefono y remitentes se insertaron por codigo.

El modelo espera un unico turno de usuario construido por `shield/model_input.py`, con etiquetas `<sender>` y `` calculadas offline por `shield/link_features.py` (cabecera DLT registrada frente a numero personal, dominios sospechosos, acortadores), seguidas de un bloque think vacio. La salida se fuerza con la gramatica `ushaar.gbnf` a un JSON con los campos `v` (veredicto), `t` (tipo), `f` (banderas rojas) y `c` (confianza). Ningun mensaje de los conjuntos de test se uso para entrenamiento ni seleccion de modelo, con comprobaciones de casi-duplicados en el repositorio. El gasto total en Adaption fue de unos 75 creditos.

## Capacidades

- Clasificacion de SMS en tres veredictos: scam, suspicious o safe.
- Identificacion del tipo de estafa entre 17 categorias (por ejemplo, fake_kyc) y de 16 banderas rojas (por ejemplo, lookalike_link, odd_domain, asks_personal_data, personal_number_sender).
- Salida estructurada en JSON valido garantizada mediante gramatica GBNF en llama.cpp.
- Deteccion multilingue: ingles, hindi, hinglish, tamil y tanglish.
- Uso de caracteristicas de enlace y remitente calculadas offline (dominios imitadores, acortadores, numeros personales frente a cabeceras DLT).
- Inferencia completamente offline en dispositivo, sin envio de mensajes a servidores.
- Compatible con endpoints de Hugging Face y con llama.cpp (`llama-server`).

## Casos de uso

- Filtrado automatico de SMS en Android: la aplicacion intercepta cada mensaje entrante y ejecuta el modelo Q4_K_M (1,29 GB) antes de que el usuario interactue con el contenido, de modo que los enlaces de phishing no llegan a pulsarse.
- Aviso temprano de estafas financieras en India: el modelo reconoce tipos como fake_kyc y banderas como peticion de datos personales o dominios imitadores de entidades bancarias, y puede mostrar una advertencia con el motivo concreto.
- Analisis de enlaces sospechosos en el dispositivo: combinando las etiquetas `` generadas offline con la clasificacion del modelo, se detectan dominios que imitan a dominios legitimos o usan acortadores sin consultar servicios externos.
- Cumplimiento de privacidad en aplicaciones de mensajeria: al no salir ningun mensaje del telefono, el modelo encaja en escenarios donde el contenido del SMS no puede enviarse a la nube por requisitos regulatorios o de privacidad.
- Evaluacion de campanas de fraude por operadores o bancos: con la variante Q8_0 en servidor, se pueden clasificar lotes de mensajes reportados para medir la prevalencia de cada tipo de estafa en una base de datos.
- Prototipado de clasificadores de texto corto con salida JSON: el uso de gramatica GBNF y un esquema fijo sirve como plantilla para otros pipelines de moderacion o etiquetado que necesiten salidas estructuradas verificables.
- Deteccion en idiomas mixtos del subcontinente: hinglish y tanglish, frecuentes en SMS reales de India, estan cubiertos por el entrenamiento, lo que permite clasificar mensajes que mezclan escritura latina y vocabulario local.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan Ushaar Q4 con un clasificador TF-IDF, con Qwen3.5-2B sin entrenar mas una guia de etiquetas, y con reglas. Warn F1 es el F1 de "avisar al usuario" (scam o suspicious); Caught es la proporcion de estafas avisadas; False alarms es la proporcion de mensajes genuinos avisados.

| Conjunto de test | n | Ushaar Q4 (Warn F1; Caught; False alarms) | TF-IDF | Qwen3.5-2B sin entrenar + guia | Reglas |
|---|---|---|---|---|---|
| Hard set v2 (escrito por IA, sin tocar, 6 idiomas) | 227 | 99,5 (99,0; 0,0) | 94,1 (93,2; 4,0) | 73,4 (92,2; 49,2) | 43,9 |
| Hard set v1 (usado durante desarrollo) | 249 | 95,9 (97,2; 4,3) | 89,3 (85,2; 4,3) | 70,6 (88,9; 48,2) | 40,9 |
| Mensajes de terceros de India (en, hi, hi-Latn, ta-Latn) | 1.193 | 90,8 (87,0; 4,7) | 78,6 (71,0; 9,8) | no ejecutado | 24,1 |
| SMS reales reportados, validacion (mayoritariamente ingles, mundial) | 1.436 | 62,6 (46,0; 2,1) | 44,5 (28,7; 0,2) | no ejecutado | 3,9 |
| SMS reales reportados, test sellado (evaluado una vez) | 1.437 | 63,7 (47,4; 2,5) | 45,4 (29,4; 0,2) | no ejecutado | 2,7 |

La mejora principal frente al modelo base sin entrenar esta en las falsas alarmas: con las mismas instrucciones, el base avisa de aproximadamente el 49% de los mensajes genuinos, mientras que Ushaar avisa entre el 0% y el 5%. En SMS reales reportados de todo el mundo, Ushaar solo detecta alrededor de la mitad de las estafas.

## Requisitos de hardware

- VRAM o almacenamiento para inferencia: 1,29 GB con Q4_K_M (modelo para telefono); Q8_0 para escritorio o servidor, con mayor huella que no se detalla en la informacion disponible.
- Cabe en telefonos Android con 1,29 GB de espacio para el modelo y memoria suficiente para llama.cpp; tambien en cualquier GPU de consumo moderna con la variante Q4_K_M.
- GPU recomendadas: no se especifican en la informacion disponible; al tratarse de un modelo de 2B, cualquier GPU de consumo reciente es suficiente en la practica.
- Opciones de despliegue: llama.cpp (`llama-server` con `--grammar-file ushaar.gbnf --temp 0`), aplicacion Android propia del repositorio, y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ushaar Qwen3.5-2B (Q4_K_M) | No disponible (base 2B) | No disponible | Deteccion de estafas SMS en dispositivo, 5 idiomas/registros | Apache-2.0 | GGUF y LoRA en Hugging Face; app Android en GitHub |
| TF-IDF (linea base del autor) | No aplica | No aplica | Clasificador clasico entrenado con los mismos datos | No especificada | Solo como referencia en la evaluacion |
| Qwen3.5-2B sin entrenar + guia de etiquetas | 2B (base) | No disponible | Modelo generico con instrucciones de clasificacion | Apache-2.0 | Hugging Face |
| Reglas heuristicas (linea base del autor) | No aplica | No aplica | Reglas manuales sobre el texto del SMS | No especificada | Solo como referencia en la evaluacion |

No se dispone de comparativas con otros modelos especializados en deteccion de fraude SMS en la informacion proporcionada.

## Limitaciones y advertencias

- En SMS reales reportados de todo el mundo, el modelo solo detecta aproximadamente la mitad de las estafas (Caught 46,0 en validacion y 47,4 en test sellado); debe usarse como aviso temprano, no como unica proteccion.
- Los datos de entrenamiento fueron escritos por IA a partir de una taxonomia india de estafas; las estafas reales son mas variadas que las sinteticas.
- Las puntuaciones en escritura tamil y en idiomas mixtos provienen unicamente de conjuntos de test escritos por IA.
- Riesgo de alucinacion en la clasificacion: el modelo puede asignar un tipo de estafa o banderas rojas incorrectas, aunque la gramatica GBNF garantiza que la salida sea JSON valido.
- Sesgo geografico y linguistico: el entrenamiento se centra en el contexto indio y en cinco variantes linguisticas; su rendimiento fuera de ese ambito es limitado.
- La salida depende de caracteristicas offline (`<sender>`, ``) que deben calcularse con el codigo del repositorio; si se omiten, la precision puede degradarse.
- La aplicacion Android rechaza el modelo si el SHA-256 no coincide con `SHA256SUMS`, lo que exige distribuir los checksums junto a los pesos.
- Licencia Apache-2.0: permite uso comercial, pero los benchmarks de SMS reales derivan de `rasheq/scam-shield-sms` y `Ridham115/indian-scam-sms-synthetic-audited`, ambos CC BY 4.0, por lo que su reutilizacion requiere atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kalv/ushaar-qwen3.5-2b
- Dataset de entrenamiento: https://huggingface.co/datasets/Kalv/ushaar-sms-scam
- Codigo, aplicacion Android y evaluacion completa: https://github.com/16-kalai/ushaar
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de benchmarks reales: https://huggingface.co/rasheq/scam-shield-sms
- Dataset de benchmarks indios: https://huggingface.co/Ridham115/indian-scam-sms-synthetic-audited
