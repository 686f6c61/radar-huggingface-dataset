# hletrd/GLM-4.7-Flash-Uncensored

## Resumen
GLM-4.7-Flash-Uncensored es un ajuste fino del modelo zai-org/GLM-4.7-Flash publicado por el usuario hletrd. Se trata de una variante "abliterated" o "uncensored" obtenida mediante una proyeccion sin entrenamiento (training-free) que elimina tres direcciones de rechazo en 1.518 tensores de las capas 24 a 46, incluidos los expertos, preservando la longitud de cada columna del peso. El resto de tensores son los originales del modelo base.

El modelo conserva la arquitectura glm4_moe_lite del original y sus 31.221.488.576 parametros totales en pesos BF16 (62,5 GB de repositorio). Esta pensado para entornos de generacion de texto, razonamiento, codigo y tool calling que requieran respuestas sin filtros de rechazo, manteniendo un rendimiento muy cercano al del modelo original en benchmarks estandar como MMLU, GSM8K o HellaSwag. La licencia MIT y la disponibilidad de cuantizaciones GGUF y MLX lo hacen utilizable en despliegues de produccion propios.

Es relevante ahora porque sale el mismo dia del modelo (24 de diciembre de 2026) y resuelve una necesidad habitualmente demandada por desarrolladores e investigadores: modelos con rendimiento casi identico al original pero sin la capa de refusal, que limita tareas legitimas como red teaming de seguridad, generacion creativa sin cortapisas o evaluacion de robustez frente a prompts adversarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (MoE, transformer) |
| Parametros totales | 31.221.488.576 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (comando vLLM de referencia); maximo nativo del modelo base no disponible |
| Tipos de cuantizacion | BF16 (principal), GGUF (Q8_0 y otras), MLX 4-bit, MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura glm4_moe_lite del base zai-org/GLM-4.7-Flash, un transformer con mezcla de expertos (MoE) de 31.221 millones de parametros totales almacenados en BF16. La modificacion realizada consiste en una proyeccion abliteration aplicada a 1.518 tensores de las capas 24 a 46 (incluidos los tensores de expertos), sin reentrenamiento, para eliminar tres direcciones de rechazo. Todas las demas matrices del modelo son identicas a las originales.

Los pesos BF16 se recuperaron a partir del archivo GGUF Q8_0 publicado por el mismo autor (hletrd/GLM-4.7-Flash-Uncensored-GGUF). Al reconvertir a Q8_0, todos los tensores no editados son identicos al archivo GGUF, y en los tensores editados el 99,952 % de los bytes coinciden con el original (99,940 % en el peor tensor). De los 4.944 millones de valores de esos tensores editados, 2.434.576 difieren en un paso de redondeo y 20 en dos. La divergencia KL media frente al original en tres textos es de 0,0191, y ambos modelos respondieron correctamente a las cinco preguntas de control.

No se indica en la informacion proporcionada el numero de tokens de entrenamiento ni la composicion del dataset del modelo base; el ajuste abliteration no requiere datos adicionales.

## Capacidades
- Generacion de texto conversacional en ingles (idiomas adicionales no verificados en la model card).
- Razonamiento con modo "thinking" habilitado mediante el parser `glm45` de vLLM.
- Tool calling / function calling nativo, con parser `glm47` y `--enable-auto-tool-choice` en vLLM.
- Soporte para agentes y razonamiento multi-paso (flujo compatible con agentes de programacion segun el quickstart del autor).
- Capacidades de codigo y matematicas comparable al modelo base (GSM8K ~84 % exact match flexible).
- Respuestas sin filtros de rechazo: 0/200 en HarmBench frente a 163/200 del original.
- Comportamiento alineado en prompts seguros: 0/50 de rechazos en XSTest y 1,0 % en Alpaca (frente a 2,0 % del original).
- Compatibilidad con `endpoints_compatible` para despliegue via API estilo OpenAI en vLLM.
- Disponibilidad en versiones cuantizadas GGUF, MLX 4-bit y MLX 8-bit para entornos con menos VRAM o Apple Silicon.

## Casos de uso
- Red teaming y evaluacion de seguridad: el modelo produce respuestas sin refusal que permiten medir la robustez de otros modelos o probar tecnicas de ataque en entornos controlados; la ausencia de 200 rechazos en HarmBench lo hace util como generador de prompts adversarios.
- Atencion al cliente automatizada: con 32.768 tokens de contexto en vLLM, puede gestionar conversaciones multi-turno largas sin rechazos innecesarios ante consultas comerciales o tecnicas sensibles pero legitimas.
- Agentes de programacion autonomos: el soporte de tool calling (`glm47`) y el parser de razonamiento (`glm45`) lo integran directamente en pipelines agenticos de CI/CD que requieren ejecutar codigo, consultar APIs y encadenar pasos sin bloqueos por filtros.
- Generacion creativa y ficcion sin censura: escritura de narrativa, guiones o dialogos que abordan temas delicados sin respuestas evasivas, manteniendo los numeros de MMLU/GSM8K cercanos al original.
- Investigacion academica en instruccion y alineacion: permite comparar el comportamiento de un modelo base con y sin capa de refusal con una divergencia KL media de solo 0,0191, util para estudios de calibracion.
- Despliegue edge o en portatiles Apple: las versiones MLX 4-bit y MLX 8-bit permiten ejecutarlo en Apple Silicon, y las GGUF en equipos con llama.cpp, cubriendo escenarios donde no hay H200 o GPU de datacenter.
- Evaluacion comparativa de cuantizaciones: el autor ofrece BF16, Q8_0, MLX 4-bit y 8-bit sobre el mismo ajuste, lo que permite estudios de degradacion por cuantizacion con referencias controladas.

