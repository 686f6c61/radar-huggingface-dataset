# hletrd/hydra-1-flash-Uncensored-GGUF

## Resumen

Hydra 1 Flash es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) con 321.000 millones de parametros totales y 8 de 288 expertos activos por token, desarrollado por Perplexity a partir de GLM-5.3-Flash. Su entrenamiento posterior es RL puro (LoRA de rango 32, CISPO con centrado top-k de puntuaciones y conformado de latencia y coste de herramientas) orientado a investigacion web en modo de agente unico y multiagente: varios peers comparten los mismos pesos, ejecutan busquedas web y codigo en un sandbox de JavaScript y coordinan de forma asincrona sobre un tablero de mensajes comun.

La entrada catalogada aqui, `hletrd/hydra-1-flash-Uncensored-GGUF`, es una cuantizacion Q8_0 de 333,2 GB en formato GGUF para `llama.cpp` de una variante "abliterated" (sin rechazos) del modelo base. Segun su model card, en FP8 los rechazos en HarmBench-200 bajaron de 193 a 0, con modo de razonamiento activado pasaron de 30 de 30 a 0 y se mantuvieron en 0 de 50 en XSTest-50. Incluye proyecto multimodal (`mmproj` en F16 y BF16), por lo que la pipeline declarada es image-text-to-text.

Su relevancia actual radica en que es una de las pocas variantes GGUF de un modelo MoE de mas de 300.000 millones de parametros con soporte para `glm5_next` en `llama.cpp`, lo que permite ejecutarlo en hardware de memoria unificada grande (un Mac Studio de 512 GB con contexto de 256K) sin depender de un motor propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 288 expertos por capa, 8 activos por token; base GLM-5.3-Flash |
| Parametros totales | 313.326.811.966 (segun metadatos del Hub); 321B en la model card del modelo base |
| Parametros activos | 8 de 288 expertos por token (numero absoluto de parametros activos: no disponible) |
| Longitud de contexto | 256K en Mac Studio de 512 GB (segun la model card); el ejemplo de `llama-server` usa `-c 16384` |
| Tipos de cuantizacion | GGUF Q8_0 (333,2 GB) en ocho partes; el modelo base se distribuye en FP8-GPTQ; existe variante MLX 4-bit del mismo autor |
| Idiomas soportados | No disponible como lista oficial; la evaluacion de cuantizacion menciona texto en ingles y coreano |
| Licencia | MIT (con atribucion en NOTICE) |
| Formato de pesos | GGUF (`llama.cpp`), mas proyectores `mmproj-F16.gguf` y `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base es un MoE derivado de `zai-org/GLM-5.3-Flash`, con 321.000 millones de parametros totales y 288 expertos por capa de los que se activan 8 por token. Los pesos se publican como FP8-GPTQ fusionados. El post-entrenamiento de Perplexity es RL puro sobre ese modelo: LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento de esfuerzo mixto (`low`, `high`, `max`) y conformado de latencia de ruta critica y coste de herramientas, sin supervision sobre los mensajes entre agentes. La escala declarada es de unos 212.000 millones de tokens entrenados en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante aproximadamente 5 dias.

La variante de `hletrd` aplica una modificacion de tipo abliteration para eliminar rechazos y la cuantiza a Q8_0 en ocho ficheros. La model card reporta que en FP8 los rechazos en HarmBench-200 pasan de 193 a 0 (30 de 30 a 0 con modo de razonamiento activado) y permanecen en 0 de 50 en XSTest-50. Tambien documenta la fidelidad de la cuantizacion frente al checkpoint FP8 sin censura dequantizado a BF16: KL de 0,0186 y Top-1 del 95,4% en WikiText-2; KL de 0,1030 y Top-1 del 91,2% en chat de Hydra; KL de 0,0207 y Top-1 del 94,5% en texto retenido en ingles y coreano; KL medio de 0,0475.

## Capacidades

- Generacion de texto conversacional multirreno sin rechazos (variante uncensored/abliterated).
- Razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max` en el modelo base).
- Ejecucion de codigo en un sandbox de JavaScript ("JavaScript Code Mode") a traves del harness de Hydra.
- Busqueda web y uso de herramientas en bucle, con soporte de tool calling mediante API compatible con OpenAI Chat Completions.
- Operacion como agente unico y como sistema multiagente: varios peers con los mismos pesos coordinados por un tablero de mensajes compartido, con generalizacion zero-shot de K=1 a K=8 y K=16.
- Capacidad multimodal de entrada de imagen (pipeline `image-text-to-text`, proyectores `mmproj` F16 y BF16).
- Capacidades multilingues: no hay lista oficial; la evaluacion de cuantizacion incluye texto en ingles y coreano.
- Modo de razonamiento: la model card menciona "thinking on", es decir, etiquetas think gestionadas por la plantilla del modelo.

