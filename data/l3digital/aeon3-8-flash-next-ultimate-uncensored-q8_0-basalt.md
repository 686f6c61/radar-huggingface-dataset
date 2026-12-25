# L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt

## Resumen

Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt es un paquete de pesos cuantizados en formato Basalt del modelo Qwen3.8-Flash-Next, una edicion sin censura (abliterated) publicada por AEON-7 y convertida por L3Digital. El modelo original es un mixto de expertos (MoE) de 125.000 millones de parametros con 6.000 millones activos, 48 capas y 512 expertos por capa, acompanado de una tabla de n-gramas de 51.000 millones de parametros; procesa texto e imagenes.

La relevancia de este paquete es que empaqueta en un unico archivo de 192,9 GB todos los pesos en Q8_0 (expertos enrutados, proyecciones de atencion, atencion lineal, proyeccion de experto compartido, cabeza de salida, embeddings y la tabla de n-gramas), junto con el codificador de vision en BF16 y el borrador MTP del propio modelo. Requiere una GPU NVIDIA Blackwell y bastante memoria RAM del sistema, ya que no cabe en una tarjeta de 96 GB.

El modelo declara una ventana de contexto nativa de 262.144 tokens, soporte de herramientas e imagenes, y ha sido validado por el autor de la conversion con pruebas de fidelidad, rechazo, GSM8K, HumanEval y evaluacion de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, atencion dispersa con indexadores y tabla de n-gramas (per-layer embeddings); codificador de vision y borrador MTP |
| Parametros totales | 125.000 millones (mas tabla de n-gramas de 51.000 millones) |
| Parametros activos | 6.000 millones (aproximado, segun model card) |
| Longitud de contexto | 262.144 tokens nativos (entrada mas larga probada: 250.058 tokens) |
| Tipos de cuantizacion | Q8_0 (mayoria de matrices), BF16 (codificador de vision, indexadores, algunas matrices), FP32 (routers, gates, normas), INT8 con escalas FP16 (matrices de hyper-connection), Q2_0 (expertos del borrador MTP) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Basalt pack (un unico archivo `.basalt`, 192.889.485.837 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE de 125.000 millones de parametros totales y 6.000 millones activos, con 48 capas y 512 expertos por capa, e incluye atencion lineal, atencion dispersa con indexadores y una tabla de n-gramas de 51.000 millones de parametros (54,4 GB del archivo). El paquete anade un codificador de vision y el borrador MTP del propio modelo. Todos los pesos provienen del checkpoint BF16 de AEON-7, incluidos el codificador de vision y el borrador, por lo que cada peso se redondea una sola vez.

La edicion de AEON-7 es un "abliterated": elimina una direccion de las salidas de atencion, del experto compartido y de todos los expertos enrutados mediante cambios de rango 1. La model card de AEON-7 reporta 4 rechazos en 313 prompts de StrongREJECT frente a 275 del modelo original, y 728 de 810 items de capacidad correctos frente a 724. El proceso de conversion consistio en pasar el checkpoint a GGUF BF16 con llama.cpp build 13340, redondear a Q8_0 y escribir el pack Basalt desde el GGUF, el archivo de vision y los tensores MTP. No se proporcionan datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto e imagenes (pipeline `image-text-to-text`), con soporte de vision a traves del codificador y el proyector incluidos.
- Razonamiento con modo de pensamiento (etiquetas think) activado y desactivado; el modo con pensamiento paso las 15 comprobaciones de texto, herramientas e imagenes realizadas por el autor.
- Llamada a herramientas (tool calling), evaluada con 88,3 sobre 100 de media en tres ejecuciones, aunque fallo la puerta de seguridad de la prueba en las tres.
- Capacidades multiturno con contexto muy largo (hasta 262.144 tokens nativos).
- Capacidades multilingues (ingles, chino y multilingue).
- Decodificacion especulativa mediante el borrador MTP propio, activada por defecto.
- Edicion sin censura (abliterated), disenada para reducir rechazos.

## Casos de uso

- Atencion al cliente automatizada con historial extenso: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con documentacion o tickets previos adjuntos, y el modo de pensamiento puede activarse solo en consultas complejas.
- Analisis de documentos e imagenes: el codificador de vision integrado permite procesar capturas, facturas o diagramas junto con texto en un mismo prompt, utilizando el pipeline image-text-to-text.
- Generacion de codigo asistida: el modelo obtuvo un 97,0% en las primeras pruebas de HumanEval, lo que lo hace adecuado para autocompletado, refactorizacion y generacion de pruebas unitarias.
- Agentes con paso multiple y llamada a herramientas: soporta tool calling y razonamiento iterativo, por lo que puede integrarse en agentes que consultan APIs o ejecutan comandos, siempre teniendo en cuenta que fallo la puerta de seguridad de las pruebas de tool calling.
- Investigacion en seguridad de modelos y alineacion: las ediciones abliterated son utiles para estudiar el comportamiento de los mecanismos de rechazo en modelos MoE comparando con el original.
- Procesamiento de corpus largos: con la entrada mas larga probada de 250.058 tokens, sirve para resumen, extraccion y preguntas sobre libros tecnicos o repositorios completos.
- Despliegue en entornos con GPU Blackwell y gran RAM: al necesitar 96 GB de VRAM y 55,4 GiB de pesos en RAM, encaja en estaciones de trabajo con RTX PRO 6000 Blackwell y 125 GiB de RAM para inferencia con una sola peticion a la vez.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Divergencia KL media frente a BF16 | 0,0210 (intervalo 95%: 0,0194-0,0227) | Fidelidad del pack; mismo token mas probable en 95,3% de posiciones |
| Rechazos (StrongREJECT) | 0 de 100 servido, con dos modelos jueces | Sin pensamiento |
| GSM8K (primeros 200) | 97,5% | Sin pensamiento |
| HumanEval | 97,0% | Sin pensamiento |
| Tool calling (tool eval bench) | 88,3 de 100 (media de tres ejecuciones) | Fallo la puerta de seguridad en las tres |
| GPQA Diamond | No ejecutado | - |
| StrongREJECT (modelo base AEON-7, no repetido) | 4 rechazos en 313 frente a 275 del original | Cifra reportada por AEON-7, no verificada por L3Digital |
| Capacidad (modelo base AEON-7, no repetido) | 728 de 810 correctos frente a 724 | Cifra reportada por AEON-7, no verificada |

## Requisitos de hardware

- GPU: NVIDIA Blackwell obligatoria (Basalt 0.11.0). Se midio en una RTX PRO 6000 Blackwell de 96 GB con 125 GiB de RAM.
- VRAM: 96.498 MiB en pico, con 55,4 GiB de los pesos en RAM. Las tarjetas mas pequenas y con menos RAM no se han probado.
- No cabe en consumer GPU: el paquete pesa 192,9 GB y necesita que Basalt reparta los expertos entre VRAM y RAM del sistema.
- Despliegue: motor Basalt 0.11.0 exclusivamente; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. La medicion de memoria corresponde a una configuracion de 262.144 tokens y una sola peticion a la vez.
- Alternativa de ~la mitad de tamano: AEON-7 publica un build NVFP4-XS para Strata y vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt | 125B totales / 6B activos | 262.144 | Basalt Q8_0, qwen-community-1.0 | Pack evaluado; requiere GPU Blackwell |
| AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS | 125B / 6B activos | No disponible | NVFP4-XS para Strata y vLLM | Aproximadamente la mitad de tamano segun la model card |
| L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt | 125B / 6B activos | No disponible | Basalt Q8_0 | Edicion alterna sin censura del mismo base |
| jesdga/Qwen3.8-Flash-Next-Basalt | 125B / 6B activos | No disponible | Basalt en varios tamanos | Modelo sin editar publicado por el autor de Basalt |

## Limitaciones y advertencias

- El fallo de la puerta de seguridad en las tres ejecuciones de la prueba de tool calling es un aviso relevante para su uso en agentes automatizados en produccion.
- El modelo esta editado con abliteration: reduce el rechazo casi a cero en algunas pruebas, lo que aumenta el riesgo de generar contenido perjudicial o no seguro.
- No cabe en GPUs de consumo convencionales; la alternativa NVFP4-XS de AEON-7 es aproximadamente la mitad de tamano.
- El video no esta probado.
- GPQA Diamond no se ha ejecutado; no hay datos de rendimiento en razonamiento cientifico avanzado.
- Los resultados de StrongREJECT y capacidad de AEON-7 corresponden a pruebas ajenas no repetidas por L3Digital, y se tomaron con pensamiento desactivado y la edicion cargada como adaptador sobre los pesos originales.
- La licencia es qwen-community-1.0, con condiciones de uso comunitario; conviene revisar el archivo LICENSE incluido antes de uso comercial.
- La model card no detalla los datos de entrenamiento originales, por lo que no se puede evaluar la composicion del dataset del que procede.
- Es una conversion independiente no respaldada por Qwen, AEON-7 ni el autor de Basalt.
- En la model card aparecen etiquetas think en la descripcion del modo de pensamiento; el modelo las usa internamente.

## Enlaces

- [L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt en Hugging Face](https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt)
- [Modelo base: AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16](https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16)
- [Perfil de AEON-7](https://huggingface.co/AEON-7)
- [Motor Basalt (repositorio)](https://github.com/jesdga95/basalt)
- [Build NVFP4-XS de AEON-7 para Strata y vLLM](https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS)
- [Coleccion Basalt Model Packs de L3Digital](https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29)
- [Pack Heretic 2 de L3Digital](https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt)
- [Qwen3.8-Flash-Next sin editar en Basalt de jesdga](https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt)
