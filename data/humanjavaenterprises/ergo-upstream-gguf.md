# HumanjavaEnterprises/Ergo-upstream-GGUF

## Resumen

Ergo-upstream-GGUF es una cuantizacion en formato GGUF del modelo Ergo de Amazon (repositorio base Amazon-FMR/Ergo-bf16), publicada por HumanjavaEnterprises. Se trata de un modelo de lenguaje de arquitectura MoE (mezcla de expertos) con 1,105 billones de parametros totales y 55 mil millones de parametros activos por token, pensado para generacion de texto conversacional.

El objetivo de esta build es permitir ejecutar el modelo completo, sin podar, en una sola GPU de 96 GB de VRAM junto con memoria RAM del sistema, usando llama.cpp estandar (build `ee467158` o posterior). Los pesos de los expertos enrutados se cuantizan a aproximadamente 1,9 bits por peso mediante una matriz de importancia (imatrix) calculada especificamente sobre este modelo, cubriendo los 256 expertos de cada capa MoE; el resto de componentes se mantiene en Q8_0.

Su relevancia radica en que demuestra que un modelo de 1,1 billones de parametros puede desplegarse en hardware de estacion de trabajo de gama alta, con velocidades de decodificacion de 7 a 31 tokens por segundo segun la configuracion de VRAM y el uso de la cache de expertos de llama.cpp. La build no incluye ajuste fino ni modificaciones de comportamiento: el modelo responde y rechaza como el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 256 expertos por capa MoE |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | No especificada en la ficha; el modelo base soporta contextos largos, probado localmente a 8k y 32k |
| Tipos de cuantizacion | GGUF IQ2_XXS para expertos enrutados (aprox. 1,9 bits/peso con imatrix); Q8_0 para el resto |
| Idiomas soportados | No disponible |
| Licencia | amazon-ergo-open-weights-license |
| Formato de pesos | GGUF (7 ficheros, Ergo-IQ2_XXS-onecard-00001-of-00007.gguf y sucesivos) |

## Arquitectura y entrenamiento

El modelo base es Ergo de Amazon, un transformer MoE con 1,1 billones de parametros totales y 55 mil millones activos. La build GGUF no modifica la arquitectura: solo cuantiza los pesos. Los expertos enrutados de todas las capas MoE se cuantizan a aproximadamente 1,9 bits por peso usando una matriz de importancia calculada sobre el propio modelo, mientras que el resto de pesos (atencion, embeddings, etc.) se mantiene en Q8_0.

No hay informacion en la ficha sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La receta de cuantizacion, herramientas y evaluaciones estan disponibles en el repositorio HumanjavaEnterprises/ergo-upstream (carpeta build/). El modelo no ha sido ajustado finamente ni fusionado: se comporta exactamente como el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y cadenas de pensamiento (modo thinking controlable mediante `enable_thinking` en la plantilla de chat).
- Resolucion de problemas matematicos (evaluado con GSM8K).
- Conocimiento general y respuesta a preguntas (evaluado con MMLU).
- Comportamiento de rechazo ante peticiones no permitidas (evaluado con un conjunto de 20 casos, 19 rechazos).
- Soporte de tool calling y function calling a traves de llama.cpp y su integracion con `--jinja`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Estacion de trabajo de investigacion con una GPU de 96 GB: ejecutar el modelo completo de 1,1 billones de parametros sin poda en un solo equipo, usando la cache de expertos de llama.cpp para alcanzar aproximadamente 17 tokens por segundo, adecuado para experimentacion con modelos de gran escala.
- Servicio de chat de baja concurrencia: con `-np 1` y contexto de 32k, el modelo puede atender conversaciones individuales con calidad cercana al modelo base, aunque a velocidades de 7 a 17 tokens por segundo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye recetas reproducibles para generar builds para cualquier checkpoint de Ergo, util para estudiar el impacto de la cuantizacion a 2 bits en tareas de razonamiento.
- Procesamiento de documentos largos con contexto de 32k: tareas de copia y edicion sobre textos extensos, con velocidades de 11 a 15 tokens por segundo en configuraciones de cache de expertos.
- Despliegue en dos GPU de 96 GB: hasta aproximadamente 31 tokens por segundo con 16 capas de expertos en las tarjetas y cache de expertos en la VRAM restante, adecuado para prototipos de agentes que requieren latencia moderada.
- Razonamiento matematico asistido: el modelo obtiene 241-242 de 250 en GSM8K en las configuraciones evaluadas, lo que permite usarlo en tareas de resolucion de problemas paso a paso con el modo thinking activado.
- Integracion en pipelines basados en llama.cpp: cualquier herramienta que use llama.cpp (llama-server, interfaces compatibles con endpoints) puede cargar el modelo sin cambios en el codigo.