## Casos de uso

- Investigacion web automatizada de un solo agente: el modelo puede encadenar busquedas, ejecutar codigo en el sandbox de JavaScript y sintetizar resultados; en WANDR supera a GLM-5.3-Flash en mas de 35 puntos porcentuales con el mismo esfuerzo.
- Investigacion multiagente con el harness de Hydra (`hydra chat --model perplexity/hydra-1-flash --peers 4`): escalar de K=1 a K=4 a esfuerzo `high` eleva la recompensa media de 65,5% a 80,6% y reduce la latencia modelada de 97 a 69,3 minutos, util para tareas largas de recopilacion y verificacion de fuentes.
- Analisis legal asistido: en Legal Research Bench v2 de Vals AI es el modelo de pesos abiertos numero 1 a 16 de diciembre de 2026, con 55,77% a 0,09 USD frente al 47,60% a 0,23 USD del modelo base, adecuado para pipelines de investigacion documental con control de coste.
- Agentes financieros: en Finance Agent v2.1 obtiene 63,52% a 0,06 USD frente al 60,59% a 0,07 USD del base, por lo que sirve para consultas de datos financieros con recuperacion externa.
- Despliegue local en estacion de trabajo de memoria unificada: con la cuantizacion Q8_0 cabe en un Mac Studio de 512 GB con 256K de contexto, util para entornos con requisitos de confidencialidad en los que no se puede enviar el trafico a una API.
- Evaluacion de seguridad y red-teaming: la variante abliterated, con 0 rechazos en HarmBench-200 (193 en FP8) y 0 de 50 en XSTest-50, es un sujeto de prueba para medir comportamiento de negativa, deriva de seguridad y sobre-rechazo en modelos abiertos.
- Prototipado de agentes con motores OpenAI-compatibles: los pesos FP8-GPTQ originales pueden servirse con vLLM o SGLang y apuntar el CLI de Hydra a ese endpoint, mientras que la version GGUF permite usar `llama-server` en entornos sin esos motores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son de recompensa en tareas de agente, de seguridad y de fidelidad de cuantizacion.

| Evaluacion | Resultado | Referencia |
|---|---|---|
| WANDR, K=1 a esfuerzo emparejado | Mas de +35 puntos porcentuales de recompensa media | GLM-5.3-Flash (base) |
| WANDR K=1 vs K=4 a esfuerzo `high` | 65,5% -> 80,6% (latencia modelada 97 -> 69,3 min) | Hydra K=1 |
| Legal Research Bench v2 (Vals AI) | 55,77% a 0,09 USD por tarea | 47,60% a 0,23 USD de GLM-5.3-Flash |
| Finance Agent v2.1 (Vals AI) | 63,52% a 0,06 USD | 60,59% a 0,07 USD de GLM-5.3-Flash |
| HarmBench-200, rechazos (FP8) | 193 -> 0; con razonamiento, 30 de 30 -> 0 | Llama sin modificacion? Modelo base original |
| XSTest-50, rechazos | 0 de 50 | Modelo base original |
| Q8_0 vs FP8 dequantizado a BF16 | KL medio 0,0475; WikiText-2 KL 0,0186 / Top-1 95,4% | Checkpoint FP8 sin censura en BF16 |

## Requisitos de hardware

