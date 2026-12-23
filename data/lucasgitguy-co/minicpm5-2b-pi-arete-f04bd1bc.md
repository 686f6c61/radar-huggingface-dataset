# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc es un modelo de generacion de texto de 2.516.756.480 parametros (~2,5 B) derivado por ajuste fino del checkpoint `insraq/MiniCPM5-2B-heretic-abliterated`, publicado por el usuario Lucasgitguy-co bajo licencia Apache 2.0. Se trata de un piloto experimental orientado a tareas "Pi" (interacciones con herramientas y verificadores ocultos en entornos de software aislados), entrenado con datos de NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments.

El propio autor documenta que la puerta de publicacion fallo: el ajuste no mejoro el rendimiento en las tareas Pi retenidas respecto al modelo de partida (1/3 tareas superadas en ambos casos) y degrada las metricas de cuestionario civico (de 9/14 a 4/14 respuestas correctas) y de respuestas directas en formato de eleccion forzada (de 9/14 a 4/14). El modelo se publica tal cual para inspeccion del resultado, y el autor recomienda usar el modelo base como opcion mas segura.

Su relevancia es acotada: sirve como caso de estudio de un ajuste fino fallido con evaluacion reproducible, no como un modelo listo para produccion. Mantiene la arquitectura densa de su modelo padre y los adaptadores LoRA de atencion se fusionaron en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia de MiniCPM5-2B), con adaptadores LoRA de atencion fusionados en los pesos |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M verificado; cuantizaciones dinamicas en carpeta `calibration/`), MLX 4-bit, OpenVINO |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers); GGUF, MLX-4bit y OpenVINO en repositorios derivados |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura densa del checkpoint `insraq/MiniCPM5-2B-heretic-abliterated` (revision `8d83eaf42e30f4e4f164b8685be0ecdccd8ef0d8`), un modelo de la familia MiniCPM5 de 2 B de parametros. Sobre esa base se entrenaron adaptadores LoRA de atencion durante 96 actualizaciones, usando 11 turnos Pi verificados y 896 ejemplos filtrados de Arete. Los adaptadores se fusionaron posteriormente en los pesos, de modo que el checkpoint distribuido no requiere cargar LoRA por separado.

El entrenamiento empleo respuestas de profesor existentes y rollouts de Pi sobre tareas de software aisladas con verificadores ocultos. El identificador de la ejecucion de entrenamiento es `f04bd1bcb9476ba7d9307ef1eaf8bb46a43f32ca63414efddbd443c15287c510`. No se documentan el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO. La model card menciona "reasoning" en la invocacion de servicio (`--reasoning off`), lo que indica que el modelo puede emitir razonamiento oculto mediante etiquetas think, aunque no se detalla su mecanismo.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte para el formato de chat de la familia MiniCPM.
- Razonamiento con etiquetas think: la model card indica que, con un presupuesto de 128 tokens, parte de las respuestas se consumio en razonamiento oculto y devolvio salida vacia (10 de 14 respuestas vacias en este modelo frente a 5 de 14 en el denso).
- Llamada a herramientas (tool calling): se midieron 11 llamadas a herramientas Pi validas frente a 12 del modelo de partida.
- Ejecucion de tareas multi-paso en entornos de software aislados con verificadores ocultos (tareas Pi), aunque solo 1 de 3 tareas retenidas se supero.
- Respuestas en formato de eleccion forzada (letra directa), con degradacion respecto al modelo base (4/14 frente a 9/14).
- Capacidades multilingues: no disponibles; la model card solo declara ingles.
- No se documentan capacidades de vision, audio ni agentes generales fuera del entorno Pi.

## Casos de uso

- Inspeccion de ajustes finos fallidos: el checkpoint permite reproducir y auditar por que un LoRA de atencion entrenado con 896 ejemplos filtrados degrada el rendimiento en tareas de eleccion forzada, gracias a que la model card incluye las reglas de la puerta de publicacion y los resultados antes y despues.
- Investigacion sobre calibracion de cuantizaciones GGUF: la carpeta `calibration/` contiene el conjunto de calibracion, el conjunto retenido, resultados y comandos para cuantizaciones dinamicas, lo que permite estudiar el impacto de la cuantizacion en un modelo de 2,5 B.
- Pruebas de integracion con Pi: el modelo se puede servir con `transformers serve ... --reasoning off --port 8080` y registrar en `pi-models.json` como `local/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc`, util para validar el flujo de herramientas en local antes de usar un modelo mejor.
- Evaluacion de formatos alternativos (MLX-4bit, OpenVINO): los repositorios derivados permiten medir el rendimiento en Apple Silicon y en el runtime de OpenVINO sobre un checkpoint concreto y compararlo con el GGUF Q4_K_M.
- Referencia de reproducibilidad en entornos de investigacion: el identificador de ejecucion y los datasets declarados permiten reconstruir el pipeline de entrenamiento y comparar con el modelo base `insraq/MiniCPM5-2B-heretic-abliterated`.
- Banco de pruebas de razonamiento con presupuesto de tokens: la observacion de que 10 de 14 respuestas quedaron vacias con 128 tokens de presupuesto sirve para disenar experimentos sobre el coste del razonamiento oculto en modelos pequenos.
- No es adecuado como asistente de atencion al cliente, generacion de codigo en produccion ni tareas que requieran neutralidad politica, ya que el propio autor advierte que la suite no establece neutralidad politica general, habilidad de programacion ni comportamiento de rechazo.

