# Nanthasit/sakthai-context-1.5b-merged-GGUF

## Resumen
SakThai Context 1.5B merged (GGUF) es una distribucion cuantizada en formato GGUF del modelo Nanthasit/sakthai-context-1.5b-merged, un modelo de 1.543.714.304 parametros (~1,5B) afinado a partir de Qwen2.5-1.5B-Instruct por el usuario Nanthasit para tareas de tool calling, function calling y flujos agenticos. El repositorio hermano almacena unicamente los pesos comprimidos para llama.cpp y Ollama; los pesos completos en safetensors, el tokenizador y los archivos de evaluacion residen en el repositorio base.

La relevancia practica del modelo esta en su huella: un unico archivo Q4_K_M de 0,99 GB (986.048.832 bytes) permite ejecutar inferencia con soporte de herramientas en CPU o en GPU de gama baja, con una ventana de contexto configurada en los ejemplos a 4096 tokens. La licencia Apache 2.0 facilita su integracion comercial, y el soporte nativo de plantilla Jinja (--jinja en llama-server) habilita el formateo de llamadas a funciones.

El modelo esta orientado exclusivamente al ingles (language: en) y no se dispone de datos publicados sobre arquitectura interna, composicion del dataset de entrenamiento ni resultados de benchmarks estandar; la unica evaluacion reportada es una prueba propia del autor sobre 5 casos de tool calling y 3 en una comprobacion puntual de set_reminder, ejecutada en CPU con 2 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen2.5-1.5B-Instruct (no se detallan capas, cabezas ni dimension oculta) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en los ejemplos de uso documentados; no se declara el maximo nativo |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, llama-cpp-python); safetensors en el repositorio base |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-1.5B-Instruct y se ha afinado para tool calling y tareas agenticas sobre los datasets Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-irrelevance-supplement (este ultimo, presumiblemente orientado a detectar consultas irrelevantes para el uso de herramientas). Tras el afinado, los pesos se fusionaron (merged) en los parametros completos, y este repositorio contiene exclusivamente las cuantizaciones derivadas.

No se publica informacion sobre numero de tokens de entrenamiento, composicion del dataset, metodologia de alineacion (RLHF, DPO u otra), ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La arquitectura subyacente corresponde a la familia Qwen2.5 de Alibaba, con tokenizador BPE y soporte de plantilla de chat Jinja, segun se deduce del uso documentado de --jinja en llama-server.

## Capacidades
- Generacion de texto conversacional en ingles con formato de chat (mensajes role/content).
- Tool calling y function calling mediante plantilla Jinja, con compatibilidad declarada en las etiquetas del repositorio.
- Tareas agenticas y razonamiento multi-paso orientado a la seleccion y ejecucion de herramientas.
- Manejo de consultas irrelevantes o fuera de dominio para el uso de herramientas (dataset sakthai-irrelevance-supplement).
- Integracion directa con llama.cpp, Ollama y llama-cpp-python.
- Compatibilidad con endpoints del Hub (tag endpoints_compatible).
- No dispone de vision, audio, modo thinking explicito, ni capacidades multilingues mas alla del ingles.

## Casos de uso
- Asistentes de agentes con tool calling en local: el modelo puede emitir llamadas a funciones estructuradas con el formato Jinja de Qwen2.5, ejecutables en entornos sin GPU dedicada con el archivo Q4_K_M de 0,99 GB.
- Atencion al cliente automatizada en ingles: gestiona conversaciones multi-turno hasta 4096 tokens de contexto, suficiente para dialogos de soporte habituales con historial y datos de pedido.
- Integracion en pipelines de automatizacion con function calling: por ejemplo, seleccionar APIs de calendario, recordatorios (caso set_reminder verificado por el autor) o consultas de estado, con deteccion de peticiones irrelevantes para no invocar herramientas de forma innecesaria.
- Despliegue en dispositivos de borde o CPU: el modelo se ha ejecutado en CPU con 2 hilos en las pruebas del autor, lo que permite prototipos y servicios de baja concurrencia en portatiles o contenedores sin acelerador.
- Ruteo y clasificacion previa de peticiones: el afinado con el suplemento de irrelevancia permite usarlo como capa que decide si una consulta requiere herramienta o debe responderse directamente.
- Entornos de desarrollo con Ollama: la ejecucion mediante ollama run hf.co/Nanthasit/sakthai-context-1.5b-merged-GGUF:Q4_K_M facilita pruebas locales de agentes y evaluacion de prompts sin infraestructura adicional.
- Prototipado de agentes en Python: con llama-cpp-python se integra en aplicaciones con create_chat_completion y n_gpu_layers=-1 para descargar capas en GPU cuando exista.

