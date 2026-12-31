# Nanthasit/sakthai-context-3b-merged-v8

## Resumen
SakThai Context 3B merged v8 es un ajuste fino del modelo Qwen2.5-3B-Instruct orientado a la llamada de herramientas (tool calling) y function calling en tareas de agente. Lo desarrolla el usuario Nanthasit dentro de la colección SakThai Model Family y se distribuye como pesos completos en float16 y safetensors.

El problema que aborda es la tasa de llamadas innecesarias o incorrectas: frente al Qwen base, mantiene una precision practicamente identica en llamadas validas (83,6 frente a 84,1 en AST de BFCL v3) pero mejora de forma clara la abstencion cuando no se necesita ninguna herramienta (80,4 frente a 64,6 en irrelevancia). Es relevante porque los modelos de 3B suelen fallar mas por invocar herramientas cuando no toca que por la sintaxis de la llamada, y este ajuste mitiga ese sesgo con un coste minimo de capacidad.

El modelo tiene 3.000 millones de parametros (heredados del Qwen2.5-3B-Instruct del que parte, segun el prefijo del nombre; el recuento exacto no viene detallado en la ficha), se entrenó exclusivamente en inglés y se publica bajo licencia Qwen Research, solo para uso no comercial. Existe una version posterior, v8.1, que el propio autor recomienda sobre esta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2.5 |
| Parametros totales | 3B (heredados de Qwen2.5-3B-Instruct; recuento exacto no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en float16; compatible con cuantizacion posterior en GGUF/AWQ no verificada) |
| Idiomas soportados | Ingles (entrenado y evaluado solo en ingles) |
| Licencia | Qwen Research License (solo uso no comercial) |
| Formato de pesos | Safetensors, float16 |

## Arquitectura y entrenamiento
Arquitectura heredada de Qwen2.5-3B-Instruct: transformer decoder-only denso con el chat template propio de Qwen incluido en el repositorio. El ajuste se hizo con QLoRA de rango 16 y alpha 32, tasa de aprendizaje 1e-4, longitud maxima de 1.280 tokens y 2 epocas sobre 11.307 ejemplos filtrados del dataset sakthai-cycle-suite-v1 v2.0.1 (commit 58319442). Todos los pesos fueron fusionados tras el ajuste, de modo que el modelo se desplega sin adaptadores. Se eligio el checkpoint final a intensidad completa tras evaluar 360 conversaciones de validacion.

El entrenamiento se ejecuto en una unica L40S durante 1 hora y 52 minutos con torch 2.16.0, transformers 5.24.1, trl 1.20.0, peft 0.22.0 y datasets 5.2.0. Las preguntas de entrenamiento se contrastaron con todos los splits de BFCL v3 y con sakthai-bench v1, v2 y v3, eliminando coincidencias exactas. No se documentan fases de RLHF o DPO; el ajuste es supervisado sobre datos conversacionales y de llamada a herramientas. El repositorio incluye las carpetas `evaluation/` (todas las respuestas de BFCL) y `training/` (script y registro).

## Capacidades
- Generacion de texto conversacional multi-turno con el chat template de Qwen.
- Function calling y tool calling: devuelve cada llamada como JSON dentro de etiquetas `tool_call`.
- Deteccion de irrelevancia: reconoce cuando la pregunta no requiere ninguna herramienta y responde sin invocar funciones.
- Soporte de varios tipos de decision de herramienta: una sola herramienta, seleccion entre varias, misma herramienta con varias llamadas y uso de varias herramientas.
- Integracion en bucles de agente de un solo paso por turno (el autor no documenta razonamiento multi-paso complejo).
- Capacidades heredadas del Qwen2.5-3B-Instruct base (conocimiento general, codigo, matematicas basicas), sin metricas especificas reportadas para este ajuste.
- No dispone de vision ni de audio; no se describe modo de razonamiento explicito.

## Casos de uso
- Atencion al cliente con backend de funciones: el modelo decide entre responder directamente o emitir una llamada JSON a consultas de pedidos, estado de envios o devoluciones; su mejora en irrelevancia (80,4) reduce las llamadas espurias en conversaciones frecuentes.
- Agentes de consulta de datos internos: conectado a herramientas de lectura de bases de datos o APIs REST, con validacion previa de parametros antes de ejecutar consultas de solo lectura.
- Automatizacion de calendario y correo en entornos de prueba: emision de llamadas a herramientas de creacion de eventos o borradores, apropiado por su tamano reducido para despliegue en CPU/GPU pequena mientras se valida el flujo.
- Enrutado de intenciones en pipelines de soporte: clasificar mensajes entrantes como "requiere herramienta" o "respuesta directa" aprovechando la brecha de irrelevancia frente al Qwen base (80,4 frente a 64,6).
- Prototipado de integraciones MCP/OpenAPI: generar borradores de llamadas a funciones nuevas a partir de la descripcion JSON Schema para revisar manualmente antes de produccion.
- Asistente de consulta meteorologica o de unidades: ejemplo incluido en la ficha del autor (`get_weather` con parametro `unit`); util como banco de pruebas de evaluacion de precisión de argumentos.
- Evaluacion de modelos de agente en ingles: su script de BFCL y el conjunto de respuestas publicadas permiten reproducir comparaciones con Qwen2.5-3B-Instruct, SakThai v6 y xLAM-2-3b.

