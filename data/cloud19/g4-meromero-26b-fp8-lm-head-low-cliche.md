# cloud19/G4-MeroMero-26B-FP8-lm-head-low-cliche

## Resumen

G4-MeroMero-26B-FP8-lm-head-low-cliche es un parche de capa de salida (`lm_head.weight`) para el modelo de rol en ruso cloud19/G4-MeroMero-26B-FP8-Dynamic-Uncensored, publicado por el usuario cloud19. No es un modelo completo: el repositorio contiene unicamente una matriz BF16 de forma `[262144, 2816]` (1 476 395 136 bytes) y un script de construccion (`build_variant.py`) que la inyecta en el checkpoint base y desactiva `tie_word_embeddings`.

El objetivo concreto es reducir la aparicion de frases hechas de rol en ruso sin tocar el cuerpo del modelo. Segun la evaluacion del autor, la frecuencia de frases de plantilla baja de 1,198 a 0,392 por cada 100 palabras y el porcentaje de respuestas que contienen al menos una cae del 28,9 % al 12,6 %, con una entropia ligeramente mayor (1,329 a 1,489) y sin degradar la precision top-1 en texto retenido (0,4514 a 0,4546).

Es relevante para quienes despliegan el base en produccion con vLLM y quieren mitigar la repetitividad estilistica sin reentrenar el modelo ni cambiar el resto de pesos. El acoplamiento es estricto: solo funciona con la revision `acc321c8f45140107b119b760eb6a2394bafca3e` del base y con su cuantizacion FP8 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa de salida (`lm_head`) sobre transformer; el cuerpo no se modifica |
| Parametros totales | No disponible para el modelo completo; la capa contiene 262144 x 2816 = 738 197 504 elementos en BF16 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El base se sirve en FP8 con `compressed-tensors`; la capa de salida es BF16 |
| Idiomas soportados | Ruso (entrenado y evaluado solo en ruso) |
| Licencia | other (se aplican los terminos del modelo base) |
| Formato de pesos | safetensors (`lm_head.safetensors`, 1,48 GB; `model.safetensors` resultante de 28,64 GB) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base; solo documenta el componente que sustituye. La capa `lm_head.weight` es un tensor BF16 de forma `[262144, 2816]`, lo que implica un vocabulario de 262 144 tokens y un ancho de representacion de 2816 en la ultima capa oculta. El script de construccion copia `model.safetensors` del base, sobrescribe los bytes de `lm_head.weight`, fija `tie_word_embeddings` a `false` en `config.json` y verifica el SHA-256 tanto de la cabeza como del fichero resultante; si alguno no coincide, aborta con codigo 1 sin dejar directorio de salida. Requiere unos 29 GB libres adicionales al checkpoint base y admite `--base`, `--copy` y `--dry-run`.

El entrenamiento se hizo exclusivamente sobre la propia capa, usando estados ocultos extraidos del base FP8. La funcion de perdida combina entropia cruzada sobre prosa y dialogo en ruso, divergencia KL respecto a la cabeza original en texto neutro y codigo, y una penalizacion L2 hacia los pesos originales. Ademas se aplica una penalizacion adicional al primer token de 36 familias de frases de plantilla identificadas en las propias respuestas del base, y se mantienen cerca del original los tokens de fin de turno, asterisco, salto de linea, comilla, guion, fin de frase y coma. El desplazamiento final de pesos es del 0,6 % en norma L2 relativa.

## Capacidades

- Generacion de texto y dialogo de rol en ruso, heredada del modelo base sin cambios en el cuerpo.
- Reduccion de frases hechas: de 1,198 a 0,392 por 100 palabras y de 28,9 % a 12,6 % de respuestas afectadas.
- Menor tasa de respuestas cortadas por limite de longitud: del 9,7 % al 6,1 %.
- Preservacion del comportamiento en texto neutro y codigo: KL de 7,5e-4 y coincidencia top-1 del 98,97 % en 69 064 posiciones.
- Mejora ligera de la prediccion de tokens en ruso: entropia cruzada de 3,510 a 3,275 y top-5 del 0,6608 al 0,6683.
- No soporta tool calling, vision, audio ni modos de razonamiento extendido de forma documentada.
- No modifica el comportamiento de seguridad: el base es uncensored y el filtrado corre a cargo del operador.

## Casos de uso

- Despliegue de chat de rol en ruso con vLLM: sustituir la cabeza en el checkpoint base y servir con `--dtype bfloat16 --quantization compressed-tensors --trust-remote-code`, obteniendo dialogos con menor densidad de muletillas sin cambiar el resto del pipeline.
- Evaluacion A/B de estilo en producto: comparar respuestas del base frente a la variante en pruebas por pares, como hizo el autor con 13 540 elecciones, para medir si la reduccion de cliches mejora la percepcion.
- Generacion de dialogos largos con personajes: al reducirse el porcentaje de respuestas truncadas (9,7 % a 6,1 %) las conversaciones multi-turno cortan menos frases a mitad.
- Pipeline de datos sinteticos en ruso: la capa produce menos plantillas repetidas, lo que reduce la duplicacion en corpus generados para entrenamiento posterior.
- Sistemas de rol con personajes y escenarios nuevos: la evaluacion del autor uso 90 chats con personajes y escenas no vistas en entrenamiento, 720 respuestas por modelo, con temperatura 1,5, min-p 0,15 y penalizacion de repeticion 1,06.
- Ajuste de estilos conversacionales sin reentrenar: cambiar solo la distribucion de salida permite adaptar el tono con un coste de construccion de 29 GB de disco y sin rehacer el ajuste del modelo completo.
- Servicio donde se quiera mayor diversidad lexica: la entropia sube de 1,329 a 1,489, util si el producto penaliza el autocompletado repetitivo.

