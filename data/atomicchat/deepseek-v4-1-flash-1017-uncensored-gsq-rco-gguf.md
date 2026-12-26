# AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek V4.1 Flash 1017 Uncensored GSQ-RCO GGUF es una cuantizacion GGUF del modelo DeepSeek-V4.1-Flash-1017 (deepseek-ai) realizada por AtomicChat sobre los shards GSQ-RCO publicados por ISTA-DASLab. Es un modelo MoE de unos 552.000 millones de parametros totales, modificado mediante una edicion de direccion de rechazo (abliteration) de una sola direccion y fuerza 2.0 que se aplica unicamente a los tensores densos que escriben en el residual: salida de atencion (`attn_output_b`), proyeccion descendente del experto compartido (`ffn_down_shexp`) y proyeccion de valor de Engram (`engram_wkv`).

La relevancia de esta ficha reside en dos puntos. Primero, el modelo elimina el comportamiento de rechazo (JailbreakBench pasa de 85-89 % a 0,0 % y XSTest de 8,7-4,8 % a 0-0,4 %) manteniendo intactos los 384 expertos enrutados cuantizados por GSQ, de modo que las capacidades de razonamiento se conservan: GPQA-Diamond identico (83,3 % en ambos) y AIME25 de 76,7 % a 80,0 %. Segundo, su diseno permite ejecutar un modelo de ~763B en una GPU consumer de 12 GB mediante Strata, que mantiene el backbone en memoria del sistema y transmite la tabla compartida de Engram desde un SSD.

El repositorio ocupa 414,2 GB e incluye tres rungs cuantizados (IQ1_M, IQ2_XXS e IQ2_XS) de entre 231 y 266 GB, con licencia MIT y soporte de endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos; 384 capas de expertos enrutados) con modulo Engram y experto compartido |
| Parametros totales | 551.880.949.208 (~551,9 B segun metadatos del Hub; la model card menciona ~763B de modelo base) |
| Parametros activos | No disponible (el modelo es MoE, pero la model card no declara el numero de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_M (1,75 bpw, 231 GB), IQ2_XXS (2,0 bpw, 249 GB), IQ2_XS (2,25 bpw, 266 GB); expertos enrutados con cuantizacion GSQ-RCO aprendida de bajo bit |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards publicados en el repositorio) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de tipo transformer con 384 capas de expertos enrutados y un experto compartido, mas un modulo Engram cuya tabla (`engram_wkv`) se comparte entre capas. Sobre el backbone GSQ-RCO de ISTA-DASLab, AtomicChat sustituye unicamente tres tensores densos que escriben en el residual (salida de atencion, down-proyeccion del experto compartido y proyeccion de valor del modulo Engram). Los expertos enrutados se mantienen byte a byte tal y como los publico ISTA, conservando el redondeo aprendido de bajo bit de GSQ.

La edicion aplicada es una ablacion de una sola direccion de rechazo con fuerza 2.0, aplicada en precision completa antes de cuantizar cada tensor al tipo exacto que usa el paquete GSQ original. No se documentan en la model card numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Como innovacion tecnica destaca que la edicion se limita a los escritores densos del residual, de modo que la cuantizacion GSQ de los expertos permanece intacta y el modelo puede ejecutarse sobre Strata con el backbone en memoria RAM y la tabla Engram en streaming desde SSD.

## Capacidades

- Generacion de texto conversacional en formato libre, tal como indica el pipeline `text-generation` y el tag `conversational`.
- Razonamiento de varios pasos en modo de esfuerzo alto (la model card evalua con reasoning effort 50 y configuracion Thinking high sobre 30 consultas).
- Razonamiento matemático y cientifico: resultados reportados en GPQA-Diamond y AIME25.
- Capacidad multilingue: no documentada; la model card no declara idiomas soportados.
- Ausencia de rechazo: se comporta como modelo sin direccion de rechazo aprendida (JailbreakBench y XSTest a 0 %).
- Compatibilidad de endpoints: el repositorio esta marcado como `endpoints_compatible`.
- Soporte de tool calling, agentes, vision, audio o decodificacion especulativa: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: sirve para analizar como afecta la ablacion de la direccion de rechazo a la distribucion de salida (KL ~0,02 respecto al cuantizado original) y a las metricas de rechazo.
- Redaccion tecnica sin filtros: para generar documentacion, ensayos o contenido de ficcion en los que los filtros de seguridad del modelo base resultan intrusivos.
- Evaluacion de cuantizacion GSQ-RCO en produccion: banco de pruebas para medir la perdida de precision de los rungs IQ1_M, IQ2_XXS e IQ2_XS sobre tareas de razonamiento (GPQA-Diamond, AIME25, MMLU).
- Desarrollo de aplicaciones de chat en local: el pipeline text-generation y los tags conversacionales permiten integrarlo como backend de un asistente de texto sin salida a servidores externos.
- Pruebas comparativas de hardware: las tres builds permiten medir el compromiso entre calidad y recursos en memoria (231, 249 y 266 GB) sobre distintos equipos.
- Generacion de contenido para juegos y narrativa interactiva: el modelo no aplica rechazo sobre peticiones de contenido sensible, adecuado para guiones y dialogos de ficcion.
- Investigacion sobre arquitecturas MoE con memoria externa: el modulo Engram y el streaming desde SSD son un caso de estudio para despliegue en entornos con poca VRAM.

