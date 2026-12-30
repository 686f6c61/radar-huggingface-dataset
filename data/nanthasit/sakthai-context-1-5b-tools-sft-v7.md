# Nanthasit/sakthai-context-1.5b-tools-sft-v7

## Resumen

SakThai Context 1.5B Tools SFT v7 es un adaptador LoRA de tipo QLoRA (4 bits NF4, rango 16) entrenado sobre Qwen/Qwen2.5-1.5B-Instruct por el autor Nanthasit (House of Sak). Su proposito concreto es el tool calling en ingles: seleccionar funciones, generar argumentos exactos y resolver llamadas paralelas de dos y tres funciones con distractores. Forma parte de la familia SakThai, que incluye variantes de 0.5B y 3B, y la version v7 se presenta como la mejor de la gama de 1.5B.

El entrenamiento se realizo con 729 pasos (4 h 03 min) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 en su version v1.7.0, que anade 500 filas del tipo `parallel_args_exact`. El resultado declarado es un 65,62 % de AST no-live (macro) en el Berkeley Function Calling Leaderboard v3 y un 90,6 % de seleccion en SakThai Bench v2, una mejora de 7,8 puntos porcentuales en AST frente a la version v6 del mismo adaptador.

Es relevante ahora porque demuestra que un adaptador de 0,1 GB entrenado en una unica GPU T4 puede acercarse en seleccion de herramientas (88,44 % en BFCL v3 non-live selection) a modelos mucho mayores, lo que abre la puerta a agentes ligeros desplegables en entornos con VRAM limitada. La ventana de contexto no es un parametro del adaptador: hereda la del modelo base Qwen2.5-1.5B-Instruct (32 768 tokens segun la documentacion de Qwen, no declarada en esta model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2.5, con adaptador LoRA (QLoRA, 4 bits NF4, r=16) |
| Parametros totales | 1.5B en el modelo base; adaptador de ~0,1 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | pesos del adaptador en safetensors; entrenamiento en QLoRA 4 bits NF4; soporta fusion y cuantizacion posterior mediante el modelo base |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, por lo que la arquitectura efectiva es la del transformer decoder-only de Qwen2.5 con atencion causal. El ajuste se hizo con QLoRA: cuantizacion NF4 de 4 bits del base, rango 16, en una unica GPU Kaggle T4 con precision fp16, tamano de lote 1x16, secuencia de 1024 tokens, dos epocas, factor de llamadas paralelas x2 y tasa de aprendizaje 2e-4. Se empleo TRL para la fase SFT, con etiquetado de tool calling en ingles y comprobacion de fugas (0 leaks, 0 NaN), con una train_loss final de 0,774 y una precision de token de evaluacion de 0,881.

Los datos provienen de Nanthasit/sakthai-cycle-suite-v1 v1.7.0, que incorpora 500 filas de `parallel_args_exact`: llamadas paralelas de 2 a 3 funciones con valores de argumento copiados literalmente y distractores. No se documenta RLHF ni DPO; la alineacion procede del modelo base y del SFT supervisado. La model card advierte de una posible contaminacion en la pista de irrelevancia de BFCL v3 (los datos de entrenamiento incluyen 19 nombres de herramientas de BFCL, 15 de ellos exclusivos del test de irrelevancia, y 92 preguntas muy similares), por lo que esa metrica debe leerse como cota superior.

## Capacidades

- Seleccion de herramientas en ingles con un 88,44 % de acierto macro en BFCL v3 Non-Live Selection.
- Generacion de argumentos para funciones, con AST no-live macro del 65,62 % y AST global micro del 69,03 %.
- Llamadas paralelas de 2 y 3 funciones con valores de argumento exactos y distractores, reforzadas en la iteracion v1.7.0.
- Generalizacion a herramientas no vistas durante el entrenamiento: 90,2 % en el subconjunto Held-Out Tools (n=41) de SakThai Bench v2.
- Tool calling y function calling en conversaciones de texto; no se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agente ligero de atencion al cliente: el adaptador selecciona funciones de consulta de pedidos o devoluciones y rellena argumentos a partir de turnos previos; con un modelo base de 1.5B cabe en una T4 y permite ejecutar varios agentes en paralelo en la misma GPU.
- Asistente de automatizacion de escritorio o CLI: traduce instrucciones en ingles a llamadas a herramientas del sistema con argumentos literales exactos, escenario para el que se entreno el bloque `parallel_args_exact`.
- Orquestacion de APIs en pipelines de datos: genera llamadas paralelas (2-3 por turno) para lanzar consultas simultaneas y reduce el numero de vueltas del agente.
- Prototipado rapido de agentes sobre Qwen2.5-1.5B-Instruct: el adaptador pesa 0,1 GB, se carga con PEFT en segundos y permite iterar sobre el base sin reentrenar todo el modelo.
- Evaluacion de enrutadores de herramientas en entornos academicos: sirve como punto de referencia de 1.5B en BFCL v3 frente a modelos de 7B o 70B, con las metricas ya publicadas.
- Clasificacion de intencion y seleccion de funcion en un enrutador previo a un LLM mayor: con un 90,6 % de seleccion en SakThai Bench v2, puede descartar herramientas irrelevantes antes de invocar un modelo grande, reduciendo coste y latencia.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), correspondientes al adaptador v5 dentro de la model card del repositorio v7:

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,6 % |
| SakThai Bench v2 | Overall Strict | 32,3 % |
| SakThai Bench v2 | Held-Out Tools (n=41) | 90,2 % |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 88,44 % |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 65,62 % |
| BFCL v3 (n=1240) | Overall AST (micro) | 69,03 % |
| BFCL v3 | Irrelevance | 72,5 % (posiblemente inflado por contaminacion) |

