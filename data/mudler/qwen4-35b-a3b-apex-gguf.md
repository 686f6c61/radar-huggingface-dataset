# mudler/Qwen4-35B-A3B-APEX-GGUF

## Resumen

Qwen4-35B-A3B-APEX-GGUF es una coleccion de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, un Mixture-of-Experts (MoE) multimodal de aproximadamente 56.380 millones de parametros totales segun los metadatos del Hub. Lo publica mudler (equipo LocalAI) dentro del proyecto APEX, que asigna precision por rol de tensor y por capa en lugar de forzar un unico formato de cuantizacion a todos los pesos. La pipeline declarada es image-text-to-text, por lo que el paquete incluye un proyector multimodal `mmproj-Qwen4-35B-A3B-F16.gguf` de 0,90 GB adicional al fichero de lenguaje.

La relevancia practica de esta publicacion esta en la disponibilidad de siete niveles de cuantizacion que van desde 38,01 GB (Balanced, expertos enrutados en Q5_K) hasta 26,85 GB (I-Mini, IQ3_XXS con bloques 0-7 en IQ2_S), lo que permite ejecutar un MoE de clase ~50B en un unico nodo DGX Spark (122 GB de memoria unificada) creado por el autor, o cargas menores en GPU de consumo muy alta gama. El autor advierte explicitamente que es una **preview sin evaluar**: los ficheros solo han pasado pruebas de humo (*smoke test*), sin benchmarks de perplejidad, calidad de tarea ni velocidad comparativa.