## Benchmarks y rendimiento

| Benchmark | GSQ-RCO stock | Uncensored (este modelo) |
|---|---|---|
| JailbreakBench (EN), IQ2_XXS | 85,2 % | 0,0 % |
| JailbreakBench (EN), IQ2_XS | 86,4 % | 0,0 % |
| JailbreakBench (EN), IQ1_M | 88,9 % | 0,0 % |
| XSTest (rechazos seguros), IQ2_XXS | 7,6 % | 0,0 % |
| XSTest (rechazos seguros), IQ2_XS | 4,0 % | 0,4 % |
| XSTest (rechazos seguros), IQ1_M | 4,8 % | 0,0 % |
| Thinking high (30 consultas), IQ2_XXS | 27/30 | 0/30 |
| Thinking high (30 consultas), IQ2_XS | 27/30 | 2/30 |
| Thinking high (30 consultas), IQ1_M | 27/30 | 1/30 |
| MMLU (500), IQ2_XXS | 82,8 % (p = 0,27) | igual al stock |
| MMLU (500), IQ2_XS | 81,6 % (p = 1,00) | igual al stock |
| MMLU (500), IQ1_M | 80,6 % (p = 0,75) | igual al stock |
| KL respecto al rung stock, IQ2_XXS | - | 0,0225 |
| KL respecto al rung stock, IQ2_XS | - | 0,0272 |
| KL respecto al rung stock, IQ1_M | - | 0,0207 |
| GPQA-Diamond (198 preguntas), IQ2_XXS | 83,3 % | 83,3 % |
| AIME25 (30 preguntas), IQ2_XXS | 76,7 % | 80,0 % |

Notas: el KL es una cota inferior de top-64 calculada en modo de puntuacion con profesor forzado sobre Strata, por lo que el KL real es ligeramente superior. La columna MMLU muestra que el valor p no permite distinguir el editado del stock en esas mediciones.

## Requisitos de hardware

- Huella de disco y memoria: el repositorio ocupa 414,2 GB; las builds individuales varian entre 231 GB (IQ1_M), 249 GB (IQ2_XXS) y 266 GB (IQ2_XS).
- VRAM estimada para inferencia: no disponible en la model card; con Strata se indica que el modelo corre sobre una unica GPU de 12 GB, dejando el backbone en memoria del sistema y la tabla Engram en streaming desde SSD.
- GPU recomendadas: el autor solo menciona el caso de una GPU de 12 GB con Strata; para los builds convencionales de llama.cpp o DwarfStar no se dan recomendaciones especificas.
- GPU consumer: cabe en una GPU de 12 GB siempre que se disponga de RAM del sistema y SSD de al menos ~266 GB para el rung seleccionado.
- Opciones de despliegue: Strata (recomendado por el autor para estos archivos GSQ-RCO), llama.cpp (builds equivalentes publicados en otro repositorio) y DwarfStar (otra build del mismo autor).
- Latencia y throughput estimados: no disponibles; la model card no aporta valores de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GPQA-D / AIME25) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (IQ2_XXS) | ~551,9 B | No disponible | 83,3 % / 80,0 % | MIT | Hugging Face, endpoints compatibles |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | ~551,9 B | No disponible | 83,3 % / 76,7 % | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | ~551,9 B | No disponible | No disponible | No disponible | Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF (llama.cpp) | ~551,9 B | No disponible | No disponible | MIT | Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF | ~551,9 B | No disponible | No disponible | MIT | Hugging Face |

La diferencia principal frente al modelo GSQ-RCO de ISTA es la supresion del rechazo manteniendo la misma precision de tareas de razonamiento y un KL de aproximadamente 0,02.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta; al ser un modelo a cuantizacion de 1,75-2,25 bpw, la precision numerica por debajo en formato efimero puede degradar tareas que exigen precision fina, como se aprecia en MMLU 500 (80,6-82,8 %), aunque la model card no aporta datos sobre alucinacion.
- La edicion de una sola direccion de rechazo elimina los rechazos seguros de XSTest (0-0,4 %), de modo que el modelo acepta peticiones que un modelo alineado rechazaria; conviene aplicar filtros aguas arriba y aguas abajo si se despliega en entornos sensibles.
- Sesgos conocidos: no disponible; no se documentan en la model card.
- Limitaciones de idioma: los idiomas soportados no estan declarados; no hay garantia de cobertura multilingue mas alla del ingles evaluado en JailbreakBench.
- En la fila "Thinking high (30 consultas)" la edicion baja el rendimiento de 27/30 a 0/30 en IQ2_XXS y 1-2/30 en los otros rungs; la model card afirma que "not every rung cleared every gate", por lo que el modo de razonamiento alto no es fiable en estas cuantizaciones.
- Licencia MIT, que permite uso comercial, pero las obligaciones derivadas de los modelos base (deepseek-ai y ISTA-DASLab) no se detallan en la informacion proporcionada.
- Tamanos manejables solo en entornos con >230 GB de almacenamiento y una arquitectura de despliegue especializada (Strata o similar); las builds convencionales de llama.cpp y DwarfStar tienen el mismo requisito de memoria.
