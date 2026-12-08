# ieuze/couplet-qwen3.5-0.8b-gguf

## Resumen

couplet-qwen3.5-0.8b-gguf es un modelo de generacion de texto en chino especializado en la composicion de pareados (couplets o duilian), esos pares de versos paralelos con estructura tonal y metricas estrictas tipicos de la tradicion literaria china. Lo desarrolla el usuario ieuze a partir del modelo base Qwen/Qwen3.5-0.8B-Base, del que conserva unicamente el tronco de texto (Qwen3_5ForCausalLM, 752 millones de parametros) tras eliminar el codificador visual.

El modelo resuelve un problema muy concreto: generar el segundo verso (下联) a partir del primero (上联) respetando reglas de tonalidad, rima y paralelismo. Para ello se sometio a un post-entrenamiento en dos fases sobre el dataset wb14123/couplet: primero un SFT completo en BF16 y despues un GRPO con reglas de metrica verificables.

Se distribuye exclusivamente en formato GGUF con cuantizacion Q4_K_M calibrada con imatrix (499 MiB) y Q8_0 (764 MiB), pensado para ejecutarse en CPU con llama.cpp. Su interes practico esta en el rendimiento en hardware minimo: sobre 2 vCPU alcanza 132,8 t/s en prefill y 36,4 t/s en generacion con el Q4_K_M, y una tasa de cumplimiento estricto del 94,0% en estilo antiguo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), tronco de texto sin codificador visual |
| Parametros totales | 752.393.024 (0,75B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M con calibracion imatrix; Q8_0 |
| Idiomas soportados | Chino (zh) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte del tronco de texto del Qwen3.5-0.8B-Base, un transformer decoder-only de 752 millones de parametros al que se le ha retirado el codificador visual para dejar solo la parte de lenguaje. Sobre esa base se aplico un post-entrenamiento en dos etapas: una primera fase de SFT a parametros completos en BF16 nativo sobre el dataset wb14123/couplet, y una segunda fase de GRPO (Group Relative Policy Optimization) con recompensas basadas en reglas de metrica verificables, de modo que el modelo aprende a respetar la estructura tonal y el paralelismo del pareado.

La innovacion destacable no esta en la arquitectura sino en el pipeline de alineamiento: el uso de GRPO con verificadores de reglas metricas permite optimizar directamente el cumplimiento formal del pareado, algo dificil de capturar solo con SFT. La exportacion a GGUF emplea una calibracion imatrix para mejorar la calidad de la cuantizacion Q4_K_M, lo que permite bajar a 499 MiB sin perder demasiada fidelidad.

## Capacidades

- Generacion de pareados chinos (下联) a partir de un verso superior (上联) con formato de prompt fijo.
- Cumplimiento de reglas metricas estrictas: paralelismo, tonalidad y estructura, optimizado via GRPO.
- Dos registros de estilo: estilo antiguo (古风) y estilo moderno (现代).
- Generacion determinista recomendada (temperature=0.0, repeat_penalty=1.0) con parada en "\n" y "<|endoftext|>".
- Inferencia en CPU via llama.cpp con buen throughput en hardware modesto.
- Compatible con endpoints (tag endpoints_compatible).
- No dispone de tool calling, function calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de pareados para festivales: dado un verso superior creado para el Año Nuevo chino, el modelo produce el inferior respetando metrica y tonalidad, con un 94,0% de cumplimiento estricto en estilo antiguo.
- Herramientas educativas de poesia clasica: integrado en una aplicacion que ensena reglas de duilian, el modelo sirve como generador de referencia y permite comparar la respuesta del alumno con una propuesta formalmente correcta.
- Generacion de contenido cultural para webs y apps: produccion automatizada de pareados para tarjetas, banners o mensajes personalizados en chino, ejecutable en un servidor de 2 vCPU.
- Prototipado rapido en local: al pesar 499 MiB en Q4_K_M, cabe en cualquier portatil y permite iterar sobre prompts y estilos sin GPU.
- Filtrado y aumentacion de datos: generar pareados sinteticos etiquetados para ampliar corpus de entrenamiento de modelos mayores de poesia china.
- Demos y bots conversacionales en chino: el modelo puede incrustarse en un bot que responda a un 上联 con su 下联, con latencias P50 de 369 ms (estilo antiguo) y 545 ms (moderno) en 2 vCPU.
- Benchmarking de cuantizacion: por su tamano reducido y su metrica objetiva de cumplimiento, sirve como banco de pruebas para comparar Q4_K_M frente a Q8_0 en llama.cpp.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no hay MMLU, HumanEval ni GSM8K):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Tamano | 499 MiB | 764 MiB |
| Throughput 2 vCPU (pp16 / tg12) | 132,8 / 36,4 t/s | No disponible |
| Cumplimiento estricto estilo antiguo (FastAPI) | 94,0% (P50 369 ms) | No disponible |
| Cumplimiento estricto estilo moderno (FastAPI) | 55,0% (P50 545 ms) | No disponible |

## Requisitos de hardware

- VRAM/RAM: aproximadamente 0,5 GB para Q4_K_M y 0,8 GB para Q8_0; cabe en RAM de sistema, no requiere GPU.
- GPU recomendadas: no necesarias; cualquier GPU consumer (RTX 3060, RTX 4090, etc.) puede cargarlo pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier consumer GPU y en practicamente cualquier equipo actual.
- Despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con endpoints; el autor valida con FastAPI.
- Latencia y throughput medidos en 2 vCPU: 132,8 t/s prefill y 36,4 t/s generacion (Q4_K_M, pp16/tg12); P50 de 369 ms en estilo antiguo y 545 ms en moderno.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables especializados en generacion de pareados chinos en la informacion proporcionada. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| couplet-qwen3.5-0.8b-gguf | 0,75B | No disponible | Pareados chinos (SFT + GRPO) | AGPL-3.0 | GGUF |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | No disponible | Proposito general | Apache-2.0 | safetensors |
| Alternativas de pareados | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo monoidioma: solo chino; no se ha entrenado ni evaluado para otros idiomas.
- Dominio muy restringido: fuera de la generacion de pareados su utilidad es practicamente nula.
- El cumplimiento estricto en estilo moderno cae al 55,0%, muy por debajo del 94,0% del estilo antiguo; no es fiable para produccion en ese registro sin revision humana.
- Riesgo de alucinacion formal: puede generar pareados que parezcan correctos pero violen reglas de tonalidad o paralelismo, especialmente con versos de entrada atipicos.
- Licencia AGPL-3.0 heredada del dataset: impone obligaciones de copyleft que pueden afectar a su integracion en productos comerciales o servicios en red; revisar antes de usar en produccion.
- El modelo base es Apache-2.0, pero la licencia efectiva del derivado es AGPL-3.0.
- Longitud de contexto no documentada; no se recomienda para entradas largas.
- Sin soporte de tool calling ni agentes; uso limitado a generacion de texto de un solo turno.
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ieuze/couplet-qwen3.5-0.8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/wb14123/couplet
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