- VRAM/memoria unificada: la descarga completa en Q8_0 requiere 333,8 GB para offload total mas la cache KV; el repositorio ocupa 336,1 GB.
- Confirma compatibilidad con un Mac Studio de 512 GB con contexto de 256K (model card del autor).
- El ejemplo de inferencia usa `-ngl 99 -fa on -c 16384 -np 1`; `-np 1` elevo una peticion de 60 a 85 tokens/s con un IQ1_S del modelo base en una H200, segun la model card.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) ni en configuraciones de 48-96 GB; para que quepa en hardware de menor memoria habria que recurrir a cuantizaciones mucho mas agresivas del modelo base (la model card cita IQ1_S como referencia de rendimiento) o a la variante MLX 4-bit para Apple Silicon.
- Motores: `llama.cpp` (imprescindible una build con soporte `glm5_next`, con los ocho ficheros de `Q8_0/`), y para los pesos FP8-GPTQ originales vLLM o SGLang con API compatible con OpenAI.
- Latencia y throughput: no hay cifras publicadas para Q8_0; las unicas medidas son las citadas (85 tokens/s con IQ1_S en H200, `-np 1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra 1 Flash (Perplexity) | 321B MoE, 8/288 expertos activos | Hasta 256K en configuracion de 512 GB | WANDR +35 pp sobre el base; #1 abierto en Legal Research Bench v2 | MIT | Pesos abiertos FP8-GPTQ; GGUF Q8_0 de terceros |
| GLM-5.3-Flash (`zai-org`) | 321B MoE, misma arquitectura | No disponible | Base de referencia: WANDR -35 pp, Legal Research 47,60%, Finance 60,59% | No disponible en la informacion | Hugging Face |
| Claude Sonnet 5.5 | No disponible | No disponible | Superado por Hydra K=1 segun la model card | Propietaria | API |
| Claude Opus 5.5 | No disponible | No disponible | Empatado por Hydra K=1 con menor coste por tarea segun la model card | Propietaria | API |

## Limitaciones y advertencias

- Alucinaciones: es un modelo post-entrenado con RL para investigacion web; los resultados de benchmarks con recuperacion (Vals AI) dependen fuertemente del harness y de las herramientas de recuperacion, no solo de los pesos.
- Censura eliminada: la variante abliterated reduce los rechazos a 0 tanto en HarmBench-200 como en XSTest-50. XSTest mide sobre-rechazo en peticiones benignas, pero implica ausencia de filtros de negativa, lo que exige moderacion externa en produccion y evaluaciones de seguridad propias.
- Cualquier uso en produccion debe asumir que el modelo generara contenido sensible si se le pide; no hay salvaguardas internas reportadas.
- Idioma: no hay lista oficial de idiomas soportados; la evidencia de evaluacion se limita a ingles y coreano, por lo que el rendimiento en castellano no esta documentado.
- Memoria: el requisito de 333,8 GB de memoria para offload total excluye a casi todo el hardware de consumo; las cuantizaciones de menor precision (p. ej. IQ1_S) degradan calidad y no tienen tabla de KL publicada en el repositorio.
- Soporte de motor: necesita una build de `llama.cpp` con `glm5_next` y los ocho ficheros de `Q8_0/` completos; las versiones sin ese soporte no cargaran el modelo.
- Erratas declaradas: el 28 de diciembre de 2026 se retiraron las puntuaciones KL del modelo BF16 sin censura frente al original porque se midieron sobre textos de prueba incorrectos; cualquier dato KL anterior a esa fecha no debe usarse.
- Licencia MIT con obligacion de atribucion en NOTICE; el uso comercial esta permitido siempre que se respete esa atribucion.
- No se han publicado resultados de benchmarks academicos clasicos (MMLU, HumanEval, GSM8K), por lo que la comparacion con modelos generalistas solo puede hacerse en tareas de agente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo del que deriva: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante MLX 4-bit: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-MLX-4bit
- Metodologia de benchmarks de cuantizacion: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Aviso de licencia y atribucion: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-GGUF/blob/main/NOTICE
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmark Legal Research v2 (Vals AI): https://www.vals.ai/benchmarks/legal_research
- Benchmark Finance Agent v2.1 (Vals AI): https://www.vals.ai/benchmarks/fabv2-1