Mejoras declaradas frente a la version v6 del mismo adaptador: seleccion en bench-v2 90,6 frente a 88,8; held-out 90,2 frente a 82,9; AST en BFCL v3 65,6 frente a 57,8 (+7,8 pp); AST global 69,0 frente a 62,0.

## Requisitos de hardware

- VRAM: el adaptador pesa 0,1 GB. Con el base en fp16 (unos 3 GB de pesos) la inferencia cabe en unos 4-5 GB de VRAM con 1024 tokens de contexto; en cuantizacion de 4 bits del base baja a unos 1,5-2 GB. El entrenamiento QLoRA de referencia se ejecuto en una T4 de 16 GB.
- GPU recomendadas: T4, L4, RTX 3060 12 GB, RTX 4090, A10, A100 y H100; el modelo es lo bastante pequeno para cualquier GPU con al menos 4 GB de VRAM en fp16.
- Cabe en GPU de consumo: si, en RTX 3060/4060 Ti de 12-16 GB y en tarjetas de 8 GB con base cuantizada a 4 bits.
- Despliegue: vLLM y TGI admitiendo adaptadores PEFT o tras fusionar el LoRA en el base; llama.cpp/Ollama requieren primero fusionar el adaptador y convertir a GGUF; tambien es posible cargarlo directamente con la libreria peft y transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano y tipo | BFCL v3 AST | bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v7 (este) | 1.5B, adaptador LoRA | 65,6 % | 90,6 % | Apache 2.0 | Hugging Face (PEFT) |
| sakthai-context-3b-merged-v8.1 | 3B, pesos completos | 86,5 % | 86,0 % | Apache 2.0 | Hugging Face (+GGUF) |
| sakthai-context-0.5b-merged-v8 | 0.5B, pesos completos | 47,6 % | 84,4 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B, pesos completos | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo ingles: la model card declara `language: en`; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de contaminacion en la metrica de irrelevancia de BFCL v3: 19 nombres de herramientas del conjunto de entrenamiento coinciden con BFCL (15 solo presentes en la prueba de irrelevancia) y 92 preguntas son muy similares. El 72,5 % debe tomarse como cota superior.
- Las puntuaciones de bench-v2 (90,6/32,3) proceden de un banco propio del autor; el salto entre seleccion (90,6 %) y strict (32,3 %) sugiere una generacion de argumentos exacta todavia fragil fuera de los casos paralelos entrenados.
- El repositorio contiene un adaptador, no pesos completos: el usuario debe descargar Qwen/Qwen2.5-1.5B-Instruct, cargar el LoRA con PEFT o fusionarlo antes de cuantizar a GGUF.
- Riesgo de alucinacion de funciones o argumentos no presentes en el esquema; el modelo puede inventar callables no declarados en contexto.
- Licencia Apache 2.0 sin restricciones adicionales declaradas para uso comercial, pero el autor no ofrece garantias de produccion y las cifras no estan verificadas por un tercero.
- La model card incluye avisos de estado y una tabla comparativa con afirmaciones de rendimiento propias; conviene contrastarlas con evaluaciones independientes antes de un despliegue critico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version 3B de referencia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Version 0.5B de referencia: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
