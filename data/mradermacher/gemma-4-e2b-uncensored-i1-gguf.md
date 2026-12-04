# mradermacher/Gemma-4-E2B-Uncensored-i1-GGUF

## Resumen

Gemma-4-E2B-Uncensored-i1-GGUF es una cuantizacion del modelo Gemma-4-E2B-Uncensored, publicada por el usuario mradermacher en Hugging Face. Se trata de un conjunto de pesos en formato GGUF generados mediante cuantizacion con imatrix (matriz de importancia), pensados para su uso con llama.cpp y herramientas compatibles. El modelo base deriva de la familia Gemma 4 en su variante E2B, aunque la model card no aporta detalles sobre el entrenamiento original ni sobre el proceso de "uncensoring" aplicado por AgenticMonarch.

La relevancia de esta publicacion es limitada y practica: ofrece un abanico amplio de niveles de cuantizacion (desde IQ1_S hasta Q6_K) para reducir los requisitos de memoria en inferencia local. Sin embargo, la informacion disponible es muy escasa: no se especifican licencia, idiomas, contexto ni parametros reales del modelo base, y el repositorio registra cero descargas y cero likes en el momento de la consulta.

El dato de parametros totales reportado en safetensors (1.391.607) resulta anómalo para un modelo denominado E2B y probablemente corresponde a un recuento parcial o erroneo; debe interpretarse con cautela. No se han publicado resultados de benchmarks ni documentacion tecnica adicional en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; arquitectura concreta no documentada) |
| Parametros totales | 1.391.607 (dato reportado en safetensors, posiblemente parcial o erroneo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones weighted/imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. Por la denominacion "Gemma-4-E2B" se infiere que pertenece a la familia Gemma 4 de Google en una variante de tamano E2B, pero no se confirma si emplea un transformer denso, una arquitectura MoE u otro diseno. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Respecto al proceso de cuantizacion, la model card indica que se trata de cuantizaciones weighted/imatrix (convert_type: hf, output_tensor_quantised: 1, quantize_version: 2) generadas a partir del modelo AgenticMonarch/Gemma-4-E2B-Uncensored. Las cuantizaciones imatrix emplean una matriz de importancia calculada sobre un corpus de calibracion para preservar mejor los pesos relevantes en niveles de compresion agresivos (IQ1, IQ2, IQ3). No se detalla el corpus de calibracion ni el metodo exacto de ajuste aplicado por el autor original para eliminar el alineamiento de seguridad.

## Capacidades

- Generacion de texto: capacidad esperada por herencia del modelo base Gemma, aunque no se documenta explicitamente.
- Razonamiento y matematicas: no confirmado en la informacion disponible.
- Generacion de codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Comportamiento "uncensored": el modelo base ha sido modificado por AgenticMonarch para reducir rechazos de seguridad, si bien no se documenta el metodo ni el alcance de dicha modificacion.

## Casos de uso

- Inferencia local en equipos de gama consumer: las cuantizaciones IQ2, IQ3 y Q4 permiten ejecutar el modelo en GPUs con 8-16 GB de VRAM mediante llama.cpp u Ollama, reduciendo el coste de despliegue frente a pesos en precision completa.
- Experimentacion con modelos sin alineamiento de seguridad: util para investigadores que estudian el comportamiento de modelos "uncensored" en entornos controlados y con fines de analisis de sesgos o de robustez.
- Prototipado rapido en estaciones de trabajo sin GPU dedicada: las variantes Q2_K e IQ1_S posibilitan pruebas en CPU con requisitos de memoria minimos, aunque con perdida de calidad esperada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes, lo que permite medir el impacto de cada nivel de compresion sobre la calidad de salida en una misma tarea.
- Despliegue en entornos air-gapped: el formato GGUF y la ausencia de dependencias de servicios en la nube facilitan su uso en sistemas aislados.
- Fines educativos: estudio practico del proceso de cuantizacion imatrix y de la conversion de pesos Hugging Face a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable, ya que el recuento de parametros reportado (1,39 M) es inconsistente con la denominacion E2B. Como referencia orientativa para un modelo de ~2.000 millones de parametros: IQ1/IQ2 en torno a 1-2 GB, Q4_K_M en torno a 1,5-2,5 GB, Q6_K en torno a 2,5-3,5 GB.
- GPU recomendadas: no disponibles en la documentacion. Para un modelo de ese tamano bastaria una RTX 3060, RTX 4060 o superior.
- ¿Cabe en GPU consumer? Si el modelo base es efectivamente de ~2B parametros, cabe en cualquier GPU consumer con 4 GB o mas de VRAM en cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. No se confirma soporte en vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones verificables del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Informacion tecnica muy incompleta: no constan licencia, idiomas, contexto, arquitectura ni datos de entrenamiento.
- El recuento de parametros reportado (1.391.607) es incoherente con la denominacion E2B y no debe tomarse como referencia fiable.
- El modelo base ha sido modificado para eliminar el alineamiento de seguridad; puede generar contenido inapropiado, ofensivo o peligroso y no es apto para aplicaciones de produccion orientadas al publico general.
- Riesgo elevado de alucinacion y de comportamiento impredecible, agravado por la falta de evaluacion documentada.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan la calidad de forma notable; no se recomiendan para tareas que requieran exactitud.
- Licencia no disponible: no puede confirmarse la legalidad del uso comercial. Se recomienda verificar la licencia del modelo base Gemma antes de cualquier despliegue.
- Repositorio sin descargas ni validacion de la comunidad; no hay evidencia de pruebas de calidad por terceros.
- Uso responsable: restringir a investigacion y entornos controlados, con supervision humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E2B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/AgenticMonarch/Gemma-4-E2B-Uncensored
