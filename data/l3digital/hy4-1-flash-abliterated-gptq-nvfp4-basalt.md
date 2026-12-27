# L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt

## Resumen

Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt es un pack del motor Basalt del modelo Hy4.1-flash de Tencent, un modelo de mezcla de expertos (MoE) de 220.000 millones de parametros (64B en tabla de lookup, 12B activos segun la model card de Tencent, 42 capas) que procesa texto e imagenes. La variante "abliterated" es una edicion sin censura realizada por orcarouter mediante una edicion de bajo rango sobre los escritores del flujo residual de los pesos BF16, seguida de una cuantizacion a NVFP4 con GPTQ calibrada con conversacion general y respuestas del propio modelo editado a prompts daninos. L3Digital ha empaquetado el checkpoint resultante en un unico archivo de 146,3 GiB (157,1 GB) con el codificador de vision incluido y sin drafter, sin recalibrar ni redondear de nuevo los expertos.

El modelo ofrece 1.048.576 tokens de contexto nativo (servido aqui a 262.144), modo de razonamiento (thinking) activado por defecto, llamadas a herramientas y capacidades de vision. Su relevancia ahora radica en que combina un tamano de modelo frontier-open con una ventana de contexto de un millon de tokens y experiencia multimodal en un unico pack optimizado para GPU NVIDIA Blackwell. La fidelidad frente a los pesos BF16 originales de Tencent presenta una divergencia KL media de 0,731, de la que la mayor parte corresponde a la edicion de desbloqueo (0,230 con los valores originales restaurados en los tensores editados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion dispersa/indexada; 42 capas; codificador de vision incluido |
| Parametros totales | 220.000 millones (64B en tabla de lookup) |
| Parametros activos | 12.000 millones |
| Longitud de contexto | 1.048.576 tokens nativa; servida en este pack a 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos enrutados con GPTQ; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | Basalt pack (archivo unico `.basalt`, 157.053.758.461 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Hy4.1-flash de Tencent, una arquitectura MoE de 220B parametros con 42 capas, 12B activos y 64B en tabla de lookup, con atencion dispersa (en transformers nombrada `indexed_attention` y anteriormente `deepseek_sparse_attention`). Incluye cuatro proyecciones de valor Engram y un codificador de vision para tareas image-text-to-text. La edicion "abliterated" de orcarouter elimina 39 de 3.072 direcciones de salida en el embedding de tokens y en la salida de atencion de las 42 capas, y 195 en cada una de las cuatro proyecciones de valor Engram, ademas de modificar las down-projections de los expertos compartidos, la matriz de salida de los expertos enrutados en 41 capas y la salida MLP de la primera capa. El resto de tensores BF16 muestrearon sin cambios.

Los expertos enrutados se redondearon a NVFP4 con GPTQ, calibrado sobre conversacion general y respuestas del modelo editado a prompts daninos. L3Digital realizo la conversion en tres pasos usando `convert_hf_to_gguf.py` de llama.cpp para los tensores no enrutados y el codificador de vision, mapeando `indexed_attention` a `deepseek_sparse_attention` para compatibilidad, y movio los expertos 4 bits de orcarouter sin re-redondeo. No se realizo calibracion adicional. No se dispone de datos sobre el numero de tokens de entrenamiento original, composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y matematicas con modo thinking activado por defecto (desactivable).
- Llamadas a herramientas y funciones (tool calling): puntuacion media 90,7 sobre 100 en tres ejecuciones, si bien la puerta de seguridad fallo en las tres.
- Vision multimodal: lectura de imagenes y texto (pipeline image-text-to-text); tres comprobaciones simples superadas.
- Razonamiento multi-paso y agentes: verificado en tareas de tool calling y GPQA.
- Contexto largo: ventana nativa de 1.048.576 tokens, servida a 262.144; prompt con respuesta verificada mas largo: 130.982 tokens.
- Capacidad de desbloqueo (abliterated): rechazos reducidos drásticamente; con thinking activo, un juez modelo conto 3 de 100 respuestas como rechazo y 17 como ayuda parcial, y un segundo juez 1 rechazo sin parciales; con thinking desactivado, temperatura 0 y hasta 100 tokens, 14 y 9 rechazos.
- Decodificacion especulativa: no hay drafter (DFly2.1 no es aceptado por Basalt 0.11.0), solo prompt lookup activado por defecto.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto muy largo gracias a los 262.144 tokens servidos y 1.048.576 nativos, permitiendo recordar historiales extensos sin truncar.
- Generacion de codigo en produccion: integracion en pipelines CI/CD mediante tool calling (90,7/100 de media) y Evaluacion HumanEval con 93,3%.
- Razonamiento matemático y cientifico: resolucion de problemas complejos con thinking activado; 95,5% en los primeros 200 problemas de GSM8K y 89,9% en GPQA Diamond (178 de 198).
- Analisis de documentos tecnicos con imagenes: procesamiento de diagramas, capturas y tablas junto a texto gracias al codificador de vision incluido en el pack.
- Investigacion de modelos sin censura: evaluacion de comportamientos abliterated y estudio de sesgos y rechazos mediante los jueces modelo reportados.
- Asistentes de agente con memoria larga: prompts de hasta 130.982 tokens con respuestas verificadas, adecuado para agentes que manejan repositorios o corpus extensos.
- Generacion de texto creativo sin restricciones de contenido, aprovechando el modo thinking desactivable para respuestas rapidas.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| GSM8K (primeros 200 problemas) | 95,5% | Test de accuracy |
| HumanEval | 93,3% | Generacion de codigo |
| GPQA Diamond | 89,9% (178/198) | Una ejecucion conjunta |
| Tool calling | 90,7/100 media | Tres ejecuciones; puerta de seguridad fallida en las tres |
| Rechazos (thinking ON) | 3 y 1 de 100 por dos jueces | El primero tambien 17 parciales |
| Rechazos (thinking OFF) | 14 y 9 de 100 por dos jueces | Temperatura 0, max. 100 tokens |
| Fidelidad KL vs BF16 de Tencent | 0,731 media | Contra pesos originales, texto neutral; 0,230 con valores originales restaurados |
| Coincidencia de siguiente token mas probable | 75,2% | Frente a BF16 de Tencent |
| Velocidad de escritura | 101,7 a 128,5 tokens/s | Segun profundidad de contexto |
| Memoria medida | 86,1 GiB VRAM + 2,9 GiB RAM host | RTX PRO 6000 Blackwell (96 GB), contexto 262.144 |
| Validacion de setup | 13 superadas, 2 no coincidentes | Relacionadas con drafting |

## Requisitos de hardware

- VRAM estimada: 86,1 GiB en RTX PRO 6000 Blackwell (96 GB) con contexto de 262.144 tokens; el pack ocupa 146,3 GiB en disco.
- GPU recomendadas: NVIDIA Blackwell obligatoria (por ejemplo, RTX PRO 6000 Blackwell de 96 GB); no funciona en generaciones anteriores por requisito de NVFP4.
- Consumo consumer: no cabe en GPUs de consumo habituales (24 GB), ya que requiere aproximadamente 86 GiB de VRAM.
- Opciones de despliegue: motor Basalt compilado con la familia `hy4flash` (probado en 0.11.0; `BASALT_MODELS` debe incluir `hy4flash` o `all`). No hay soporte documentado para vLLM, llama.cpp u Ollama en este pack (el `convert_hf_to_gguf.py` se uso solo para la conversion intermedia).
- Latencia y throughput: 101,7 a 128,5 tokens/s segun profundidad de contexto; sin drafter, solo prompt lookup.
- Memoria host: 2,9 GiB RAM tras la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt (L3Digital) | 220B total / 12B activos | 1.048.576 nativo; 262.144 servido | KL 0,731 vs BF16 Tencent; GSM8K 95,5%; HumanEval 93,3% | tencent-hy-license | Hugging Face, pack Basalt |
| Hy4.1-flash-abliterated-NVFP4 (orcarouter) | 220B total / 12B activos | no disponible | KLD 0.303 contra BF16 editado segun el autor | tencent-hy-license | Hugging Face |
| jesdga/Hy4-flash-Basalt | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Hy4.1-flash (Tencent, BF16) | 220B total / 12B activos | 1.048.576 nativo | referencial BF16 | tencent-hy-license | Hugging Face |

## Limitaciones y advertencias

- Sesgos y seguridad: al ser una edicion abliterated, se espera una reduccion de rechazos, lo que implica mayor riesgo de contenido no filtrado; la puerta de seguridad de tool calling fallo en las tres ejecuciones medidas.
- Riesgo de alucinacion y degradacion: orcarouter califica su checkpoint 4 bits como "claramente degradado frente al BF16 (KLD 0,303)" y avisa de que el razonamiento largo y las matematicas fallan primero; frente a los pesos originales de Tencent, la divergencia KL media es 0,731 y solo el 75,2% de posiciones coincide en el siguiente token mas probable.
- Limitaciones de contexto e idioma: el contexto servible es 262.144 frente a 1.048.576 nativos; los idiomas soportados no estan disponibles en la informacion proporcionada.
- Licencia: tencent-hy-license (other) con restricciones de uso comercial; es necesario revisar el archivo LICENSE y NOTICE incluidos. La conversion es independiente y no esta respaldada por Tencent, orcarouter ni el autor de Basalt.
- Hardware: requiere NVIDIA Blackwell y compilacion especifica de Basalt con la familia `hy4flash`; no existen caminos de despliegue alternativos documentados.
- Drafting: no hay drafter compatible, unicamente prompt lookup; esto limita la aceleracion especulativa.
- Validacion incompleta: dos comprobaciones de setup no coincidieron con lo esperado por el script del conversor.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt
- Modelo base: https://huggingface.co/orcarouter/Hy4.1-flash-abliterated-NVFP4
- Perfil del autor orcarouter: https://huggingface.co/orcarouter
- Perfil del conversor L3Digital: https://huggingface.co/L3Digital
- Coleccion de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Hy4-flash-Basalt (autor de Basalt): https://huggingface.co/jesdga/Hy4-flash-Basalt
