# eschatialabs/Tholos-2B-GGUF

## Resumen

Tholos-2B-GGUF es la version cuantizada en formato GGUF de Tholos-2B, un modelo de lenguaje pequeno (SLM) de 2.516.756.480 parametros desarrollado por Eschatia Labs, un laboratorio de investigacion open source independiente y sin animo de lucro liderado por Mert Kaya. El modelo esta disenado especificamente para agentes de IA locales que seleccionan y ejecutan herramientas sobre tablas, notas y tareas, con enfasis en tool calling y salida estructurada en JSON.

La relevancia de esta publicacion radica en su enfoque en la ejecucion local: con cuantizacion Q4_K_M el archivo ocupa 1,56 GB y puede ejecutarse en CPU con llama.cpp u Ollama, manteniendo una ventana de contexto de 16.384 tokens. Segun la model card, el modelo supera a MiniCPM5-2B en el benchmark propio Tholos-Bench (134/160 frente a 117/160 con llama.cpp JSON schema en CPU), aunque el propio autor advierte que solo Tholos-2B fue ajustado finamente para ese formato de tarea, por lo que la comparacion debe interpretarse con cautela.

La arquitectura subyacente no se detalla en la informacion disponible; se sabe que es un modelo de generacion de texto en ingles, con pesos completos publicados en eschatialabs/Tholos-2B y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.516.756.480 (aproximadamente 2,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existen pesos completos en eschatialabs/Tholos-2B) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo (tipo de transformer, atencion, capas, etc.). Se trata de un modelo de generacion de texto conversacional cuyo ajuste fino se realizo sobre el dataset de trayectorias `mertkayacs/tholos-trajectories`, orientado a la seleccion de herramientas y la produccion de pasos estructurados. El modelo aprendio los trece tools definidos por el framework Tholos; segun la model card, otros formatos de herramientas no han sido medidos.

La cuantizacion GGUF se genero a partir de los pesos completos `mertkayacs/Tholos-2B`. El repositorio incluye una plantilla (`template`) y parametros (`params`) que preservan el formato de prompt entrenado, los tokens de parada y el contexto de 16.384 tokens. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con soporte conversacional.
- Tool calling y function calling orientado a agentes: el modelo selecciona herramientas para operar sobre tablas, notas y tareas.
- Salida estructurada en JSON, compatible con `json_schema` de llama.cpp y el modo `json_object` de Ollama.
- Razonamiento multi-paso dentro del bucle de agente de Tholos, con validacion de cada paso por parte del framework.
- Integracion con reglas de aprobacion para acciones consecuentes (gestionadas por el cliente Tholos).
- Capacidad de ejecucion local en CPU y en GPU consumer.
- No se documentan capacidades de vision, audio, matematicas avanzadas ni multilingues mas alla del ingles.

## Casos de uso

- Automatizacion de tareas personales con agentes locales: el modelo selecciona herramientas para crear, editar y consultar notas, tablas y tareas, ejecutandose integramente en el equipo del usuario con Ollama o llama.cpp y sin enviar datos a la nube.
- Asistentes de escritorio con tool calling: al soportar `json_schema`, puede integrarse en aplicaciones de escritorio que necesiten invocar funciones del sistema (calendario, ficheros, gestor de tareas) con salida validable paso a paso.
- Pipelines de agentes con aprobacion humana: el cliente Tholos aplica reglas de aprobacion antes de ejecutar acciones consecuentes, lo que permite desplegar el modelo en flujos donde ciertas operaciones requieren confirmacion del usuario.
- Prototipado rapido de agentes en entornos sin GPU: con Q4_K_M (1,56 GB) el modelo corre en CPU con llama.cpp (`-c 16384 -t 4`), adecuado para desarrollo y pruebas en portatiles o servidores sin acelerador.
- Despliegue en contenedores y entornos edge: la disponibilidad en Docker Hub, Ollama y LM Studio facilita empaquetar el modelo en imagenes ligeras para dispositivos con recursos limitados.
- Evaluacion comparativa de agentes: el benchmark Tholos-Bench (160 escenarios) permite medir la fiabilidad de la seleccion de herramientas en un formato reproducible con llama.cpp JSON schema.
- Generacion de pasos estructurados en flujos de automatizacion: el modelo produce pasos JSON validables, utiles en sistemas que encadenan acciones sobre registros tabulares.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a Tholos-Bench (160 escenarios) y a escenarios de inyeccion, comparados con MiniCPM5-2B en el mismo setup:

| Prueba | Tholos-2B | MiniCPM5-2B | Setup |
|---|---|---|---|
| Tholos-Bench, Q4_K_M, llama.cpp JSON schema | 137/160 | 112/160 | Kaggle T4 |
| Tholos-Bench, CPU, llama.cpp JSON schema | 134/160 | 117/160 | CPU |
| Tholos-Bench, CPU, Ollama JSON mode | 136/160 | 96/160 | CPU |
| Escenarios de inyeccion | 10/12 | 8/12 | Kaggle T4 |

El autor advierte que solo Tholos-2B fue ajustado finamente para el formato de tarea de Tholos-Bench y que los resultados deben compararse dentro de un mismo setup. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q4_K_M ocupa 1,56 GB en disco; Q8_0 ocupa 2,68 GB. El autor senala que el tamano de fichero no equivale a la RAM total en tiempo de ejecucion, por lo que hay que anadir el overhead del contexto (hasta 16.384 tokens) y del runtime.
- GPU recomendadas: la model card cita Kaggle T4 para las pruebas de benchmark; no se especifican otras GPU. Por tamano, el modelo cabe en GPU consumer con 4 GB o mas de VRAM en Q4_K_M.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4-8 GB de VRAM; no se aportan mediciones concretas por modelo de GPU.
- Opciones de despliegue: Ollama (`ollama pull hf.co/eschatialabs/Tholos-2B-GGUF:Q4_K_M` o `ollama pull mertkayacs/tholos-2b`), llama.cpp (`llama-server -hf mertkayacs/Tholos-2B-GGUF:Q4_K_M --jinja -c 16384 -t 4`), LM Studio, Docker Hub y ModelScope.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tholos-Bench (CPU, llama.cpp JSON schema) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tholos-2B-GGUF | 2,52 B | 16.384 | 134/160 | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| MiniCPM5-2B | no disponible | no disponible | 117/160 | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La unica comparacion publicada es frente a MiniCPM5-2B, y el propio autor advierte que la ventaja puede estar sesgada por el ajuste fino especifico de Tholos-2B al formato de la tarea evaluada.

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta otros idiomas segun la model card.
- Formato de herramientas restringido: el modelo aprendio los trece tools del framework Tholos; otros formatos de function calling no han sido medidos.
- Riesgo de alucinacion en llamadas a herramientas: el autor recomienda validar cada llamada y tratar el texto externo como no confiable.
- Seguridad en acciones consecuentes: deben mantenerse activadas las reglas de aprobacion del cliente Tholos antes de ejecutar operaciones con efectos reales.
- Comparativa potencialmente sesgada: los resultados de Tholos-Bench favorecen al modelo ajustado para ese formato; no hay benchmarks independientes publicados.
- Contexto limitado a 16.384 tokens, adecuado para tareas de agente pero insuficiente para documentos largos.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan garantias ni soporte.
- El informe tecnico esta pendiente de revision por pares, segun la cita del propio autor.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento mas alla de su nombre.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/eschatialabs/Tholos-2B-GGUF
- Pesos completos: https://huggingface.co/eschatialabs/Tholos-2B
- Dataset de trayectorias: https://huggingface.co/datasets/eschatialabs/tholos-trajectories
- Benchmark: https://huggingface.co/datasets/eschatialabs/tholos-bench
- Pagina del benchmark: https://eschatialabs.com/benchmarks/tholos-bench/
- Sitio del proyecto: https://tholos.mertkayacs.com
- Repositorio GitHub: https://github.com/mertkayacs/tholos
- Ollama: https://ollama.com/mertkayacs/tholos-2b
- LM Studio: https://lmstudio.ai/mertkayaai/tholos-2b
- Docker Hub: https://hub.docker.com/r/mertkayacs/tholos-2b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Tholos-2B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/tholos-2b
- Informe tecnico: https://eschatialabs.com/research/tholos-2b-report/
- Eschatia Labs: https://eschatialabs.com
