# Nanthasit/sakthai-context-3b-tools-sft-v2

## Resumen

SakThai Context 3B — Tool-Calling QLoRA v2 es un adaptador LoRA sobre Qwen2.5-3B-Instruct, desarrollado por Nanthasit (House of Sak), orientado especificamente a tool calling y function calling en ingles. El modelo resuelve el problema de seleccion de herramientas y generacion de argumentos estructurados en pipelines de agentes, partiendo de un backbone de 3B parametros con una ventana de contexto de 32.768 tokens (heredada de Qwen2.5-3B-Instruct).

El adaptador se entrena con QLoRA (4-bit NF4, rango 16) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, sin fuga de datos, y se distribuye como pesos PEFT en safetensors (0,1 GB de repositorio). Es relevante porque demuestra que un fine-tune ligero sobre un modelo de 3B puede alcanzar puntuaciones altas de seleccion de herramientas en BFCL v3, si bien el propio autor advierte que no supera a su modelo base en AST cuando este usa su plantilla de chat nativa.

La ficha corresponde a una version marcada como obsoleta y sustituida por sakthai-context-3b-tools-sft-v6 y por el modelo de pesos completos sakthai-context-3b-merged-v8.1. La licencia es la Qwen Research License, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT, rango 16, QLoRA 4-bit NF4 en entrenamiento) |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct); el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct); el entrenamiento se hizo con secuencias de 1024 tokens |
| Tipos de cuantizacion | El adaptador se entrena con QLoRA NF4 4-bit; no se publican pesos cuantizados GGUF para esta version |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (no comercial) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con QLoRA (cuantizacion 4-bit NF4) sobre Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2.5 con atencion de ventana deslizante y RoPE. El entrenamiento se realizo con TRL en una GPU Kaggle T4, con computo en fp16, tamano de lote 1x16, longitud de secuencia 1024, 2 epocas y tasa de aprendizaje 2e-4.

Los datos provienen de Nanthasit/sakthai-cycle-suite-v1 v1.4.0, un dataset verificado frente a fugas de datos. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El objetivo declarado del entrenamiento es la seleccion de herramientas y la generacion de argumentos en formato de llamada a funcion, con enfasis en preguntas de irrelevancia (no-call) y en herramientas no vistas durante el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de multi-turno.
- Tool calling y function calling: seleccion de la herramienta correcta entre un conjunto de candidatas y generacion de argumentos en JSON.
- Manejo de preguntas de irrelevancia (cuando no corresponde invocar ninguna herramienta).
- Evaluado en herramientas no vistas (held-out): 85,4% de seleccion en un conjunto de 41 herramientas.
- Soporte de llamadas paralelas y de multiples pasos, aunque el autor senala que la version 1.5B de la familia es la mas fuerte en llamadas paralelas.
- Capacidad de agente: encadenamiento de llamadas a herramientas dentro de un bucle de razonamiento.
- Capacidades multilingues: solo ingles; no se documenta soporte de otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Enrutamiento de herramientas en asistentes conversacionales: el modelo selecciona que API invocar en cada turno a partir de un catalogo de funciones, con una tasa de seleccion del 93,38% en BFCL v3 Non-Live, lo que lo hace adecuado para clasificadores de intencion previos a la ejecucion.
- Automatizacion de back-office con APIs internas: generacion de argumentos para llamadas a funciones de gestion (creacion de tickets, consultas de estado) donde el esquema JSON es conocido y acotado.
- Agentes de multiples pasos en entornos controlados: el modelo puede encadenar busquedas y acciones sucesivas en un bucle de agente, siempre que se valide el esquema de argumentos antes de ejecutar.
- Prototipado rapido de pipelines de function calling en investigacion: al ser un adaptador PEFT de 0,1 GB sobre Qwen2.5-3B-Instruct, se puede cargar y evaluar sobre el modelo base sin reentrenar.
- Evaluacion comparativa de estrategias de prompting para tool calling: el modelo sirve como referencia para medir el impacto de plantillas de chat en la tasa de acierto de seleccion.
- Filtrado previo de consultas irrelevantes: gracias a la evaluacion especifica en preguntas no-call de BFCL v3, puede emplearse para descartar peticiones que no requieren herramienta antes de costosas llamadas a APIs.
- Fine-tuning incremental sobre dominio propio: al ser un adaptador LoRA ligero, se puede continuar el entrenamiento sobre un catalogo de herramientas propio con recursos modestos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 88,4 |
| SakThai Bench v2 | Overall Strict / Args | 33,0 |
| SakThai Bench v2 | Partial Arguments | 50,4 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Non-Live Selection (macro) | 93,38 |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Non-Live AST (macro) | 70,38 |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Overall Selection (micro) | 87,74 |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Overall AST (micro) | 70,65 |

