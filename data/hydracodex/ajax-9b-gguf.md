# HYDRACODEX/Ajax-9B-GGUF

## Resumen

Ajax-9B en formato GGUF es la version cuantizada y empaquetada para llama.cpp del modelo Ajax-9B, un modelo derivado de Qwen/Qwen3.5-9B (relacion de cuantizacion) y ajustado especificamente para tareas de agente y uso de herramientas (tool use). Lo publica el repositorio HYDRACODEX en Hugging Face bajo licencia Apache 2.0, con un total de cuatro archivos: dos variantes del modelo base cuantizadas (4 y 8 bits), un adaptador LoRA obligatorio y un proyector multimodal para imagenes.

Su particularidad es que ha sido entrenado especificamente para las herramientas de Odysseus (framework de agentes open source), por lo que el autor desaconseja su uso fuera de ese entorno. Incluye soporte de vision mediante `mmproj`, ventana de contexto configurable en 65536 tokens en el ejemplo de arranque, y decodificacion especulativa de tipo draft-mtp. Es relevante porque muestra el patron de modelos pequenos (9B) especializados en agentes con cuantizacion y adaptador separado, desplegables en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-9B (arquitectura base no detallada en la model card) |
| Parametros totales | No disponible; el autor indica que el recuento de parametros esta sin verificar y el nombre comercial es "9B" |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 65536 tokens (valor usado en el comando de arranque con `-c 65536`) |
| Tipos de cuantizacion | Q4_K_M (4 bits) y Q8_0 (8 bits); el adaptador se distribuye en f32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivos: `ajax-base-Q4_K_M.gguf`, `ajax-base-Q8_0.gguf`, `ajax-adapter-f32.gguf`, `mmproj-ajax-f16.gguf` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, indicado como modelo base con relacion de cuantizacion. La model card no detalla la arquitectura interna mas alla de esa ascendencia, pero si los componentes del paquete: un modelo base cuantizado, un adaptador LoRA (f32, 0,35 GB) que el autor senala como "siempre necesario", y un proyector multimodal (`mmproj-ajax-f16.gguf`, 0,9 GB) para entrada de imagenes. La decodificacion especulativa se activa en llama.cpp con `--spec-type draft-mtp --spec-draft-n-max 3`, lo que sugiere entrenamiento con Multi-Token Prediction.

El modelo esta ajustado especificamente para las herramientas del framework Odysseus y etiquetado con `agent` y `tool-use`. No se publican detalles sobre volumen de datos de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. Los creditos remiten a la model card del modelo original Ajax-9B.

## Capacidades

- Generacion de texto orientada a agentes y razonamiento multi-paso.
- Uso de herramientas (tool calling / function calling) entrenado para las herramientas concretas de Odysseus.
- Capacidad multimodal de entrada: acepta imagenes mediante el proyector `mmproj-ajax-f16.gguf`.
- Razonamiento con decodificacion especulativa MTP para acelerar inferencia en llama.cpp.
- Ventana de contexto configurable hasta 65536 tokens.
- Capacidad multilingue: no disponible (no se declaran idiomas en la model card).
- Modo de razonamiento extendido: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Automatizacion de agentes con Odysseus: el modelo ha sido entrenado para las herramientas especificas de este framework, por lo que se usaria directamente como backend de llama-server y Cookbook, aprovechando la integracion con Ajax Router y el adaptador obligatorio.
- Ejecucion local en portatiles Apple Silicon: el autor indica que la cuantizacion GGUF esta pensada "for llama.cpp, on Macs and smaller cards", permitiendo desplegar el modelo con Q4_K_M (5,8 GB) en equipos de consumo.
- Flujos de agente con herramientas y entrada visual: el proyector multimodal permite tareas donde el agente recibe capturas de pantalla o imagenes junto con llamadas a funciones (por ejemplo, automatizacion de interfaces).
- Investigacion sobre cuantizacion y LoRA: la separacion entre modelo base cuantizado y adaptador f32 permite experimentar con la combinacion base+adapter en llama.cpp sin reentrenar.
- Servicios de agentes de contexto largo: con `-c 65536`, el modelo puede mantener conversaciones largas con historial de acciones y resultados de herramientas.
- Evaluacion en GAIA: el autor reporta 49,7 en una pasada con Q4_K_M, por lo que el caso natural es benchmarking de agentes en tareas GAIA dentro de Odysseus.
- Prototipado con decodificacion especulativa: el modelo sirve para probar la aceleracion MTP (`--spec-type draft-mtp`) en entornos llama.cpp.

## Benchmarks y rendimiento

| Benchmark / prueba | Resultado |
|---|---|
| GAIA (una pasada, con `ajax-base-Q4_K_M.gguf`) | 49,7 |
| GAIA con `ajax-base-Q8_0.gguf` | No evaluado ("not scored") |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / RAM estimada segun los archivos publicados: Q4_K_M 5,8 GB, Q8_0 9,8 GB, adaptador f32 0,35 GB, mmproj f16 0,9 GB. Sumando adaptador y proyector, el total en disco ronda 7,05 GB con Q4_K_M y 11,05 GB con Q8_0, mas memoria para el KV cache segun contexto.
- El autor indica compatibilidad con Macs y "smaller cards", sin concretar GPU.
- GPU recomendadas especificas: no disponibles en la informacion proporcionada.
- El comando de ejemplo usa `-ngl 99` para descargar todas las capas en GPU, implicando que cabe completo en GPUs de consumo con al menos ~7 GB de VRAM (Q4_K_M) o ~11 GB (Q8_0), aunque no se hace recomendacion explicita.
- Despliegue mediante llama.cpp / llama-server: opciones activas en el ejemplo (`--jinja`, `-c 65536`, `--spec-type draft-mtp --spec-draft-n-max 3`, `--port 8080`).
- Integracion con Odysseus: Cookbook gestiona el arranque, incluido Ajax Router.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Notas |
|---|---|---|---|---|---|
| Ajax-9B (GGUF) | "9B", sin verificar | 65536 | Apache 2.0 | Agente/tool use para Odysseus | Requiere adaptador y proyector |
| Qwen/Qwen3.5-9B | No disponible | No disponible | No disponible | Modelo base generalista | Es el modelo base del que deriva Ajax |
| Ajax-9B (original) | No disponible | No disponible | Apache 2.0 (segun este repo) | Agente/tool use | Version no cuantizada referenciada por el autor |

No se dispone de datos suficientes sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor desaconseja explicitamente usar Ajax fuera de Odysseus, ya que el ajuste se hizo para las herramientas de ese framework; fuera de el el rendimiento en tool calling puede degradarse.
- El recuento de parametros esta sin verificar y el nombre "9B" no garantiza el tamano real de los pesos.
- El archivo que Hugging Face lista como de 32 bits es el adaptador, no un modelo de 32 bits.
- El adaptador `ajax-adapter-f32.gguf` es siempre necesario; no es opcional.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: inherente al modelo y a tareas de agente, sin mitigaciones documentadas.
- Idiomas: no se declaran idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B puede tener condiciones propias; conviene revisar su licencia.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La cuantizacion Q8_0 no fue evaluada en GAIA, por lo que no hay referencia de rendimiento para esa variante.

## Enlaces

- Repo GGUF: https://huggingface.co/HYDRACODEX/Ajax-9B-GGUF
- Modelo original Ajax-9B: https://huggingface.co/pewdsiepie/Ajax-9B
- Ajax Router: https://huggingface.co/pewdsiepie/Ajax-Router
- Odysseus (GitHub): https://github.com/odysseus-dev/odysseus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
