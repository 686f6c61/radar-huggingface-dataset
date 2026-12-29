# 1bit-MONSTER/gpt-neox-20b-GGUF

## Resumen
`1bit-MONSTER/gpt-neox-20b-GGUF` es un re-host del archivo GGUF Q4_K_M de `gpt-neox-20b`, producido originalmente por EleutherAI y cuantizado por el repositorio `mradermacher/gpt-neox-20b-GGUF`. El autor del repositorio no ha realizado la cuantizacion ni la conversion: reproduce sin cambios los bytes del cuantizador citado en una revision concreta y aporta mediciones de rendimiento para el motor 1bit sobre GPU AMD Strix Halo.

Se trata de un modelo grande de preentrenamiento (20.554.567.680 parametros, sin ajuste de instrucciones) con arquitectura GPT-NeoX propia de EleutherAI. Es relevante porque permite ejecutar un modelo de 20B en 4 bits (archivo de aproximadamente 13,1 GB en el repositorio) en hardware de consumo y en placas integradas con iGPU, aunque el propio autor advierte que la calidad del Q4_K_M queda por debajo de su umbral interno.

El repositorio esta pensado para el motor `1bit engine` (ruta llama.cpp GGUF), con soporte declarado de endpoints compatibles en Hugging Face. No es un modelo instruido: sirve como base para generacion de texto y para experimentar con cuantizacion y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only denso, segun el modelo base EleutherAI/gpt-neox-20b) |
| Parametros totales | 20.554.567.680 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base eleutherAI/gpt-neox-20b usa 2048 tokens; dato no confirmado en esta ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo incluido) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

Otros datos del repositorio: tamano de 13,1 GB, 984 descargas, 0 likes, creado el 2026-09-26 y actualizado el 2026-12-28. Pipeline no disponible.

## Arquitectura y entrenamiento
El modelo es el `EleutherAI/gpt-neox-20b` original, un transformer decoder-only denso de 20.554.567.680 parametros. No es un modelo MoE y no hay parametros activos que reportar. La cuantizacion a Q4_K_M reduce el peso en disco a alrededor de 13,1 GB, lo que permite cargarlo en memoria de GPU o de memoria unificada en equipos donde el BF16 (unas 4 veces mayor) no cabria.

No hay informacion en la model card sobre el dataset de entrenamiento, el numero de tokens, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del autor del repositorio. El autor indica explicitamente que no cuantizo, convirtio ni reescribio la model card original de mradermacher: solo re-hosteo los bytes. El unico dato tecnico propio es la evaluacion de calidad: frente al BF16 de `EleutherAI/gpt-neox-20b`, el Q4_K_M obtiene un 87,3 % de coincidencia top-1 y una KLD media de 0,0698, medido sobre 16 x 512 tokens de wikitext-2 en CPU (2026-11-29). El umbral del autor para aceptar una cuantizacion es del 95 %, por lo que recomienda usar Q8_0 o superior si se prioriza la calidad.

## Capacidades
- Generacion de texto autoregresiva en ingles y otros idiomas segun el modelo base (los idiomas concretos no estan documentados en la ficha).
- Modelo de preentrenamiento sin ajuste de instrucciones: no sigue instrucciones de forma fiable sin tecnicas de prompting adicionales.
- No se documenta soporte de tool calling, function calling ni uso agente.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No hay capacidades de vision, audio ni multimodalidad.
- Ejecutable a traves de la ruta llama.cpp GGUF del motor 1bit, lo que permite inferencia local en CPU, Vulkan (retirado) y la ruta HRX GPU.

## Casos de uso
- Generacion de texto de continuacion en investigacion: el modelo puede usarse como base para estudiar el comportamiento de modelos densos de 20B cuantizados a 4 bits, comparando sus salidas con el BF16 de referencia y reproduciendo la metrica de KLD documentada.
- Experimentacion con cuantizacion y hardware local: con 13,1 GB de archivo, sirve para validar pipelines de carga GGUF, medir throughput en iGPU o CPU y comparar rutas de ejecucion (llama.cpp, motor 1bit) sin requerir un servidor con GPU dedicada.
- Base para ajuste fino (fine-tuning) posterior: al ser un checkpoint no instruido, es un punto de partida para continuar el preentrenamiento o aplicar SFT/DPO en una tarea concreta, siempre que se disponga de hardware adecuado.
- Evaluacion de infraestructura para despliegue en servidor: las mediciones documentadas (292 tok/s de prompt processing y 14,6 tok/s de generacion en Strix Halo con Vulkan) permiten estimar si el hardware objetivo cumple requisitos de servicio antes de invertir en cuantizaciones mayores.
- Pruebas de compatibilidad con servidores compatibles con la API de endpoints de Hugging Face: el tag `endpoints_compatible` sugiere que puede integrarse en infraestructuras que consumen el formato estandar de inferencia.
- Referencia historica en comparativas de modelos open: al ser un modelo legacy de EleutherAI, sirve como linea base en estudios que comparan generaciones de modelos abiertos y su degradacion al cuantizar a 4 bits.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato cuantitativo de calidad reportado por el autor es:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 frente a BF16 | 87,3 % | 16 x 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD media frente a BF16 | 0,0698 | Mismas condiciones |
| Umbral de calidad del autor | 95 % | El Q4_K_M no lo cumple |

