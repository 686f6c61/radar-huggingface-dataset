# MouseWurX/Wicked-Glimmer1.5-30B-Muse-GGUF

## Resumen
Wicked Glimmer1.5 30B Muse GGUF es una coleccion de cuantizaciones GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por MouseWurX bajo su metodo propio denominado WickTrim (imatrix con precision mixta y seleccion de escalado). Su proposito es reducir el modelo base de aproximadamente 27.854 millones de parametros a tamanos entre 10,7 GB y 19,8 GB para que pueda ejecutarse en GPU de consumo con llama.cpp, manteniendo el error de cuantizacion lo mas bajo posible.

La relevancia actual reside en que el autor publica los errores medidos frente a otras cuantizaciones competidoras (GSQ-RCO de Xylolabs e ISTA DASLab, y las de Unsloth), lo que permite comparar objetivamente la fidelidad de cada archivo respecto al modelo original. El repositorio tiene 213,5 GB en total y acumula 13.145 descargas.

Se trata de una version no oficial: el modelo original es de Meta y el autor declara explicitamente que Meta no respalda esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hijo del modelo base Muse-Glimmer-1.5-30B, del que no se detalla arquitectura) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M (GGUF, precision mixta con imatrix) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Tabla de archivos publicados por el autor:

| Archivo | Descarga | Memoria grafica estimada | Error Wikipedia | Error C | Error otro codigo |
|---|---|---|---|---|---|
| 10.7GB-IQ2_XXS | 10,7 GB | 10,1 GB | 0,108 | 0,084 | 0,091 |
| 11.5GB-IQ3_XXS | 11,5 GB | 10,9 GB | 0,079 | 0,062 | 0,066 |
| 14.1GB-Q3_K_M | 14,1 GB | 13,3 GB | 0,034 | 0,026 | 0,032 |
| 15.3GB-IQ4_XS | 15,3 GB | 14,5 GB | 0,024 | 0,031 | 0,034 |
| 16.9GB-Q4_K_M | 16,9 GB | 16,2 GB | 0,011 | 0,015 | 0,017 |
| 19.8GB-Q5_K_M | 19,8 GB | 18,9 GB | 0,005 | 0,006 | 0,006 |

El error mide cuanto se aleja la prediccion del siguiente token del modelo cuantizado respecto a la del modelo completo; valores mas bajos indican mayor fidelidad.

## Arquitectura y entrenamiento
Esta ficha corresponde a una cuantizacion, no a un modelo entrenado desde cero. El modelo de partida es meta-models/Muse-Glimmer-1.5-30B (relacion base_model_relation: quantized), del cual no se documentan en la informacion disponible ni arquitectura detallada, ni volumen de tokens de entrenamiento, ni metodo de alineacion (RLHF/DPO).

La innovacion tecnica del repositorio es el metodo WickTrim, que combina calibracion con imatrix, precision mixta por capas y ajuste de escalado. Segun el autor, los tres archivos mas pequenos se seleccionaron mediante estas puntuaciones y, en los de 10,7 GB y 11,5 GB, tambien se eligio el ultimo paso de escalado a partir de ellas. El autor advierte que estas puntuaciones se evaluaron sobre texto nuevo que el proceso de calibracion no habia visto.

## Capacidades
- Generacion de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Ejecucion local en llama.cpp y en cualquier aplicacion basada en llama.cpp que soporte Muse Glimmer 1.5, con soporte de plantilla de chat mediante la opcion --jinja.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades sobre codigo (C y otros lenguajes), evaluadas indirectamente a traves del error de prediccion por token.
- Generacion de texto general en estilo enciclopedico, evaluada sobre texto de Wikipedia.
- Soporte multimodal: no disponible; el autor indica que estos archivos gestionan solo texto.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso
- Ejecucion local en GPU de 12 GB: el archivo 10.7GB-IQ2_XXS ocupa unos 10,1 GB de memoria grafica y deja margen para el contexto de conversacion. El autor recomienda empezar por el para tarjetas de 12 GB (sin haberlo probado el mismo en esas tarjetas).
- Ejecucion local en GPU de 16 GB: el archivo 14.1GB-Q3_K_M (13,3 GB de memoria) reduce el error a aproximadamente un tercio del de IQ2_XXS en Wikipedia (0,034 frente a 0,108), siendo la opcion recomendada para ese rango de VRAM.
- Asistencia de programacion en produccion ligera: los archivos Q4_K_M y Q5_K_M alcanzan errores muy bajos en codigo C (0,015 y 0,006) y otro codigo (0,017 y 0,006), lo que los hace adecuados para autocompletado y revision de codigo con fidelidad cercana al modelo completo.
- Servidor de chat autoalojado: despliegue mediante llama-server -m <archivo>.gguf --jinja -ngl 99 para ofrecer un endpoint de generacion de texto compatible con clientes preparados para plantillas jinja.
- Aplicaciones con presupuesto de VRAM ajustado en servidores: en tarjetas de 24 GB o superiores, Q5_K_M (19,8 GB) ofrece la mayor fidelidad de la coleccion, con errores por debajo de 0,006 en las tres metricas.
- Prototipado e investigacion sobre cuantizacion: la coleccion incluye errores medidos frente a alternativas de Unsloth, Xylolabs e ISTA DASLab, lo que la hace util como material de referencia para estudio comparativo de politicas de cuantizacion.

