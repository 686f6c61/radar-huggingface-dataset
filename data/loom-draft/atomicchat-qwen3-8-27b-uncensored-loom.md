# loom-draft/AtomicChat-Qwen3.8-27B-Uncensored-loom

## Resumen

AtomicChat-Qwen3.8-27B-Uncensored-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario loom-draft para ejecutar el checkpoint GGUF `Qwen3.8-27B-Uncensored-AD-Q4_K_M.gguf` de AtomicChat sobre GPUs AMD Strix Halo mediante el runtime `hrx-loom` y `loom-serve`. No es un modelo entrenado desde cero: los pesos son los del GGUF original sin modificar, y el aporte del repositorio es la portabilidad del grafo de ejecución a Loom, generado con la herramienta `loom-port` sin intervención de un LLM en el bucle.

El modelo subyacente es una variante "uncensored" de la familia Qwen3.8 de 27.000 millones de parámetros, cuantizada en Q4_K_M. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 40.960 tokens por petición, concurrencia de una sola petición y un límite de salida de 4.096 tokens configurado en el preset.

Su relevancia es acotada pero específica: es una de las pocas publicaciones que documenta rendimiento medido de un 27B en Strix Halo comparando Loom frente a llama.cpp ROCm, con mejoras de hasta el 36 % en prefill de documentos de 2k tokens y un rendimiento de decodificación prácticamente empatado. El repositorio es experimental (runtime en borrador, sin evidencias de corrección publicadas) y tiene un uso muy limitado (104 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); arquitectura exacta no disponible |
| Parametros totales | 27B (según nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El repositorio no contiene información sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento. Por el nombre y la procedencia (`AtomicChat/Qwen3.8-27B-Uncensored-GGUF`) se trata de un transformer de 27B de la familia Qwen3.8, con una modificación de "uncensored" que presumiblemente elimina o relaja las capas de rechazo del modelo original; no se documenta el método (abliteración, fine-tuning, DPO u otro). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica del paquete es de despliegue, no de modelado: `loom-port` traduce el GGUF a programas Loom ejecutables sobre ROCm/hrx-system, con dos ajustes destacados en el arranque: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). El paquete se generó contra el commit `85a695125d` de loom-port y `cffb8e5e85` de ROCm/hrx-system, y requiere compilar `loom-serve` desde ese mismo commit porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no lo sirven.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto largo de hasta 40.960 tokens por petición, con buen rendimiento de prefill documentado hasta 16k tokens.
- Capacidad de imagen: el modelo original la soporta, pero Loom no la implementa (marcado como no soportado en la tabla de características).
- Tool calling: no determinado en la documentación.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento configurable: no determinado.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo).
- Entrada/salida de audio: no aplicable.
- Multilingüismo: no disponible.
- Concurrencia: una única petición simultánea en el preset publicado.

## Casos de uso

- Asistente conversacional local sobre Strix Halo: el paquete permite servir un 27B cuantizado en Q4_K_M en un equipo AMD con memoria unificada, con API compatible con OpenAI y un preset ya ajustado, sin necesidad de configurar llama.cpp manualmente.
- Procesado de documentos largos: la ventana de 40.960 tokens y un prefill medido de 450-474 tok/s para documentos de 1k-2k tokens y 396 tok/s para 16k lo hacen adecuado para resumir o extraer información de contratos, informes o expedientes en una sola pasada.
- Experimentación con modelos sin filtros de contenido: para investigadores que estudian comportamiento de modelos "uncensored" o evalúan sesgos y riesgos, el paquete ofrece una vía de ejecución reproducible en hardware AMD.
- Benchmarking de runtimes: el repositorio incluye metodología y datos crudos de comparación Loom frente a llama.cpp ROCm, útil para quien evalúe motores de inferencia en Strix Halo.
- Integración en pipelines de desarrollo con cliente OpenAI: cualquier aplicación que ya use el SDK de OpenAI puede apuntar a `http://127.0.0.1:8080/v1` y consumir el modelo sin cambios de código, útil para prototipos locales.
- Evaluación de cuantización Q4_K_M en tareas de generación: permite medir la pérdida de calidad de la cuantización de 4 bits en un 27B frente a ejecuciones en f32 o Q8 en el mismo hardware.
- Servicio de un solo usuario en estación de trabajo: con concurrencia 1 y 4.096 tokens de salida máxima, encaja en escenarios de asistente personal o copiloto de escritorio, no en servidores multiusuario.

