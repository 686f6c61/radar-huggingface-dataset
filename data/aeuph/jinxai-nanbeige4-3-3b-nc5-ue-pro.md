# AEUPH/jinxai-nanbeige4.3-3b-nc5-ue-pro

## Resumen

AEUPH/jinxai-nanbeige4.3-3b-nc5-ue-pro es una version cuantizada y optimizada del modelo Nanbeige/Nanbeige4.3-3B, publicado por el usuario AEUPH bajo el esquema propietario "JINXAI NC5-UE-Pro". La build combina una preservacion en FP16 de aproximadamente el 2 % de los pesos considerados "super-edges" (pesos atipicos sin recortar, o "unclamped") con el resto de las capas lineales empaquetadas en 4 bits sin valores atipicos, lo que reduce el repositorio de 7,77 GB a 3,6 GB (factor 2,16x) con un promedio de 4,641 bits por peso en las capas lineales.

El modelo base, Nanbeige4.3-3B, es un transformer de aproximadamente 3.000 millones de parametros desarrollado por Nanbeige, y esta ficha se centra en la build cuantizada con soporte declarado para MCP (Model Context Protocol) y un gateway en vivo. La relevancia de esta publicacion es fundamentalmente practica: demuestra una tecnica de cuantizacion mixta que preserva integramente los pesos mas sensibles (retencion de super-pesos del 100 %) mientras comprime el resto a 4 bits, con una similitud coseno media de 0,995434 respecto al modelo original.

La informacion disponible es limitada: no se publican detalles sobre el dataset de entrenamiento, idiomas soportados, benchmarks estandar ni parametros activos. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); detalles de capas y atencion no disponibles |
| Parametros totales | ~3.000 millones (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NC5-UE-Pro: ~2 % de pesos "super-edges" en FP16 sin recortar + bulk en 4 bits empaquetado; 4,641 bpw en capas lineales |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible de forma explicita; el repo ocupa 3,9 GB y requiere `custom_code` (transformers con codigo remoto) |

## Arquitectura y entrenamiento

El modelo base es Nanbeige4.3-3B, un transformer de ~3B parametros. La build NC5-UE-Pro no reentrena el modelo: aplica una cuantizacion post-entrenamiento mixta. Segun la model card, el esquema separa aproximadamente el 2 % de los pesos con mayor magnitud o sensibilidad ("super-edges") y los mantiene en FP16 sin limitar su rango ("unclamped"), mientras que el resto de las capas lineales se empaqueta en 4 bits con una representacion que evita valores atipicos ("outlier-free bulk"). El resultado declarado es de 4,641 bits por peso en capas lineales, una reduccion de 7,77 GB a 3,6 GB (2,16x) y una similitud coseno media de 0,995434 frente al modelo original, con retencion del 100 % de los super-pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. El unico mecanismo tecnico destacable documentado es la propia cuantizacion NC5-UE-Pro y la integracion declarada con MCP.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo base de ~3B parametros.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, aunque no se documentan evaluaciones que las cuantifiquen.
- Soporte de MCP (Model Context Protocol) declarado en los tags y en la model card, con un gateway en vivo en `https://mcp.dubwarz.live/MCP`.
- Integracion con agentes: la model card enlaza un "Interactive Agent Studio Space" para probar el modelo en flujos de agente.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Despliegue en GPU de consumo: con 3,6 GB de pesos en el esquema NC5-UE-Pro, el modelo cabe en tarjetas de 8 GB o incluso 6 GB, lo que permite ejecutar un modelo de ~3B en portatiles con RTX 3060/4060 sin offloading agresivo.
- Prototipado de agentes con MCP: el soporte declarado de MCP y el gateway en vivo permiten conectar el modelo a herramientas externas (busqueda, calculo, APIs) para construir agentes multi-paso en entornos de desarrollo.
- Servidores de inferencia de bajo coste: al reducir el peso en disco y en VRAM un factor 2,16x, es adecuado para despliegues con multiples instancias por GPU o para entornos con memoria limitada.
- Evaluacion de tecnicas de cuantizacion: la build sirve como caso de estudio reproducible (SHA-256 publicado, similitud coseno 0,995434) para investigar el impacto de preservar pesos atipicos en FP16 frente a cuantizacion uniforme a 4 bits.
- Generacion de texto y codigo en aplicaciones locales: tareas de autocompletado, resumen o generacion de codigo en herramientas de escritorio que requieren ejecucion offline.
- Experimentacion en el Agent Studio: el Space interactivo permite probar el modelo en tareas de agente antes de integrarlo en un pipeline propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la similitud coseno media de 0,995434 respecto al modelo original, junto con la retencion del 100 % de los super-pesos. La model card enlaza benchmarks verificados en GPU en `https://mcp.dubwarz.live/benchmarks`, pero no se incluyen sus cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,6 GB solo para pesos; con cache KV y overhead de runtime, entre 4,5 y 6 GB en funcion de la longitud de contexto y el batch.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) es suficiente; en datacenter, A100/H100/L40S permiten alto throughput con batching.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o superiores con el esquema NC5-UE-Pro.
- Opciones de despliegue: al requerir `custom_code`, la carga con `trust_remote_code=True` en transformers es el camino documentado; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato de pesos no se detalla y el esquema NC5-UE-Pro es propietario.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEUPH/jinxai-nanbeige4.3-3b-nc5-ue-pro | ~3B | No disponible | NC5-UE-Pro (4,641 bpw) | Apache 2.0 | Hugging Face, 28 descargas |
| Nanbeige/Nanbeige4.3-3B (base) | ~3B | No disponible | Original (7,77 GB) | Apache 2.0 | Hugging Face |
| Alternativas de ~3B (p. ej. Llama-3.2-3B, Qwen2.5-3B) | ~3B | 128K / 32K segun modelo | GGUF, AWQ, GPTQ, bitsandbytes | Licencias propias (Llama Community, Apache 2.0) | Amplia disponibilidad y soporte en vLLM/llama.cpp |

La comparativa con alternativas de ~3B es cualitativa: no hay benchmarks publicados en la informacion disponible para comparar rendimiento. La ventaja de esta build es el tamano reducido con preservacion de pesos atipicos; la desventaja, el soporte limitado en runtimes estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo base de ~3B, es esperable una alineacion limitada y riesgo de respuestas sesgadas o inseguras.
- Riesgo de alucinacion: no cuantificado; los modelos de ~3B sin alineamiento documentado suelen alucinar en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: no se especifican ni la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B y la del codigo `custom_code` incluido en el repo.
- Caveats para produccion: el esquema NC5-UE-Pro es propietario y requiere `custom_code`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita su integracion en infraestructura estandar. El repo tiene 28 descargas y 0 likes, sin validacion comunitaria. La build se publico el 2026-12-21 y la informacion tecnica es escasa (sin benchmarks, sin contexto, sin idiomas).

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-nanbeige4.3-3b-nc5-ue-pro
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Agent Studio (Space): https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks verificados en GPU: https://mcp.dubwarz.live/benchmarks
- Gateway MCP 2.0 en vivo: https://mcp.dubwarz.live/MCP
