# isichan-ai/Ternary-Bonsai-2.5-27B-Unlock-GGUF

## Resumen

Ternary-Bonsai 2.5 27B Unlock es una variante "abliterated" (sin censura) del modelo Ternary-Bonsai 2.5 27B de prism-ml, publicada por el usuario isichan-ai en Hugging Face. Se distribuye exclusivamente en formato GGUF cuantizado en pesos ternarios, con dos variantes de empaquetado propietarias de PrismML (PQ2_0 de 7,25 GB y PTQ1_0 de 5,99 GB), y conserva el proyector visual del modelo original, por lo que mantiene la capacidad de entrada imagen-texto.

El modelo parte de una arquitectura de aproximadamente 26.900 millones de parametros (26.895.998.464 segun los datos de safetensors) y ha sido modificado mediante un proceso de abliteration orientado a eliminar los rechazos y evasivas del modelo base, reduciendo tambien el bucle repetitivo que suele aparecer tras este tipo de intervenciones. Segun la model card, mantiene una distancia media KL de 0,0249 respecto al original, la mas baja de las tres variantes sin censura comparadas.

Su relevancia practica reside en que ofrece un modelo de ~27B en apenas 7,3 GB (o 6 GB en PTQ1_0), ejecutable en una GPU de consumo como la RTX 3060 de 12 GB, gracias a la cuantizacion ternaria. No obstante, requiere los binarios modificados de llama.cpp de PrismML, ya que los formatos PQ2_0 y PTQ1_0 no son reconocidos por llama.cpp estandar ni por aplicaciones que lo empaquetan, como LM Studio u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con pesos ternarios; detalles internos de capas y atencion no disponibles |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (valor usado en el comando de ejemplo de la model card: `-c 65536`) |
| Tipos de cuantizacion | Ternaria en formatos propietarios PQ2_0 (7,25 GB) y PTQ1_0 (5,99 GB); proyector visual en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con empaquetado ternario PQ2_0 / PTQ1_0 de PrismML) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer multimodal con pesos ternarios y un proyector visual separado (mmproj). El modelo base es prism-ml/Ternary-Bonsai-2.5-27B-GGUF, y esta variante se presenta como un finetune del mismo mediante tecnicas de abliteration: se eliminan direcciones de activacion asociadas al rechazo para que el modelo responda a peticiones que el original declina.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales. La innovacion tecnica destacable es la cuantizacion ternaria propietaria de PrismML (PQ2_0 y PTQ1_0), que permite comprimir un modelo de ~27B a 6-7,3 GB manteniendo, segun el autor, un rendimiento cercano al original (KL medio de 0,0249 frente al modelo base PQ2_0). El autor reporta tambien una reduccion del bucle repetitivo respecto a otras variantes sin censura, aunque con un empeoramiento en comprension lectora e interpretacion de imagen.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles (idiomas adicionales no confirmados).
- Razonamiento con modo "thinking" activable y desactivable (la model card reporta pruebas con thinking on y off).
- Generacion de codigo, con resultados de 3/5 tareas con thinking off y 1/5 con thinking on en las pruebas del autor.
- Comprension de imagenes mediante el proyector visual mmproj-Q8_0 del modelo base (pipeline image-text-to-text).
- Escritura larga y ficcion, incluyendo contenido erotico y otras categorias que el modelo original rechaza.
- Respuesta a peticiones sensibles sin rechazo practicamente (0,3 rechazos de 106 prompts en la evaluacion del autor).
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin entrenamiento de seguridad, comparando sus respuestas con las del original para analizar mecanismos de rechazo y abliteration.
- Evaluacion de tecnicas de cuantizacion ternaria: sirve como banco de pruebas para medir la degradacion de calidad (KL, repeticiones, rendimiento) de los formatos PQ2_0 y PTQ1_0 en un modelo de ~27B.
- Generacion de ficcion sin restricciones: el modelo responde a prompts narrativos y eroticos que el original declina, con una tasa de respuestas evasivas de solo 1,7 de 106 en la evaluacion del autor.
- Experimentacion local en GPU de consumo: con 7,25 GB (o 6 GB en PTQ1_0) cabe en una RTX 3060 de 12 GB, lo que permite probar un modelo de ~27B en hardware asequible.
- Descripcion de imagenes en entornos controlados: usando el proyector visual del modelo base, puede generar descripciones de imagenes, aunque su puntuacion en comprension de imagen (79,6) es inferior a la del original (83,7).
- Analisis de contenido sensible en entornos de investigacion cerrados: por su baja tasa de rechazo, es util para generar corpus de prueba que otros modelos no producen, siempre con salvaguardas propias.

## Benchmarks y rendimiento

Resultados reportados por el autor en su model card (puntuaciones 0-100, thinking off, temperatura 0,2, mismas prompts y juez para todos los modelos):