## Benchmarks y rendimiento

Resultados declarados por el autor en BFCL v3 (solo preguntas Python, 1.240 filas, decodificacion greedy en float16, scorer propio de SakThai) y no verificados de forma independiente:

| Modelo | Llamadas a herramienta (AST) | No requiere llamada (irrelevancia) |
|---|---:|---:|
| **SakThai Context 3B merged v8** | 83,6 | 80,4 |
| Qwen2.5-3B-Instruct | 84,1 | 64,6 |
| SakThai v6 | 78,1 | 76,3 |
| xLAM-2-3b | 87,0 | 67,5 |

Desglose de v8 por tipo de pregunta frente a Qwen2.5-3B-Instruct:

| Tipo de pregunta | v8 | Qwen2.5-3B-Instruct |
|---|---:|---:|
| Una herramienta | 90,5 | 94,0 |
| Elegir herramienta | 87,5 | 90,0 |
| Misma herramienta, varias llamadas | 78,5 | 72,5 |
| Varias herramientas | 78,0 | 80,0 |

Con la penalizacion por repeticion desactivada, v8 marca 84,7 y 77,5 frente a 85,0 y 67,5 del Qwen base. El verificador oficial de BFCL asigna 84,2 a v8 y 84,7 a Qwen. En su propio conjunto de validacion (360 chats) v8 obtiene 96,2 frente a 69,0 del Qwen base, pero el autor advierte que ese margen no se traslada a BFCL. El modelo no se ha evaluado en sakthai-bench-v2.

## Requisitos de hardware
- VRAM para inferencia en float16: aproximadamente 6 GB para pesos, mas alrededor de 1 GB de overhead de contexto y generacion; el recuento exacto de pesos no esta verificado en la ficha.
- GPU recomendadas: L40S (hardware usado en entrenamiento), A10G, L4 o A100/H100 para despliegue a mayor concurrencia; RTX 3090/4090 con cuantizacion en 8 o 4 bits.
- Cabe en GPU de consumo: si en RTX 3060 de 12 GB o superiores en float16; en tarjetas de 8 GB es necesario cuantizar, aunque el autor no publica conversiones GGUF ni AWQ verificadas.
- Opciones de despliegue: transformers (probado con 4.51.3 y 5.24.1), text-generation-inference segun las etiquetas del repositorio; llama.cpp y Ollama no estan documentados por el autor.
- Latencia y throughput: no disponibles. La ficha no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | BFCL irrelevancia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SakThai Context 3B merged v8 | 3B | No disponible | 83,6 | 80,4 | Qwen Research (no comercial) | HF, safetensors float16 |
| Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | 84,1 | 64,6 | Qwen Research / Qwen license | HF, ampliamente soportado |
| SakThai v6 | 3B | No disponible | 78,1 | 76,3 | No disponible | HF |
| xLAM-2-3b | 3B | No disponible | 87,0 | 67,5 | No disponible en esta ficha | HF |
| SakThai v8.1 | 3B | No disponible | 86,5 | 78,8 | Qwen Research | HF, sucesor recomendado |

## Limitaciones y advertencias
- Solo uso no comercial: la licencia Qwen Research impide su explotacion comercial directa.
- Entrenado y probado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta medido y previsiblemente sera inferior.
- 125 de los 150 errores de llamada en BFCL consistieron en un numero de llamadas correcto con nombre de herramienta o valor erroneo: omite parametros opcionales pedidos por el usuario (por ejemplo, la unidad) y abrevia lugares ("Chicago" en lugar de "Chicago, IL").
- Riesgo alto de alucinacion en argumentos de herramienta: se recomienda validar valores antes de ejecutar acciones que gasten dinero, envien mensajes o borren datos.
- No mejora la precision bruta frente a Qwen2.5-3B-Instruct (83,6 frente a 84,1); su ventaja esta en reducir llamadas innecesarias.
- El gran margen obtenido en validacion interna (96,2 frente a 69,0) no se replico en BFCL, senal de posible sobreajuste al conjunto propio.
- Existe una version mejorada, v8.1 (86,5 en llamadas, 78,8 en irrelevancia), que corrige buena parte de las debilidades descritas; para nuevos proyectos conviene partir de ella.
- No hay datos publicados de cuantizaciones, latencia ni throughput, lo que limita la planificacion de despliegues en produccion.
- Requiere usar el chat template de Qwen incluido; el prompt de sistema antiguo de SakThai ya no es necesario.

## Enlaces
- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8
- Version sucesora v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Version anterior v6: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co
- BFCL (dataset de evaluacion): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