## Benchmarks y rendimiento
El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Publica metricas propias de error de prediccion del siguiente token respecto al modelo completo:

| Metrica (error, menor es mejor) | IQ2_XXS 10,7 GB | IQ3_XXS 11,5 GB | Q3_K_M 14,1 GB | IQ4_XS 15,3 GB | Q4_K_M 16,9 GB | Q5_K_M 19,8 GB |
|---|---|---|---|---|---|---|
| Wikipedia | 0,108 | 0,079 | 0,034 | 0,024 | 0,011 | 0,005 |
| Codigo C | 0,084 | 0,062 | 0,026 | 0,031 | 0,015 | 0,006 |
| Otro codigo | 0,091 | 0,066 | 0,032 | 0,034 | 0,017 | 0,006 |

Comparaciones que el autor cita explicitamente: en 10,7 GB, WickTrim tiene un 11 % menos de error que Unsloth UD-IQ2_XXS en texto de Wikipedia, un 22 % menos en codigo C y un 21 % menos en otro codigo; frente a IQ2_XXS de Xylolabs, un 8 %, 28 % y 30 % menos respectivamente. El autor tambien indica que en 14,1 GB y 15,3 GB los archivos de otros autores pueden ser preferibles en algunos casos.

## Requisitos de hardware
- VRAM estimada: entre 10,1 GB (IQ2_XXS) y 18,9 GB (Q5_K_M) segun el archivo, mas espacio adicional para la ventana de contexto.
- GPU recomendadas: el autor sugiere empezar con el archivo de 10,7 GB en tarjetas de 12 GB y con el de 14,1 GB en tarjetas de 16 GB, aclarando que no los ha probado en esas tarjetas. Para Q5_K_M se necesita una GPU con al menos 24 GB de VRAM (por ejemplo, clase RTX 4090 o superiores).
- Cabe en GPU de consumo: si, desde 12 GB de VRAM con IQ2_XXS o IQ3_XXS, y desde 16 GB con Q3_K_M.
- Opciones de despliegue: llama.cpp y cualquier aplicacion basada en el que soporte Muse Glimmer 1.5; ejemplo oficial: llama-server -m Wicked-Glimmer1.5-30B-Muse-11.5GB-IQ3_XXS.gguf --jinja -ngl 99. Compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Cuantizacion | Tamano (Wikipedia) | Tamano (C) | Tamano (otro codigo) | Licencia |
|---|---|---|---|---|
| WickTrim (este repo), 10,7 GB | 0,108 | 0,084 | 0,091 | apache-2.0 |
| Xylolabs GSQ-RCO, 10 GB | 0,118 | 0,117 | 0,130 | no disponible |
| Unsloth UD-IQ2_XXS, 10 GB | 0,121 | 0,109 | 0,115 | no disponible |
| ISTA DASLab GSQ-RCO, 10 GB | 0,169 | 0,163 | 0,189 | no disponible |
| WickTrim, 18,5 GB (Q5_K_M, 19,8 GB) | 0,005 | 0,006 | 0,006 | apache-2.0 |
| Unsloth, 18,5 GB | 0,007 | 0,008 | 0,008 | no disponible |
| Xylolabs regular, 18,5 GB | 0,006 | 0,010 | 0,010 | no disponible |

Nota: la grafica de Wikipedia del autor incluye el punto WickTrim 18,5 GB con error 0,005, mientras que la tabla de descargas lista Q5_K_M en 19,8 GB; no se detalla la correspondencia exacta entre ambos datos. El autor aclara que los archivos "regular" de Xylolabs son los generados con la mezcla propia de tipos de llama.cpp.

## Limitaciones y advertencias
- Version no oficial: el modelo original es de Meta; el autor declara que Meta no respalda ni avala esta cuantizacion.
- Solo texto: el autor indica explicitamente que estos archivos gestionan unicamente texto.
- Fidelidad imperfecta: el propio autor advierte que todo proceso de reduccion altera las respuestas respecto al modelo original; incluso en IQ2_XXS el error de prediccion es de 0,108 en Wikipedia.
- Recomendaciones de hardware no verificadas: las sugerencias para tarjetas de 12 GB y 16 GB se derivaron de los tamanos de archivo y el autor indica que no las ha probado en esas GPU.
- Dependencia de variedad de backend: requiere aplicaciones basadas en llama.cpp que soporten Muse Glimmer 1.5; el soporte en otras herramientas (vLLM, TGI) no se documenta.
- Idiomas: no disponibles; no se puede confirmar cobertura multilingue ni comportamiento en castellano.
- Sesgos y alucinaciones: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 en los archivos de cuantizacion; las condiciones del modelo base deben consultarse en su propio repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Wicked-Glimmer1.5-30B-Muse-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper tecnico (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Codigo en GitHub: https://github.com/MouseWurX/WickTrim
- Perfil del autor: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Cuantizaciones Xylolabs GSQ-RCO: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Cuantizaciones ISTA DASLab GSQ-RCO: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Graficas de error: https://mousewurx-wicktrim-paper.static.hf.space/graphs/glimmer-fresh-wiki.svg, https://mousewurx-wicktrim-paper.static.hf.space/graphs/glimmer-fresh-c.svg, https://mousewurx-wicktrim-paper.static.hf.space/graphs/glimmer-fresh-other.svg
- Articulos referenciados en los tags: arxiv:2505.22988 y arxiv:2611.26157