## Benchmarks y rendimiento
La model card solo reporta una evaluacion propia con llama.cpp en cuantizacion Q4_K_M: 5/5 en tool calling y 3/3 en una comprobacion puntual de set_reminder, ejecutada en CPU con 2 hilos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL, etc.) en la informacion disponible.

| Evaluacion | Configuracion | Resultado |
|---|---|---|
| Tool calling (self-run) | llama.cpp, Q4_K_M, CPU, 2 hilos | 5/5 |
| set_reminder (spot-check) | llama.cpp, Q4_K_M, CPU, 2 hilos | 3/3 |
| MMLU / HumanEval / GSM8K | no disponible | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,0 GB para el archivo Q4_K_M (986.048.832 bytes) mas la cache KV correspondiente a 4096 tokens; con n_gpu_layers=-1 se requiere una GPU con al menos ~1,2-1,5 GB libres.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM, incluidas RTX 2050/3050 (4 GB), GTX 1650 (4 GB) o iGPUs compatibles; tambien cabe en A100, H100, RTX 4090 y similares, aunque el modelo no aprovecha su capacidad y seria sobredimensionado.
- Ejecucion en CPU: verificada por el autor con 2 hilos, lo que permite despliegue sin GPU; la latencia y el throughput exactos no estan disponibles.
- Opciones de despliegue: llama.cpp (llama serve -hf ... :Q4_K_M -c 4096 o llama-server con --jinja), Ollama (ollama run o ollama pull), llama-cpp-python (Llama.from_pretrained con n_ctx=4096 y n_gpu_layers=-1), y compatibilidad con endpoints del Hub.
- Latencia y throughput: no disponibles; no se publican tokens por segundo ni tiempos de respuesta medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 1.5B (GGUF) | ~1,5B | 4096 tokens en ejemplos | Tool calling y agentes en ingles | Apache 2.0 | Unico archivo GGUF Q4_K_M (0,99 GB) |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32768 tokens (modelo base, segun especificaciones publicas de Qwen) | Instrucciones generales multilingues | Apache 2.0 | GGUF y safetensors en el Hub |
| Otros afinados de 1.5B para tool calling | no disponible | no disponible | Function calling | no disponible | no disponible |

La comparativa con el modelo base Qwen2.5-1.5B-Instruct es directa: SakThai hereda su arquitectura y tokenizador, reduce el enfoque a tool calling en ingles y ofrece cuantizaciones GGUF listas para llama.cpp y Ollama; el contexto maximo nativo no se declara en el repositorio y los ejemplos usan 4096 tokens.

## Limitaciones y advertencias
- Idioma: soporte declarado exclusivamente para ingles (en); el rendimiento en castellano no esta garantizado.
- Sin datos de benchmarks estandar ni de evaluacion amplia: las unicas cifras son 5/5 y 3/3 en pruebas propias del autor, insuficientes para valorar robustez en produccion.
- Riesgo de alucinacion en llamadas a herramientas: al ser un modelo de 1,5B afinado para function calling, no se documentan tasas de error con esquemas complejos, multiples herramientas o parametros anidados.
- Contexto limitado: los ejemplos usan n_ctx=4096; no se declara el maximo nativo de Qwen2.5-1.5B en esta ficha, por lo que no debe asumirse un contexto mayor sin verificar en el repositorio base.
- Datos de entrenamiento no documentados: se listan los datasets (combined-v6, combined-v7, irrelevance-supplement) pero no su contenido, tamano ni proceso de filtrado; no se puede evaluar sesgo ni contaminacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; incluye condiciones estandar de la licencia.
- Unica cuantizacion publicada (Q4_K_M): no hay variantes Q8_0, Q5_K_M o f16 en este repositorio, lo que limita el ajuste de precision.
- Modelo derivado y fusionado: al haberse fusionado pesos tras el afinado, no se documenta la receta exacta de merge ni sus efectos sobre capacidades generales del modelo base.
- Popularidad nula en el momento de la ficha (0 descargas, 0 likes) y creacion reciente (2026-12-26): no existe validacion independiente por parte de la comunidad.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-GGUF
- Repositorio base (safetensors, tokenizer, evaluaciones): https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged
- Archivo Q4_K_M: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-GGUF/resolve/main/sakthai-1.5b-Q4_K_M.gguf
- Dataset combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-GGUF/blob/main/LICENSE