El autor anade una correccion fechada el 25 de diciembre de 2026: con la plantilla de chat nativa de Qwen, el modelo base Qwen2.5-3B-Instruct obtiene 84,1% de AST en BFCL v3 frente al 70,4% de este adaptador. En consecuencia, el fine-tune no mejora a su modelo base cuando este se evalua correctamente con su propia plantilla; las puntuaciones del modelo base recogidas en versiones anteriores de la model card se midieron con el prompt de SakThai, penalizando a Qwen en torno a 16 puntos.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 6-7 GB para el modelo base de 3B mas el adaptador (carga en GPU de 8 GB, como la T4 usada en entrenamiento, con margen reducido).
- VRAM estimada en cuantizacion 4-bit: en torno a 2-3 GB, condicionada a que se cuantice el modelo base y se preserve el adaptador.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (T4, RTX 3060 Ti, RTX 4060); A100 o H100 no son necesarias para inferencia, solo para entrenamiento a mayor escala.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores, siempre que se cargue el modelo base en fp16 o cuantizado.
- Opciones de despliegue: PEFT con Transformers; llama.cpp, Ollama y TGI no incluyen pesos cuantizados GGUF para esta version concreta, aunque se podria fusionar el adaptador y convertir a GGUF manualmente.
- Latencia y throughput: no disponible en la informacion proporcionada. El entrenamiento se realizo en T4 con secuencia de 1024, lo que sugiere un coste de inferencia moderado pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Estado |
|---|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v2 (este) | 3B | Adaptador LoRA | 70,38% (non-live macro) | 88,4% | Qwen Research | Obsoleto |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos + GGUF | 86,5% | 86,0% | Qwen Research | Recomendado |
| sakthai-context-3b-tools-sft-v6 | 3B | Adaptador LoRA | no disponible en el extracto | no disponible en el extracto | Qwen Research | Sustituto |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% | Qwen Research | Recomendado (1,5B) |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | Qwen Research | Recomendado (edge) |
| Qwen2.5-3B-Instruct (base) | 3B | Modelo base | 84,1% (con plantilla nativa) | no disponible | Qwen Research | Base |

La conclusion del propio autor es que este adaptador queda por detras tanto de Qwen2.5-3B-Instruct con su plantilla nativa (84,1% frente a 70,4% de AST) como del modelo de pesos completos 3b-merged-v8.1 (86,5% de AST). La unica metrica donde destaca es la seleccion en SakThai Bench v2 (88,4%), por encima de 3b-merged-v8.1 (86,0%).

## Limitaciones y advertencias

- Version obsoleta: el autor marca explicitamente este adaptador como deprecado y recomienda usar sakthai-context-3b-tools-sft-v6 o, como flagship, sakthai-context-3b-merged-v8.1.
- Rendimiento inferior al modelo base: en BFCL v3 AST con plantilla nativa, Qwen2.5-3B-Instruct obtiene 84,1% frente al 70,4% de este adaptador; la mejora no se sostiene frente al base.
- Generacion de argumentos debil: solo 33,0% de acierto estricto en argumentos y 50,4% en argumentos parciales en SakThai Bench v2, lo que limita su uso en ejecuciones reales sin validacion de esquema.
- Solo ingles: la model card declara el idioma en, sin soporte documentado de castellano ni de otros idiomas.
- Licencia no comercial: la Qwen Research License impide el uso comercial; la propia model card corrige una version anterior que indicaba Apache 2.0 por error.
- Ventana de entrenamiento reducida: aunque el backbone soporta 32.768 tokens, el entrenamiento se hizo con secuencias de 1024, por lo que el comportamiento en contextos largos no esta validado para tool calling.
- Riesgo de alucinacion en argumentos: al ser un modelo de 3B, los valores de parametros pueden ser plausibles pero incorrectos; se recomienda validacion estricta contra el esquema JSON antes de ejecutar acciones.
- Benchmarks no verificados: todos los resultados declarados tienen verified: false en el model-index.
- Repository de solo 0,1 GB: no incluye pesos completos, solo el adaptador; requiere descargar el modelo base Qwen2.5-3B-Instruct por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de calibracion BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo sustituto: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Flagship de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Alternativa 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Alternativa edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
