# mradermacher/Tane-Heretic-Gemma-4-E2B-i1-GGUF

## Resumen

Tane-Heretic-Gemma-4-E2B-i1-GGUF es una publicacion de cuantizaciones GGUF realizada por el usuario mradermacher sobre el modelo base Tane-Heretic-Gemma-4-E2B, alojado en el repositorio Project-Ikusei/Tane-Heretic-Gemma-4-E2B. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos cuantizados en multiples formatos para facilitar su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

El nombre sugiere una variante derivada de la familia Gemma (posiblemente Gemma 4 con variante E2B), aunque la model card no proporciona informacion verificable sobre la arquitectura original, el proceso de entrenamiento ni el origen exacto de los pesos. El repositorio incluye unicamente metadatos de cuantizacion generados por la herramienta de mradermacher, sin documentacion adicional sobre capacidades, licencia o idiomas.

La relevancia de esta ficha es limitada: se trata de un repo recien creado (diciembre de 2026), sin descargas ni likes, con un tamano de 0.0 GB registrado, lo que sugiere que los ficheros pueden no estar disponibles o que las metricas no se han actualizado. Cualquier evaluacion practica requiere consultar el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere familia Gemma; sin confirmar) |
| Parametros totales | 1.391.607 (dato de safetensors, inusualmente bajo para un modelo de lenguaje; posible metadato erroneo o parcial) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion verificable sobre la arquitectura del modelo base. El nombre "Gemma-4-E2B" apunta a un derivado de la familia Gemma de Google, pero ni la model card ni los metadatos del repositorio confirman la arquitectura concreta (transformer denso, MoE o hibrida), el numero de capas, la dimension de embeddings ni el mecanismo de atencion.

Respecto al entrenamiento, la model card no documenta el corpus utilizado, el numero de tokens, ni si hubo fases de RLHF, DPO o fine-tuning supervisado. El sufijo "Heretic" es habitual en la comunidad para designar ajustes que eliminan o atenuan los mecanismos de rechazo y alineacion de seguridad del modelo original, pero no hay confirmacion tecnica en la informacion disponible. Las cuantizaciones se han generado con la herramienta de mradermacher usando pesos ponderados e imatrix (weighted/imatrix quants), lo que suele mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto: presumible, dado que deriva de un modelo de lenguaje, aunque no se documenta explicitamente.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible. El metadato `skip_mmproj: 1` indica que no se ha incluido el proyector multimodal en las cuantizaciones, por lo que, aunque el modelo base tuviera vision, esta distribucion GGUF no la conservaria.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs con 8-12 GB de VRAM o en CPU con llama.cpp, siempre que el modelo base tenga un tamano manejable.
- Experimentacion con cuantizaciones de baja precision: los formatos IQ1 e IQ2 permiten probar el modelo en entornos con menos de 4 GB de memoria, util para prototipado rapido.
- Pruebas de alineacion y seguridad: si el sufijo "Heretic" implica la eliminacion de mecanismos de rechazo, el modelo puede servir para estudiar el comportamiento de sistemas sin filtros, con las cautelas eticas correspondientes.
- Integracion en pipelines con llama.cpp u Ollama: al ser GGUF, se puede cargar directamente en estas herramientas para tareas de generacion de texto en local.
- Evaluacion comparativa de cuantizaciones: el amplio abanico de formatos (desde IQ1 hasta Q6_K) permite medir la degradacion de calidad segun la precision.
- Despliegue en entornos sin conectividad: al ser un fichero unico autocontenido, es adecuado para escenarios offline o air-gapped.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, dado que el numero de parametros registrado (1,39 M) es incoherente con un modelo de lenguaje utilizable. Si el modelo base tuviera un tamano tipico de la familia Gemma (por ejemplo, 2B), las cuantizaciones Q4_K_M ocuparian en torno a 1,5-2 GB y las Q6_K alrededor de 2,5 GB.
- GPU recomendadas: no disponible. Para un modelo de ~2B, una RTX 3060 de 12 GB o una RTX 4090 serian suficientes; para un modelo mayor, se requeririan A100 o H100.
- Cabe en GPU de consumo: probablemente si, en el rango de 2B, pero no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada, y el tamano y naturaleza del modelo base no estan confirmados.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe arquitectura, datos de entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para produccion.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base Project-Ikusei/Tane-Heretic-Gemma-4-E2B y, en ultima instancia, la de Gemma si aplica.
- Posible eliminacion de salvaguardas: el sufijo "Heretic" sugiere que el modelo puede haber sido ajustado para reducir rechazos de seguridad, con el consiguiente riesgo de generar contenido inapropiado o danino.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni documentacion, no hay evidencia sobre su fiabilidad factual.
- Metadatos inconsistentes: el recuento de parametros (1,39 M) y el tamano del repo (0.0 GB) no cuadran con un modelo de lenguaje funcional, lo que sugiere errores en los metadatos o ficheros no publicados.
- Sin soporte multimodal: el flag `skip_mmproj: 1` confirma que las cuantizaciones no incluyen proyector de vision, aunque el modelo base lo tuviera.
- Sin descargas ni validacion comunitaria: cero descargas y cero likes implican ausencia de verificacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tane-Heretic-Gemma-4-E2B-i1-GGUF
- Modelo base: https://huggingface.co/Project-Ikusei/Tane-Heretic-Gemma-4-E2B
