# MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF

## Resumen
Wicked Qwen4 35B A3B GGUF es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B, desarrollada por MouseWurX mediante su metodo propio "WickTrim" con imatrix y precision mixta, orientada a ejecucion local en llama.cpp. El modelo base pertenece a la familia Qwen4 de Alibaba y es un modelo de mezcla de expertos (MoE) con 35B de parametros en su nombre comercial y 3B activos por token; los metadatos del Hub registran 56.376.690.560 parametros en los pesos completos.

La relevancia de esta ficha reside en que reduce un modelo MoE originalmente orientado a servidor a archivos de entre 24 y 37 GB, con el objetivo de que pueda caber en GPU de consumo y en configuraciones de un solo equipo. El autor publica comparativas de fidelidad frente al modelo original y frente a las cuantizaciones estandar de llama.cpp, con mejoras declaradas a igual tamano. La variante se etiqueta como "uncensored", lo que implica que se tramitan los rechazos del modelo original y debe evaluarse con cautela en produccion.

Cabe advertir que Qwen4 no aparece en el catalogo publico de Alibaba que puede verificarse con la informacion disponible; los datos de arquitectura de detalle y contexto del modelo base no figuran en la informacion proporcionada, por lo que se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), modelo base Qwen4-35B-A3B; detalle de capas y atencion no disponible |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | 3B segun nomenclatura A3B; detalle no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_M (24,1 GB), Q2_K (25,1 GB), IQ3_XXS (26,1 GB), IQ3_S (27,2 GB), Q3_K_M (29,4 GB), IQ4_XS (31,1 GB), Q4_K_M (33,7 GB), Q5_K_M (37,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos de Qwen con activacion de aproximadamente 3B parametros por token. El autor indica que la cuantizacion se realiza con imatrix y precision mixta, y que cada archivo incorpora una correccion ("small fix") presente tambien en los archivos de comparacion de llama.cpp. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO en el modelo base.

La innovacion tecnica de esta variante es el metodo WickTrim, que el autor documenta en un informe tecnico y recomienda descargar el archivo mas grande que quepa en la GPU con margen para el contexto. En los archivos GGUF de esta familia, 11,5 GB corresponden a la tabla de embeddings, que puede residir en memoria del sistema y no en VRAM, de modo que el consumo en GPU es inferior al tamano del archivo. El autor declara que el modelo puede procesar imagenes con un archivo adicional, pero no detalla el componente multimodal ni su formato.

## Capacidades
- Generacion de texto conversacional en formato chat.
- Razonamiento y generacion de codigo (evaluados por el autor sobre codigo C y C++ de llama.cpp).
- Capacidad multimodal declarada: el autor indica que procesa imagenes con un archivo adicional, sin detallar el mecanismo.
- Ejecucion en llama.cpp, con soporte compatible con endpoints.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso
- Inferencia local en estacion de trabajo con una GPU de 24 GB: cargar IQ2_M o Q2_K para ejecutar un MoE de nombre comercial 35B con 12-13 GB en VRAM y el resto de la tabla de embeddings en RAM del sistema.
- Asistente de programacion en local: usar Q4_K_M o Q5_K_M sobre una GPU de 24-32 GB para tareas de autocompletado y explicacion de codigo C/C++, donde el autor reporta un 96,2 % y un 96,6 % de coincidencia con el modelo original en la eleccion del siguiente token.
- Prototipado de agentes conversacionales sin enviar datos a servicios externos: despliegue en llama.cpp u Ollama con contexto corto y trafico moderado de un solo usuario.
- Evaluacion de cuantizaciones en investigacion: comparar fidelidad de IQ frente a Q_K con los datos de WikiText-2 y codigo que publica el autor, como referencia metodologica para estudios de compresion.
- Analisis de imagenes en local: siempre que se anada el archivo adicional que menciona el autor, sin detalles disponibles sobre calidad o resolucion.
- Generacion de contenido sin filtros de seguridad en entornos controlados: la etiqueta "uncensored" implica que se ha retirado el rechazo del modelo original, util en tareas de redaccion creativa o analisis de contenido sensible con supervisión humana.
- Pruebas de ajuste fino y destilacion sobre una base MoE compacta: usar los pesos GGUF solo para evaluacion, no para entrenamiento, ya que el formato GGUF no es apto para reentrenar.

## Benchmarks y rendimiento
El autor no publica benchmarks academicos (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad: coincidencia con la eleccion del siguiente token del modelo original, sobre el test de WikiText-2 y sobre codigo C/C++ de llama.cpp.

| Archivo | Descarga | VRAM | Wikipedia, WickTrim | Wikipedia, llama.cpp | Codigo, WickTrim | Codigo, llama.cpp |
|---|---|---|---|---|---|---|
| IQ2_M | 24 GB | 12 GB | 83,3 % | 75,3 % | 91,6 % | 88,6 % |
| Q2_K | 25 GB | 13 GB | 85,6 % | 76,4 % | 92,5 % | 88,9 % |
| IQ3_XXS | 26 GB | 14 GB | 86,9 % | 80,8 % | 93,4 % | 90,4 % |
| IQ3_S | 27 GB | 15 GB | 88,3 % | 83,3 % | 94,0 % | 92,2 % |
| Q3_K_M | 29 GB | 17 GB | 90,4 % | 84,6 % | 95,1 % | 92,8 % |
| IQ4_XS | 31 GB | 19 GB | 91,3 % | 87,9 % | 95,5 % | 94,5 % |
| Q4_K_M | 34 GB | 21 GB | 92,1 % | 88,9 % | 96,2 % | 94,8 % |
| Q5_K_M | 37 GB | 25 GB | 92,9 % | 91,4 % | 96,6 % | 96,1 % |

El autor incluye ademas graficos de error (distancia a la distribucion del modelo original) frente a otros fabricantes de cuantizaciones: Xylolabs (GSQ-RCO y archivos regulares), ISTA DASLab y Unsloth. En sus graficos, WickTrim presenta menor error que llama.cpp en todos los tamanos y compite con Unsloth, que lidera por debajo de 19 GB en codigo segun el propio autor.

## Requisitos de hardware
- VRAM para inferencia: 12 GB (IQ2_M), 13 GB (Q2_K), 14 GB (IQ3_XXS), 15 GB (IQ3_S), 17 GB (Q3_K_M), 19 GB (IQ4_XS), 21 GB (Q4_K_M) y 25 GB (Q5_K_M), segun el autor, sin contar el espacio para el contexto.
- Memoria del sistema: al menos 11,5 GB adicionales para la tabla de embeddings si no se carga en GPU.
- GPU recomendadas: RTX 3090 o RTX 4090 de 24 GB para IQ2_M a Q4_K_M; A6000, L40S o RTX 5090 de 32 GB para Q4_K_M y Q5_K_M con contexto amplio; A100 u H100 para mayor concurrencia.
- Cabe en GPU de consumo: si, desde tarjetas de 12 GB con IQ2_M hasta 24 GB con Q4_K_M, siempre con el resto en RAM.
- Opciones de despliegue: llama.cpp, Ollama, y backends compatibles con GGUF; el autor no detalla soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | WickTrim Qwen4 35B A3B | Cuantizaciones llama.cpp | Unsloth | ISTA DASLab |
|---|---|---|---|---|
| Parametros | 56,4B totales, 3B activos | mismos | mismos | mismos |
| Formato | GGUF | GGUF | GGUF | GGUF |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Error en Wikipedia a 12 GB | 0,181 | 0,374 | 0,189 | 0,206 |
| Error en codigo a 12 GB | 0,201 | 0,325 | 0,159 | 0,210 |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible | no disponible |
| Disponibilidad | Hub, 43 671 descargas, 1 like | llama.cpp | Hub y otros | Hub y otros |

Comparativa (comparativa de cuantizaciones del mismo modelo base, no de modelos distintos): frente a un modelo denso de 35B, un MoE con 3B activos ofrece menor coste por token, pero los datos de latencia y contexto no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Alucinacion: la cuantizacion a 2-3 bits introduce desviaciones en la eleccion del siguiente token de entre el 7 % y el 17 % respecto al modelo original, lo que puede traducirse en errores factuales adicionales.
- Etiqueta "uncensored": el autor ha eliminado los rechazos del modelo original; el modelo puede generar contenido inapropiado y requiere filtros propios en produccion.
- Riesgo de licencia: la cuantizacion declara Apache 2.0 enlazando a la licencia del modelo base, pero no se verifican las condiciones de Alibaba para modelos derivados ni existe declaracion de respaldo por parte de Alibaba.
- El autor aclara que no es una version oficial de Alibaba y que Alibaba no lo respalda.
- Idiomas y contexto: no disponibles; no se puede garantizar cobertura multilingue ni contextos largos.
- Vision: solo con un archivo adicional no especificado; no apta para produccion multimodal sin validacion.
- Repositorio de 444,9 GB con archivos de hasta 37 GB; problemas de descarga, almacenamiento y gestion en entornos con cuota.
- La comparativa con llama.cpp usa archivos con la misma correccion aplicada, segun el autor; con otros backends el rendimiento puede variar.
- A 2026-12-28 el repositorio tiene 1 like y una actualizacion reciente; el numero de descargas (43 671) indica interes pero no calidad verificada de forma independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Informe tecnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Codigo: https://github.com/MouseWurX/WickTrim
- Perfil del autor: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Informe Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Grafico de error en Wikipedia: https://mousewurx-wicktrim-paper.static.hf.space/graphs/qwen4-makers-wiki.svg
- Grafico de error en codigo: https://mousewurx-wicktrim-paper.static.hf.space/graphs/qwen4-makers-code.svg
