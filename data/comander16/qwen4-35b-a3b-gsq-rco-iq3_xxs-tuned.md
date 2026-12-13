# comander16/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Tuned

## Resumen
Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Tuned es un repositorio de pesos GGUF cuantizados del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Qwen. Esta ficha corresponde a la variante publicada por el usuario comander16, que no modifica los pesos: los GGUF son bit a bit identicos al build IQ3_XXS de ISTA-DASLab, a su vez una cuantizacion GSQ-RCO del modelo original en BF16. El repositorio anade una configuracion de ejecucion validada para llama.cpp, una auditoria del router MoE y una replicacion local de benchmarks.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en hardware de una sola GPU mediante cuantizacion agresiva (3,25 bits por peso) con recuperacion de calidad cercana al BF16 segun los autores de la cuantizacion. La relevancia actual radica en que combina razonamiento, codigo y capacidades multimodales (pipeline image-text-to-text) con un contexto muy largo y un coste de VRAM contenido.

La informacion disponible no permite confirmar el numero exacto de parametros del modelo original ni la composicion de su dataset de entrenamiento; los datos tecnicos se limitan a lo declarado en la model card y a las mediciones locales del autor del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion lineal hibrida (hibrido linear-attention) |
| Parametros totales | 20.480.458.752 (dato real de safetensors); la nomenclatura del modelo indica 35B-A3B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado en la informacion) |
| Longitud de contexto | Hasta 262.000 tokens (medido en configuracion local); contexto nativo no confirmado |
| Tipos de cuantizacion | IQ3_XXS (3,25 bpw) para pesos principales; tabla n-gram/PLE en Q8_0; KV cache en q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con capas de atencion lineal hibridas, lo que permite mantener un estado fijo en parte de las capas y reducir el coste de memoria de la cache KV en contextos largos. La cuantizacion GSQ-RCO aplica una asignacion de precision por tensor: segun la auditoria del repositorio, 44 tensores de expertos quedan por debajo de IQ3 (IQ1_M, IQ2_XXS, IQ2_XS e IQ2_S), concentrados en las capas iniciales, mientras el resto usa precisiones superiores. El build IQ3_XXS ocupa 15,54 GB y, segun los autores de la cuantizacion, recupera el 100,2 por ciento de la media de tareas del BF16 a 3,25 bpw.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo original. La model card del repositorio no aporta estos datos y se limita a documentar la cuantizacion, la configuracion de inferencia y los resultados de benchmarks locales.

## Capacidades
- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo configurables (low, high, xhigh y off; el nivel max no esta soportado y devuelve error HTTP 400).
- Generacion y comprension de codigo, con soporte para tareas de tipo LiveCodeBench y problemas de entrada estandar.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text declarado en la model card).
- Soporte de tool calling y function calling, verificado con una tarea de uso de herramientas en OpenCode V2.
- Uso como agente en flujos multi-paso, con prompt de sistema especifico para codigo y anti-bucle incluido en el repositorio.
- Decodificacion especulativa mediante draft MTP, con tasas de aceptacion medidas del 51 al 81 por ciento.
- Capacidades multilingues no documentadas en la informacion disponible.

## Casos de uso
- Asistente de codigo en local: el modelo puede integrarse en OpenCode V2 como proveedor personalizado y resolver tareas de edicion y generacion de codigo con tool calling, gracias a su soporte de agentes y a la configuracion validada incluida en el repositorio.
- Razonamiento matematico de alta dificultad: con esfuerzo xhigh alcanza 29 de 30 en AIME 2025 en la replicacion local, por lo que es adecuado para resolver problemas de competicion o verificar demostraciones paso a paso.
- Analisis de documentos largos: con contexto de hasta 262.000 tokens y un consumo medido de 20,7 GB de VRAM, permite procesar repositorios completos o expedientes extensos en una sola pasada.
- Despliegue en una sola GPU de gama profesional: con 15,2 GB a 16K de contexto cabe en tarjetas de 24 GB o superiores, lo que facilita servir el modelo en estaciones de trabajo sin clústeres multi-GPU.
- Evaluacion y replicacion de benchmarks: el repositorio incluye scripts para regenerar subconjuntos de LiveCodeBench y AIME, util para equipos que auditan afirmaciones de cuantizacion.
- Procesamiento de imagenes con texto: al declarar pipeline image-text-to-text, puede emplearse en tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes, aunque la informacion disponible no detalla el alcance de esta capacidad.
- Generacion de codigo en produccion con latencia controlada: el rendimiento medido de 185 a 245 tokens por segundo en una L40S con decodificacion especulativa lo hace viable para asistentes interactivos.

