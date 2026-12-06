# mradermacher/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-i1-GGUF

## Resumen

EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated, publicada por el usuario mradermacher. Se trata de un derivado comunitario construido sobre una base Qwen3.5 de 4B de parametros, presumiblemente sometido a procesos de "abliteration" (eliminacion o atenuacion de los mecanismos de rechazo del modelo original) y a una fusion hibrida con otro modelo no especificado en la informacion disponible. El nombre sugiere una combinacion de pesos orientada a modificar el comportamiento de alineamiento del modelo base.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no incluye model card descriptiva, no declara licencia, no especifica idiomas soportados ni pipeline, y no se han publicado resultados de benchmarks. El dato de parametros totales registrado en safetensors (1.550.888) es inconsistente con el nombre del modelo (4B), lo que apunta a que la informacion disponible es incompleta o erronea. El tamano del repositorio aparece como 0.0 GB, lo que impide verificar que los ficheros de pesos esten realmente presentes.

Por tanto, esta ficha documenta lo que se puede afirmar con rigor a partir de los metadatos y de la model card del autor, marcando explicitamente como "no disponible" todo aquello que no consta. No se recomienda su uso en produccion sin una evaluacion previa independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer derivado de Qwen3.5, no confirmado) |
| Parametros totales | 1.550.888 segun safetensors (inconsistente con el nombre "4B"); no disponible de forma fiable |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small-IQ4_NL), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix/weighted) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. El nombre indica una base Qwen3.5 de 4B, lo que sugiere una familia de transformers densos, pero no se confirma en la informacion proporcionada. El termino "Hybrid" en el nombre podria referirse a una fusion de pesos (merge) entre dos modelos, aunque no se especifica cuales ni con que metodo. El termino "Abliterated" indica que se han aplicado tecnicas de abliteration para reducir los rechazos del modelo alineado original, un procedimiento que modifica direcciones en el espacio de activaciones relacionadas con el comportamiento de seguridad.

Respecto al entrenamiento, no consta numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o cualquier otra fase de post-entrenamiento. La cuantizacion se ha realizado con el metodo i1 de mradermacher, que emplea matrices de importancia (imatrix) ponderadas para reducir la perdida de calidad en las cuantizaciones de baja precision. No se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto: capacidad presumible por herencia de la base Qwen3.5, no verificada en la informacion disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion experimental de tecnicas de abliteration: el modelo puede emplearse en entornos de investigacion para comparar el comportamiento de un modelo abliterado frente a su base alineada, midiendo tasas de rechazo y calidad de respuesta en tareas controladas.
- Pruebas de cuantizacion GGUF: dado que el repositorio ofrece un amplio conjunto de cuantizaciones (desde IQ1_S hasta Q6_K), sirve para estudiar el impacto de la precision en la calidad de salida sobre un modelo derivado.
- Experimentacion local en hardware modesto: las cuantizaciones de baja precision (Q2_K, IQ2, IQ3) permiten ejecutar el modelo en equipos con poca VRAM o incluso en CPU mediante llama.cpp, util para prototipado.
- Investigacion sobre seguridad y alineamiento: el caracter "abliterated" lo hace interesante para estudiar como se degradan o modifican los comportamientos de rechazo tras eliminar direcciones de activacion.
- Generacion de texto creativo sin restricciones en entornos de prueba: uso acotado a experimentacion, dado que la falta de licencia impide un uso comercial claro.
- Docencia y demostraciones de despliegue con llama.cpp u Ollama: permite ilustrar el flujo completo de descarga, cuantizacion y ejecucion de un modelo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. Si el modelo fuese realmente de 4B parametros, las cuantizaciones Q4_K_M rondarian los 2,5-3 GB y Q8 los 4-5 GB; las cuantizaciones Q2/IQ2 quedarian por debajo de 2 GB. Sin confirmacion del tamano real, estas cifras son orientativas.
- GPU recomendadas: no disponible. Para un modelo de 4B en Q4_K_M bastaria una GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070); para precisiones mayores, RTX 4090 o A100/H100 no serian necesarias.
- Cabe en GPU consumer: presumiblemente si, en cuantizaciones bajas, aunque no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables verificables a partir de la informacion proporcionada, dado que no se confirma la arquitectura, el tamano real ni el rendimiento del modelo.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido. Se debe contactar con el autor o consultar la licencia del modelo base antes de cualquier uso en produccion.
- El proceso de abliteration elimina o atenua los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado. No es apto para aplicaciones orientadas al publico sin filtros adicionales.
- El dato de parametros totales (1.550.888) es incompatible con el nombre "4B" y con el tamano tipico de un modelo de esa familia; existe riesgo de que los metadatos sean erroneos o de que el repositorio este incompleto.
- El tamano del repositorio figura como 0.0 GB, lo que sugiere que los ficheros de pesos podrian no estar disponibles o no haberse indexado correctamente.
- No hay model card, ni documentacion de entrenamiento, ni evaluacion de sesgos, alucinacion o calidad. El riesgo de alucinacion es desconocido.
- No se especifican idiomas soportados; el comportamiento multilingue no esta garantizado.
- Es un derivado comunitario sin revision por pares; no debe tratarse como equivalente al modelo base oficial.
- Las cuantizaciones IQ1/IQ2 de muy baja precision pueden degradar notablemente la coherencia y la calidad de las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-i1-GGUF
- Modelo base del que deriva: https://huggingface.co/EEU/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated
