# gufo-org/Inkling-2-Mini-DFlash2-GGUF

## Resumen

Inkling-2-Mini-DFlash2-GGUF es una conversión a formato GGUF del modelo borrador (draft model) de decodificación especulativa DFlash 2 desarrollado por Inco AI para el modelo objetivo Inkling 2 Mini de Thinking Machines. No se trata de un modelo de lenguaje autónomo: su función es proponer tokens candidatos que el modelo objetivo verifica uno a uno, de modo que la salida final es idéntica a la que produciría Inkling 2 Mini por sí solo, pero con mayor velocidad de generación. Esta build concreta la publica el proyecto Gufo, que también mantiene el motor de inferencia homónimo capaz de ejecutar este borrador.

El modelo cuenta con 494.983.424 parámetros en pesos BF16 y se distribuye en dos ficheros GGUF: una versión BF16 de 1,0 GB (fuente para otras cuantizaciones) y una Q4_K_M de 300 MB pensada para servir en producción. La relevancia actual radica en que la decodificación especulativa se ha consolidado como la técnica estándar para acelerar la inferencia de LLM sin degradar la calidad de salida, y este borrador está específicamente entrenado para el objetivo Inkling 2 Mini.

La licencia es Apache 2.0 tanto para el borrador original como para el modelo objetivo y el tokenizador embebido, lo que facilita su uso comercial. Es importante subrayar que el modelo no genera texto por sí mismo y que llama.cpp puede leer el formato pero no ejecutar este borrador con el objetivo Inkling 2 Mini; el soporte real está implementado en Gufo (PR gufo-org/gufo#1527).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de decodificación especulativa DFlash 2 (block diffusion); no disponible el detalle interno de capas |
| Parametros totales | 494.983.424 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (probado con contexto de 32.000 tokens en las mediciones de velocidad) |
| Tipos de cuantizacion | BF16 y Q4_K_M (45 matrices Q4_K, 4 Q6_K, 32 tensores F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base original) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa basado en DFlash 2, la evolución del método DFlash (block diffusion for flash speculative decoding) presentado por Inco AI. En lugar de generar tokens de uno en uno, el borrador propone bloques de tokens candidatos que el modelo objetivo valida; el resultado final es exactamente el del objetivo, solo que más rápido. El checkpoint define `dflash.target_layers = [5, 23, 41, 48]`, es decir, el borrador consume las activaciones de las visitas a las capas 5, 23 y 41 y la normalización final del objetivo, el mismo esquema que el borrador DSpark nativo de Inkling. El metadato `dflash.selector_softcap_mode = after_correction` registra cómo el selector de candidatos aplica su soft cap.

La conversión a GGUF se realizó con `tools/models/inkling2/convert_dflash2.py` de Gufo a partir de `incoai/Inkling-2-Mini-DFlash2` en la revisión `4f9088ea66c21f2b99ed657d1941c306b03e84d2` (safetensors BF16). El conversor escribe los nombres de tensor y metadatos DFlash2 de llama.cpp y copia el tokenizador de `unsloth/Inkling-2-Mini-GGUF` (revisión `8078d149286eec7193795413b9e0643da6d11fa1`). Las matrices se mantienen en BF16 y las normas y bases de convolución en F32. La cuantización Q4_K_M se generó con `llama-quantize`. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decodificación especulativa: propone tokens candidatos para el objetivo Inkling 2 Mini, que los verifica; la salida es idéntica a la del objetivo sin borrador.
- Aceleración de inferencia: incrementa el throughput del objetivo en las cargas medidas (ver tabla de velocidad).
- Compatibilidad con muestreo greedy y con muestreo por defecto (default sampling).
- Funcionamiento con contextos largos: se han medido escenarios con 32.000 tokens de contexto.
- Soporte multiusuario: mediciones con 8 usuarios concurrentes.
- No es un modelo de chat ni de generación autónoma: no responde prompts por sí mismo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking para este borrador.

## Casos de uso

- Servicio de chat de baja latencia: desplegar Inkling 2 Mini con este borrador en Gufo reduce el tiempo hasta el primer token y acelera la generación en conversaciones interactivas; en la medición con greedy se pasa de 52,3 a 91,8 tokens por segundo.
- Asistente con contexto largo: en escenarios de 32.000 tokens de contexto, el borrador eleva el rendimiento de 38,3 a 69,1 tokens por segundo, adecuado para resúmenes de documentos extensos o análisis de código de gran tamaño.
- Backend multiusuario: con 8 usuarios concurrentes el total sube de 117 a 148 tokens por segundo, útil para servicios con varias sesiones simultáneas sobre la misma GPU.
- Sustitución del borrador nativo DSpark: el borrador DFlash 2 supera al DSpark de Inkling en todas las cargas medidas (91,8 frente a 78,5 tokens por segundo en greedy), por lo que es una opción directa para mejorar un despliegue existente.
- Prototipado en hardware de consumo o integrado: el fichero Q4_K_M de 300 MB se sirve junto al objetivo cuantizado en una única máquina, como demuestra la medición sobre AMD Strix Halo (gfx1151).
- Evaluación de pipelines de decodificación especulativa: sirve para comparar el rendimiento de distintos borradores sobre el mismo objetivo en un entorno controlado, con receta de conversión y cuantización reproducible documentada.
- Investigación sobre decodificación especulativa: el formato GGUF con metadatos DFlash2 explícitos (`target_layers`, `selector_softcap_mode`) facilita experimentar con selectores y capas objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Al ser un borrador que verifica el objetivo, la calidad de salida es la del objetivo Inkling 2 Mini. Sí se publican mediciones de velocidad (tokens por segundo) del 30 de noviembre de 2026 sobre AMD Strix Halo (gfx1151), sirviendo el objetivo UD-Q4_K_XL por HTTP con ocho prompts de chat:

| Carga | Sin borrador | DSpark de Inkling | Este borrador (Q4_K_M) |
|---|---:|---:|---:|
| Un usuario, greedy | 52,3 | 78,5 | 91,8 |
| Un usuario, muestreo por defecto | 52,3 | 73,4 | 84,5 |
| Un usuario, contexto de 32.000 tokens | 38,3 | 59,7 | 69,1 |
| 8 usuarios, total | 117 | 140 | 148 |

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 300 MB en Q4_K_M y 1,0 GB en BF16, adicionales a la memoria del modelo objetivo.
- GPU recomendadas: no se especifican modelos concretos; las mediciones publicadas se realizaron sobre AMD Strix Halo (gfx1151), una GPU integrada.
- GPU de consumo: el tamaño reducido del borrador permite acompañar a un objetivo cuantizado en hardware de consumo o integrado; no se detallan modelos concretos.
- Despliegue: Gufo es el único motor que ejecuta este borrador con el objetivo Inkling 2 Mini (soporte añadido en el PR gufo-org/gufo#1527). llama.cpp puede leer el layout del fichero pero no ejecuta el borrador con este objetivo. No se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: según la tabla anterior, entre 69,1 y 91,8 tokens por segundo en un solo usuario y 148 tokens por segundo agregados con 8 usuarios sobre Strix Halo.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Función | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Inkling-2-Mini-DFlash2-GGUF (este) | 494.983.424 | GGUF (BF16, Q4_K_M) | Borrador especulativo para Inkling 2 Mini | Apache 2.0 | Hugging Face, ejecutable en Gufo |
| DSpark de Inkling 2 Mini | no disponible | integrado en el objetivo | Borrador especulativo nativo para Inkling 2 Mini | Apache 2.0 | Integrado en Inkling 2 Mini |
| incoai/Inkling-2-Mini-DFlash2 | 494.983.424 | safetensors BF16 | Borrador especulativo original para Inkling 2 Mini | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros borradores especulativos comparables en la documentación proporcionada. En rendimiento, este borrador supera al DSpark nativo en las cuatro cargas medidas.

## Limitaciones y advertencias

- No es un modelo autónomo: no genera texto por sí solo y no debe usarse sin el objetivo Inkling 2 Mini.
- Dependencia de motor: solo Gufo ejecuta este borrador con el objetivo; llama.cpp lee el fichero pero no lo ejecuta en ese escenario.
- Dependencia de versión del objetivo: el borrador está entrenado para las capas 5, 23 y 41 y la normalización final de Inkling 2 Mini; cambios en el objetivo pueden invalidarlo.
- Idiomas soportados no documentados; las capacidades lingüísticas dependen del objetivo.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad para este borrador.
- Contexto máximo no documentado; las mediciones llegan a 32.000 tokens, pero no se especifica el límite del objetivo.
- Licencia Apache 2.0 permite uso comercial, pero debe mantenerse la atribución a Inco AI (borrador), Thinking Machines (objetivo) y Unsloth (tokenizador), según LICENSE y NOTICE del repositorio.
- Las cifras de velocidad proceden de una única plataforma (AMD Strix Halo) y pueden no extrapolarse a otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/gufo-org/Inkling-2-Mini-DFlash2-GGUF
- Modelo base (borrador original): https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del objetivo (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio de Gufo: https://github.com/gufo-org/gufo
- PR de soporte DFlash2 en Gufo: https://github.com/gufo-org/gufo/pull/1527
- Blog de Gufo: https://gufo.blog/
- Documentación de Inkling 2 Mini en Gufo: https://gufo.blog/docs/development/models/inkling-2-mini
- Blog de DFlash 2 (Inco AI): https://inco.ai/blog/dflash2/
- Paper DFlash (ICML 2026): referencia en la cita BibTeX de la model card, sin URL directa disponible
