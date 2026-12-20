# Nanthasit/sakthai-context-1.5b-tools-sft-v5

## Resumen

SakThai Context 1.5B Tools SFT v5 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario Nanthasit. El objetivo del proyecto es especializar un modelo pequeno (1.500 millones de parametros) en tareas de tool calling y function calling en ingles, con un enfasis explicito en el manejo de casos de "irrelevancia" (cuando el modelo debe abstenerse de invocar herramientas ante peticiones que no las requieren).

El adaptador se entrena mediante QLoRA (cuantizacion 4-bit NF4, rango r=16) sobre el dataset propio Nanthasit/sakthai-cycle-suite-v1 en su version v1.5.0, con un muestreo sobremuestreado x3 de la pista `irrelevance_no_tool`. La hipotesis del autor es que este enfasis en datos de irrelevancia corrige una brecha detectada en el benchmark BFCL v3 (alrededor del 60% en la categoria de irrelevancia).

El modelo es relevante como ejemplo de ajuste fino ligero y de bajo coste (entrenado en una unica GPU Kaggle T4) orientado a un caso de uso muy concreto: agentes y pipelines de tool calling con deteccion fiable de cuando NO llamar a una herramienta. Su licencia Apache 2.0 y su base Qwen2.5 lo hacen facilmente desplegable en entornos de produccion modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) con adaptador LoRA/QLoRA |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); adaptador LoRA r=16 (tamano de repo 0.1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento (secuencia de entrenamiento); contexto nativo del base Qwen2.5-1.5B-Instruct no especificado en la ficha |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; cuantizaciones de inferencia no especificadas en la ficha |
| Idiomas soportados | Ingles (EN-only) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA con rango r=16, configurado como QLoRA con cuantizacion 4-bit NF4) aplicado sobre Qwen/Qwen2.5-1.5B-Instruct. El entrenamiento se realizo con TRL en una unica GPU Kaggle T4, en precision fp16, con batch size 1x16, longitud de secuencia 1024, tasa de aprendizaje 2e-4 y 2 epocas (mismo regimen que el baseline 1.5b-v3). Se ejecutaron 602 pasos en 3 horas y 4 minutos, con una perdida de entrenamiento final de 0.730 y una precision de token en evaluacion de 0.8995 (frente a 0.881 en la version v4), sin valores NaN ni fugas de datos ("zero-leak" frente a bench-v2 y BFCL v3).

La unica variable modificada respecto a la version anterior es la inclusion de la pista `irrelevance_no_tool` del dataset Nanthasit/sakthai-cycle-suite-v1 v1.5.0, compuesta por 900 filas que cubren matematicas en texto, capacidades ausentes, charla informal y rechazos, sobremuestreadas x3. El objetivo declarado es evaluar si este sesgo hacia datos de irrelevancia corrige la brecha de rendimiento en la categoria de irrelevancia del benchmark BFCL v3 (situada alrededor del 60% en versiones previas). El autor indica que el estado es "TRAINED — EVAL RUNNING" y que la evaluacion esta pendiente.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: el ajuste se centra en la seleccion y emision correcta de llamadas a herramientas.
- Deteccion de irrelevancia: abstenerse de invocar herramientas ante peticiones que no las requieren (matematicas en texto, charla, rechazos, capacidades ausentes).
- Razonamiento multi-paso orientado a agentes (heredado del base Qwen2.5-1.5B-Instruct y reforzado con el dataset de tool calling).
- Capacidades multilingues limitadas al ingles (la ficha declara EN-only).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Agentes de atencion al cliente con function calling: el modelo puede decidir cuando invocar una herramienta (consulta de pedidos, cambio de direccion) y cuando responder directamente, gracias al entrenamiento especifico en la pista `irrelevance_no_tool` que reduce llamadas innecesarias.
- Pipelines de automatizacion con APIs: integrado como enrutador de intenciones que decide si una consulta requiere una llamada a API externa o una respuesta textual, con un modelo de solo 1.5B desplegable en CPU o GPU modesta.
- Asistentes conversacionales de bajo coste: su tamano (1.5B) y licencia Apache 2.0 permiten desplegarlo en entornos con recursos limitados para chat multi-turno en ingles.
- Evaluacion y benchmarking de tecnicas QLoRA: el adaptador sirve como referencia reproducible de ajuste fino con TRL y PEFT sobre Qwen2.5-1.5B, con hiperparametros y dataset publicados.
- Filtrado de peticiones en sistemas RAG: el modelo puede clasificar si una pregunta del usuario debe resolverse con recuperacion documental o con una herramienta estructurada, evitando invocaciones erroneas.
- Prototipado de agentes en investigacion: al ser un adaptador ligero (0.1 GB) sobre un base ampliamente soportado, permite experimentar con variantes de datos de irrelevancia y medir su efecto en BFCL sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha indica que la evaluacion esta pendiente ("eval-pending") y que la hipotesis de mejora en BFCL v3 (categoria de irrelevancia, ~60% en versiones previas) esta por verificar. Los unicos datos numericos publicados son de entrenamiento: train_loss 0.730, eval token-acc 0.8995, 602 pasos, 0 NaN, 0 fugas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA (0.1 GB) se carga sobre Qwen2.5-1.5B-Instruct; en fp16 el base ocupa aproximadamente 3 GB, en cuantizacion 4-bit aproximadamente 1 GB. No se especifican cuantizaciones de inferencia en la ficha.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente para el modelo base en fp16; el entrenamiento se realizo en una unica Kaggle T4 (16 GB).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria en cuantizacion 4-bit.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen2.5-1.5B-Instruct, puede servirse con vLLM, TGI, llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF; la ficha no detalla despliegues probados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 1.5B Tools SFT v5 | 1.5B (adaptador LoRA sobre Qwen2.5-1.5B-Instruct) | 1024 en entrenamiento | Tool calling + deteccion de irrelevancia, EN-only | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | Contexto nativo de Qwen2.5-1.5B | Instrucciones generales y tool calling generico | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | Contexto nativo de Qwen2.5-3B | Instrucciones generales, tool calling | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a la familia Qwen2.5 porque la informacion proporcionada no incluye otros adaptadores de tool calling comparables. El valor diferencial de SakThai v5 es el sesgo explicito hacia datos de irrelevancia, no documentado en el base.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles (EN-only); su rendimiento en castellano u otros idiomas no esta garantizado.
- La evaluacion esta pendiente: no hay resultados publicados de BFCL v3 ni de otros benchmarks, por lo que la mejora hipotetica en la categoria de irrelevancia no esta confirmada.
- El contexto de entrenamiento es de 1024 tokens; conversaciones o documentos mas largos pueden degradar el rendimiento aunque el base soporte ventanas mayores.
- Riesgo de alucinacion y de llamadas erroneas a herramientas fuera de la distribucion del dataset de entrenamiento (900 filas de irrelevancia y el resto del cycle-suite v1.5.0).
- Es un adaptador PEFT: requiere cargar el base Qwen2.5-1.5B-Instruct y aplicar el adaptador, o fusionarlo antes de desplegar; no es un modelo autonomo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de la licencia del modelo base Qwen2.5 y del dataset utilizado antes de uso comercial.
- El proyecto tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v5
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Leaderboard del proyecto: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
