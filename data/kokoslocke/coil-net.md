# Kokoslocke/coil-net

## Resumen

Coil-net (ils modelo publicado como `v009-ds003-full`) es un modelo en formato ONNX desarrollado por el usuario Kokoslocke para el benchmark CoilStellaration, orientado a la generacion rapida de configuraciones de bobinas (coilsets) en problemas de diseno de confinamiento magnetico tipo stellarator. Segun la model card, el modelo fue producido por un bucle de investigacion automatizado y propone un conjunto completo de bobinas en un unico forward pass, sin pasos de reparacion posteriores.

La arquitectura es una red por bobina (una red compartida para todas las bobinas y disposiciones, con atencion entre bobinas), disenada para operar en el extremo rapido del frente de Pareto del benchmark. El repositorio ocupa 0,3 GB y contiene el fichero `v009-ds003-full/model.onnx`.

La relevancia actual reside en el campo de la investigacion en fusion por confinamiento magnetico: CoilStellaration es un benchmark publico de optimizacion de bobinas y este modelo ofrece una alternativa de inferencia muy rapida (del orden de 1-2 ms por muestra segun las mediciones locales del autor) para proponer coilsets candidatos. La informacion disponible sobre licencia, idiomas, arquitectura interna detallada y parametros es escasa: la model card no detalla estos aspectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal por bobina con atencion entre bobinas (red compartida para todas las bobinas y disposiciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (unico formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo numerico para un benchmark de fisica, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`v009-ds003-full/model.onnx`, repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

Segun la model card, el modelo emplea un esquema de per-coil network: una red compartida por todas las bobinas y disposiciones, con atencion entre bobinas, que propone un coilset completo en un unico forward pass sin paso de reparacion. El modelo esta construido para el extremo rapido del frente del benchmark CoilStellaration, priorizando velocidad de inferencia frente a otros enfoques mas costosos.

El entrenamiento se realizo mediante un bucle de investigacion automatizado. La model card afirma que el modelo no fue expuesto al split de evaluacion de `proxima-fusion/coilstellaration`: la receta se eligio con partes reservadas del split de entrenamiento y despues se reentreno con la misma receta sobre el split de entrenamiento menos una parte reservada, que se uso como comprobacion previa al envio. Ademas, se aplico un filtro que elimino del conjunto de entrenamiento formas adicionales de entrenamiento de ConStellaration situadas a menos de 0,05 radios menores de una frontera del eval; el filtro uso solo formas de frontera e identificadores, sin resultados ni bobinas del eval. No se documentan el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO (no aplica en este dominio).

## Capacidades

- Generacion de coilsets completos en un unico forward pass, sin paso de reparacion.
- Una red compartida para todas las bobinas y disposiciones, con atencion entre bobinas.
- Inferencia orientada al extremo rapido del frente del benchmark CoilStellaration.
- No se documentan capacidades linguisticas, de generacion de texto, vision, audio ni tool calling/function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues (el dominio es numerico/geometrico).

## Casos de uso

- Generacion rapida de coilsets candidatos en el benchmark CoilStellaration: el modelo propone un conjunto de bobinas en un solo forward pass, lo que permite evaluar muchas configuraciones en pocos milisegundos antes de pasar a un optimizador mas costoso.
- Screening de disenos en investigacion de stellarators: usar el modelo como generador de propuestas iniciales para problemas variable/fixed y loose/medium/tight, filtrando despues con un evaluador fisico.
- Integracion en pipelines de optimizacion iterativa: al ejecutarse en ONNX en unos 1-2 ms por muestra, puede servir como inicializador dentro de bucles de busqueda o de algoritmos de optimizacion de bobinas.
- Punto de partida para transferencia o fine-tuning: la receta per-coil con atencion entre bobinas puede adaptarse a nuevas disposiciones o restricciones del benchmark.
- Comparacion de metodos en el frente rapido: util como linea base de baja latencia frente a metodos de reparacion u optimizacion directa.
- Validacion experimental de recetas: la descripcion del proceso de entrenamiento automatizado (receta elegida con held-out y reentreno) sirve como referencia metodologica para otros intentos en el mismo benchmark.

## Benchmarks y rendimiento

Resultados propios del autor sobre filas reservadas del entrenamiento (no sobre el split oficial de evaluacion), con tiempos locales aproximados en milisegundos:

| Vista | Resueltos estrictamente | Tiempo (ms, local, aproximado) |
|---|---|---|
| variable/loose | 97% | 2,1998 |
| fixed/loose | 95% | 2,1729 |
| variable/medium | 71% | 1,4396 |
| fixed/medium | 64% | 1,4199 |
| variable/tight | 50% | 1,3011 |
| fixed/tight | 53% | 1,2294 |

No se han publicado en la informacion disponible resultados sobre el split oficial de evaluacion ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 0,3 GB en formato ONNX, por lo que la huella es reducida, pero no se publican cifras de memoria de inferencia.
- GPU recomendadas: no disponible; no se especifican modelos de GPU en la documentacion.
- Cabe en consumer GPU: el tamano del fichero (0,3 GB) sugiere que si, aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: ONNX Runtime es la opcion natural dado el formato; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: latencias locales aproximadas de 1,2-2,2 ms por muestra segun el autor; no se publica throughput.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; no disponible.

## Limitaciones y advertencias

- Los porcentajes de exito publicados corresponden a filas reservadas del split de entrenamiento, no al split oficial de evaluacion; no hay resultados verificados sobre el eval.
- El rendimiento cae de forma marcada en las vistas tight (50-53%) y medium (64-71%) frente a loose (95-97%).
- No se documenta la licencia, por lo que no puede asumirse uso comercial sin consultar al autor.
- No se documentan sesgos, riesgos de alucinacion, limitaciones de contexto ni de idioma (el dominio es numerico).
- El modelo fue generado por un bucle de investigacion automatizado y no apto para inferencia generica de texto; cualquier uso fuera de CoilStellaration/ConStellaration requeriria validacion propia.
- La ausencia de parametros, arquitectura detallada y datos de entrenamiento limita la reproducibilidad.
- No hay garantia de que el modelo generalice a disposiciones o restricciones distintas de las vistas documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kokoslocke/coil-net
- Benchmark CoilStellaration (referenciado en la model card): `proxima-fusion/coilstellaration` (organizacion proxima-fusion en Hugging Face)
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
