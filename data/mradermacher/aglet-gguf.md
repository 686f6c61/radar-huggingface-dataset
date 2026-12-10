# mradermacher/AGLET-GGUF

## Resumen

AGLET-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF del modelo AGLET, publicado por el usuario mradermacher. No se trata de un modelo original, sino de una conversión y empaquetado para su uso con motores de inferencia compatibles con GGUF, como llama.cpp, Ollama o LM Studio. El modelo base, AGLET, está alojado en el repositorio Newbiest/AGLET de Hugging Face.

La información disponible sobre el repositorio es muy limitada: no se especifican arquitectura, número de parámetros, longitud de contexto, idiomas soportados ni licencia. La model card únicamente documenta el proceso de cuantización mediante metadatos internos (versión de cuantización 2, tipo de conversión hf, tensor de salida cuantizado) y enumera los formatos generados.

El interés de este repositorio radica en ofrecer variantes de cuantización de un modelo que, de otro modo, solo estaría disponible en precisión completa. Al no publicarse especificaciones técnicas del modelo base en la información proporcionada, esta ficha refleja únicamente los datos verificables del repositorio y marca como "no disponible" todo aquello que no se ha podido confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato original no especificado |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base AGLET (transformer, MoE, SSM u otra), ni sobre el volumen o composición de sus datos de entrenamiento, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio de cuantización no incluye estos datos.

Lo único verificable es el proceso de cuantización: se ha utilizado la versión 2 del pipeline de cuantización, con conversión de tipo "hf" y cuantización del tensor de salida. Se han generado doce variantes que cubren desde precisión casi completa (x-f16) hasta cuantizaciones agresivas de 2 bits (Q2_K), pasando por la familia K-quant (Q3 a Q6) y una variante IQ4_XS del esquema de cuantización con importancia. No se ha incluido una variante IQ2 o IQ3, lo que sugiere que el modelo podría degradarse notablemente por debajo de 4 bits o que el autor no las consideró útiles.

## Capacidades

- No se dispone de información publicada sobre las capacidades del modelo base en la documentación del repositorio de cuantización.
- No se puede confirmar soporte de tool calling, function calling ni razonamiento multi-paso.
- No se puede confirmar capacidad multilingüe ni cobertura de idiomas.
- No se puede confirmar soporte de visión, audio ni modo de razonamiento extendido.
- La única capacidad verificable es la de ejecución en motores compatibles con GGUF (llama.cpp y derivados) gracias al formato de los pesos.

## Casos de uso

- Despliegue en CPU: las variantes Q4_K_M y Q5_K_M permiten ejecutar el modelo en equipos sin GPU mediante llama.cpp, algo imposible con los pesos originales si estos requieren precisión completa.
- Inferencia en GPU de consumo: las cuantizaciones Q3_K_M y Q4_K_S reducen el uso de VRAM lo suficiente para probar el modelo en tarjetas de gama media, siempre que el tamaño del modelo base lo permita (dato no disponible).
- Evaluación rápida del modelo base: la variante x-f16 permite comprobar el comportamiento del modelo con pérdida de precisión mínima antes de invertir en infraestructura para los pesos originales.
- Integración en Ollama o LM Studio: al estar en GGUF, las variantes pueden importarse directamente en estas herramientas para prototipado local sin configuración adicional.
- Experimentación con cuantización agresiva: la disponibilidad de Q2_K permite estudiar la degradación de calidad del modelo base a 2 bits en tareas concretas.
- Servicio ligero en entornos con memoria limitada: las variantes Q3 y Q4 posibilitan servir el modelo en contenedores con presupuestos de RAM o VRAM ajustados, a costa de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al desconocerse el número de parámetros del modelo base. Como referencia general, un modelo de 7B en Q4_K_M ocupa aproximadamente 4,5 GB y en Q8_0 unos 7,5 GB; un modelo de 13B en Q4_K_M ronda los 8 GB. Estas cifras son orientativas y no se han confirmado para AGLET.
- GPU recomendadas: no disponible sin conocer el tamaño del modelo.
- Compatibilidad con GPU de consumo: probable en las variantes Q3 y Q4 si el modelo base es de tamaño moderado (7B-13B), pero no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier motor con soporte GGUF (koboldcpp, text-generation-webui). vLLM y TGI no son compatibles de forma nativa con GGUF en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría, al desconocerse el tamaño, la arquitectura y el propósito del modelo base AGLET.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo base en Newbiest/AGLET antes de cualquier uso en producción.
- El repositorio no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base.
- Las cuantizaciones de 2 y 3 bits (Q2_K, Q3_K_S) pueden degradar de forma significativa la calidad de las respuestas; se recomienda validar su comportamiento en la tarea concreta antes de usarlas.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Al ser una cuantización de terceros, no hay garantía de que el proceso se haya realizado con los parámetros óptimos ni de que se hayan preservado todas las capacidades del modelo original.
- No se dispone de información sobre el pipeline de la tarea, lo que impide confirmar para qué tipo de inferencia fue diseñado el modelo base.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/AGLET-GGUF
- Modelo base: https://huggingface.co/Newbiest/AGLET