## Benchmarks y rendimiento

El repositorio publica mediciones de rendimiento de inferencia (no de calidad) en AMD Strix Halo con límite de potencia de 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 13,2 | +2 % |
| Decode, contexto 2k | 12,9 | +1 % |
| Decode, contexto 32k | 10,8 | -4 % |
| Prefill, documento 1k | 450,7 | +33 % |
| Prefill, documento 2k | 474,5 | +36 % |
| Prefill, documento 8k | 464,0 | +33 % |
| Prefill, documento 16k | 396,1 | +17 % |
| Prefill, documento 32k | 285,3 | -9 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones, cada una mediana de sus muestras (4 muestras para decode_2k, una para el resto); Loom cronometrado por el cliente, llama.cpp por su servidor; sin ajuste fino en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. Roofline no calculado. Medido el 2026-12-19 en un runner AMD DevLab Dispatch Strix Halo (X2-LA05-S01-D04), Linux.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 27B ocupa típicamente en torno a 15-17 GB de pesos, más KV cache para 40.960 tokens (no cuantificada en el repositorio).
- GPU recomendadas: AMD Strix Halo (memoria unificada) es el único hardware validado en las mediciones; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: Strix Halo es un APU con memoria unificada, no una GPU discreta; no se documenta compatibilidad con GPUs de consumo NVIDIA o AMD discretas.
- Opciones de despliegue: `loom-serve` (cliente `hrx-loom` 0.3.0 o compilado desde el commit indicado), Lemonade (`lemonade pull`), y llama.cpp ROCm como alternativa de referencia con el mismo GGUF.
- Latencia y throughput: decode de 10,8-13,2 tok/s según contexto; prefill de 285-474 tok/s según longitud del documento, medido en Strix Halo a 85 W.
- Requisito adicional: `--pool_backing=fixed` reserva el pool de memoria al arrancar, por lo que la memoria debe estar disponible desde el inicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AtomicChat-Qwen3.8-27B-Uncensored-loom | 27B | 40.960 | MIT | Paquete Loom en HF (104 descargas) |
| AtomicChat/Qwen3.8-27B-Uncensored-GGUF | 27B | no disponible | no disponible en esta ficha | GGUF en HF (modelo base) |
| llama.cpp ROCm con el mismo GGUF | 27B | 65.536 (configuración del benchmark) | MIT (herramienta) | Repositorio público |

Frente al GGUF original, el paquete Loom no cambia los pesos ni la licencia, pero añade un runtime específico para Strix Halo con mejor prefill y un preset listo para usar. Frente a llama.cpp, Loom gana en prefill de documentos cortos y medios (hasta +36 %) y empata en decodificación, pero pierde ligeramente en contexto muy largo (32k). No se dispone de comparativas con otros modelos de 27B (como Gemma, Mistral o Llama de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra un commit concreto de loom-port; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía y hay que compilar `loom-serve` desde ese commit.
- Sin evidencias de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` del repositorio aparecen como "no evidence", por lo que no hay garantía publicada de que la salida coincida con la de llama.cpp o con la aritmética exacta del modelo.
- Modelo "uncensored": la eliminación o relajación de filtros de rechazo implica riesgo elevado de generar contenido inapropiado, peligroso o ilegal; no se documenta el método ni su alcance.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni tasas de alucinación; la cuantización Q4_K_M introduce además pérdida de precisión frente a f32.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir un rendimiento fiable en castellano.
- Capacidades no determinadas: tool calling, modo thinking y muestreo aparecen como "not determined"; no deben asumirse en producción.
- Sin visión: aunque el modelo original soporta imagen, Loom no la implementa.
- Concurrencia 1: no apto para servidores multiusuario sin cambiar el preset.
- El uso de `completion_spin_ns=4294967295` mantiene la CPU ocupada durante la espera de la GPU, lo que afecta al consumo energético y a otros procesos del mismo equipo.
- Licencia MIT declarada en el repositorio, pero no se verifica la licencia del modelo base AtomicChat; conviene comprobar la del upstream antes de uso comercial.
- Repositorio con tamaño de 0.0 GB reportado y muy pocas descargas: no hay evidencia de mantenimiento ni de comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Qwen3.8-27B-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/AtomicChat/Qwen3.8-27B-Uncensored-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50526159660
- `info.json` con datos crudos de rendimiento: no disponible como enlace directo; referenciado en el repositorio
