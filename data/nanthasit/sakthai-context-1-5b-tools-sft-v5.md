# Nanthasit/sakthai-context-1.5b-tools-sft-v5

## Resumen

SakThai Context 1.5B Tools SFT v5 es un adaptador LoRA (QLoRA, 4 bits NF4, rango 16) entrenado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, orientado especificamente a tool calling (function calling) en ingles. El adaptador pesa aproximadamente 0,1 GB y se distribuye en formato PEFT/safetensors, por lo que requiere cargar el modelo base de 1.5B parametros para su uso. El repo acumula 237 descargas y 2 likes en el momento de la consulta, con licencia Apache 2.0.

El modelo se entrena con SFT sobre el dataset Nanthasit/sakthai-cycle-suite-v1 en su version 1.5.0, que incorpora la pista irrelevance_no_tool (900 filas sin herramientas) sobremuestreada x3. Esta decision experimental es el eje de la ficha: el autor documenta que la hipotesis de mejorar la deteccion de irrelevancia con ese sobremuestreo fue rechazada en modelos de 1.5B, ya que diluye la capacidad de tool calling sin ganar apenas en el apartado de irrelevancia (59,6 % en BFCL frente al 55,8 % del adaptador v3).

Es relevante ahora como referencia negativa y como snapshot concreto de un experimento reproducible en una unica GPU T4 (Kaggle): aporta metricas publicas en BFCL v3 (n=1240) y SakThai Bench v2, y su propio autor lo marca como obsoleto, recomendando el adaptador sakthai-context-1.5b-tools-sft-v7 para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, 4 bits NF4, rango 16) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5B (modelo base); el adaptador LoRA no declara numero propio de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (secuencia maxima de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | QLoRA 4 bits NF4 durante el entrenamiento; no se declaran cuantizaciones GGUF publicadas para este adaptador |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador; requiere modelo base) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El ajuste se realizo con TRL/SFT en configuracion QLoRA (4 bits NF4, rango 16) en una unica GPU T4 de Kaggle, en fp16, con batch efectivo 1x16, secuencia de 1024 tokens y 2 epocas. El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 version 1.5.0, que respecto a la version usada en el adaptador v3 anade la pista irrelevance_no_tool (900 filas sin herramienta), sobremuestreada x3. El entrenamiento registra 729 pasos en 4h03m, train_loss 0.774, eval token-accuracy 0.881, cero valores NaN y cero fugas de datos (zero-leak).

La variable experimental es precisamente ese sobremuestreo de irrelevancia, con el resto de hiperparametros fijos respecto al adaptador v3. El resultado publicado por el autor es que la hipotesis se rechaza: bench-v2 selection baja de 90,2 % a 88,4 %, held-out tools baja de 85,4 % a 78,0 % y BFCL v3 baja de 90,9 %/61,4 % a 89,6 %/59,6 %. En el subconjunto de irrelevancia el modelo pasa de 55,8 % a 59,6 %, una mejora de apenas 3,8 puntos a costa de degradar el resto de capacidades. El autor concluye que el sobremuestreo de irrelevancia diluye el comportamiento de tool calling en modelos de 1.5B.

## Capacidades

- Generacion de texto conversacional en ingles sobre el base Qwen2.5-1.5B-Instruct.
- Tool calling / function calling: seleccion de la herramienta correcta con una puntuacion de 88,4 % en SakThai Bench v2 y 89,62 % en BFCL v3 Non-Live Selection.
- Generacion de llamadas estructuradas (argumentos) con una calidad AST claramente inferior a la seleccion: 59,56 % de AST en BFCL v3 Non-Live y 31,3 % en la metrica strict de SakThai Bench v2.
- Generalizacion a herramientas no vistas: 78,0 % en el subconjunto held-out tools (n=41).
- Deteccion de preguntas irrelevantes sin herramienta: 59,6 % en BFCL v3 (subconjunto de irrelevancia).
- Capacidades generales del base heredadas (razonamiento basico y codigo a nivel de un modelo de 1.5B), no evaluadas de forma especifica en la informacion disponible.
- Soporte multilingue limitado al ingles declarado en la model card.

## Casos de uso

- Prototipado de agentes de tool calling en una unica GPU: el adaptador permite probar seleccion de herramientas con 1,5B de parametros y licencia Apache 2.0, util para validar pipelines de function calling antes de escalar a un modelo mayor.
- Experimentacion academica sobre sobremuestreo de irrelevancia: este modelo sirve para reproducir el efecto documentado de duplicar tres veces la pista irrelevance_no_tool y comprobar como degrada held-out tools (78,0 % frente a 85,4 %) y BFCL AST (59,56 % frente a 61,4 %).
- Asitente de seleccion de herramienta en backend de bajo coste: cuando el caso de uso tolera que la generacion de argumentos exactos sea imperfecta (strict 31,3 %), el modelo acierta la herramienta en un 88,4 % sobre bench-v2 y puede actuar como router de acciones.
- Evaluacion comparativa de adaptadores de la familia SakThai: permite reproducir las metricas BFCL v3 (n=1240) y bench-v2 (n=500) en su misma configuracion de entrenamiento y compararlas con las versiones v3, v7 y los modelos fusionados de 3B.
- Docencia y demostraciones sobre QLoRA: con ~0,1 GB de adaptador y entrenamiento documentado en 729 pasos y 4h03m en una T4, es un caso de estudio realista de SFT con LoRA r16 y 4 bits NF4.
- Base de partida para investigacion en deteccion de no-llamada: los 59,6 % en irrelevancia y los 78,0 % en held-out tools sirven de linea base medible para tecnicas de calibracion de "no toolbox" en modelos pequenos.
- Integracion en pipelines locales con llama.cpp/Ollama: el base Qwen2.5-1.5B-Instruct dispone de cuantizaciones GGUF, y el adaptador puede aplicarse o fusionarse en local para inferencia sin GPU dedicada, siempre que se valide el impacto en AST.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index de la model card:

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,4 | No |
| SakThai Bench v2 | Overall Strict | 31,3 | No |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 | No |
| BFCL v3 Non-Live | Selection (macro) | 89,62 | No |
| BFCL v3 Non-Live | AST (macro) | 59,56 | No |
| BFCL v3 | Overall AST (micro) | 61,21 | No |

