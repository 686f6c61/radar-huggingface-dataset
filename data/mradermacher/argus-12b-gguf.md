# mradermacher/Argus-12B-GGUF

## Resumen

Argus-12B es un modelo de lenguaje multimodal de tipo vision-language model (VLM) desarrollado por rrchat, publicado en Hugging Face y cuantizado a formato GGUF por mradermacher. Segun los metadatos disponibles, deriva de la familia Gemma 4 de Google (etiqueta gemma-4-12b-it) y cuenta con aproximadamente 11.907 millones de parametros. Esta disenado para tareas de instruccion, conversacion, codigo, matematicas, uso de herramientas (tool calling), function calling y agentes, con soporte bilingue ingles-ruso.

La relevancia de esta ficha concreta radica en que se trata de la version cuantizada en GGUF del modelo base rrchat/Argus-12B, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama u otros runners compatibles con GGUF. El repositorio incluye cuantizaciones desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), ademas de ficheros mmproj para el componente multimodal (vision), lo que facilita el despliegue en entornos con VRAM limitada.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas, y el modelo esta etiquetado como compatible con endpoints y orientado a baja latencia y respuesta directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), derivada de Gemma 4 (etiqueta gemma-4-12b-it); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0; versiones i1 (imatrix) en repositorio separado |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en formato transformers/HF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio, que indican que se trata de un modelo multimodal con vision (VLM) basado en la familia Gemma 4 de Google, concretamente con la referencia gemma-4-12b-it. El modelo base es rrchat/Argus-12B, y la version aqui descrita es una cuantizacion estatica en GGUF realizada por mradermacher. Se incluyen ficheros mmproj (multi-modal projection) en f16 y Q8_0, lo que confirma la presencia de un codificador visual acoplado al modelo de lenguaje.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Las etiquetas mencionan "unsloth" (herramienta de fine-tuning eficiente) y "rr-gen2", lo que sugiere un proceso de ajuste fino, pero no se aportan detalles tecnicos verificables. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno con instrucciones.
- Razonamiento y resolucion de problemas de matematicas (etiqueta "math").
- Generacion y asistencia de codigo (etiqueta "code").
- Capacidades multimodales de vision: el modelo incluye proyeccion multimodal (mmproj) para procesar imagenes.
- Tool calling y function calling, con etiquetas especificas ("tool-use", "function-calling").
- Soporte para agentes y flujos multi-paso (etiqueta "agent"), incluyendo mencion a MCP (Model Context Protocol).
- Capacidades de enrutamiento ("router") y respuesta directa ("direct-response").
- Soporte bilingue ingles y ruso.
- Orientado a baja latencia y inferencia rapida ("low-latency", "fast-inference").
- Seguimiento de instrucciones y uso conversacional.

## Casos de uso

- Atencion al cliente bilingue (ingles/ruso): el modelo puede gestionar conversaciones multi-turno en ambos idiomas gracias a su entrenamiento bilingue y su orientacion conversacional, aunque la longitud de contexto no esta documentada.
- Asistentes con acceso a herramientas: su soporte de tool calling y function calling permite integrarlo en agentes que consultan APIs externas, bases de datos o servicios web mediante MCP.
- Analisis de imagenes en flujos de trabajo: al ser un VLM con ficheros mmproj, puede describir imagenes, extraer texto o responder preguntas sobre capturas en aplicaciones de soporte tecnico o documentacion.
- Generacion de codigo asistida en IDE: las etiquetas de codigo y seguimiento de instrucciones lo hacen adecuado para autocompletado y explicacion de fragmentos en entornos de desarrollo, con despliegue local via GGUF.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (7,1 GB) y Q4_K_M (7,5 GB) permiten ejecutar el modelo en GPUs consumer de 8-12 GB de VRAM, ideal para prototipos y entornos sin acceso a GPU de datacenter.
- Enrutamiento y clasificacion de consultas: la etiqueta "router" sugiere uso en sistemas que deciden que modelo o herramienta debe atender una peticion, aprovechando la baja latencia declarada.
- Automatizacion de tareas de razonamiento matematico en entornos educativos o de analisis, con ejecucion local para preservar privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,9 GB; Q3_K_S ~5,6 GB; Q4_K_S ~7,1 GB; Q4_K_M ~7,5 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB. A estos valores hay que sumar el fichero mmproj (0,2-0,3 GB) si se usa la parte multimodal y el overhead de contexto KV cache.
- GPU recomendadas: para Q4_K_M, GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080); para Q8_0, GPUs de 16 GB o superiores (RTX 4090, A100 40 GB, H100). En GPUs de datacenter se puede ejecutar en fp16 con mayor margen.
- Cabe en GPU consumer: si, en configuraciones Q4_K_S/Q4_K_M con GPUs de 8-12 GB; las cuantizaciones mayores requieren 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y runners compatibles con GGUF; el modelo base (rrchat/Argus-12B) puede servirse con transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles; el autor declara orientacion a baja latencia, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argus-12B (este) | ~11,9 B | no disponible | Si (VLM) | Apache 2.0 | GGUF en HF; base en rrchat/Argus-12B |
| Gemma 2 9B IT | ~9 B | 8K (segun documentacion publica de Gemma 2) | No | Gemma Terms | HF, GGUF por terceros |
| Qwen2.5-VL 7B | ~7 B | 32K+ (segun documentacion publica) | Si | Apache 2.0 (segun variante) | HF, GGUF por terceros |

Nota: los datos de los modelos comparativos provienen de conocimiento general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa. No se dispone de comparativas de rendimiento verificadas para Argus-12B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 4 y de un ajuste fino por rrchat, pueden heredarse sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo LLM de ~12 B, es esperable en tareas de conocimiento factual sin recuperacion.
- Limitaciones de contexto o idioma: solo se declaran ingles y ruso; no hay soporte documentado de espanol ni de otros idiomas. La longitud de contexto no esta especificada, lo que impide planificar cargas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base rrchat/Argus-12B y la familia Gemma 4 no impongan terminos adicionales (Gemma suele tener su propia licencia de uso; la ficha declara Apache 2.0 para esta cuantizacion, lo que debe contrastarse con el repositorio base).
- Caveats para produccion: la cuantizacion GGUF degrada la calidad respecto a fp16, especialmente en Q2_K y Q3; se recomienda Q4_K_M o superior para uso serio. La parte multimodal requiere cargar el fichero mmproj y un runner que lo soporte. No hay benchmarks publicados que permitan validar el rendimiento en tareas concretas.
- El repositorio tiene solo 1 like y 2663 descargas, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Argus-12B-GGUF
- Modelo base: https://huggingface.co/rrchat/Argus-12B
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Argus-12B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Argus-12B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
