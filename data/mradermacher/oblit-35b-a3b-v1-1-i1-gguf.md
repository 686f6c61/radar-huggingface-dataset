# mradermacher/Oblit-35B-A3B-v1.1-i1-GGUF

## Resumen

Oblit-35B-A3B-v1.1-i1-GGUF es una recuantizacion en formato GGUF del modelo Oblit-35B-A3B-v1.1, publicado por el usuario mradermacher en Hugging Face. El modelo original pertenece a oblitai y, por su nomenclatura (35B-A3B), se trata presumiblemente de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Los metadatos del Hub indican 55.518.065.792 parametros en los pesos completos, un dato coherente con un modelo MoE de gran tamano.

Esta publicacion concreta no es un modelo nuevo, sino un paquete de cuantizaciones GGUF generadas con el metodo de imatrix (importancia ponderada), disenado para ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. Incluye un amplio abanico de niveles de cuantizacion, desde IQ1_S e IQ2_XXS hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y uso de memoria.

Su relevancia radica en que facilita el despliegue local de un modelo MoE de 35B en equipos con VRAM limitada, algo imposible con los pesos en precision completa. No obstante, la informacion disponible sobre el modelo base es muy escasa: no se documentan licencia, idiomas, contexto ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), inferida por la nomenclatura 35B-A3B; no confirmada en la informacion disponible |
| Parametros totales | 55.518.065.792 (metadatos del Hub); ~35B segun el nombre del modelo |
| Parametros activos | ~3B (inferido del sufijo A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix/weighted) |
| Tamano del repositorio | 53,4 GB |
| Metodo de cuantizacion | imatrix (importancia ponderada), quantize_version 2 |
| Modelo base | oblitai/Oblit-35B-A3B-v1.1 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original. La nomenclatura "35B-A3B" sugiere un transformer con capas de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, pero no se confirma en la model card. Los metadatos del Hub indican 55.518.065.792 parametros en los pesos, cifra superior a los 35B del nombre, lo que podria deberse a parametros adicionales, embeddings o una discrepancia de nomenclatura.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion tecnica concreta es la relativa al proceso de cuantizacion: se han generado cuantizaciones ponderadas mediante imatrix (importancia ponderada), con version 2 del formato de cuantizacion y conversion desde pesos HF.

## Capacidades

- Generacion de texto conversacional (el tag "conversational" figura en los metadatos del Hub).
- Razonamiento y generacion de codigo: presumible por tratarse de un LLM de gran escala, aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere uso con la infraestructura de inferencia de Hugging Face.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M o IQ4_XS permiten ejecutar el modelo en GPUs con 16-24 GB de VRAM mediante llama.cpp, algo inviable con los pesos en precision completa.
- Prototipado de aplicaciones conversacionales: el tag "conversational" indica que el modelo esta orientado a dialogos multi-turno; puede usarse en entornos de desarrollo para validar flujos de chat antes de pasar a produccion.
- Despliegue en servidores con VRAM limitada: las cuantizaciones Q2_K o IQ2_XXS reducen drasticamente el uso de memoria, permitiendo servir el modelo en GPUs de gama media cuando no hay acceso a A100/H100.
- Evaluacion comparativa de cuantizaciones: el amplio rango de niveles (de IQ1_S a Q6_K) permite medir el impacto de la cuantizacion en la calidad de salida para un caso de uso concreto.
- Integracion en pipelines con llama.cpp/Ollama: el formato GGUF es compatible con herramientas de inferencia local ampliamente usadas, facilitando la integracion en aplicaciones de escritorio o entornos sin conexion.
- Experimentacion en investigacion: investigadores que necesiten probar un modelo MoE de ~35B en hardware asequible pueden usar estas cuantizaciones para estudios preliminares antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion elegida. Con Q4_K_M, un modelo de ~35B ocupa aproximadamente 20-22 GB; con Q2_K, en torno a 12-14 GB; con Q6_K, alrededor de 28-30 GB. Estas cifras son estimaciones basadas en el tamano del modelo y no estan confirmadas en la informacion disponible.
- GPU recomendadas: para cuantizaciones altas (Q5_K_M, Q6_K), GPUs con 24 GB o mas (RTX 4090, A6000, A100). Para cuantizaciones medias (Q4_K_M, IQ4_XS), GPUs de 16-24 GB (RTX 4080, RTX 4090). Para cuantizaciones bajas (Q2_K, IQ2_XXS), GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion. Las cuantizaciones Q2/Q3 caben en GPUs de 12 GB; las Q4 en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni referencias a modelos comparables. Como referencia estructural, otros modelos MoE de tamano similar (por ejemplo, familias de ~30-40B con ~3B activos) podrian ser comparables, pero no se dispone de datos verificados para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base (oblitai/Oblit-35B-A3B-v1.1) antes de cualquier despliegue en produccion.
- Idiomas no documentados: se desconoce el soporte multilingue real.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas.
- Riesgo de alucinacion: inherente a los LLM; no hay datos de evaluacion que permitan cuantificarlo.
- Las cuantizaciones de baja precision (IQ1_S, IQ2_XXS) pueden degradar notablemente la calidad de salida; se recomienda validar con benchmarks propios antes de usarlas en produccion.
- La informacion sobre arquitectura y parametros activos es inferida del nombre, no confirmada; podria haber discrepancias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Oblit-35B-A3B-v1.1-i1-GGUF
- Modelo base: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