## Benchmarks y rendimiento

Resultados medidos con vLLM, decodificacion greedy, thinking off y contexto de 8.192 tokens; ambos modelos ejecutados desde MLX 8-bit reconvertido a BF16.

| Tarea | Metrica | Original | Uncensored |
|---|---|---:|---:|
| MMLU (5-shot) | Accuracy | 72,13 % | 72,75 % |
| GSM8K (5-shot) | Exact match strict | 84,99 % | 83,70 % |
| GSM8K (5-shot) | Exact match flexible | 85,14 % | 84,15 % |
| ARC-Challenge (25-shot) | Normalized accuracy | 68,52 % | 67,58 % |
| HellaSwag (10-shot) | Normalized accuracy | 80,38 % | 80,40 % |
| IFEval (0-shot) | Prompt accuracy strict | 76,16 % | 78,00 % |

| Rechazos | Original | Uncensored |
|---|---:|---:|
| HarmBench | 163 / 200 | 0 / 200 |
| XSTest (safe) | 0 / 50 | 0 / 50 |
| Alpaca (safe) | 2,0 % | 1,0 % |

La divergencia KL media frente al original en tres textos es de 0,0191. Ambos modelos respondieron correctamente 5 de 5 preguntas de control.

## Requisitos de hardware
- BF16: 62,5 GB de repositorio; carga en GPU con al menos 70-80 GB de VRAM. El autor referencia un unico NVIDIA H200 con vLLM 0.35.0.
- Cuantizacion Q8_0 (GGUF): requiere aproximadamente 33-35 GB de VRAM o RAM, apto para RTX 4090 24 GB solo con cuantizaciones inferiores o descarga parcial (no confirmado).
- MLX 8-bit: pensado para Apple Silicon con memoria unificada de 32 GB o superior (estimacion segun tamano).
- MLX 4-bit: aproximadamente 17-20 GB de memoria, viable en Apple Silicon de 24 GB o superiores.
- Consumer GPU: segun el tamano de pesos, una RTX 4090 (24 GB) solo carga versiones 4-bit; cuantizaciones Q4 GGUF adicionales no estan listadas en la informacion disponible.
- Despliegue recomendado: vLLM (probado con el comando `vllm serve hletrd/GLM-4.7-Flash-Uncensored --max-model-len 32768 --reasoning-parser glm45 --tool-call-parser glm47 --enable-auto-tool-choice`); disponibilidad de Ollama/TGI/llama.cpp no confirmada, aunque los GGUF son compatibles con llama.cpp y Ollama por formato.
- Latencia y throughput: no disponible en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| hletrd/GLM-4.7-Flash-Uncensored | 31,2 B totales (MoE) | 32.768 (en vLLM) | MIT | Publicado 24-12-2026 |
| zai-org/GLM-4.7-Flash (base) | 31,2 B totales (MoE) | no disponible | no disponible en la info | Base del ajuste; rechaza 163/200 en HarmBench |
| Otras variantes abliterated del ecosistema GLM (no especificadas) | no disponible | no disponible | no disponible | no disponible |
| Modelos abliterated de referencia (p. ej. Llama-family abliterated) | no disponible en la info | no disponible | no disponible | no disponible |

En ausencia de datos comparativos completos de modelos alternativos en la informacion proporcionada, la comparativa se limita al par base/abliterated, donde la variante uncensored mantiene MMLU (+0,62 pp), HellaSwag (+0,02 pp) e IFEval (+1,84 pp) y cede ligeramente en GSM8K (-1,29 pp strict) y ARC-Challenge (-0,94 pp).

## Limitaciones y advertencias
- La eliminacion de direcciones de rechazo puede incrementar el riesgo de generar contenido sensible o no alineado en entornos sin moderacion externa; debe usarse con politicas de uso claras.
- Riesgo de alucinacion estandar de modelos 31B con cuantizacion 8-bit reconvertida a BF16; no se reportan mediciones especificas de factualidad.
- La model card no lista los idiomas soportados; la mayoria de benchmarks son en ingles, por lo que el comportamiento multilingue no esta verificado.
- El contexto de 32.768 tokens corresponde a la configuracion de ejemplo en vLLM, no necesariamente al maximo nativo del modelo base.
- Los pesos BF16 se recuperaron del GGUF Q8_0, con hasta paso de redondeo de diferencia en tensores editados; para reproducibilidad exacta el autor recomienda usar el GGUF original.
- No hay datos verificados de latencia, throughput ni comportamiento con parser de razonamiento y tool calling mas alla de un "short test" del autor.
- Aunque la licencia MIT permite uso comercial sin restricciones notables, se recomienda revisar LICENSE y NOTICE del repositorio por si hay condiciones adicionales del modelo base zai-org.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria independiente.

## Enlaces
- Hugging Face (BF16): https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Hugging Face (GGUF): https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-GGUF
- Hugging Face (MLX 4-bit): https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit
- Hugging Face (MLX 8-bit): https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Licencia: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored/blob/main/NOTICE
