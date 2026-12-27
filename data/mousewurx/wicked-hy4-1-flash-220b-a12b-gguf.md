# MouseWurX/Wicked-Hy4.1-Flash-220B-A12B-GGUF

## Resumen

Wicked Hy4.1 Flash 220B A12B GGUF es una cuantizacion extrema del modelo Hy4.1 Flash de Tencent, un modelo de mezcla de expertos (MoE) de 218.938.353.741 parametros totales, publicada por el usuario independiente MouseWurX. La cuantizacion se ha realizado con la tecnica propia del autor denominada WickTrim, que combina imatrix y precision mixta para comprimir el modelo a 1,75 y 2,1 bits por peso en los expertos sin eliminar ninguno de los 512 expertos de cada capa. El resultado son archivos GGUF de 73,3 GB e 79,9 GB, pensados para equipos que no pueden alojar la version completa.

El modelo base es un MoE de 220B con aproximadamente 12B de parametros activos, orientado a generacion de texto y conversacion en ingles. La cuantizacion no es una version oficial de Tencent y el autor declara explicitamente que Tencent no respalda esta distribucion. La licencia heredada es tencent-hy-license.

Es relevante ahora porque demuestra que un MoE de 220B puede ejecutarse en hardware de gama alta de consumo o en estaciones con memoria unificada, a costa de una fidelidad reducida frente al modelo original: el archivo de 1,75 bits coincide con el modelo completo en la siguiente palabra entre el 73% y el 89% de los casos segun el tipo de texto, mientras que el de 2,1 bits lo hace entre el 78% y el 91%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 512 expertos por capa, todos retenidos tras la cuantizacion |
| Parametros totales | 218.938.353.741 (metadatos del Hub) |
| Parametros activos | 12B (indicado en el nombre del modelo: A12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (1,75 bits por peso en expertos), IQ2_XXS (2,1 bits por peso en expertos); tabla de palabras (Engram) a 4 bits en ambos casos |
| Idiomas soportados | ingles (en) |
| Licencia | tencent-hy-license |
| Formato de pesos | GGUF (llama.cpp), dos fragmentos por archivo: modelo y tabla de palabras |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de Tencent con 218.938.353.741 parametros totales, 512 expertos por capa y aproximadamente 12B de parametros activos por token. La cuantizacion WickTrim de MouseWurX mantiene los 512 expertos en todas las capas, sin poda, y aplica precision mixta junto con una matriz de importancia (imatrix) para asignar distintas precisiones a distintos pesos. Cada archivo se entrega en dos piezas: el modelo propiamente dicho y una tabla de palabras denominada Engram, de 35,6 GB a 4 bits, identica en ambos archivos.

El autor documenta que el archivo de 1,75 bits no supera su propio criterio de calidad tras el redondeo: queda un 8% peor en medicina y un 11% peor en ciencia respecto a su plan previo al redondeo, aunque sigue superando a un archivo plano del mismo tamano con un 20% menos de error global. El archivo de 2,1 bits si supera el criterio. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF, DPO u otros) del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y generacion de codigo, con una coincidencia del 89% (1,75 bits) y del 91% (2,1 bits) con el modelo completo en texto de codigo.
- Llamadas a herramientas (tool calling): coincidencia del 88% y 91% respectivamente frente al modelo completo.
- Tareas de dominio cientifico y medico, aunque con mayor deriva: coincidencia del 74% y 77% en ciencia y del 77% y 82% en medicina.
- Conversaciones largas, con coincidencia del 82% y 85%.
- Capacidad multilingue limitada al ingles segun la model card.
- Compatible con endpoints (tag endpoints_compatible) y con el pipeline text-generation.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede mantener conversaciones multi-turno con una deriva moderada (coincidencia del 82% al 85% con el modelo completo en chats largos) en equipos con 80-120 GB de memoria disponible.
- Generacion de codigo offline: con una coincidencia del 89-91% en texto de codigo, es viable para autocompletado y generacion de funciones en entornos sin acceso a la nube, integrado mediante llama.cpp.
- Automatizacion con tool calling en local: la coincidencia del 88-91% en llamadas a herramientas permite construir agentes sencillos que invocan APIs en una estacion de trabajo aislada.
- Procesamiento de documentacion tecnica en ingles: resumenes y extraccion de informacion de articulos cientificos, asumiendo mayor error en ciencia (coincidencia del 74-80%) y evitando decisiones criticas sin revision.
- Evaluacion e investigacion de tecnicas de cuantizacion: los archivos sirven como referencia para comparar WickTrim frente a cuantizaciones planas del mismo tamano en condiciones controladas.
- Prototipado de agentes multi-paso en investigacion: permite probar flujos agenticos con un MoE de 220B en hardware que no admite el modelo completo, aceptando la perdida de fidelidad documentada.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad frente al modelo completo de Tencent: divergencia KL y tasa de coincidencia de la siguiente palabra.

