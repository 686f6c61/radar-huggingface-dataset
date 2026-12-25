# mradermacher/Luna_Sanguinea_12B-i1-GGUF

## Resumen

Luna_Sanguinea_12B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base Luna_Sanguinea_12B, publicada por el usuario mradermacher. El modelo original, alojado en el repositorio SicariusSicariiStuff/Luna_Sanguinea_12B, cuenta con aproximadamente 12.250 millones de parametros (12.247.802.880 segun los metadatos del Hub) y esta orientado a tareas conversacionales, segun las etiquetas del repositorio.

El repositorio ofrece cuantizaciones generadas con el metodo imatrix (importance matrix), lo que permite reducir el peso del modelo manteniendo la calidad relativa en distintos niveles de compresion. El tamano total del repositorio es de 81,3 GB, lo que indica que incluye un amplio abanico de variantes de cuantizacion, desde IQ1_S hasta Q6_K.

Es relevante para desarrolladores que necesitan ejecutar un modelo de 12B en hardware con recursos limitados mediante llama.cpp, Ollama u otros motores compatibles con GGUF. La ficha se elabora a partir de la informacion disponible en el repositorio y la model card; muchos datos tecnicos del modelo base no estan documentados en las fuentes consultadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 12.247.802.880 (~12,25B) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato Hugging Face (convert_type: hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Luna_Sanguinea_12B en las fuentes consultadas. Los metadatos indican que el modelo fue convertido desde formato Hugging Face (convert_type: hf) y cuantizado a GGUF mediante el proceso de mradermacher, con quantize_version 2 y output_tensor_quantised 1. Las cuantizaciones emplean el metodo imatrix (weighted/imatrix quants), que utiliza una matriz de importancia para asignar mayor precision a los tensores mas relevantes.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas especificas del modelo base.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Compatible con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integracion con infraestructuras de inferencia estandar.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues en la informacion disponible.
- No se menciona modo de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Asistentes conversacionales locales: al estar disponible en GGUF con cuantizaciones desde IQ1_S hasta Q6_K, el modelo puede ejecutarse en equipos de sobremesa con llama.cpp u Ollama para prototipar chatbots conversacionales sin depender de la nube.
- Despliegue en entornos con VRAM limitada: las variantes Q4_K_M o Q4_K_S permiten cargar un modelo de 12B en GPUs consumer de 8-12 GB, adecuado para pruebas de concepto y desarrollo local.
- Evaluacion comparativa de cuantizaciones: el amplio rango de variantes (desde IQ1_S hasta Q6_K) permite medir el impacto de la compresion en la calidad de las respuestas conversacionales.
- Integracion en pipelines de inferencia compatibles con endpoints: la etiqueta endpoints_compatible sugiere que puede servirse mediante servidores de inferencia estandar para aplicaciones internas.
- Investigacion sobre cuantizacion imatrix: util como caso de estudio para analizar el comportamiento de las cuantizaciones ponderadas por importancia en modelos de ~12B.
- Despliegue en CPU: las variantes de menor precision (Q2_K, IQ2_XS, IQ1_M) permiten inferencia en CPU con memoria RAM moderada, aunque con perdida de calidad esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y 12,25B de parametros):
  - IQ1_S / IQ1_M: ~2,5-3,5 GB
  - Q2_K / IQ2_XS / IQ2_S / IQ2_M / IQ2_XXS: ~4-5 GB
  - Q3_K_S / Q3_K_M / Q3_K_L / IQ3_XS / IQ3_S / IQ3_M / IQ3_XXS: ~5,5-7 GB
  - Q4_0 / Q4_1 / Q4_K_S / Q4_K_M / IQ4_XS / small-IQ4_NL: ~7-8,5 GB
  - Q5_K_S / Q5_K_M: ~8,5-9,5 GB
  - Q6_K: ~10-11 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100 para las variantes de mayor precision; las variantes Q4 caben en GPUs consumer de 8-12 GB.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas para cuantizaciones Q4 o inferiores; las variantes Q5/Q6 requieren 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF; la etiqueta endpoints_compatible sugiere soporte en servidores de inferencia estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- La licencia del modelo base y del repositorio de cuantizaciones no esta disponible; no puede confirmarse si se permite uso comercial.
- Los idiomas soportados no estan documentados; no se garantiza cobertura multilingue.
- La arquitectura y el contexto maximo no estan documentados, lo que impide planificar aplicaciones con requisitos de contexto largo.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad de generacion; deben reservarse para entornos con recursos muy limitados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No hay benchmarks publicados que permitan estimar el riesgo de alucinacion o el rendimiento real.
- El modelo fue creado en diciembre de 2026 segun los metadatos, dato a verificar por su caracter atipico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Luna_Sanguinea_12B-i1-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Luna_Sanguinea_12B