Metricas adicionales publicadas en el texto de la model card: bench-v2 (500) con 47,8 % partial y 0 casos degenerados en T4; BFCL v3 con n=1240. El autor indica que frente al adaptador v3 (mismos hiperparametros, sin sobremuestreo de irrelevancia) se obtuvieron 90,2 % selection, 85,4 % held-out y 90,9 %/61,4 % en BFCL.

## Requisitos de hardware

- VRAM estimada: adaptador de ~0,1 GB sumado al modelo base de 1,5B; en fp16 el base ocupa entorno a 3 GB de pesos y en cuantizacion de 4 bits alrededor de 1 GB, mas overhead de activaciones y cache KV.
- GPU de entrenamiento declarada: una unica T4 de Kaggle (16 GB), con QLoRA 4 bits NF4, batch 1x16 y secuencia 1024.
- GPU recomendadas: entra holgadamente en cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4070, RTX 4090) y en GPUs de datacenter como A100 u H100 para inferencia por lotes.
- Si cabe en consumer GPU: si, en tarjetas desde 6-8 GB cargando el base en cuantizacion 4/8 bits con PEFT y fusionando el adaptador.
- Opciones de despliegue: PEFT + Transformers (carga directa del adaptador, libreria declarada peft), vLLM o TGI tras fusionar el adaptador con el base, y llama.cpp u Ollama si se usa una cuantizacion GGUF del Qwen2.5-1.5B-Instruct base combinada con el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo y tamano | BFCL v3 AST | bench-v2 selection | bench-v2 strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SakThai 1.5B tools SFT v5 (este) | Adaptador LoRA, 1,5B | 59,56 % | 88,4 % | 31,3 % | Apache 2.0 | Publicado, marcado como obsoleto |
| SakThai 1.5B tools SFT v7 | Adaptador LoRA, 1,5B | 65,6 % | 90,6 % | No disponible | Apache 2.0 | Recomendado por el autor |
| SakThai 3B merged v8.1 | Pesos completos, 3B | 86,5 % | 86,0 % | 30,3 % | Apache 2.0 | Flagship con GGUF |
| SakThai 0.5B merged v8 | Pesos completos, 0,5B | 47,6 % | 84,4 % | No disponible | Apache 2.0 | Edge, ~1 GB |
| SakThai 1.5B tools SFT v3 | Adaptador LoRA, 1,5B | 61,4 % | 90,2 % | No disponible | Apache 2.0 | Version previa |
| Qwen2.5-1.5B-Instruct | Modelo base, 1,5B | No disponible en la informacion | No disponible | No disponible | Apache 2.0 | Hugging Face |

El patrón claro es que el v7 mejora al v5 en las dos metricas principales (65,6 % frente a 59,56 % en AST y 90,6 % frente a 88,4 % en selection), y que el salto de tamano a 3B multiplica la puntuacion AST hasta 86,5 %. El modelo de 0.5B sacrifica AST pero mantiene un 84,4 % de selection con aproximadamente 1 GB de huella.

## Limitaciones y advertencias

- Estado obsoleto: la model card lo marca explicitamente como "Deprecated / Superseded" y recomienda usar sakthai-context-1.5b-tools-sft-v7.
- Resultado experimental negativo declarado por el propio autor: el sobremuestreo x3 de irrelevancia degrada selection, held-out tools y BFCL AST respectivamente frente al adaptador v3.
- Brecha grande entre seleccion y ejecucion: 88,4 % de selection frente a 31,3 % de strict en bench-v2. Genera llamadas con argumentos incorrectos en una proporcion alta de casos.
- Solo ingles: la model card declara unicamente "en"; no hay evaluacion multilingue.
- Formato adaptador: es un LoRA PEFT, no un modelo autonomo; requiere cargar Qwen/Qwen2.5-1.5B-Instruct y no dispone de GGUF propio publicado.
- Los benchmarks son autoinformados y figuran con verified: false; no hay evaluacion independiente en la informacion disponible.
- Riesgo de alucinacion y sesgo de idioma heredados del base Qwen2.5-1.5B ya cuantizado en 4 bits por los benchmarks del autor; no se reportan pruebas de seguridad ni de robustez adversarial.
- Secuencia de entrenamiento de 1024 tokens: no hay evidencia en la informacion disponible de que el adaptador mantenga el comportamiento en contextos largos, pese a que el nombre del modelo incluye "context".
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), la ausencia de benchmarks verificados y la baja calidad en strict hacen recomendable validar en el caso de uso concreto antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Adaptador recomendado (v7): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
- Benchmark BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
