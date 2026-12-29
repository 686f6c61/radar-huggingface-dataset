# Nanthasit/sakthai-context-0.5b-tools-sft-v8

## Resumen

SakThai Context 0.5B — Tool-Calling SFT v8 es un adaptador LoRA (con QLoRA y rsLoRA) entrenado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Está especializado en tool calling y function calling para agentes, con un enfoque explícito en selección de herramientas y generación de argumentos en inglés. El modelo se distribuye como adaptador PEFT (no como pesos fusionados), con licencia Apache 2.0 y un tamaño de repositorio mínimo.

Su relevancia radica en que demuestra que un modelo de 0,5B parámetros puede alcanzar un 84,4 % de selección correcta de herramientas en el benchmark propio sakthai-bench-v2 y un 47,6 % de AST en BFCL v3 Non-Live, lo que lo sitúa como una opción de borde (edge) para despliegues con recursos muy limitados. El entrenamiento se realizó en una Tesla T4 de Google Colab en fp16, con 10.930 pares de entrenamiento y 494 de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con adaptador LoRA/QLoRA (rsLoRA, r=16) |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no declarada en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) + configuracion, tokenizer y chat template |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct y se afina mediante QLoRA con rango 16 y rsLoRA sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (version 1.4.0), verificado contra fugas de datos. El entrenamiento se ejecuto en Google Colab sobre una Tesla T4 en fp16, con batch 2x8, longitud de secuencia 1536, 2 epocas, tasa de aprendizaje 0,0002 y sobremuestreo paralelo x3.

El conjunto de entrenamiento consta de 10.930 pares de entrenamiento y 494 de evaluacion, con una duracion de 4.248,6 segundos y cero eventos NaN. La mejor precision de token en evaluacion fue del 87,42 % en el checkpoint-592. El adaptador no fusiona pesos: se aplica sobre el modelo base en tiempo de inferencia.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de herramientas y generacion de argumentos.
- Soporte para agentes y razonamiento multi-paso orientado a llamadas a funciones.
- Manejo de preguntas de irrelevancia (no-call) en el benchmark BFCL v3.
- Capacidad de generalizacion a herramientas no vistas (held-out tools, 78,0 % en n=41).
- No se declaran capacidades de vision, audio ni modo thinking.

## Casos de uso

- Enrutamiento de herramientas en agentes ligeros: el modelo selecciona la funcion adecuada entre un conjunto de herramientas con un 84,4 % de acierto en sakthai-bench-v2, adecuado para asistentes de borde con presupuesto de memoria reducido.
- Automatizacion de llamadas a APIs en dispositivos con menos de 1 GB de VRAM: al ser un adaptador de 0,5B, puede ejecutarse en CPU o en GPU consumer de gama baja.
- Clasificacion de intenciones con salida estructurada: la generacion de argumentos parciales (42,7 %) permite construir pipelines que validen y completen argumentos antes de ejecutar la funcion.
- Prototipado rapido de agentes en Google Colab: el entrenamiento y la evaluacion se realizaron en T4, por lo que el flujo de experimentacion es reproducible en entornos gratuitos.
- Filtrado de consultas irrelevantes: el modelo aprende a no invocar herramientas cuando la pregunta no lo requiere, util para evitar llamadas innecesarias en produccion.
- Investigacion sobre tool calling en modelos pequenos: sirve como linea base para comparar tecnicas de SFT y rsLoRA en modelos de 0,5B.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 84,4 |
| SakThai Bench v2 | Overall Strict / Args | 32,0 |
| SakThai Bench v2 | Partial Arguments | 42,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 |
| BFCL v3 Non-Live (n=1240) | Non-Live Selection (macro) | 77,69 |
| BFCL v3 Non-Live | Non-Live AST (macro) | 47,56 |
| BFCL v3 | Overall Selection (micro) | 75,24 |
| BFCL v3 | Overall AST (micro) | 50,73 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el modelo fusionado en cuantizacion de 4 bits (segun la ficha del modelo hermano 0.5b-merged-v8); el adaptador anade una sobrecarga minima sobre el modelo base.
- GPU recomendadas: Tesla T4 (entrenamiento realizado), GPUs consumer de gama baja; el modelo base de 0,5B cabe en cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM en cuantizacion.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI mediante el modelo base fusionado o cargando el adaptador PEFT con la libreria `peft`; el autor distribuye tambien una version fusionada (`0.5b-merged-v8`) con soporte GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v8 (este) | 0,5B | Adaptador LoRA | 47,6 % | 84,4 % | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | Apache 2.0 |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5 % | 86,0 % | Apache 2.0 |

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- El rendimiento en generacion estricta de argumentos es bajo (32,0 % strict, 42,7 % partial), por lo que en produccion conviene validar y reparar argumentos antes de ejecutar funciones.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen2.5-0.5B-Instruct; no es un modelo autonomo.
- La longitud de contexto no esta declarada en la ficha; debe consultarse la del modelo base.
- Riesgo de alucinacion inherente a modelos de 0,5B; no se han publicado evaluaciones de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard del autor: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo hermano fusionado: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo hermano 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo hermano 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
