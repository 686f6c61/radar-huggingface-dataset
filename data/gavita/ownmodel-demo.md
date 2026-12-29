# Gavita/ownmodel-demo

## Resumen

Gavita/ownmodel-demo es un adaptador LoRA de rango 8 entrenado sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros desarrollado por Hugging Face. El adaptador ha sido ajustado con 51 ejemplos extraidos del historial de chat del propio autor, durante 150 pasos con una tasa de aprendizaje de 0.001, completando el entrenamiento en CPU en 61.5 segundos. El objetivo declarado es especializar el modelo base en el estilo conversacional del autor.

Se trata de un experimento de ajuste fino de caracter personal y caracter demostrativo, no un modelo listo para produccion. La model card publica una comparativa sobre un conjunto held-out: la perplejidad baja de 97.82 a 6.08, el token F1 sube de 0.094 a 0.137 y el exact match se mantiene en 0.000. El repositorio figura con 0 descargas y 0 likes en el momento de redactar esta ficha, con un tamano de 0.0 GB, lo que sugiere pesos no publicados o de tamano despreciable dado el rango LoRA.

Su relevancia es metodologica mas que de capacidad: ilustra un flujo completo de adaptacion de un modelo pequeno en CPU con muy pocos datos, publicando metricas antes y despues, y distribuyendo el adaptador como artefacto safetensors. Es un ejemplo reproducible de bajo coste para experimentar con LoRA sobre SmolLM2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 8 sobre transformer decoder-only (base: SmolLM2-135M-Instruct) |
| Parametros totales | 135M en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | HuggingFaceTB/SmolLM2-135M-Instruct |
| Rango LoRA | 8 |
| Pasos de entrenamiento | 150 |
| Tasa de aprendizaje | 0.001 |
| Datos de entrenamiento | 51 ejemplos del historial de chat del autor |
| Hardware de entrenamiento | CPU (61.5 segundos) |
| Pipeline | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M-Instruct, un transformer denso de 135 millones de parametros con atencion causal y alineamiento por instrucciones heredado del modelo base. Sobre esa arquitectura se inserta un modulo LoRA de rango 8, cuyo detalle de matrices objetivo (query, key, value, salida) no se especifica en la informacion disponible.

El entrenamiento se realizo sobre 51 ejemplos tomados del historial de chat del autor, con 150 pasos, lr 0.001 y ejecucion completa en CPU en 61.5 segundos. No se documentan tecnicas como RLHF, DPO, decodificacion especulativa ni modificaciones a la atencion. La model card reporta una comparativa held-out: token F1 de 0.094 a 0.137, exact match 0.000 en ambos casos y perplejidad de 97.82 a 6.08. La caida marcada de perplejidad y el bajo token F1 son compatibles con un ajuste de estilo sobre un corpus muy reducido y de dominio estrecho.

## Capacidades

- Generacion de texto conversacional heredada de SmolLM2-135M-Instruct, con el estilo adaptado al historial de ejemplo del autor.
- Respuesta a instrucciones en formato chat, siempre que se aplique el adaptador sobre el modelo base.
- Capacidad de ajuste de bajo rango (LoRA r=8) como plantilla para experimentos similares.
- Tool calling, function calling, razonamiento multi-paso y soporte de agentes: no documentados en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Vision, audio o modo de pensamiento: no disponibles.

## Casos de uso

- Aprendizaje de LoRA en CPU: sirve como receta reproducible de bajo coste (61.5 s, 51 ejemplos, rango 8) para validar que el pipeline propiomodel chat funciona antes de escalar a otros datasets.
- Prototipado de un asistente con estilo personal: el adaptador reproduce el tono del historial del autor para demostraciones internas de chat, aunque con calidad muy limitada por el tamano del modelo base y los datos.
- Evaluacion de tecnicas de ajuste fino: la comparativa held-out (perplejidad 97.82 a 6.08, F1 0.094 a 0.137) es un punto de partida para medir sobreajuste y calidad en adaptadores de rango bajo.
- Docencia y talleres: ejemplo publico y ligero de un flujo end-to-end (dataset pequeno, entrenamiento, publicacion en safetensors, inferencia con CLI) sin necesidades de GPU.
- Experimentos de personalizacion sobre modelos de 135M: base para comprobar hasta que punto un adaptador LoRA r=8 modifica el estilo de respuesta sin reentrenar el modelo completo.
- Evaluacion de la herramienta ownmodel: el comando `ownmodel chat --run runs/run1` permite comprobar la carga y ejecucion de runs de entrenamiento LoRA antes de integrarlos en un flujo mayor.

En todos los casos conviene recordar que el repositorio figura con 0 descargas y que la model card no documenta licencia, idiomas ni benchmarks estandar; los usos anteriores deben plantearse como experimentales.

## Benchmarks y rendimiento

La model card publica una unica comparativa sobre un conjunto held-out del propio autor, sin describir su tamano ni su composicion:

| Metrica | Baseline | Tuned |
|---|---|---|
| Token F1 | 0.094 | 0.137 |
| Exact match | 0.000 | 0.000 |
| Perplejidad | 97.82 | 6.08 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 135M en BF16 el coste de pesos es de aproximadamente 270 MB, y el adaptador de rango 8 anade una cantidad muy pequena, no cuantificada en la model card.
- GPU recomendadas: no se indican en la informacion disponible; el modelo base de 135M cabe con holgura en cualquier GPU consumer reciente.
- GPU consumer: el modelo base de 135M entra en cualquier GPU consumer con al menos unos cientos de MB libres, y el adaptador LoRA es compatible con inferencia en GPU o incluso en CPU.
- Opciones de despliegue: la model card propone `pip install ownmodel` y `ownmodel chat --run runs/run1`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia, el entrenamiento en CPU se completo en 61.5 segundos para 150 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gavita/ownmodel-demo | LoRA r=8 sobre SmolLM2-135M-Instruct | 135M en base; adaptador no disponible | no disponible | no disponible | repo HF, 0 descargas |
| HuggingFaceTB/SmolLM2-135M-Instruct | Modelo base, transformer denso | 135M | no disponible en esta ficha | no disponible en esta ficha | publico en HF |
| Adaptadores LoRA genericos sobre SmolLM2 | LoRA | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks ni de otras alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento con 51 ejemplos: riesgo alto de sobreajuste y de memorizacion del historial del autor; el exact match de 0.000 en held-out junto con el token F1 de 0.137 indica una calidad de prediccion muy baja a nivel de secuencia exacta.
- Perplejidad 6.08: puede reflejar dominio muy estrecho o leakage entre entrenamiento y evaluacion, no necesariamente calidad general.
- Modelo base de 135M: capacidad de razonamiento, matematicas y codigo muy limitada para tareas exigentes.
- Sin declaracion de licencia: no se autoriza el uso comercial de forma explicita; hay que contactar con el autor o tratar el artefacto como no licenciado.
- Idiomas no declarados: no se garantiza cobertura multilingue.
- Sin datos de contexto, cuantizacion ni benchmark estandar: no se puede planificar produccion con este repositorio.
- Repositorio con 0 descargas, 0 likes y 0.0 GB: pesos del adaptador no verificables en el momento de la consulta.
- Tool calling, agentes y function calling no documentados; no asumir su soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gavita/ownmodel-demo
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
