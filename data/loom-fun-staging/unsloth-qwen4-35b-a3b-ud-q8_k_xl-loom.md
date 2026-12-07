# loom-fun-staging/unsloth-Qwen4-35B-A3B-UD-Q8_K_XL-loom

## Resumen

El modelo identificado como `loom-fun-staging/unsloth-Qwen4-35B-A3B-UD-Q8_K_XL-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) construido sobre el checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su variante de cuantizacion `UD-Q8_K_XL`. No se trata de un modelo entrenado desde cero, sino de un artefacto de empaquetado generado con el flujo de trabajo `loom-skills` sobre hardware AMD Ryzen AI Max+ 395 ("Strix Halo"), orientado a servir el modelo mediante `loom-serve` y el ecosistema Lemonade.

El modelo subyacente es un Qwen4 de 35B de parametros totales con arquitectura MoE (Mixture of Experts) y 3B de parametros activos, segun se deduce de la nomenclatura "35B-A3B". Incluye capacidades de vision (pipeline `image-text-to-text`), decodificacion especulativa mediante MTP (Multi-Token Prediction) y un preset `chat-1m` que sirve hasta 1.048.576 tokens por peticion. La relevancia de este paquete radica en que ofrece una via optimizada para ejecutar un modelo grande con contexto de un millon de tokens en hardware de consumo AMD (Strix Halo, 85 W), con mejoras de rendimiento medidas frente a llama.cpp ROCm.

La licencia es MIT y el autor del empaquetado es `loom-fun-staging`. El checkpoint base pertenece a Unsloth (cuantizaciones) y el modelo original a Qwen. No se dispone de informacion sobre el dataset de entrenamiento, los idiomas soportados ni resultados de benchmarks academicos del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (Mixture of Experts), segun nomenclatura 35B-A3B; detalles internos no disponibles |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens por peticion (preset `chat-1m`) |
| Tipos de cuantizacion | Q8_K_XL (UD, Unsloth Dynamic); MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base), empaquetado como `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen4 de 35B de parametros totales con arquitectura MoE y 3B de parametros activos, lo que implica que en cada token solo se activa una fraccion del total, reduciendo el coste computacional de inferencia. El checkpoint ha sido cuantizado por Unsloth en formato `UD-Q8_K_XL` (Unsloth Dynamic, 8 bits), que preserva mayor precision en capas criticas. El paquete Loom incluye un modelo auxiliar MTP (`mtp-Qwen4-35B-A3B-Q8_0.gguf`) para decodificacion especulativa, con una tasa de aceptacion de tokens redactados del 69 % en configuracion de un solo flujo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en la informacion proporcionada. El modelo soporta un modo de "thinking" opcional (desactivable mediante `enable_thinking: false` en la plantilla de chat) y capacidades de vision integradas en el pipeline `image-text-to-text`. La innovacion tecnica destacable del paquete es la integracion de decodificacion especulativa MTP con una puerta de decision que activa o desactiva el drafting segun el escenario (por ejemplo, en 4 flujos paralelos decidio redactar con una aceptacion del 66 %).

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" opcional (etiquetas think gestionadas por la plantilla de chat).
- Capacidades de vision: pipeline `image-text-to-text`, lo que permite entrada de imagenes junto con texto.
- Decodificacion especulativa mediante MTP con profundidad de drafting configurable (2 en Loom).
- Servicio de contexto largo: hasta 1.048.576 tokens por peticion con el preset `chat-1m`.
- Soporte de multiples flujos concurrentes (medido con 4 streams).
- Compatibilidad con la API OpenAI (`/v1/chat/completions`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con el preset `chat-1m`, el modelo puede procesar peticiones de hasta 1.048.488 tokens (medido en 940 s), adecuado para resumir o consultar corpus completos de libros, expedientes o codigo fuente en una sola pasada.
- Asistente de codigo en local: el modelo puede integrarse en un flujo de trabajo de desarrollo en una estacion de trabajo AMD Strix Halo, sirviendo completaciones y explicaciones de codigo sin depender de la nube, con decodificacion a 58-60 tok/s.
- Procesamiento de imagenes y texto combinados: gracias al pipeline `image-text-to-text`, puede emplearse para describir capturas de pantalla, extraer informacion de diagramas o responder preguntas sobre documentos escaneados.
- Servicio multi-usuario en un solo equipo: con 4 flujos concurrentes agregando 122,9-127,2 tok/s, puede atender a un pequeno equipo de desarrollo o investigacion desde un unico nodo Strix Halo.
- Prototipado de agentes con contexto largo: la ventana de un millon de tokens permite mantener historiales de conversacion muy extensos o concatenar multiples herramientas y resultados intermedios sin truncar.
- Evaluacion de modelos Qwen4 en hardware AMD: el paquete sirve como referencia reproducible para comparar el rendimiento de Loom frente a llama.cpp ROCm en la misma maquina y con el mismo GGUF.
- Despliegue con Lemonade: mediante `lemonade pull` se puede integrar el modelo en el ecosistema Lemonade para pruebas de inferencia local con una sola orden.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones de rendimiento de inferencia (no a benchmarks academicos como MMLU o HumanEval) realizadas en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1397` con el mismo GGUF y los mismos prompts.

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, muestreo recomendado | 59,8 | +108 % | 97 % |
| Decode tok/s, prompt corto, greedy | 59,1 | +104 % | 96 % |
| Decode tok/s, contexto 2k, muestreo recomendado | 50,0 | +83 % | 92 % |
| Decode tok/s, contexto 2k, greedy | 65,4 | +117 % | 90 % |
| Decode tok/s, contexto 32k, muestreo recomendado | 53,7 | no disponible | 93 % |
| Decode tok/s, contexto 32k, greedy | 55,9 | +108 % | 94 % |
| Prefill tok/s, documento 1k | 1945,3 | +142 % | 34 % |
| Prefill tok/s, documento 2k | 2387,8 | +176 % | 32 % |
| Prefill tok/s, documento 8k | 2574,5 | +175 % | 38 % |
| Prefill tok/s, documento 16k | 2422,8 | +176 % | 39 % |
| Prefill tok/s, documento 32k | 2336,0 | +195 % | 45 % |
| 4 flujos, decode agregado, muestreo recomendado | 122,9 | +70 % | 48 % |
| 4 flujos, decode agregado, greedy | 127,2 | +64 % | 49 % |
| Decodificacion especulativa, tokens aceptados | 69 % | n/a | n/a |

Mediciones adicionales del preset `chat-1m`: decode 58,3 tok/s, decode a contexto 32k 57,4 tok/s, 4 flujos 126,1 tok/s, y una peticion de 1.048.488 tokens completada en 940 s (run 47728693157). El muestreo recomendado es temperatura 1,0, top_p 0,95, top_k 20. No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con memoria unificada; el preset `chat-1m` requiere `--memory_bytes=110000000000` (110 GB) con `--pool_backing=elastic`.
- VRAM estimada: no disponible de forma desagregada; el paquete esta disenado para memoria unificada de APU AMD, no para GPU discreta con VRAM separada.
- GPU recomendadas: AMD Strix Halo (Ryzen AI Max+ 395) es el objetivo declarado; no se documenta soporte para A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo con memoria unificada suficiente (110 GB para el preset de 1M de contexto; el preset por defecto requiere menos, aunque la cifra exacta no se detalla).
- Opciones de despliegue: `loom-serve` (con `loom-fetch` para descargar el paquete), Lemonade (`lemonade pull`), y comparativamente llama.cpp ROCm `b1397` como referencia.
- Latencia y throughput: decode 58-60 tok/s en un flujo, 122-127 tok/s agregados en 4 flujos, prefill 1945-2575 tok/s segun tamano de documento; peticion de ~1M tokens en 940 s.
- Ajustes relevantes: `completion_spin_ns=4294967295` para espera activa de finalizaciones GPU (usado en las mediciones) y `--pool_backing=fixed` para comprometer el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete Loom) | 35B totales / 3B activos | 1.048.576 tokens | MIT | GGUF + `.loom` | Optimizado para Strix Halo; decodificacion especulativa MTP; vision |
| Qwen4-35B-A3B GGUF (Unsloth, sin empaquetar) | 35B totales / 3B activos | no disponible | MIT (heredada) | GGUF | Checkpoint base; requiere motor de inferencia propio (llama.cpp, etc.) |
| llama.cpp ROCm b1397 sirviendo el mismo GGUF | 35B totales / 3B activos | 65.536 tokens (segun argumentos `-c 65536`) | MIT | GGUF | Referencia de rendimiento; entre 64 % y 195 % mas lento segun metrica |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta orientado especificamente a AMD Strix Halo y al ecosistema Loom; no se documenta compatibilidad con GPUs NVIDIA ni con otros backends.
- El preset `chat-1m` requiere 110 GB de memoria y tarda 940 s en completar una peticion de ~1M tokens, lo que limita su uso interactivo a escenarios por lotes o de alta latencia tolerada.
- La tasa de aceptacion de decodificacion especulativa es del 69 % en un flujo y del 66 % en 4 flujos; el beneficio del drafting depende del escenario y la puerta de decision puede desactivarlo.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- No se dispone de informacion sobre idiomas soportados; el soporte multilingue no esta confirmado.
- La licencia MIT se declara en la tarjeta, pero debe verificarse que se aplica tambien al checkpoint base de Qwen y a la cuantizacion de Unsloth antes de uso comercial.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es `loom-fun-staging` (entorno de staging), lo que sugiere que no es un artefacto estable de produccion.
- Las mediciones de rendimiento provienen de runners que difieren entre sesiones y de medianas de 1-3 sesiones; la variabilidad entre ejecuciones puede afectar a la reproducibilidad.
- No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que no es posible evaluar la calidad del modelo frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun-staging/unsloth-Qwen4-35B-A3B-UD-Q8_K_XL-loom
- Checkpoint base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de referencia (DevLab Dispatch 47728693157): https://github.com/loom-fun/loom-skills/actions/runs/47728693157