## Benchmarks y rendimiento

| Benchmark | Resultado local (este repo) | Referencia |
|---|---|---|
| AIME 2025 (xhigh, n=1) | 29/30 = 96,7 % | BF16: 95,33 (media de 10) |
| AIME 2025 (high, n=1) | 27/30 = 90,0 % | No disponible |
| LiveCodeBench subconjunto (xhigh) | 8/12 (facil 4/4, medio 3/4, dificil 1/4) | Conjunto completo, cuantizacion DASLab: 71,24 |
| DeepSWE (BF16 oficial) | No medido localmente | 61,8 |
| Terminal-Bench 4.1 (BF16 oficial) | No medido localmente | 21,2 |
| FrontierCode-AA (BF16 oficial) | No medido localmente | 16,1 |
| NL2Repo (BF16 oficial) | No medido localmente | 51,7 |
| Work360 (BF16 oficial) | No medido localmente | 42,9 |
| APEX (BF16 oficial) | No medido localmente | 59,0 |
| AA-Briefcase (BF16 oficial) | No medido localmente | 1486 Elo |

Los resultados locales son de una sola ejecucion (n=1) y no deben interpretarse como estimaciones robustas. La comparacion con BF16 procede de la tabla publicada por Qwen y de las mediciones de los autores de la cuantizacion.

## Requisitos de hardware
- VRAM medida en L40S de 46 GB: 15,2 GB a 16K de contexto, 17,7 GB a 131K y 20,7 GB a 262K, con cache KV en q8_0.
- GPU recomendadas: L40S (configuracion validada), A100 o H100 para contextos maximos y mayor throughput; tarjetas de 24 GB como RTX 4090 o RTX 3090 son suficientes para contextos moderados.
- Cabe en GPU de consumo con 24 GB de VRAM si se limita el contexto; para 262K se recomienda una GPU de 24 GB o mas con atencion flash activada.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de Qwen4 a partir de la PR 33626 o build b12969; no se documentan otras opciones como vLLM u Ollama en la informacion disponible.
- Rendimiento medido: 185 a 245 tokens por segundo con decodificacion especulativa MTP (aceptacion del 51 al 81 por ciento) frente a unos 135 tokens por segundo en configuracion estandar.
- La tabla n-gram/PLE en Q8_0 ocupa 21,76 GB adicionales en disco; existe una alternativa BF16 de 40,96 GB en el repositorio original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Tuned | 20,48B (safetensors); 35B-A3B por nomenclatura | Hasta 262K medido | IQ3_XXS, 3,25 bpw | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (BF16 original) | 35B-A3B | No disponible | BF16 | Apache 2.0 | Pesos originales en Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B-A3B | No disponible | GSQ-RCO IQ3_XXS | Apache 2.0 | GGUF en Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias
- Los pesos de este repositorio son identicos al build de ISTA-DASLab; el valor anadido es la configuracion y la documentacion, no una mejora del modelo.
- La replicacion de benchmarks es de una sola ejecucion (n=1) y no constituye una estimacion estadisticamente significativa.
- El nivel de razonamiento max no esta soportado: la plantilla solo admite low, high, xhigh y off, y max devuelve error HTTP 400.
- La cuantizacion IQ3_XXS degrada 44 tensores de expertos por debajo de IQ3, concentrados en capas iniciales; el impacto en calidad no se ha medido de forma aislada.
- La auditoria del router no puede analizar la frecuencia de activacion de expertos porque llama.cpp no la expone; solo se verifica la salud de los pesos.
- Existe una discrepancia entre los 20,48 mil millones de parametros de safetensors y la nomenclatura 35B-A3B que la informacion disponible no aclara.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones idiomaticas; se aplican las advertencias generales de los modelos de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Los ficheros de test privado de LiveCodeBench no se redistribuyen en el repositorio por motivos de proteccion del benchmark.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/comander16/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Tuned
- Modelo base de cuantizacion: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de referencia: arxiv:2604.18556
- Paper de referencia: arxiv:2605.00649
