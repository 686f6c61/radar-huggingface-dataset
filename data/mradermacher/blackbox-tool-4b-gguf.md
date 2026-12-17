# mradermacher/BLACKBOX-Tool-4B-GGUF

## Resumen

BLACKBOX-Tool-4B-GGUF es la version cuantizada en formato GGUF del modelo BLACKBOX-Tool-4B, desarrollado por blackboxai-org y distribuida por el usuario mradermacher. Se trata de un modelo de 4.022 millones de parametros orientado especificamente al uso de herramientas (tool-use) y llamadas a funciones (function-calling), construido sobre la arquitectura Qwen3 y afinado mediante una tecnica denominada blackbox-autorl.

El modelo esta disenado para tareas de interaccion con herramientas externas, evaluacion de relevancia en llamadas a funciones y generacion de codigo estructurado, con entrenamiento adicional sobre el dataset MadeAgents/xlam-irrelevance-7.5k. Su relevancia radica en que ofrece una alternativa compacta (4B) y ejecutable en hardware de consumo para pipelines de agentes y function calling, un nicho habitualmente dominado por modelos mucho mas grandes.

Al estar distribuido en GGUF con cuantizaciones desde Q2_K hasta f16, el modelo puede desplegarse en entornos locales mediante llama.cpp u Ollama sin necesidad de GPUs de datacenter. La model card no proporciona datos detallados sobre licencia, contexto o idiomas mas alla del ingles, por lo que varios parametros quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (según tags del repositorio) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE según la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base BLACKBOX-Tool-4B emplea una arquitectura transformer derivada de Qwen3, segun los tags del repositorio (`qwen3`, `tool-use`, `function-calling`, `bfcl`, `blackbox-autorl`). La variante publicada por mradermacher es una conversion a GGUF con cuantizaciones estaticas generadas mediante `convert_type: hf`, sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

El entrenamiento del modelo base combina un ajuste orientado a tool-use y function-calling con el dataset MadeAgents/xlam-irrelevance-7.5k, que aporta ejemplos de relevancia e irrelevancia en llamadas a funciones. El tag `blackbox-autorl` sugiere el uso de una tecnica de refuerzo automatizado (auto-RL) propietaria de blackboxai-org, aunque la model card no detalla hiperparametros, numero de tokens de entrenamiento ni composicion completa del dataset. El tag `bfcl` indica evaluacion o entrenamiento orientado al Berkeley Function Calling Leaderboard. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling estructurado, con enfasis en la seleccion correcta de herramientas y la evaluacion de relevancia de llamadas.
- Razonamiento multi-paso orientado a agentes que encadenan llamadas a funciones.
- Generacion de codigo asociado a invocaciones de herramientas (argumentos JSON, parametros estructurados).
- Capacidad de descartar llamadas irrelevantes gracias al ajuste sobre el dataset xlam-irrelevance-7.5k.
- No se documentan capacidades de vision, audio, modo thinking explicito ni soporte multilingue mas alla del ingles.

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede decidir que herramienta invocar en cada turno de una conversacion multi-paso, con enfasis en evitar llamadas innecesarias gracias a su entrenamiento en relevancia de funciones.
- Integracion en asistentes de API: generacion de llamadas JSON estructuradas a endpoints REST o funciones internas, aprovechando su tamano compacto para desplegarse junto al backend.
- Pipelines de CI/CD con function calling: el modelo puede actuar como planificador que selecciona scripts o comandos a ejecutar en un pipeline, con la ventaja de ejecutarse localmente sin depender de APIs externas.
- Enrutamiento de consultas en sistemas RAG: clasificar si una pregunta requiere invocar una herramienta de busqueda o puede responderse directamente, usando el ajuste de irrelevancia del dataset de entrenamiento.
- Prototipado de agentes en hardware de consumo: al caber en GPUs de gama media con cuantizacion Q4_K_M (2,6 GB), permite iterar sobre disenos de agentes sin infraestructura cloud.
- Evaluacion comparativa de function calling: util como baseline ligero en pruebas internas alineadas con el Berkeley Function Calling Leaderboard (BFCL), dado el tag `bfcl` del modelo.
- Despliegue en entornos con restricciones de conectividad: al ser GGUF y ejecutable con llama.cpp u Ollama, puede operar en maquinas sin acceso a internet ni a APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,8 GB; Q4_K_M ~2,6 GB (recomendada); Q8_0 ~4,4 GB; f16 ~8,2 GB (ademas del overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M (RTX 3050, RTX 4060, GTX 1660); para f16 se recomienda RTX 3060 12 GB o superior. En datacenter, A100/H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas usando Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base tambien puede cargarse con transformers (libreria declarada en el repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BLACKBOX-Tool-4B-GGUF | 4,02B | No disponible | Tool-use / function calling | No disponible | GGUF en HF (mradermacher) |
| Qwen3-4B (base arquitectonica) | ~4B | No disponible en esta ficha | Uso general | No disponible en esta ficha | HF |
| Modelos 4B orientados a function calling (p. ej. variantes de Qwen2.5-3B/7B ajustadas) | 3-7B | No disponible en esta ficha | Function calling | Variables | HF |

La comparativa se limita a la arquitectura base Qwen3 y a la categoria de modelos 4B para function calling; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial sin consultar el repositorio del modelo base (blackboxai-org/BLACKBOX-Tool-4B).
- El modelo esta entrenado y documentado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se dispone de datos sobre longitud de contexto, lo que impide planificar conversaciones multi-turno largas con garantias.
- Riesgo de alucinacion en la generacion de argumentos de funciones: al ser un modelo de 4B, la precision en esquemas JSON complejos puede degradarse; se recomienda validacion estricta de las llamadas generadas.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion, lo que limita las opciones de optimizacion de calidad por tamano.
- El modelo es una cuantizacion estatica de terceros (mradermacher), no una publicacion oficial de blackboxai-org; para produccion conviene contrastar con el modelo base en safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/BLACKBOX-Tool-4B-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/BLACKBOX-Tool-4B
- Vista general de cuantizaciones: https://hf.tst.eu/model#BLACKBOX-Tool-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
