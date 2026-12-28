# m4ck/Muse-Glimmer-1.5-30B-DFlash2-Polish

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-Polish es un modelo drafter publicado por el usuario m4ck en Hugging Face, derivado por ajuste fino de meta-models/Muse-Glimmer-1.5-30B-assistant, el drafter DFlash 2 de Meta para el modelo Muse Glimmer 1.5 de 30.000 millones de parametros. Su funcion es exclusivamente acelerar la generacion de texto mediante decodificacion especulativa: propone tokens que el modelo objetivo verifica, de modo que el contenido de las respuestas no cambia y solo mejora la velocidad de escritura. El ajuste adicional se ha realizado sobre todo con texto en polaco, de ahi el sufijo Polish de la ficha.

El modelo pesa 2.772.159.744 parametros (unos 2,77 B) en formato safetensors BF16, ocupa 6,3 GB en el repositorio y conserva el diseno y el formato de configuracion del drafter original de Meta. El repositorio incluye ademas una version comprimida a 2-3 bits (STQ_PAIR1) para el motor Basalt, que reduce la huella en tarjeta de 1,74 GiB a 0,875 GiB, junto con un script para insertar el drafter en un paquete STQ de Muse Glimmer.

Su relevancia actual reside en que la decodificacion especulativa es una de las palancas practicas para reducir la latencia de entornos de inferencia en produccion, y este drafter mejora la tasa de aceptacion de tokens en tareas en polaco (de 2,17 a 2,40 tokens aceptados por ventana en ensayos en polaco y de 5,55 a 5,92 en analisis en polaco), manteniendo el rendimiento en ingles. La licencia es Apache 2.0, igual que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash 2 (etiquetado con el tag qwen3; layout identico al drafter de Meta) |
| Parametros totales | 2.772.159.744 (2,77 B) |
| Parametros activos | No disponible (no se declara como modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo (safetensors); STQ_PAIR1 de 2-3 bits en basalt/stq/ para Basalt |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors + config.json); cuantizado en basalt/stq/ para Basalt |

## Arquitectura y entrenamiento

Se trata de un drafter para decodificacion especulativa basado en la arquitectura DFlash 2 de Meta, con el mismo diseno, layout de pesos y archivo de configuracion que meta-models/Muse-Glimmer-1.5-30B-assistant. En este esquema, el drafter genera propuestas de tokens (hasta 8 borradores por ventana en la evaluacion publicada) que el modelo Muse Glimmer verifica despues, por lo que la calidad de las respuestas finales la decide el modelo principal y no el drafter.

El entrenamiento parte del drafter de Meta y aplica un ajuste adicional «tuned further, mostly on Polish text», es decir, centrado en textos en polaco. La model card solo publica cifras de aceptacion por ventana sobre textos reservados (held-out): 2,40 frente a 2,17 tokens aceptados en ensayos en polaco; 5,92 frente a 5,55 en analisis en polaco; 4,23 frente a 4,15 en razonamiento largo (thinking); 3,51 frente a 3,52 en ingles; y 5,06 frente a 4,91 en el conjunto de todos los textos. No se detallan volumen de tokens, composicion del dataset ni tecnicas de alineamiento (RLHF/DPO) en la informacion disponible.

## Capacidades

- Decodificacion especulativa: propone hasta 8 tokens borrador por ventana, que el modelo objetivo Muse Glimmer verifica; no genera respuestas por si solo.
- Mejora de aceptacion en polaco: tasa de tokens aceptados por ventana mas alta que el drafter original de Meta en ensayos y analisis en polaco.
- Preservacion del rendimiento en ingles: 3,51 tokens aceptados por ventana frente a 3,52 del drafter de Meta.
- Compatibilidad con razonamiento largo: se evaluo sobre textos de thinking largo, con 4,23 tokens aceptados por ventana frente a 4,15.
- Formatos duales: BF16 en safetensors y STQ_PAIR1 de 2-3 bits para Basalt.
- Integracion en paquetes STQ de Muse Glimmer mediante el script basalt/insert_drafter.py.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia en polaco en produccion: sirve como drafter acoplado a Muse Glimmer 1.5 30B para reducir la latencia en generacion de texto en polaco, con una tasa de aceptacion de 2,40 tokens por ventana en ensayos y 5,92 en analisis, superior a la del drafter original.
- Despliegue en Basalt con presupuesto de VRAM ajustado: la variante STQ_PAIR1 ocupa 0,875 GiB en tarjeta frente a 1,74 GiB del BF16, lo que permite anadir el drafter a un paquete STQ de Muse Glimmer sin duplicar el consumo de memoria.
- Generacion de ensayos y contenido largo en polaco: en tareas de redaccion en polaco, donde el drafter alcanza 2,40 tokens aceptados por ventana, reduce el tiempo de respuesta del modelo de 30B al amortizar varias pasadas del modelo objetivo.
- Analisis de documentos en polaco: en tareas de analisis, el incremento de 5,55 a 5,92 tokens aceptados por ventana se traduce directamente en mayor velocidad de salida para resumenes y extraccion de informacion.
- Razonamiento con modo thinking extenso: en generaciones con cadenas de pensamiento largas, el drafter mantiene una aceptacion de 4,23 tokens por ventana, lo que beneficia a pipelines que necesitan respuestas razonadas con menor latencia.
- Integracion en pipelines existentes de Muse Glimmer STQ: el script insert_drafter.py permite inyectar el drafter en una copia de un paquete STQ de Muse Glimmer y obtener un nuevo paquete listo para servir con Basalt, sin cambiar el modelo principal ni su formato.
- Evaluacion comparativa de drafters para modelos de 30B: al compartir layout con el drafter de Meta y publicar metricas de aceptacion en cinco categorias de texto, sirve como referencia en estudios de decodificacion especulativa en entornos multilingues polaco-ingles.

