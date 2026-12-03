# mradermacher/Spark-X2.6-1.7B-Uncensored-Peymandc-i1-GGUF

## Resumen

Spark-X2.6-1.7B-Uncensored-Peymandc-i1-GGUF es una cuantizacion en formato GGUF del modelo Peymandc/Spark-X2.6-1.7B-Uncensored-Peymandc, un LLM de 1.707.657.216 parametros (aproximadamente 1,7 mil millones) derivado de la familia Spark-X2.6 y sometido a un proceso de "abliteration" o decensurado que elimina los mecanismos de rechazo del modelo original. La cuantizacion la firma mradermacher, un autor habitual en el ecosistema de pesos comprimidos para llama.cpp, que emplea tecnicas de imatrix para preservar la calidad en rangos de bits bajos.

El modelo base esta etiquetado con los descriptores "heretic", "uncensored", "decensored" y "abliterated", lo que indica que se ha modificado el comportamiento de alineacion para reducir las negativas a responder. Esta pensado para inferencia local en entornos con recursos limitados, ya que sus cuantizaciones van desde los 0,6 GB del IQ1_S hasta los 1,4 GB del Q5_K_M, lo que permite ejecutarlo en practicamente cualquier GPU de consumo e incluso en CPU.

La relevancia de esta ficha radica en que documenta un artefacto de cuantizacion, no un modelo original: el valor anadido lo aporta mradermacher con sus quants i1 (imatrix), que suelen ofrecer mejor relacion calidad/tamano que los quants estaticos. El repositorio acumula 4025 descargas y una licencia Apache 2.0, lo que facilita su uso comercial, aunque con las salvedades propias de un modelo decensurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Spark-X2.6; detalles internos no disponibles) |
| Parametros totales | 1.707.657.216 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_XS, i1-Q3_K_L, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M (y superiores segun la model card) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Spark-X2.6-1.7B. Por el nombre y el tamano (1,7B parametros) se trata presumiblemente de un transformer decoder-only de la familia Spark-X2.6, pero la model card no especifica numero de capas, dimension oculta, atencion (MHA/GQA/MQA), ni funcion de activacion. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Lo que si consta es el proceso de post-entrenamiento aplicado por Peymandc: el modelo ha sido "abliterated"/"decensored", una tecnica que identifica y neutraliza las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder ante ciertos contenidos. La cuantizacion de mradermacher anade una capa de optimizacion: los quants i1 usan un fichero imatrix (incluido en el repo, 0,1 GB) generado a partir de datos de calibracion, lo que mejora la fidelidad de los pesos cuantizados respecto a los quants estaticos equivalentes. El modelo base tambien tiene una version de quants estaticos publicada por el mismo autor.

## Capacidades

- Generacion de texto conversacional en ingles y chino, segun los idiomas declarados en la model card.
- Respuestas sin rechazo ante peticiones que un modelo alineado convencionalmente declinaria, gracias al proceso de abliteration.
- Conversacion multi-turno (tag "conversational" en el repositorio).
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su integracion en servicios de inferencia.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo "thinking".
- Capacidades de razonamiento, codigo y matematicas no verificadas ni declaradas por el autor.

## Casos de uso

- Inferencia local en hardware modesto: con cuantizaciones de 0,6 a 1,4 GB, el modelo cabe en GPUs de consumo con 4-8 GB de VRAM o incluso en CPU, lo que permite desplegar un chatbot privado en un portatil sin conexion.
- Experimentacion con tecnicas de abliteration: investigadores que estudien el efecto del decensurado pueden comparar este modelo con su version alineada usando el mismo prompt y medir diferencias de rechazo.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde un modelo alineado impondria restricciones.
- Prototipado rapido de asistentes conversacionales: su tamano reducido permite iterar en local con llama.cpp u Ollama antes de escalar a modelos mayores.
- Educacion e investigacion sobre sesgos: analisis de como el proceso de decensurado afecta a la calidad, coherencia y seguridad de las respuestas en ingles y chino.
- Despliegue en entornos con recursos muy limitados: el quant IQ1_S (0,6 GB) permite ejecutar el modelo en dispositivos con poca memoria, aunque con perdida de calidad notable (la propia model card lo etiqueta como "for the desperate").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto. Los quants van de 0,6 GB (IQ1_S) a 1,4 GB (Q5_K_M); se recomienda al menos 2-4 GB de VRAM para los quants pequenos con contexto moderado.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). En GPUs profesionales (A100, H100) el modelo esta sobredimensionado en capacidad y solo tendria sentido para servir muchas instancias en paralelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La model card referencia los README de TheBloke para el uso de ficheros GGUF y la concatenacion de partes multiples.
- Latencia y throughput: no disponibles. Al ser un modelo de 1,7B en cuantizaciones bajas, se espera una latencia baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-1.7B-Uncensored-Peymandc (i1-GGUF) | 1,7B | no disponible | Apache 2.0 | GGUF | Decensurado, quants imatrix |
| Spark-X2.6-1.7B-Uncensored-Peymandc (GGUF estatico) | 1,7B | no disponible | Apache 2.0 | GGUF | Mismo modelo, quants estaticos de mradermacher |
| Spark-X2.6-1.7B-Uncensored-Peymandc (base) | 1,7B | no disponible | Apache 2.0 | safetensors | Pesos originales en transformers |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con modelos de la misma categoria (por ejemplo, otros modelos de 1-2B decensurados). La comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Modelo decensurado: la abliteration elimina los rechazos, por lo que puede generar contenido ofensivo, ilegal o danino. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion elevado: con 1,7B parametros, la capacidad de razonamiento y factualidad es limitada; no debe usarse como fuente de verdad.
- Idiomas: solo se declaran en y zh; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Contexto: no documentado; no se debe asumir una ventana larga.
- Licencia Apache 2.0 permite uso comercial, pero el desarrollador asume la responsabilidad legal del contenido generado.
- Calidad de cuantizaciones extremas: los quants IQ1 e IQ2 degradan notablemente la coherencia; la propia model card advierte que IQ1_S es "for the desperate".
- No hay informacion sobre sesgos especificos, pero al derivar de un modelo decensurado es previsible que amplifique sesgos presentes en los datos de entrenamiento.
- El repositorio tiene solo 1 like y 4025 descargas, lo que sugiere poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Spark-X2.6-1.7B-Uncensored-Peymandc-i1-GGUF
- Modelo base: https://huggingface.co/Peymandc/Spark-X2.6-1.7B-Uncensored-Peymandc
- Quants estaticos del mismo autor: https://huggingface.co/mradermacher/Spark-X2.6-1.7B-Uncensored-Peymandc-GGUF
- Pagina de resumen de quants: https://hf.tst.eu/model#Spark-X2.6-1.7B-Uncensored-Peymandc-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
