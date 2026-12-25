# Nanthasit/sakthai-context-3b-merged-v8

## Resumen

SakThai Context 3B merged v8 es un ajuste fino de Qwen2.5-3B-Instruct orientado especificamente a la llamada de herramientas (tool calling y function calling) en ingles. Lo desarrolla el usuario de Hugging Face Nanthasit dentro del proyecto SakThai, y se distribuye como pesos completos en float16 con el chat template de Qwen incluido.

El problema que aborda es el exceso de llamadas innecesarias a herramientas: segun los datos del autor, el modelo base Qwen2.5-3B-Instruct puntua 64,6 en la metrica de irrelevancia de BFCL v3 (preguntas donde no debe llamarse a ninguna herramienta), mientras que esta version alcanza 80,4. En la metrica de llamadas correctas (AST) se mantiene practicamente igual que el base (83,6 frente a 84,1), por lo que la mejora se concentra en evitar ejecuciones espurias.

Esta construido sobre la arquitectura Qwen2 (transformer denso) con 3B de parametros, contexto de 32K tokens, y se ha entrenado mediante QLoRA sobre 11.307 ejemplos durante 2 epocas en una unica GPU L40S. Es relevante para desarrolladores que despliegan agentes ligeros en local o en entornos con restricciones de VRAM y que necesitan reducir falsos positivos en la invocacion de funciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (Qwen2.5) |
| Parametros totales | 3B (según nombre y modelo base Qwen/Qwen2.5-3B-Instruct; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; modelo base Qwen2.5 admite hasta 32.768 tokens |
| Tipos de cuantizacion | Pesos publicados en float16 (safetensors); cuantizaciones GGUF/AWQ no disponibles |
| Idiomas soportados | Ingles unicamente |
| Licencia | Qwen Research License (uso solo no comercial) |
| Formato de pesos | safetensors (transformers); tamano del repo 6,2 GB |

## Arquitectura y entrenamiento

Arquitectura transformer densa de Qwen2.5-3B-Instruct, sin cambios estructurales respecto al base. El ajuste se realizo con QLoRA (rank 16, alpha 32, learning rate 1e-4, secuencias de hasta 1.280 tokens) y los adaptadores se fusionaron en los pesos finales. Se eligio el checkpoint final a plena intensidad tras evaluar 360 conversaciones de validacion.

Datos de entrenamiento: el dataset `Nanthasit/sakthai-cycle-suite-v1` (v2.0.1, commit `58319442`), con 11.307 ejemplos tras filtrado y 2 epocas. Las preguntas de entrenamiento se comprobaron contra todos los splits de BFCL v3 y contra sakthai-bench v1, v2 y v3, eliminando coincidencias exactas. El entrenamiento se ejecuto con torch 2.16.0, transformers 5.24.1, trl 1.20.0, peft 0.22.0 y datasets 5.2.0, en una sola GPU L40S durante 1 hora y 52 minutos. No hay informacion sobre RLHF ni DPO en la model card.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Tool calling y function calling en JSON, con cada llamada devuelta dentro de etiquetas tool_call.
- Seleccion entre multiples herramientas con esquema declarado por el usuario.
- Multiples llamadas a la misma herramienta en un mismo turno.
- Deteccion de irrelevancia: evita invocar funciones cuando ninguna encaja, con 80,4 en BFCL v3 frente a 64,6 del modelo base.
- Integracion con el chat template oficial de Qwen2.5 (no requiere el prompt de sistema antiguo de SakThai).
- No se documentan capacidades de vision, audio, code interpreter ni agentes multiturno con memoria externa.

## Casos de uso

- Despliegue local de agentes de asistente personal en portatil: por su tamano de 3B es viable con cuantizacion en 4-8 bits y su habilidad para no llamar a funciones irrelevantes reduce ejecuciones erroneas de herramientas como calendarios o correo.
- Automatizacion de consultas metereologicas y de vuelos: el modelo genera la llamada con parametros de ciudad y unidad; el desarrollador debe validar los valores porque el modelo tiende a omitir parametros opcionales.
- Pipelines de CI/CD con verificacion de esquema: al devolver JSON estructurado dentro de tool_call, se puede insertar un validador JSON Schema que rechace llamadas incompletas antes de ejecutar acciones.
- Fusion de herramientas en entornos de bajo presupuesto: con 3B parametros y 6,2 GB de pesos en fp16, cabe en una RTX 3060 12 GB en fp16 y en GPUs de 8 GB cuantizado, adecuado para prototipos de agentes sin infraestructura dedicada.
- Clasificacion de intencion con enrutado a API: el modelo decide entre llamar a una funcion o responder en texto libre, util como router entre un backend LLM mayor y funciones deterministas.
- Evaluacion de fiabilidad de tool calling en investigacion: con los scripts, respuestas BFCL y log de entrenamiento publicados en el repo, sirve como referencia reproducible para comparar tecnicas QLoRA sobre Qwen2.5-3B.
- Prototipado de asistentes de soporte en ingles con acciones restringidas: se le pasan las funciones disponibles y se confia en que no encadene llamadas no solicitadas, aunque conviene revisar los argumentos antes de ejecutarlas.

## Benchmarks y rendimiento

Resultados declarados por el autor en BFCL v3 (subconjunto Python, 1.240 filas, decodificacion greedy, float16, scorer SakThai, sin verificacion independiente marcada):

| Modelo | Llamadas a herramienta (AST) | Irrelevancia (no llamar) |
|---|---:|---:|
| SakThai Context 3B merged v8 | 83,62 | 80,42 |
| Qwen2.5-3B-Instruct | 84,1 | 64,6 |
| SakThai v6 | 78,1 | 76,3 |
| xLAM-2-3b | 87,0 | 67,5 |

Desglose por tipo de pregunta:

| Metrica | Un solo proceso | Elegir herramienta | Varias llamadas misma herramienta | Varias herramientas |
|---|---:|---:|---:|---:|
| v8 | 90,5 | 87,5 | 78,5 | 78,0 |
| Qwen2.5-3B-Instruct | 94,0 | 90,0 | 72,5 | 80,0 |

Notas del autor: con repeticion desactivada, v8 marca 84,7 y 77,5 frente a 85,0 y 67,5 del base. El checker oficial de BFCL arroja 84,2 para v8 y 84,7 para Qwen base; estas cifras no son comparables con la leaderboard publica de BFCL. En el conjunto de validacion propio, v8 obtiene 96,2 frente a 69,0 del base, pero esa brecha no se traslada a BFCL. v8 no ha sido evaluado en sakthai-bench-v2.

## Requisitos de hardware

- Inferencia en float16: 6,2 GB de pesos, requiere aproximadamente 7-8 GB de VRAM incluyendo cache KV segun longitud de contexto.
- Cabe en consumer GPU: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB. En 8 GB debe recurrirse a cuantizacion (no publicada por el autor, habria que generarla con llama.cpp o AutoAWQ a partir de los safetensors).
- GPU profesionales sugeridas: L40S (empleada en el propio entrenamiento), A10, L4; H100 y A100 tambien funcionan sin problema aunque son sobredimensionadas para 3B.
- Opciones de despliegue: transformers (testado con 4.51.3 y 5.24.1), text-generation-inference (etiqueta del repo), vLLM; llama.cpp, Ollama y LM Studio serian posibles tras conversión a GGUF, no verificados por el autor.
- Latencia y throughput: no se han publicado mediciones.

## Comparativa con modelos similares

| Aspecto | SakThai v8 | Qwen2.5-3B-Instruct | xLAM-2-3B | SakThai v6 |
|---|---|---|---|---|
| Parametros | 3B | 3B | 3B | 3B |
| Contexto | 32K (segun base) | 32K | no disponible | 32K (segun base) |
| BFCL v3 AST | 83,6 | 84,1 | 87,0 | 78,1 |
| BFCL v3 irrelevancia | 80,4 | 64,6 | 67,5 | 76,3 |
| Licencia | Qwen Research (no comercial) | Apache 2.0 / Qwen (segun variante) | no disponible | Qwen Research |
| Disponibilidad | solo pesos via HF | ampliamente disponible | via HF | via HF |
| Idioma | Ingles | Multilingue | Multilingue | Ingles |

## Limitaciones y advertencias

- Licencia Qwen Research: uso no comercial. Cualquier despliegue en produccion con animo de lucro queda fuera de lo permitido sin acuerdo adicional.
- Solo ingles: el autor advierte que entrenamiento y pruebas se hicieron unicamente en ese idioma.
- Errores de parametros: de 150 errores de llamada en BFCL, 125 tenian el numero correcto de llamadas pero nombre o valor incorrecto; habitos destacados son omitir parametros opcionales (por ejemplo, la unidad) y acortar ubicaciones ("Chicago" en lugar de "Chicago, IL").
- Recomendacion explicita del autor: validar los valores antes de ejecutar acciones que gasten dinero, envian mensajes o borran datos.
- Riesgo de alucinacion: no cuantificado por el autor; el modelo genera JSON pero puede producir valores plausibles pero incorrectos.
- Sobreajuste al conjunto de validacion: 96,2 en validacion propio frente a resultados planos en BFCL sugiere que el modelo se ajusta excesivamente a los datos de entrenamiento.
- Existe una version v8.1 que segun el autor puntua 86,5 en llamadas y 78,8 en irrelevancia sobre el mismo subconjunto; v8 debe considerarse sustituida.
- Como derivado de Qwen2.5, hereda los sesgos y limitaciones del modelo base, no auditadas en esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8
- Version posterior v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Version anterior v6: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Berkeley Function Calling Leaderboard: https://gorilla-llm.github.io/BFCL/
- Repositorio del dataset BFCL: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