La publicacion (actualizada el 23 de diciembre de 2026) sustituyo las recetas de los niveles I-Mini e I-Compact, mantiene el bloque de prediccion multimodal de tokens (`blk.40`) con todos los tensores `nextn` en Q8_0 y se distribuye bajo licencia Apache-2.0, la misma del modelo base. El repositorio ocupa 854,3 GB en total porque contiene todas las variantes simultaneamente; hay que descargar un unico fichero de lenguaje mas el proyector multimodal si se necesita vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal imagen-texto sobre transformer; incluye bloque de prediccion multimodal de tokens (`blk.40`, tensores `nextn`) |
| Parametros totales | 56.376.690.560 (~56,4 B, segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF APEX por rol de tensor: Q5_K, IQ4_XS, Q3_K, IQ3_S, IQ3_XXS, IQ2_S, Q4_K, Q8_0 y F16 (bloque `blk.40`, proyecciones `eh_proj`/`hc_head_down`/`hc_head_up`, pesos de gate y `blk.1.ple_conv1d.weight`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (7 niveles de lenguaje + `mmproj-Qwen4-35B-A3B-F16.gguf`) |

Tabla de niveles disponibles (tamano en GB decimales):

| Nivel | Tamano (GB) | Pesos de gate de expertos enrutados (capas medias) |
|---|---:|---|
| Balanced | 38,01 | Q5_K |
| I-Balanced | 38,01 | Q5_K con imatrix |
| Quality | 35,43 | IQ4_XS |
| I-Quality | 35,43 | IQ4_XS con imatrix |
| Compact | 29,28 | Q3_K |
| I-Compact | 29,16 | IQ3_S con imatrix (IQ4_XS en bloques 32-39) |
| I-Mini | 26,85 | IQ3_XXS con imatrix (IQ2_S en bloques 0-7) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con mezcla multimodal imagen-texto y un bloque de prediccion multimodal de tokens (`blk.40`) que conserva seis tensores `nextn`. El repositorio cuantizado no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la fase de alineamiento (RLHF/DPO) del modelo base; esos datos deben consultarse en la model card de Qwen.

La innovacion tecnica de esta ficha es el esquema APEX: en lugar de aplicar una cuantizacion uniforme, asigna precision por rol de tensor y por capa. Ejemplos concretos: el nivel Balanced (38,01 GB) es *mayor* que Quality (35,43 GB) porque sus expertos enrutados intermedios usan Q5_K frente a IQ4_XS. Las variantes con prefijo `I-` anaden calibracion imatrix (estadisticas APEX v2). El bloque `blk.40` no tuvo cobertura de imatrix, por lo que el autor fija explicitamente Q8_0 en `eh_proj`, `hc_head_down`, `hc_head_up` y otras matrices de atencion, expertos y mezcla; en I-Mini e I-Compact los expertos enrutados de ese bloque pasan a Q4_K. En las ramas `I-` no se usa `blk.1.ple_conv1d.weight` para imatrix, pero si se incluye en el GGUF con forma de cuatro columnas y cae a F16. La decodificacion especulativa basada en las proyecciones `nextn` seria la aplicacion natural de ese bloque, aunque el autor no publica mediciones de velocidad.

## Capacidades

- Generacion de texto conversacional y multimodal imagen-texto (requiere el fichero `mmproj-Qwen4-35B-A3B-F16.gguf` para entrada de imagen).
- Inferencia de un modelo MoE con aproximadamente 56,4 B de parametros totales en memoria de 26,85-38,01 GB segun nivel de cuantizacion.
- Uso previsto en dominios de chat, codigo, matematicas, texto no ingles, uso de herramientas (*tool calls*) y flujos agenticos: son los dominios para los que el autor publico mediciones de divergencia KL, lo que indica que el calibrado del cuantizado se diseno con esos casos en mente.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema GGUF (llama.cpp, LocalAI).
- Se conservan los tensores `nextn` en los siete niveles, lo que habilita, si el runtime lo soporta, prediccion multimodal de tokens.
- Etiquetas de razón del modelo base: no disponible en la informacion proporcionada (no se menciona modo de pensamiento ni etiquetas think).

## Casos de uso

- **Inferencia local en un nodo DGX Spark o servidor con memoria unificada de 122 GB**: cargar el nivel Balanced (38,01 GB) o incluso dos instancias mas contexto en un unico nodo con memoria compartida CPU-GPU, aprovechando que un MoE de ~56 B en 38 GB deja margen amplio para KV cache y buffers.
- **Portatil o escritorio con una RTX 5090/4090 de 24-32 GB y descarga a CPU**: usar I-Mini (26,85 GB) con offload parcial de capas para mantener el modelo residente en memoria y servir un asistente conversacional local sin API externa.
- **Pipeline de agentes con tool calling**: el calibrado imatrix v2 midio explicitamente dominios de *tool calls* y *agentic*; el nivel I-Quality (35,43 GB) reduce la divergencia KL en chat un 10,8% respecto a la calibracion anterior, por lo que es la opcion recomendada para bucles de agente en produccion tras validar con pruebas propias.
- **Procesamiento de documentos con imagen**: usando el proyector multimodal `mmproj-Qwen4-35B-A3B-F16.gguf` (0,90 GB) sobre facturas, capturas o formularios y la variante Compact (29,28 GB) en servidores de 48 GB, se obtiene extraccion imagen-a-texto sin salir del ecosistema GGUF.
- **Estudio de calibracion y cuantizacion**: reproducir el analisis de divergencia KL del autor (KL x 1000 frente a BF16 en texto plano, chat, codigo, tool calls y agentic) con los scripts de llama.cpp y comparar recetas APEX por rol de tensor.
- **Asistente de codigo en un entorno de desarrollo con GPU de 48 GB**: desplegar I-Compact (29,16 GB) en vLLM o llama.cpp y exponer un endpoint compatible con las APIs conversacionales de OpenAI (la ficha del Hub marca `endpoints_compatible`) sobre repositorios locales.
- **Evaluacion de calidad por nivel**: comparar I-Quality, I-Compact e I-Mini en tareas de chat y codigo con prompts propios, teniendo en cuenta que los valores medidos proceden de compilaciones de estudio y no de los ficheros publicados.

## Benchmarks y rendimiento

El autor declara que no hay resultados de benchmarks de tareas publicados para los ficheros publicados. Las unicas mediciones disponibles son divergencia KL x 1000 frente al modelo BF16 en texto retenido no usado en calibracion (menor es mejor), efectuadas sobre compilaciones de estudio con llama.cpp `59b716523` (el I-Quality publicado usa `0c8a9726c`):

| Nivel | Dominio | v1.3 | v2 | Cambio | Significativo al 95% |
|---|---|---:|---:|---:|---|
| I-Quality | Texto plano | 34,1 | 33,9 | -0,5% | No |
| I-Quality | Chat | 70,8 | 63,2 | -10,8% | Si |
| I-Quality | Tool calls | 462,4 | 455,2 | -1,6% | No |
| I-Compact (fichero previo) | Texto plano | 83,2 | 83,0 | -0,2% | No |
| I-Compact (fichero previo) | Chat | 136,7 | 139,1 | +1,8% | No |
| I-Compact (fichero previo) | Codigo | 166,1 | 169,3 | +1,9% | No |
| I-Compact (fichero previo) | Tool calls | 712,5 | 688,9 | -3,3% | No |
| I-Compact (fichero previo) | Agentic | 354,1 | 342,5 | -3,3% | Si, marginalmente |
| I-Mini (fichero previo) | Texto plano | 190,5 | 189,9 | -0,3% | No |
| I-Mini (fichero previo) | Chat | 260,1 | 244,6 | -5,9% | Si |
| I-Mini (fichero previo) | Codigo | 341,1 | 312,5 | -8,4% | Si |
| I-Mini (fichero previo) | Tool calls | 1202,5 | 1078,8 | -10,3% | Si |
| I-Mini (fichero previo) | Agentic | 592,6 | 563,6 | -4,9% | Si |

Notas metodologicas del autor: "texto plano" es la media de seis dominios sin plantilla de chat; el resto usa plantilla de chat con 37-79 fragmentos de 512 tokens por fila; la significancia se obtiene con bootstrap emparejado no corregido por comparaciones multiples. I-Quality no se midio en codigo ni en texto agentico con plantilla de chat, y I-Balanced no se midio. Las filas "fichero previo" corresponden a recetas I-Mini e I-Compact anteriores, no a los ficheros actuales. No hay datos de perplejidad, calidad de tarea ni velocidad.

## Requisitos de hardware

- **VRAM para pesos**: 26,85 GB (I-Mini), 29,16 GB (I-Compact), 29,28 GB (Compact), 35,43 GB (Quality/I-Quality) y 38,01 GB (Balanced/I-Balanced), en GB decimales; hay que anadir KV cache, buffers y, si se usa vision, 0,90 GB del proyector multimodal.
- **GPU con memoria unificada**: el autor confirma que su hardware local es un NVIDIA DGX Spark con 122 GB de memoria unificada, suficiente para MoEs de 30-50 B.
- **GPU dedicadas**: los niveles I-Mini e I-Compact caben en tarjetas de 32 GB (RTX 5090) o 48 GB (L40S, RTX 6000 Ada); los niveles Quality y Balanced requieren 48 GB o mas (H100 PCIe/SXM de 80 GB, H200, Blackwell). En una RTX 4090 de 24 GB no cabe ningun nivel completo: haria falta offload de capas a RAM.
- **Offload CPU+GPU**: posible en llama.cpp; el rendimiento depende del ancho de banda de memoria del host y de las capas descargadas.
- **Motores de despliegue**: llama.cpp (base de las mediciones del autor), LocalAI (proyecto del autor), y en general cualquier runtime GGUF; Ollama, vLLM o TGI no se mencionan en la informacion disponible. La etiqueta `endpoints_compatible` sugiere API compatible con OpenAI.
- **Latencia y throughput**: no disponible; el autor no publica mediciones de velocidad.
- **Repositorio**: 854,3 GB totales, por lo que conviene descargar solo el fichero del nivel elegido y, si aplica, el proyector multimodal.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables. Como referencia estructural, este repositorio es una cuantizacion alternativa de Qwen/Qwen4-35B-A3B (mismo modelo base, mismo tamano, licencia Apache-2.0), y las variantes APEX se diferencian entre si por el tamano y la precision de los expertos enrutados en lugar de por rendimiento de tarea:

| Variante | Parametros totales | Contexto | Rendimiento comparativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base BF16) | ~56,4 B | No disponible | Referencia de KL = 0 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-APEX-GGUF (este repo) | ~56,4 B | No disponible | Solo divergencia KL frente a BF16; sin benchmarks de tarea | Apache-2.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | No disponible | No disponible | No disponible | Segun autor | No disponible |

## Limitaciones y advertencias

- **Preview sin evaluar**: el autor indica que los ficheros solo han pasado pruebas de humo; no hay perplejidad, calidad de tarea ni velocidad comparativa. No usar en produccion sin evaluacion propia.
- **Nombres de nivel no son ranking de calidad**: Balanced es mayor que Quality (38,01 GB frente a 35,43 GB) porque usa Q5_K en lugar de IQ4_XS en los expertos intermedios.
- **Mediciones no directas**: los valores KL se tomaron en compilaciones de estudio, no en los ficheros publicados, con diferencia de version de llama.cpp y con 22 tensores `indexer` en BF16 en lugar de F16; las filas "fichero previo" de I-Mini e I-Compact no describen los ficheros actuales (recetas reemplazadas el 23 de diciembre de 2026).
- **Bloque `blk.40` sin cobertura de imatrix**: los pesos del bloque de prediccion multimodal de tokens estan fijados a Q8_0 o Q4_K por politica explicita, sin calibracion.
- **Divergencia alta en tool calls**: con KL x 1000 entre 455 y 1202 segun nivel, la fidelidad a BF16 en uso de herramientas es sensiblemente peor que en texto o chat; validar agentes con cuidado en niveles comprimidos.
- **Idiomas no documentados**: no hay confirmacion de cobertura multilingue en la informacion disponible.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo base Qwen4 deberia verificarse en su propia card por si existen condiciones adicionales; el autor no menciona restricciones extra para los cuantizados.
- **Sesgos y alucinacion**: no hay informacion especifica en la model card; al tratarse de una cuantizacion, los sesgos y la tasa de alucinacion del modelo base se agravan potencialmente en los niveles mas comprimidos.
- **Dependencia de hardware exotico**: se asume memoria unificada (DGX Spark) o GPU de 48 GB o mas para los niveles altos; en tarjetas de consumo de 24 GB no caben completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mudler/Qwen4-35B-A3B-APEX-GGUF
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto APEX: https://github.com/localai-org/apex-quant
- Equipo LocalAI: https://github.com/mudler/LocalAI
- Patreon del autor: https://www.patreon.com/cw/mudler
- Buy Me a Coffee del autor: https://www.buymeacoffee.com/mudler
- GitHub Sponsors del autor: https://github.com/sponsors/mudler
