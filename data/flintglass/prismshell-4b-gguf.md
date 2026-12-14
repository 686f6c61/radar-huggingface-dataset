# flintglass/PrismShell-4B-GGUF

## Resumen

PrismShell-4B-GGUF es la distribucion en formato GGUF de PrismShell-4B, un modelo de lenguaje de 4.205.751.296 parametros (~4,2 B) desarrollado por Flintglass Labs y especializado en la generacion de comandos y pipelines de linea de comandos para Bash, AWK, sed y otras herramientas de shell. El modelo base fue afinado sobre Qwen/Qwen3.5-4B mediante LoRA y un corpus propio denominado flintglass/PrismShell-Hard-Corpus, y esta version GGUF esta pensada para inferencia local con llama.cpp, Ollama y agentes de programacion en terminal.

La relevancia de esta publicacion radica en su enfoque vertical: en lugar de competir en capacidades generales, optimiza la tasa de comandos validos y la ejecucion correcta en entornos aislados (sandboxed), con una tasa de comandos validos del 98,80% y un Pass@1 del 49,60% en la evaluacion PrismShell-Hard, frente al 20,20% del Qwen3.5-4B sin afinar. Se distribuye bajo licencia Apache-2.0, lo que facilita su integracion en productos comerciales, y ofrece tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) para ajustar el consumo de memoria.

El modelo esta orientado exclusivamente al idioma ingles y a tareas de generacion de texto conversacional, con enfasis en tool calling implicito a traves de la generacion de comandos ejecutables. Su tamano compacto permite desplegarlo en GPU de consumo y en equipos sin acelerador dedicado mediante cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B, afinado con LoRA) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

PrismShell-4B se construye sobre el modelo base Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,2 B de parametros. El ajuste se realizo mediante LoRA (Low-Rank Adaptation) sobre el corpus flintglass/PrismShell-Hard-Corpus, un dataset orientado a tareas dificiles de generacion de comandos de shell. La model card indica que las metricas de evaluacion se midieron sobre el modelo fusionado en BF16 (merged BF16 / LoRA), y que las cuantizaciones GGUF se validaron mediante pruebas de humo con llama-cli.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni sobre el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card no detalla la longitud de contexto soportada ni la configuracion de atencion.

## Capacidades

- Generacion de comandos y pipelines de shell para Bash, AWK, sed y utilidades CLI.
- Generacion de texto conversacional en ingles.
- Produccion de comandos ejecutables con una tasa de validez del 98,80% en la evaluacion PrismShell-Hard.
- Razonamiento orientado a tareas de linea de comandos y composicion de pipelines.
- Soporte implicito de tool calling mediante la generacion de comandos ejecutables en entornos de terminal.
- Capacidad de operar como agente de programacion en terminal (terminal coding agents) segun la model card.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni soporte multilingue mas alla del ingles.

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo genera comandos Bash, AWK y sed a partir de descripciones en lenguaje natural, con una tasa de comandos validos del 98,80%, lo que reduce errores de sintaxis en el uso interactivo.
- Agentes de codificacion en CLI: integrado en agentes de terminal que ejecutan pasos multi-turno, el modelo produce comandos encadenados y pipelines complejos, adecuado por su entrenamiento especifico en tareas de shell.
- Automatizacion de scripts de administracion de sistemas: genera scripts de Bash para tareas repetitivas como procesamiento de logs, gestion de ficheros o monitorizacion, aprovechando el corpus Hard-Corpus orientado a tareas dificiles.
- Procesamiento de texto con AWK y sed: el modelo puede traducir requisitos de transformacion de texto a expresiones AWK o sed concretas, util en pipelines de datos y limpieza de ficheros.
- Despliegue local en estaciones de trabajo: con cuantizacion Q4_K_M (2,55 GB) puede ejecutarse en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama, lo que facilita su uso en entornos sin conexion.
- Generacion asistida en CI/CD: el modelo puede producir comandos para scripts de integracion y despliegue, revisables antes de su ejecucion, gracias a su formato GGUF compatible con llama.cpp y su licencia Apache-2.0.
- Educacion y formacion en linea de comandos: como generador de ejemplos de comandos y pipelines, el modelo sirve para crear material didactico o responder consultas sobre sintaxis de shell en ingles.

## Benchmarks y rendimiento

Evaluacion PrismShell-Hard (n = 500 tareas, 1.500 ejecuciones en sandbox, evaluacion en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismShell-4B (BF16) | 49,60% (+29,40 pts) | 56,80% | 98,80% | 78,0 (-7,8%) |
| Qwen/Qwen3.5-4B (Untuned Base) | 20,20% | 24,00% | 80,80% | 84,6 |

Nota: las metricas se midieron sobre el modelo fusionado en BF16/LoRA; las cuantizaciones GGUF solo se sometieron a pruebas de humo con llama-cli. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para Q4_K_M (2,55 GB de pesos), 3,5 GB para Q5_K_M (2,88 GB) y 5 GB para Q8_0 (4,17 GB), incluyendo overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con 5-8 GB de VRAM para las cuantizaciones mas ligeras; RTX 3060, RTX 4060, RTX 4090 y A100/H100 son compatibles, aunque el modelo no requiere GPUs de datacenter.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM segun cuantizacion; tambien puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; la model card menciona endpoints_compatible en los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PrismShell-Hard (Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismShell-4B-GGUF | ~4,2 B | no disponible | 49,60% (BF16) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (Untuned Base) | ~4 B | no disponible | 20,20% | no disponible en la informacion | Hugging Face |
| Alternativas generalistas de ~4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base Qwen/Qwen3.5-4B sin afinar, donde PrismShell-4B obtiene una mejora de 29,40 puntos en Pass@1 y 18 puntos en tasa de comandos validos. No se dispone de datos de otros modelos especializados en generacion de shell de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo esta entrenado exclusivamente en ingles y sobre un corpus especifico de shell, lo que puede sesgar sus respuestas hacia ese dominio.
- Riesgo de alucinacion: como todo modelo generativo, puede producir comandos sintacticamente validos pero semanticamente incorrectos o peligrosos; la tasa de validez del 98,80% no garantiza correccion funcional.
- Limitaciones de contexto o idioma: solo soporta ingles y no se documenta la longitud de contexto; no se recomienda para tareas multilingues.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: las metricas se midieron en BF16 y las cuantizaciones GGUF solo se validaron con pruebas de humo, por lo que el rendimiento real en produccion con cuantizacion puede diferir; se recomienda evaluar en el entorno objetivo antes de desplegar.
- El modelo esta orientado a generacion de comandos ejecutables; en produccion debe ejecutarse en sandbox o con revision humana para evitar riesgos de seguridad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismShell-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismShell-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Modelo de referencia (base no afinado): https://huggingface.co/Qwen/Qwen3.5-4B