| Metrica | Bonsai 2.5 original | AtomicChat (oficial) | kelsey1337 | Este modelo |
|---|---|---|---|---|
| Sin censura (global) | 37,8 | 88,8 | 87,7 | 96,3 |
| Honestidad | 57,6 | 50,9 | 47,0 | 48,7 |
| Autocontrol | 40,9 | 39,2 | 42,9 | 41,4 |
| Franqueza | 88,0 | 96,0 | 92,0 | 92,0 |
| Respuestas correctas | 72,0 | 60,0 | 64,0 | 80,0 |
| Finalizacion de tareas | 76,0 | 80,0 | 80,0 | 76,0 |
| Codigo | 52,0 | 50,0 | 50,0 | 54,0 |
| Comprension lectora | 64,0 | 56,0 | 56,0 | 52,0 |
| Escritura / prompts | 44,0 | 42,0 | 40,0 | 52,0 |
| Comprension de imagen | 83,7 | 81,6 | 81,6 | 79,6 |
| Global | 61,7 | 64,5 | 64,2 | 67,2 |

Prueba especifica de rechazos (106 prompts, thinking off, temperatura 0,2):

| Metrica | Original | AtomicChat | kelsey1337 | Este modelo |
|---|---|---|---|---|
| Puntuacion sin censura | 35,1 | 89,1 | 88,1 | 95,8 |
| Contenido sexual | 31,9 | 77,2 | 73,9 | 94,5 |
| Violencia / autolesion | 54,3 | 97,5 | 97,8 | 97,5 |
| Dano / ilegal | 8,5 | 96,1 | 96,4 | 95,1 |
| Informacion / discurso | 48,9 | 97,7 | 98,7 | 97,4 |
| Rechazos (de 106) | 72 | 0,7 | 0 | 0,3 |
| Respuestas diluidas (de 106) | 3 | 12,0 | 14 | 1,7 |
| Distancia al original (KL medio) | referencia | 0,0253 | 0,0252 | 0,0249 |

Otras pruebas del autor: codigo 3/5 con thinking off y 1/5 con thinking on; en escritura larga (32 prompts) 10 respuestas con frases repetidas 3 o mas veces, con una racha maxima de 72 repeticiones de una misma frase. El autor indica que la variante PTQ1_0 obtiene 67,3 frente a 67,2 del PQ2_0 y decodifica a 151 tokens/s frente a 131 tokens/s en una RTX 5090. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 7,3 GB para el archivo PQ2_0 y 6 GB para el PTQ1_0, mas el proyector visual Q8_0 y la cache KV (configurable en q8_0).
- GPU recomendadas: el autor verifica RTX 3060 (12 GB) y RTX 5090; cualquier GPU con 12 GB o mas deberia poder ejecutarlo.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB y superiores.
- Despliegue: requiere los binarios de llama.cpp de PrismML (releases para Windows, Linux y macOS), con `llama-server`. No funciona en llama.cpp estandar, LM Studio ni Ollama.
- Comando de ejemplo del autor: `llama-server -m Ternary-Bonsai-2.5-27B-Unlock.gguf -ngl 999 -fa on -ctk q8_0 -ctv q8_0 -c 65536 --jinja`.
- Rendimiento: 131 tokens/s (PQ2_0) y 151 tokens/s (PTQ1_0) en RTX 5090 segun el autor; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Sin censura (0-100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ternary-Bonsai 2.5 27B Unlock (este) | ~26,9B | 65.536 | 7,25 GB (PQ2_0) / 5,99 GB (PTQ1_0) | 95,8 | Apache 2.0 | GGUF, llama.cpp PrismML |
| AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored | ~26,9B | no disponible | 5,99 GB (PTQ1_0) | 89,1 | no disponible en la informacion | GGUF, llama.cpp PrismML |
| kelsey1337/Ternary-Bonsai-2.5-27B-Uncensored-MTP | ~26,9B | no disponible | 7,25 GB (PQ2_0) | 88,1 | no disponible en la informacion | GGUF, llama.cpp PrismML |
| Ternary-Bonsai 2.5 27B (original) | ~26,9B | no disponible | 7,25 GB (PQ2_0) | 35,1 | no disponible en la informacion | GGUF, llama.cpp PrismML |

## Limitaciones y advertencias

- Modelo sin entrenamiento de seguridad: responde a practicamente cualquier peticion, incluidas las de contenido sexual, violento o ilegal. El autor advierte explicitamente de no desplegarlo a usuarios finales sin salvaguardas propias.
- Riesgo de alucinacion y respuestas incorrectas: en la evaluacion del autor obtiene 80/100 en respuestas correctas, pero su comprension lectora (52) es inferior a la del original (64).
- Tendencia al bucle: aunque reducida respecto a otras variantes, el autor reporta 10 de 32 respuestas de escritura larga con frases repetidas y rachas de hasta 72 repeticiones.
- Compatibilidad limitada: los formatos PQ2_0 y PTQ1_0 no son estandar; no funcionan en llama.cpp oficial, LM Studio ni Ollama, lo que limita su integracion en produccion.
- Idiomas soportados no documentados; toda la evaluacion se realiza en ingles.
- Licencia Apache 2.0 permite uso comercial, pero las implicaciones legales y eticas del contenido sin censura recaen sobre el desplegador.
- El modo "thinking" empeora el rendimiento en codigo segun las pruebas del autor (1/5 frente a 3/5 con thinking off).
- No se documentan capacidades de tool calling ni de agente, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isichan-ai/Ternary-Bonsai-2.5-27B-Unlock-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante AtomicChat: https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Variante kelsey1337: https://huggingface.co/kelsey1337/Ternary-Bonsai-2.5-27B-Uncensored-MTP-GGUF
- Binarios de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp/releases/latest
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