## Benchmarks y rendimiento

| Tokens aceptados por ventana (8 borradores, textos reservados) | Meta (original) | Este modelo |
|---|---:|---:|
| Ensayos en polaco | 2,17 | 2,40 |
| Analisis en polaco | 5,55 | 5,92 |
| Razonamiento largo (thinking) | 4,15 | 4,23 |
| Ingles | 3,52 | 3,51 |
| Conjunto completo de textos | 4,91 | 5,06 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden la tasa de aceptacion del drafter y no la calidad de las respuestas, que depende del modelo objetivo Muse Glimmer.

## Requisitos de hardware

- Inferencia: al ser un drafter y no un modelo generador completo, debe ejecutarse junto a Muse Glimmer 1.5 30B; las cifras de VRAM corresponden solo al drafter.
- VRAM para el drafter en BF16: 1,74 GiB en tarjeta, segun la model card.
- VRAM para el drafter en STQ_PAIR1 (2-3 bits): 0,875 GiB en tarjeta.
- Tamano del repositorio: 6,3 GB, que incluye pesos completos en distintas variantes.
- GPU recomendadas: no disponibles en la informacion proporcionada; el requisito dominante sera el del modelo objetivo de 30B.
- Cabe en GPU de consumo: no se especifica en la informacion proporcionada; debe evaluarse en conjunto con el modelo Muse Glimmer y la precision elegida.
- Opciones de despliegue: Basalt es el motor explicitamente soportado (variante STQ_PAIR1), con el requisito de la PR #5181 de Basalt; otros motores como vLLM, llama.cpp, Ollama o TGI no aparecen en la informacion disponible.
- Latencia y throughput: no se publican valores absolutos; solo tasas de aceptacion por ventana como proxy indirecto de la aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tokens aceptados/ventana, todos los textos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| m4ck/Muse-Glimmer-1.5-30B-DFlash2-Polish (este) | 2,77 B | No disponible | 5,06 | Apache 2.0 | Hugging Face; 0 descargas y 0 likes en el momento de la consulta |
| meta-models/Muse-Glimmer-1.5-30B-assistant (drafter original de Meta) | No disponible | No disponible | 4,91 | Apache 2.0 (segun la model card de este repositorio) | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (modelo objetivo) | 30 B (segun el nombre) | No disponible | No aplica (no es drafter) | No disponible | Hugging Face |

Los dos drafters comparten arquitectura y layout de pesos; las diferencias publicadas son la mejora de 4,91 a 5,06 tokens aceptados por ventana en el conjunto completo y los incrementos especificos en polaco (2,17 a 2,40 en ensayos; 5,55 a 5,92 en analisis), con una ligera perdida en ingles (3,52 a 3,51). No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Un drafter no es un modelo generador: no debe usarse solo; sin el modelo objetivo Muse Glimmer 1.5 30B no produce respuestas utiles.
- Las metricas publicadas son de aceptacion de tokens por ventana sobre textos reservados, no de calidad de respuesta; este modelo es de fecha 2026-12-28 y usa datos selectivos, pero la model card acota las pruebas a cinco categorias de texto.
- Cobertura linguistica limitada a polaco e ingles; el ajuste centrado en polaco no garantiza el mismo comportamiento en otros idiomas.
- En ingles la mejora es nula (3,51 frente a 3,52), de modo que el beneficio solo es claro en polaco y en el conjunto global.
- La variante cuantizada STQ_PAIR1 de 2-3 bits requiere la PR #5181 de Basalt, no fusionada por defecto en la informacion disponible, y sus pesos comprimidos pueden introducir perdida adicional de aceptacion no documentada.
- Repositorio no oficial (el autor indica «Unofficial»): sin revision de seguridad, sin garantia de mantenimiento y con 0 descargas y 0 likes en el momento de la consulta.
- Licencia Apache 2.0, permisiva para uso comercial, pero al derivar de los pesos de Meta conviene verificar los terminos del modelo base en su repositorio original.
- Riesgo de alucinacion: no aplica directamente al drafter, ya que el modelo objetivo verifica cada token; el riesgo del sistema recae en Muse Glimmer.
- Sin datos de sesgos, contexto maximo, requisitos de hardware del sistema completo ni resultados de benchmarks de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/m4ck/Muse-Glimmer-1.5-30B-DFlash2-Polish
- Modelo base (drafter de Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Basalt (repositorio): https://github.com/jesdga95/basalt
- Basalt, PR #5181: https://github.com/jesdga95/basalt/pull/5181
