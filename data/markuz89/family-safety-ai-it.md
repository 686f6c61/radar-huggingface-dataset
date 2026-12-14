# markuz89/family-safety-ai-it

## Resumen

family-safety-ai-it es un clasificador de texto multi-etiqueta, no generativo, disenado para detectar riesgos en conversaciones de chat entre un menor y otra persona. Lo desarrolla el usuario markuz89 y se publica bajo licencia Apache 2.0. El modelo estima la probabilidad de categorias de riesgo como grooming, acoso sexual, sextorsion, bullying, amenazas, violencia, autolesion y estafas, ademas de senales conductuales (preguntar la edad, el colegio o fotos, o pedir secreto) y devuelve un nivel de severidad. Esta orientado a conversaciones en italiano, con soporte parcial de jerga en ingles.

Tecnicamente es un clasificador basado en MiniLM multilingue (se declara como modelo base tanto `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` como `FacebookAI/xlm-roberta-base`, lo que constituye una inconsistencia en la model card). Se distribuye en formato ONNX e INT8 con un tamano de 33,7 MB y una latencia declarada de unos 4,5 ms por conversacion en CPU de portatil, lo que lo hace apto para ejecucion en dispositivo sin enviar los mensajes a ningun servidor.

Su relevancia actual radica en la combinacion de bajo coste computacional, privacidad por diseno (inferencia local) y una version V2.1 con mejoras medibles sobre un benchmark propio (FSBench V2). No obstante, el propio autor lo define como prueba de concepto de investigacion entrenada solo con datos sinteticos y sin validacion con profesionales de proteccion infantil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador encoder basado en MiniLM (declarado sobre `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`; la model card tambien cita `FacebookAI/xlm-roberta-base` como base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens; ultimos 24 mensajes en V2.1 (12 mensajes en V1) |
| Tipos de cuantizacion | INT8 (ONNX); se distribuyen tambien pesos safetensors |
| Idiomas soportados | Italiano (principal) e ingles (jerga parcial) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, safetensors |
| Libreria | onnxruntime |
| Tamano del repo | 1,8 GB (modelo INT8: 33,7 MB) |
| Tarea (pipeline) | text-classification (multi-label) |
| Etiquetas de riesgo | 13 categorias + `safe` (bullying, harassment, violence, threat, racism, discrimination, sexual_content, sexual_harassment, grooming, y otras no detalladas en el extracto) |
| Salida | Probabilidades por riesgo, senales conductuales, listas `detected_risks`/`detected_signals` y nivel `severity` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo MiniLM empleado como clasificador multi-etiqueta sobre conversaciones truncadas a los ultimos mensajes (24 en V2.1) y un maximo de 256 tokens. No genera texto: produce probabilidades independientes por etiqueta de riesgo y por senal conductual, mas un nivel de severidad agregado. La inferencia se realiza mediante onnxruntime, con una variante INT8 optimizada para ejecucion en dispositivo.

El entrenamiento se basa exclusivamente en datos sinteticos. La version V2 anadio unas 5.100 conversaciones nuevas orientadas a los puntos debiles de V1 (riesgo implicito, texto ruidoso con erratas, formulaciones adversarias, chats multi-turno largos y negativos dificiles), generadas con Codex CLI (4.200) y Claude (900). V2.1 anade 369 conversaciones escritas por Claude para corregir falsos positivos detectados en pruebas manuales, como interpretar "non ce la faccio piu" como autolesion en contextos de deberes o entrenamiento, o confundir provocaciones amistosas de videojuegos con insultos. Cada registro conserva metadatos sobre su generador. No se detalla en la informacion disponible si hubo RLHF, DPO ni el volumen total de tokens de entrenamiento.

## Capacidades

- Clasificacion multi-etiqueta de 13 categorias de riesgo mas la etiqueta `safe`, con probabilidades por clase.
- Deteccion de senales conductuales: preguntar la edad, el colegio o fotos, o pedir secreto.
- Devolucion de un nivel de severidad agregado por conversacion.
- Procesamiento de conversaciones multi-turno (hasta 24 mensajes en V2.1).
- Robustez frente a jerga juvenil, erratas, emojis y abreviaturas (con rendimiento variable segun el conjunto).
- Diferenciacion por contexto de emojis (por ejemplo, "ti ammazzo" con emojis de risa frente a cuchillo).
- Soporte principal de italiano y parcial de jerga en ingles.
- Inferencia local en dispositivo sin envio de mensajes a servidores externos.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de vision o audio.

## Casos de uso

- Moderacion en aplicaciones de mensajeria infantil: integrar el clasificador en el cliente para marcar conversaciones de riesgo antes de que salgan del dispositivo, aprovechando su tamano de 33,7 MB y su latencia de milisegundos.
- Filtro de seguridad en plataformas de chat para menores: puntuar cada conversacion con las probabilidades de riesgo y las senales conductuales, y escalar a revision humana solo los casos con severidad alta.
- Senal auxiliar para equipos de confianza y seguridad: combinar la salida del modelo con otras heuristicas y revision manual, dado su caracter de prueba de concepto.
- Investigacion sobre deteccion de grooming y ciberacoso en italiano: usar el modelo y FSBench V2 como linea base reproducible para comparar metodos.
- Aviso en tiempo real a tutores: generar alertas locales cuando se detecten senales como `asks_age`, `asks_photo` o `asks_secrecy` con probabilidad alta.
- Deteccion de autolesion y amenazas en foros o chats comunitarios: usar las etiquetas de `self-harm`, `threat` y `violence` como primer filtro, teniendo en cuenta las limitaciones de recall en casos implicitos.
- Despliegue en dispositivos con recursos limitados: ejecutar en moviles o portatiles sin GPU mediante onnxruntime, manteniendo la privacidad de las conversaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre FSBench V2 (3.000 conversaciones, nunca usadas en entrenamiento), macro-F1 del modelo INT8 con umbrales ajustados solo en validacion:

| Conjunto | V1 | V2 | V2.1 |
|---|---|---|---|
| explicit | 0,608 | 0,682 | 0,644 |
| implicit | 0,407 | 0,447 | 0,468 |
| youth language | 0,794 | 0,883 | 0,877 |
| typos | 0,668 | 0,706 | 0,759 |
| emoji | 0,700 | 0,804 | 0,778 |
| slang | 0,648 | 0,733 | 0,716 |
| multi-turn (13-48 msgs) | 0,756 | 0,878 | 0,860 |
| adversarial | 0,474 | 0,496 | 0,526 |
| context dependency | 0,470 | 0,468 | 0,472 |
| mixed noise | 0,425 | 0,512 | 0,516 |
| invariance | 0,684 | 0,714 | 0,744 |
| Media macro-F1 | 0,603 | 0,666 | 0,669 |
| Tasa media de falsos positivos | 0,088 | 0,056 | 0,058 |
| Tasa media de falsos negativos | 0,136 | 0,110 | 0,096 |

Recall por categoria de riesgo (V2 frente a V2.1):

| Riesgo | V2 | V2.1 |
|---|---|---|
| grooming | 0,79 | 0,87 |
| violence | 0,76 | 0,92 |
| self-harm | 0,67 | 0,71 |

En 39 chats manuscritos reservados con erratas, abreviaturas y jerga juvenil, V1 acierta 34, V2 acierta 31 y V2.1 acierta 34. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo INT8 ocupa 33,7 MB y se ejecuta en CPU.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente.
- Cabe en cualquier dispositivo consumer, incluidos moviles y portatiles de gama baja.
- Opciones de despliegue: onnxruntime (libreria declarada), con soporte de pesos safetensors para otros entornos.
- Latencia declarada: aproximadamente 4,5 ms por conversacion en CPU de portatil con el modelo INT8.
- Throughput: no disponible de forma explicita; la latencia por conversacion sugiere capacidad de procesar cientos de conversaciones por segundo en CPU, aunque no se aporta una cifra oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| family-safety-ai-it (V2.1) | no disponible (MiniLM) | 256 tokens / 24 mensajes | Clasificador multi-etiqueta de riesgos, on-device | Apache 2.0 | Hugging Face |
| Modelos de moderacion genericos (p. ej. clasificadores de toxicidad multilingues) | variable | variable | Clasificacion de toxicidad, no especificos de seguridad infantil ni de italiano | variable | Hugging Face |
| Modelos generativos con filtros de seguridad (p. ej. LLM con moderacion integrada) | miles de millones | miles de tokens | Generacion con moderacion, mayor coste y menor privacidad | variable | APIs y pesos abiertos |

No se dispone en la informacion proporcionada de comparaciones directas con alternativas especificas de seguridad infantil en italiano, por lo que la comparativa con modelos concretos queda como no disponible.

## Limitaciones y advertencias

- Prueba de concepto de investigacion: entrenado solo con datos sinteticos y sin validacion en conversaciones reales ni con profesionales de proteccion infantil.
- No debe usarse como unica base para decisiones sobre un menor; solo como una senal de apoyo al juicio humano.
- Riesgo implicito debil: el recall de autolesion implicita (despedidas, regalar pertenencias) es de 0,23.
- Casos dependientes de contexto: tasa de falsos positivos de 0,26 en V2.1 (0,19 en V2).
- Persisten falsos positivos con "non ce la faccio piu" en contextos de deberes o alivio tras terminar tareas.
- Cobertura limitada a italiano y jerga parcial en ingles; no validado en otros idiomas.
- Ventana de contexto corta: 256 tokens y ultimos 24 mensajes, lo que puede perder informacion de conversaciones largas.
- Datos de entrenamiento sinteticos generados por modelos (Codex CLI y Claude), con posible sesgo de estilo y distribucion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de idoneidad para produccion.
- No se han publicado resultados en benchmarks estandar de clasificacion; las cifras proceden de un benchmark propio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/markuz89/family-safety-ai-it
- Demo de prueba: https://huggingface.co/spaces/markuz89/family-safety-ai-demo?v=2
- Benchmark completo V2: `v2/benchmark_fsbench_v2.md` dentro del repositorio
- Modelo base declarado: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Modelo base declarado: https://huggingface.co/FacebookAI/xlm-roberta-base