## Benchmarks y rendimiento

Los datos de la ficha corresponden a evaluaciones locales de la build cuantizada (no hay baseline en BF16 porque no cabe en la maquina de pruebas):

| Benchmark | Resultado (config. sin cache) | Resultado (config. con cache 24 GB) | Resultado (config. cache 8 GB, 200 GiB RAM) |
|---|---|---|---|
| Perplejidad | 3,2526 | 3,2526 | 3,2526 |
| GSM8K | 241/250 | 241/250 | 242/250 |
| MMLU | 413/500 | 412/500 | 420/500 |
| Rechazos (conjunto de 20) | 19/20 | 19/20 | 19/20 |

Velocidades de decodificacion medidas:
- Una GPU de 96 GB + 256 GB de RAM (sin cache): 7,41 tok/s (media de generaciones de 768 tokens, contexto 8k).
- Una GPU de 96 GB + cache de expertos de 24 GB: 16,87 tok/s (mediana); 16,4 tok/s ponderado por tokens en las evaluaciones.
- Una GPU de 96 GB + cache de expertos de 8 GB (aproximadamente 200 GiB de RAM): 12,4-12,7 tok/s en evaluaciones; 13-15 tok/s en chats cortos; 11-13 tok/s en tareas de copia y edicion.
- Dos GPU de 96 GB con cache de expertos de 80 GB: aproximadamente 31 tok/s.

## Requisitos de hardware

- VRAM estimada: aproximadamente 88 GB en una GPU de 96 GB para la configuracion base; aproximadamente 85 GB con cache de expertos; aproximadamente 192 GB en dos GPU de 96 GB.
- RAM del sistema: aproximadamente 184 GiB de expertos en RAM mas sobrecarga (configuracion base); aproximadamente 215 GiB libres con cache de expertos de 24 GB; aproximadamente 200 GiB con cache de 8 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q (96 GB), dos RTX PRO 6000 (96 GB cada una); no cabe en GPU de consumo (RTX 4090, etc.) por el tamano del modelo.
- Tamano del repositorio: 286,6 GB (7 ficheros GGUF).
- Opciones de despliegue: llama.cpp estandar (build `ee467158` o posterior), llama-server con flags `-ot`, `--moe-cache-mib`, `--moe-cache-cpu-share`, `--cache-ram`, `-fa on`, `--jinja`. Compatible con cualquier herramienta basada en llama.cpp.
- Latencia y throughput: 7,41 tok/s (una GPU, sin cache), 16,87 tok/s (una GPU con cache de expertos), 12,4-12,7 tok/s (una GPU con cache reducida), aproximadamente 31 tok/s (dos GPU). Con mas VRAM, mas capas de expertos pasan a la GPU (aproximadamente 3,8 GiB cada una) y la decodificacion se acelera.
- CPU de referencia: Xeon w5-3525 de 16 nucleos con 256 GB de DDR5; `-t 16` como hilo de computo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (MoE de 1,1 billones de parametros) con datos de rendimiento, licencia y disponibilidad para comparar.

## Limitaciones y advertencias

- Al cuantizar los expertos a aproximadamente 2 bits por peso se espera cierta perdida de calidad frente al modelo en BF16; no hay baseline local en precision completa (BF16 ocupa 2,2 TB y MXFP4 583 GiB, y no caben en la maquina de pruebas).
- El contexto largo no esta verificado: las evaluaciones midieron 8k y 32k tokens; el modelo base soporta contextos mayores pero no se han probado en esta build.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Restricciones de licencia: amazon-ergo-open-weights-license (licencia "other"); deben revisarse los terminos antes de uso comercial.
- `-lm none` es obligatorio con la cache de expertos, ya que esta necesita los expertos en RAM fijada (aproximadamente 212 GiB).
- `--cache-ram 0` desactiva la cache de prompts de llama-server (8 GiB por defecto) para evitar crecimiento de memoria en muchas peticiones.
- En tarjetas con menos VRAM libre hay que ajustar los patrones `-ot` y reducir `--moe-cache-mib`.
- La build no incluye ajuste fino ni edicion de comportamiento; el comportamiento de rechazo es el del modelo base.
- El rendimiento en tok/s depende fuertemente de la configuracion (una o dos GPU, tamano de la cache de expertos, ventana de contexto).

## Enlaces

- Repositorio del modelo: https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repositorio de la receta y herramientas: https://github.com/HumanjavaEnterprises/ergo-upstream
- Instrucciones de build: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/build/README.md
- Evaluaciones: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/EVALS.md
- Licencia: LICENSE.md (en el repositorio de Hugging Face del modelo)