## Benchmarks y rendimiento

Chats generados: 90 conversaciones con personajes y escenas no usadas en entrenamiento, 720 respuestas por modelo, ruso, temperatura 1,5, min-p 0,15, penalizacion de repeticion 1,06.

| Metrica | Base | Esta cabeza | Diferencia, intervalo 95 % |
|---|---|---|---|
| Frases de plantilla por 100 palabras | 1,198 | 0,392 | −0,916 … −0,704 |
| Respuestas con frase de plantilla, % | 28,9 | 12,6 | −20,4 … −12,2 |
| Palabras por respuesta | 107,8 | 105,2 | −7,4 … +1,9 |
| Respuestas cortadas por limite de longitud, % | 9,7 | 6,1 | −7,8 … +0,3 |
| Palabras malformadas por 1000 | 0,000 | 0,026 | 0,000 … +0,066 |

Texto retenido (367 959 posiciones en ruso):

| Metrica | Base | Esta cabeza |
|---|---|---|
| Precision top-1, ruso | 0,4514 | 0,4546 |
| Precision top-5, ruso | 0,6608 | 0,6683 |
| Entropia cruzada, ruso | 3,510 | 3,275 |
| Entropia, ruso | 1,329 | 1,489 |

Prueba por pares con usuarios reales:

| Segunda respuesta de | Elecciones | Segunda respuesta elegida |
|---|---|---|
| Esta cabeza | 13 540 | 51,3 % |
| Modelo base (control) | 3 398 | 50,1 % |

La diferencia de 1,2 puntos queda dentro del ruido (z ≈ 1,2) y la comparacion no es limpia porque la variante llevaba una penalizacion extra de muestreo contra el eco del usuario y respondia en 2,6 s frente a 10,2 s. El resultado debe leerse como "no peor que el base".

## Requisitos de hardware

- Casa con una RTX 4090 de 24 GB: el checkpoint resultante de 28,64 GB no cabe entero, ni siquiera el base FP8 en torno a 29 GB; hace falta descarga de capas en CPU o GPU de mayor capacidad.
- A100 40 GB u H100 80 GB: permiten cargar el checkpoint completo en BF16 (28,64 GB de pesos) con holgura para cache KV, aunque la longitud de contexto no esta documentada.
- Espacio en disco: unos 29 GB adicionales al checkpoint base durante la construccion de la variante.
- Despliegue: servido con vLLM 0.31.0 y 0.36.0 mediante `vllm serve ./variant --dtype bfloat16 --quantization compressed-tensors --trust-remote-code`.
- Latencia observada en produccion: 2,6 s por respuesta para la variante frente a 10,2 s del base, diferencia atribuida a configuración de servicio y no solo a la cabeza.
- Formatos GGUF, llama.cpp, Ollama o TGI: no documentados para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-26B-FP8-lm-head-low-cliche | Cabeza de 738 M sobre un base de 26B (nomenclatura del autor) | No disponible | 0,392 frases de plantilla por 100 palabras; CE en ruso 3,275 | other | Hugging Face, repo de 1,5 GB |
| G4-MeroMero-26B-FP8-Dynamic-Uncensored | 26B (nomenclatura del autor) | No disponible | 1,198 frases de plantilla por 100 palabras; CE en ruso 3,510 | other | Hugging Face |
| Alternativas de rol en ruso del mismo rango | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los sesgos del modelo base no se corrigen y no hay evaluacion demografica o de sesgo en la documentacion.
- Riesgo de alucinacion heredado y no medido: la cabeza solo cambia la distribucion de salida, no la fidelidad de los hechos.
- El entrenamiento y las pruebas se hicieron unicamente en ruso; otros idiomas no se evaluaron.
- La distribucion de salida es algo mas plana que la del base: para igualar la entropia a temperatura 0,7 hay que usar aproximadamente 0,65.
- El modelo base es uncensored y esta variante no altera ese comportamiento; hay que aplicar filtrado propio si el despliegue lo requiere.
- No es compatible con otras cuantizaciones ni revisiones del base: el script rechaza un fichero base de distinto tamano o contenido. La revision valida es `acc321c8f45140107b119b760eb6a2394bafca3e`.
- No mejora razonamiento, memoria ni trama narrativa; solo reduce la frecuencia de frases concretas.
- Las construcciones "no X sino Y" (90 respuestas antes, 85 despues) y la repeticion de la pregunta del usuario (176 antes, 187 despues, de 720) no cambian de forma clara.
- Aparecen palabras malformadas a razon de 0,026 por 1000, frente a 0,000 del base.
- La licencia es "other" y remite a los terminos del modelo base; no hay permisos comerciales explicitos en la documentacion disponible.
- Repositorio con 0 descargas y 0 likes: no hay validacion independiente de la comunidad.
- El resultado de la prueba con usuarios no demuestra preferencia frente al base.

## Enlaces

- Hugging Face: https://huggingface.co/cloud19/G4-MeroMero-26B-FP8-lm-head-low-cliche
- Modelo base: https://huggingface.co/cloud19/G4-MeroMero-26B-FP8-Dynamic-Uncensored
