# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2

## Resumen

Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2 es un adaptador PEFT/QLoRA publicado por el usuario ahmedelgebaly sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. No es un modelo completo, sino un conjunto de pesos LoRA de aproximadamente 0,4 GB que debe cargarse junto con el modelo base de 8.000 millones de parametros. El adaptador se ha entrenado en dos etapas: primero sobre SciQ (preguntas de ciencias) y despues sobre SQuAD (comprension lectora), continuando el adaptador padre SciQ-QLoRA-v2-e2.

El objetivo declarado es el ajuste para tareas de question answering y generacion de texto conversacional, dentro de un escenario academico denominado AAST Scenario 4.2. El entrenamiento se realizo con Axolotl 0.17.0.dev0 y PEFT 0.19.1, usando QLoRA en 4 bits NF4 con rango LoRA 32, alpha 64 y dropout 0,05. La validacion se hizo sobre el split de validacion de SQuAD v1, con una perdida final de 1,0161 y una perplejidad de 2,7625.

Su relevancia es limitada y experimental: se trata de un adaptador de bajo uso (61 descargas, 0 likes) orientado a un experimento de investigacion concreto, no a un modelo de produccion. El autor recomienda explicitamente el checkpoint hermano e1 por tener la menor perdida final de validacion, y advierte de que en esta ejecucion la perdida de validacion empezo a subir tras el paso 2500, por lo que el checkpoint final no es el de mejor calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre el modelo base |
| Parametros totales | 8.000 millones en el modelo base; el adaptador LoRA ocupa aproximadamente 0,4 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso secuencias de 512 tokens) |
| Tipos de cuantizacion | QLoRA 4 bits NF4 durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B Instruct, un transformer decoder-only de Meta con atencion por grupos (GQA) y ventana de contexto nativa de 128.000 tokens, aunque la ficha del adaptador no documenta cambios en la arquitectura base. El adaptador es un LoRA de rango 32, alpha 64 y dropout 0,05, entrenado en precision de 4 bits NF4 (QLoRA) mediante Axolotl 0.17.0.dev0 y PEFT 0.19.1.

El entrenamiento consta de dos etapas encadenadas: una primera etapa sobre SciQ (adaptador padre SciQ-QLoRA-v2-e2) y una segunda etapa de continuacion sobre el fichero `seq_sciq_then_squad.jsonl` en formato Alpaca, con validacion en SQuAD v1. La segunda etapa duro 2 epocas, 5580 pasos, con longitud de secuencia 512, tasa de aprendizaje 2e-4 con decaimiento coseno y tamano de lote efectivo 16. La perdida de validacion minima fue 0,9652 en el paso 2500, y la perdida final fue 1,0161, lo que indica sobreajuste en la parte final del entrenamiento. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Llama 3.1 8B Instruct.
- Question answering extractivo y generativo, reforzado especificamente mediante el ajuste sobre SQuAD v1.
- Respuesta a preguntas de ciencias, reforzada mediante la etapa previa sobre SciQ.
- Razonamiento y codigo heredados del modelo base, aunque no se han evaluado tras el ajuste.
- Soporte de tool calling y function calling heredado del modelo base; no verificado en el adaptador.
- Capacidades multilingues heredadas del modelo base; no documentadas en la ficha.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion academica de aprendizaje secuencial: el adaptador sirve para reproducir el experimento AAST Scenario 4.2 y medir el olvido catastrofico entre SciQ y SQuAD comparando los checkpoints e1 a e5.
- Investigacion sobre QLoRA y continuacion de adaptadores: permite estudiar como evoluciona la perdida de validacion a lo largo de las epocas y por que el checkpoint final no coincide con el minimo.
- Punto de partida para ajuste posterior en dominios cientificos: al estar ya ajustado sobre SciQ, puede servir como inicializacion para tareas de divulgacion cientifica o asistencia educativa.
- Sistemas de comprension lectora en prototipos: puede integrarse en pipelines de extraccion de respuestas sobre pasajes de texto, aprovechando el ajuste sobre SQuAD.
- Banco de pruebas de despliegue PEFT: util para validar flujos de carga de adaptadores con transformers y peft antes de pasar a adaptadores en produccion.
- Comparativa de checkpoints intermedios: los cinco adaptadores hermanos (e1 a e5) permiten analizar el efecto del numero de epocas sobre la calidad final en tareas de QA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD v1) | 1,0161 |
| Perplejidad de validacion final | 2,7625 |
| Perdida de validacion minima | 0,9652 (paso 2500) |
| Pasos de entrenamiento | 5580 |
| Epocas de la segunda etapa | 2 |

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,4 GB en disco, pero la inferencia requiere cargar el modelo base Llama 3.1 8B Instruct completo.
- VRAM estimada para inferencia en BF16: aproximadamente 16 GB para los pesos del modelo base, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 6 a 8 GB, suficiente para GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080.
- GPU recomendadas para BF16: A100 40 GB, H100 80 GB o L40S; para cuantizacion 4 bits, cualquier GPU consumer con 8 GB o mas.
- Opciones de despliegue: transformers con peft para cargar el adaptador; vLLM y TGI soportan adaptadores LoRA; llama.cpp y Ollama requeririan fusionar el adaptador con el modelo base previamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2 (este) | 8B base + LoRA | No disponible (base: 128k) | Llama 3.1 Community | Publico, 61 descargas |
| Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1 | 8B base + LoRA | No disponible (base: 128k) | Llama 3.1 Community | Publico, recomendado por el autor |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Llama 3.1 Community | Publico, gated |
| Adaptador padre SciQ-QLoRA-v2-e2 | 8B base + LoRA | No disponible (base: 128k) | Llama 3.1 Community | Publico |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint final no es el de menor perdida de validacion: el minimo se alcanzo en el paso 2500 (0,9652) y la perdida subio despues hasta 1,0161, lo que sugiere sobreajuste.
- El autor recomienda usar el checkpoint hermano e1 en lugar de este por tener la menor perdida final de validacion.
- Es un adaptador experimental de un escenario academico concreto (AAST Scenario 4.2), con solo 61 descargas y 0 likes; no hay evidencia de uso en produccion.
- No se han publicado evaluaciones en benchmarks estandar ni en tareas fuera de SQuAD y SciQ.
- Riesgo de olvido catastrofico de capacidades del modelo base tras el ajuste secuencial, no cuantificado en la ficha.
- El entrenamiento uso secuencias de 512 tokens, por lo que el comportamiento en contextos largos no esta verificado.
- La licencia Llama 3.1 Community impone restricciones de uso comercial y requiere aceptar los terminos de Meta antes de descargar los pesos del modelo base.
- Es necesario citar los articulos originales de SciQ y SQuAD al usar este trabajo.
- Riesgo de alucinacion inherente al modelo base, no evaluado tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e2
- Checkpoint recomendado (e1): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Checkpoint e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3
- Checkpoint e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4
- Checkpoint e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