Datos de rendimiento en hardware Strix Halo (Vulkan, backend posteriormente retirado; las cifras HRX estan pendientes de medicion):

| Metrica | Valor |
|---|---|
| pp512 (procesamiento de prompt) | 292 tok/s |
| tg128 (generacion de tokens) | 14,6 tok/s |

## Requisitos de hardware
- VRAM estimada: aproximadamente 13,1 GB para el archivo Q4_K_M, mas overhead de contexto y runtime; con memoria unificada se comparte con el sistema.
- Cabe en GPU de consumo con 16 GB o mas (por ejemplo RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090) y en tarjetas profesionales como A100 o H100 (sobradamente).
- En iGPU con memoria unificada: el autor mide en Ryzen AI MAX+ 395 (Radeon 8060S y NPU XDNA 2) con el motor 1bit.
- Opciones de despliegue: motor 1bit (`1bit serve -m gpt-neox-20b.Q4_K_M.gguf --device hrx`), llama.cpp por ser GGUF, y cualquier runtime compatible con GGUF. Ollama, vLLM y TGI no estan documentados en la ficha del modelo.
- Latencia y throughput: 14,6 tok/s de generacion y 292 tok/s de prompt processing en Strix Halo con Vulkan; no hay cifras HRX publicadas todavia.
- Si se busca calidad, el autor recomienda un Q8_0 o un GGUF mayor de este modelo, lo que eleva sustancialmente los requisitos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| 1bit-MONSTER/gpt-neox-20b-GGUF | 20,55B | No disponible | GGUF Q4_K_M | Apache 2.0 | 87,3 % top-1 vs BF16; 14,6 tok/s en Strix Halo |
| EleutherAI/gpt-neox-20b (BF16 original) | 20,55B | No disponible | Safetensors/BF16 (referencia) | Apache 2.0 | Linea base de calidad |
| mradermacher/gpt-neox-20b-GGUF | 20,55B | No disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Fuente de los bytes re-hosteados |
| GPT-NeoX-20B quantizaciones Q8_0 u otras del mismo family | 20,55B | No disponible | GGUF Q8_0 o superior | Apache 2.0 | No disponible |

No se han incluido otros modelos comparables de 20B en la informacion proporcionada.

## Limitaciones y advertencias
- El autor declara explicitamente que el Q4_K_M esta por debajo de su umbral de calidad: 87,3 % de coincidencia top-1 y KLD de 0,0698 frente al BF16, algo lejos del 95 % que exige. Para produccion con requisitos de calidad, usar Q8_0 o superior.
- Es un modelo de preentrenamiento sin ajuste de instrucciones: no debe esperarse seguimiento fiable de instrucciones, respuestas seguras ni formato estructurado sin trabajo adicional.
- Riesgo de alucinacion y de generar contenido sesgado u ofensivo propio de un modelo base sin alineacion; no se documentan evaluciones especificas de sesgo en la informacion disponible.
- Idiomas soportados no documentados: no asumir un buen rendimiento multilingue.
- Las mediciones de rendimiento del autor corresponden al backend Vulkan, ya retirado del motor; las cifras de la ruta HRX estan pendientes de re-medicion.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar las condiciones del repositorio original de EleutherAI y del cuantizador mradermacher si se redistribuye o se usa comercialmente.
- El repositorio tiene 0 likes y esta actualizado recientemente; no hay evidencia de soporte comunitario amplio.
- Uso de endpoints compatibles declarado en metadatos, pero no se detalla configuracion, versiones ni garantias de servicio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/gpt-neox-20b-GGUF
- Modelo base: https://huggingface.co/EleutherAI/gpt-neox-20b
- Cuantizacion original: https://huggingface.co/mradermacher/gpt-neox-20b-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales del laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