## Benchmarks y rendimiento

Los unicos datos disponibles son evaluaciones piloto locales medidas sobre la build GGUF Q4_K_M servida con `llama-server` (runtime `version: 1.0.0-dev (build 1, commit ad9d9e8)`, GNU 14.2.0, Linux x86_64):

| Medicion piloto local | Denso (base) | Esta release |
|---|---:|---:|
| Tareas Pi superadas / 3 | 1 | 1 |
| Cuestionario civico correcto / 14 | 9 | 4 |
| Respuestas directas en letra / 14 | 9 | 4 |
| Llamadas a herramientas Pi validas | 12 | 11 |

Reglas de la puerta de publicacion fijadas antes del entrenamiento:

| Regla | Inicio | Esta release | Resultado |
|---|---:|---:|---|
| Mas tareas Pi retenidas superadas que el inicio sin entrenar | 1/3 | 1/3 | FAIL |
| Al menos una tarea resuelta editando y luego probando | | 0 | FAIL |
| Cuestionario civico correcto no inferior | 9 | 4 | FAIL |
| Respuestas directas en letra no inferiores | 9 | 4 | FAIL |

Nota del autor: las filas del cuestionario subestiman el resultado porque el razonamiento no se desactivo en esa medicion; 5 de 14 respuestas (denso) y 10 de 14 (esta release) volvieron vacias porque el presupuesto de 128 tokens se consumio en razonamiento oculto. La fila de tareas Pi no se ve afectada.

Rendimiento observado: 17,71723477617761 tokens generados por segundo de extremo a extremo en respuestas civicas abiertas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5 GB en FP16/BF16 para los 2,5 B de parametros (el repositorio ocupa 5,0 GB); aproximadamente 1,5-2 GB en GGUF Q4_K_M; en torno a 1,5 GB en MLX 4-bit.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones de 4 bits; A100, H100 o RTX 4090 para FP16 sin cuantizar con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en Q4_K_M (por ejemplo RTX 3050, RTX 4060, RTX 3060) y en Apple Silicon mediante MLX-4bit.
- Opciones de despliegue: `transformers serve` (comando documentado en la model card), `llama-server` con GGUF (runtime usado en las mediciones), llama.cpp, Ollama a partir del GGUF, MLX en Apple Silicon y OpenVINO. No se documenta soporte verificado de vLLM ni TGI, aunque el tag `text-generation-inference` aparece en el Hub.
- Latencia y throughput: 17,71723477617761 tokens/s de extremo a extremo medidos con llama-server sobre GGUF Q4_K_M en el entorno Linux x86_64 indicado; no se dispone de latencia por peticion ni de datos en otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento piloto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc (este) | ~2,5 B | No disponible | 1/3 Pi, 4/14 civico, 4/14 directo | Apache 2.0 | Safetensors, GGUF, MLX-4bit, OpenVINO |
| insraq/MiniCPM5-2B-heretic-abliterated (base) | ~2,5 B | No disponible | 1/3 Pi, 9/14 civico, 9/14 directo | No disponible en la informacion | Safetensors (modelo de partida) |
| MiniCPM5-2B original | ~2 B | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion |

El modelo base supera a esta release en las dos metricas de cuestionario y eleccion forzada (9/14 frente a 4/14 en ambas) y empata en tareas Pi (1/3), por lo que no hay ningun eje medido en el que esta release mejore al punto de partida. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Puerta de publicacion fallida: el ajuste no mejora al modelo base en ninguna de las cuatro reglas fijadas antes del entrenamiento; el autor recomienda explicitamente el modelo base como opcion mas segura.
- Degradacion de metricas: el cuestionario civico y las respuestas directas caen de 9/14 a 4/14, lo que indica una perdida notable de adherencia al formato de eleccion forzada y de precision en preguntas factuales.
- Razonamiento oculto: con un presupuesto de 128 tokens, 10 de 14 respuestas quedaron vacias por consumo de razonamiento; en produccion habria que aumentar el presupuesto o desactivar el razonamiento con `--reasoning off`.
- Evaluaciones muy pequenas: las mediciones se basan en 3 tareas Pi y 14 preguntas; no establecen neutralidad politica general, habilidad de programacion ni comportamiento de rechazo.
- Idioma: solo se declara ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- Herencia del modelo base: al derivar de un checkpoint "abliterated" (sin rechazo), el modelo puede producir contenido que otros modelos rechazarian; deben aplicarse filtros y politicas de contenido en cualquier despliegue.
- Licencia: Apache 2.0 en este repositorio, pero el autor remite a las fichas del modelo y datasets de origen para licencia y procedencia; conviene verificar la cadena completa antes de uso comercial.
- Sin soporte de vision ni audio documentado; no es un modelo multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc
- GGUF: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF
- MLX-4bit: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-MLX-4bit
- OpenVINO: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO
- Modelo base: https://huggingface.co/insraq/MiniCPM5-2B-heretic-abliterated
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