| Texto | Coincidencia 1,75 bits | Coincidencia 2,1 bits | Techo (modelo completo leido dos veces) |
|---|---|---|---|
| Wikipedia | 73% | 78% | 97% |
| Codigo | 89% | 91% | 99% |
| Tareas (jobs) | 83% | 86% | 97-98% |
| Medicina | 77% | 82% | 97% |
| Ciencia | 74% | 80% | 96% |
| Llamadas a herramientas | 88% | 91% | 98% |
| Chats largos | 82% | 85% | 97% |

Divergencia KL (menor es mejor):

| Texto | IQ1_M WickTrim | IQ1_M plano | IQ2_XXS WickTrim | IQ2_XXS plano |
|---|---|---|---|---|
| Wikipedia | 0,5541 | 0,8033 | 0,4012 | 0,5172 |
| Codigo | 0,2371 | 0,3457 | 0,1543 | 0,2103 |
| Tareas | 0,1693 | 0,2564 | 0,1369 | 0,1490 |
| Medicina | 0,6056 | 0,6702 | 0,4006 | 0,4565 |
| Ciencia | 0,7205 | 0,8352 | 0,5068 | 0,6029 |
| Llamadas a herramientas | 0,4655 | 0,4816 | 0,3380 | 0,3764 |
| Chats largos | 0,5040 | 0,5685 | 0,3592 | 0,4101 |

En tareas propias de evaluacion (147 tareas retenidas, un intento): 1,75 bits supero 108 de 147 y 2,1 bits 105 de 147. El archivo de 3 bits de Xylolabs, mucho mayor, promedio 112 en dos intentos. Ninguna de las 302 respuestas quedo atrapada en bucle.

## Requisitos de hardware

- VRAM/memoria estimada: 73,3 GB para IQ1_M (37,7 GB de modelo + 35,6 GB de tabla de palabras) y 79,9 GB para IQ2_XXS (44,2 GB + 35,6 GB). El repositorio completo ocupa 119,4 GB.
- El autor no ha medido como reparte llama.cpp estos archivos entre memoria de GPU y memoria de sistema.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, requieren GPUs con 80 GB o mas (A100 80GB, H100) o configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs de 48 GB. Puede ejecutarse en estaciones con memoria unificada de 128 GB o superior si llama.cpp permite el reparto.
- Despliegue: llama.cpp, senalando al primer fragmento (`-00001-of-00002`) con ambos archivos en la misma carpeta. Compatible con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Bits | Rendimiento frente a Hy4.1 completo |
|---|---|---|---|
| Wicked Hy4.1 Flash IQ1_M (este) | 73,3 GB | 1,75 | 108/147 tareas; coincidencia 73-89% |
| Wicked Hy4.1 Flash IQ2_XXS (este) | 79,9 GB | 2,1 | 105/147 tareas; coincidencia 78-91% |
| Xylolabs Hy4.1-flash IQ2_M | 56,3 GB (sin tabla de palabras) | 2 bits | No medido en los textos del autor |
| AngelSlim Hy4.1 IQ2_CH | 55,2 GB (sin tabla de palabras) | 2 bits | No medido en los textos del autor |
| Xylolabs 3 bits | no disponible | 3 | Promedio 112/147 en dos intentos |

Los archivos de Xylolabs y AngelSlim son mas pequenos porque no incluyen la tabla de palabras de 35,6 GB. El autor indica que no los ha medido en sus textos.

## Limitaciones y advertencias

- Deriva alta frente al modelo completo: incluso a 1,75 bits la coincidencia con la siguiente palabra baja al 73% en Wikipedia y al 74% en ciencia.
- El archivo IQ1_M no supera el criterio de calidad del propio autor tras el redondeo (8% peor en medicina, 11% peor en ciencia respecto a su plan), aunque mejora un 20% a un archivo plano del mismo tamano.
- El archivo IQ2_XXS rinde peor que el archivo de 3 bits de Xylolabs en las tareas del autor (-4,8% con margen de +/-4,4%), diferencia superior al ruido.
- Solo ingles: la model card declara language: en.
- Licencia tencent-hy-license: restricciones de uso comercial no detalladas en la informacion disponible; revisar el archivo LICENSE del repositorio antes de uso en produccion.
- Distribucion no oficial: Tencent no respalda ni avala esta cuantizacion.
- Riesgo de alucinacion no medido explicitamente; la divergencia KL y la menor coincidencia en medicina y ciencia sugieren mayor propension a errores en dominios especializados.
- El reparto de memoria GPU/sistema de llama.cpp para estos archivos no esta medido.
- Longitud de contexto no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Wicked-Hy4.1-Flash-220B-A12B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Informe tecnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Codigo en GitHub: https://github.com/MouseWurX/WickTrim
- Perfil del autor: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Licencia: https://huggingface.co/MouseWurX/Wicked-Hy4.1-Flash-220B-A12B-GGUF/blob/main/LICENSE
- Cuantizacion comparable de Xylolabs: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
