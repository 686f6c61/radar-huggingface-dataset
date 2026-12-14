# ITLL/granite-4.2-8b

## Resumen

Granite-4.2-8B es un modelo de lenguaje de tipo decoder-only dense transformer desarrollado por el Granite Team de IBM, publicado el 25 de agosto de 2026 bajo licencia Apache 2.0. Es el modelo de tamano medio de la familia Granite 4.2 y se construye sobre el modelo base ibm-granite/granite-4.1-8b-base, incorporando razonamiento nativo mediante cadena de pensamiento (etiquetas think) antes de generar la respuesta final.

El modelo resuelve el problema de equilibrar profundidad de razonamiento y latencia: permite alternar entre modo de pensamiento completo (por defecto), sin pensamiento y de bajo esfuerzo sobre una misma instancia. Con 8.791.592.960 parametros, atencion GQA (32 cabezas de atencion, 8 cabezas KV) y una ventana de contexto nativa de 128K tokens extensible hasta 512K, esta pensado para tareas de razonamiento, generacion de codigo, tool calling y flujos agenticos multilingues.

Su relevancia actual radica en que combina capacidades de razonamiento y llamada a herramientas con una licencia permisiva (Apache 2.0) y soporte declarado para 12 idiomas, lo que lo hace apto para despliegue comercial y de investigacion sin restricciones de uso. El repositorio ocupa 17,6 GB y se distribuye en formato safetensors para la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only dense transformer (GraniteForCausalLM) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K nativo, extension a 512K |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bfloat16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso solo decoder con atencion de consultas agrupadas (GQA): 32 cabezas de atencion y 8 cabezas KV, con tamano de cabeza 128. Emplea embeddings posicionales rotatorios (RoPE) con theta = 10.000.000, normalizacion RMSNorm con epsilon 1e-5, activacion SwiGLU en el MLP con tamano oculto 12800, 40 capas y tamano de embedding 4096. Los embeddings de entrada y salida no estan atados. La precision de los pesos es bfloat16.

El modelo parte de Granite-4.1-8B-Base y se ajusta para incorporar razonamiento nativo con etiquetas think, ademas de modos de pensamiento flexibles (completo, sin pensamiento y de bajo esfuerzo). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento paso a paso mediante cadena de pensamiento nativa (etiquetas think).
- Modos de pensamiento conmutables: completo (por defecto), sin pensamiento y de bajo esfuerzo, para ajustar profundidad frente a latencia.
- Generacion de codigo y resolucion de problemas matematicos y de logica multi-paso.
- Tool calling aumentado con razonamiento: el modelo razona que herramienta invocar y por que antes de emitir la llamada.
- Soporte de flujos agenticos y razonamiento multi-paso.
- Capacidades multilingues en 12 idiomas probados (otros pueden funcionar sin validacion completa).
- Conversacion multi-turno con contexto largo.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con documentos de referencia extensos gracias a su ventana de 128K tokens, alternando modo sin pensamiento para respuestas rapidas y modo completo para consultas complejas.
- Generacion de codigo en produccion: soporta tool calling y razonamiento previo a la llamada, lo que permite integrarlo en pipelines de CI/CD para generar parches, revisar cambios o invocar herramientas de build y test.
- Agentes autonomos multi-paso: la combinacion de razonamiento nativo y llamada a funciones permite construir agentes que planifican, seleccionan herramientas y verifican resultados intermedios.
- Analisis de documentos largos: con extension a 512K tokens puede procesar informes, contratos o bases de codigo extensas en una sola pasada.
- Asistencia matematica y logica: el modo de pensamiento completo mejora el rendimiento en problemas de varios pasos donde se requiere justificar el razonamiento.
- Soporte multilingue empresarial: cubre 12 idiomas probados, adecuado para organizaciones con operaciones en Europa, Asia y Oriente Medio.
- Razonamiento de bajo coste en tiempo real: el modo de bajo esfuerzo permite desplegar el modelo en escenarios de alta concurrencia donde la latencia es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 17,6 GB para los pesos, mas memoria para KV cache y overhead; se recomienda al menos 24 GB para contexto corto.
- Para contexto largo (128K) se requiere memoria adicional significativa para la KV cache; con GQA (8 cabezas KV) el coste es menor que en atencion multi-cabeza completa, pero sigue siendo elevado.
- GPU recomendadas: A100 (40/80 GB) o H100 para contexto largo y despliegue en produccion; RTX 4090 (24 GB) puede alojar los pesos en bfloat16 con contexto limitado.
- Cabe en GPU de consumo como RTX 4090 o RTX 3090 con cuantizacion, aunque la model card no especifica formatos de cuantizacion soportados.
- Opciones de despliegue: transformers (libreria declarada); no se confirman en la informacion disponible soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, dentro de la propia familia Granite 4.2 existen variantes de 3B y 30B densas con la misma arquitectura base; el 8B ocupa la posicion intermedia en tamano y coste de inferencia.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Granite-4.2-8B | 8,79B | 128K (512K extendido) | Apache 2.0 | Razonamiento nativo, tool calling |
| Granite-4.2-3B | No disponible | No disponible | Apache 2.0 | Variante compacta de la familia |
| Granite-4.2-30B | No disponible | No disponible | Apache 2.0 | Variante grande de la familia |

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de esos datos.
- Riesgo de alucinacion inherente a los modelos generativos; el modo de razonamiento no elimina este riesgo y puede aumentar la longitud de las respuestas erroneas.
- El soporte de idiomas esta probado solo para los 12 declarados; otros idiomas pueden funcionar pero sin validacion.
- Aunque la licencia Apache 2.0 permite uso comercial sin restricciones, conviene verificar las condiciones de los datos de entrenamiento, no detalladas en la model card.
- El rendimiento en tareas de razonamiento depende del modo de pensamiento seleccionado; el modo sin pensamiento puede degradar la calidad en problemas complejos.
- No se especifican formatos de cuantizacion ni soporte confirmado en motores de inferencia distintos de transformers.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITLL/granite-4.2-8b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Coleccion Granite 4.2: https://huggingface.co/collections/ibm-granite/granite-42-language-models
- Blog tecnico: https://huggingface.co/blog/ibm-granite/granite-4-2
- Repositorio GitHub: https://github.com/ibm-granite/granite-4.2-language-models
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
