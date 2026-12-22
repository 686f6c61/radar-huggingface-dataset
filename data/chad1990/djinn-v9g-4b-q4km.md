# Chad1990/djinn-v9g-4B-q4km

## Resumen

djinn-v9g-4B es un modelo de lenguaje compacto de 4.000 millones de parametros, derivado de Qwen3 Dense y ajustado para dialogo conversacional en chino con soporte secundario de ingles. Lo publica el usuario Chad1990 en Hugging Face como un build experimental, distribuido unicamente en formato GGUF (variantes Q4_K_M de ~2,3 GB y F16 de ~7,5 GB) para su uso con llama.cpp y Ollama, incluyendo servidor compatible con la API de OpenAI.

El modelo parte de la arquitectura Qwen3: transformer causal denso de 36 capas con atencion por grupos (GQA, 32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 32.768 tokens. Su interes practico reside en que el archivo Q4_K_M puede ejecutarse en CPU sin GPU dedicada, lo que lo hace apto para entornos con memoria muy limitada, pruebas locales y despliegues de bajo coste centrados en conversacion en chino.

Es relevante ahora porque demuestra el flujo habitual de la comunidad: tomar un modelo base abierto (Qwen3, licencia Apache 2.0), afinarlo para una tarea concreta y publicarlo cuantizado en GGUF con licencia MIT. No obstante, el propio autor advierte de que es un build experimental con un compromiso deliberado hacia el dialogo en chino, a costa de un rendimiento notablemente inferior en benchmarks de conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 dense causal LM, 36 capas, GQA (32 Q / 8 KV heads) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos |
| Tipos de cuantizacion | Q4_K_M (~2,3 GB), F16 (~7,5 GB) |
| Idiomas soportados | Chino (principal), ingles |
| Licencia | MIT (pesos); modelo base Qwen3 bajo Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3 Dense: un transformer causal de 36 capas con atencion por grupos (32 cabezas de consulta y 8 de clave/valor), 4.000 millones de parametros totales y 3.600 millones sin contar las capas de embedding. La ventana de contexto nativa es de 32.768 tokens y la interfaz de dialogo utiliza la plantilla de chat de Qwen3.

No se dispone de informacion sobre el proceso de ajuste: la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como SFT, RLHF o DPO. El autor solo indica que el build esta afinado hacia dialogo en chino y que existe un compromiso deliberado que reduce el rendimiento en benchmarks de conocimiento amplio. Los enlaces al informe tecnico de Qwen3 (arXiv:2505.09388) se incluyen como referencia del modelo base, no del ajuste.

## Capacidades

- Generacion de texto y dialogo multi-turno mediante la plantilla de chat de Qwen3.
- Conversacion en chino como idioma principal, con soporte de ingles.
- Razonamiento aritmetico basico, aunque con debilidad reconocida en calculos de varios pasos.
- Resolucion de problemas matematicos sencillos (GSM8K autoevaluado en 88,02).
- Ejecucion local en CPU mediante llama.cpp y Ollama.
- Exposicion como API compatible con OpenAI a traves de llama-server.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Chatbot de atencion al cliente en chino: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para hilos largos con historial de incidencias, y ejecutarse en servidores sin GPU.
- Asistente conversacional embebido en aplicaciones de escritorio o moviles: con el archivo Q4_K_M de ~2,3 GB cabe en equipos consumer y se integra via llama.cpp u Ollama sin dependencias de nube.
- Prototipado rapido de productos de dialogo: la API compatible con OpenAI de llama-server permite sustituir llamadas a un proveedor externo por inferencia local durante el desarrollo.
- Generacion de respuestas en entornos con restricciones de memoria: despliegues en contenedores pequenos o dispositivos edge donde un modelo de 7B o superior no cabe.
- Traduccion y asistencia bilingue chino-ingles en tareas de soporte interno: el modelo maneja ambos idiomas, aunque con calidad claramente superior en chino.
- Filtrado y resumen de conversaciones en chino: con prompts cortos y enfocados, puede resumir hilos o extraer informacion de transcripciones dentro de la ventana de contexto.
- Base para re-cuantizacion y experimentacion: la variante F16 (~7,5 GB) permite generar otras cuantizaciones o formatos para investigacion.

## Benchmarks y rendimiento

Los datos oficiales corresponden al modelo base Qwen3 y provienen del informe tecnico (arXiv:2505.09388); la ultima columna son mediciones propias del autor con un arnes interno distinto (extraccion generativa frente a few-shot), por lo que no son directamente comparables.

| Benchmark | Qwen3-4B-Base (oficial) | Qwen3-8B-Base (oficial) | djinn-v9g-4B (automedido) |
|---|---:|---:|---:|
| GSM8K | 87,79 | 89,84 | 88,02 |
| MMLU | 72,99 | 76,89 | 47,47 |
| C-Eval | no disponible | no disponible | 79,64 |
| CMMLU | no disponible | no disponible | 34,55 |

El patron es coherente con el ajuste declarado: GSM8K y C-Eval (chino) se mantienen altos, mientras que MMLU y CMMLU caen de forma pronunciada respecto al base, reflejando la especializacion hacia dialogo en chino.

## Requisitos de hardware

- VRAM/RAM para inferencia: ~2,3 GB con Q4_K_M (ejecutable en CPU); ~7,5 GB con F16, mas el espacio de la cache KV segun contexto.
- GPU recomendadas: no se especifican; el autor indica que Q4_K_M funciona en CPU y que F16 esta pensado para maquinas con GPU dedicada.
- Cabe en GPU consumer: si, con Q4_K_M en practicamente cualquier GPU con 4 GB o mas de VRAM; F16 requiere ~8 GB o mas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con API compatible con OpenAI), Ollama (via Modelfile).
- Latencia y throughput: no disponible. El autor recomienda `-c 8192 --parallel 1` en CPU porque contextos mayores aumentan la memoria de cache KV y ralentizan la generacion.
- Ajustes de muestreo sugeridos: temperature 0,6-0,8 y top_p 0,9 para dialogo general; temperatura mas baja para tareas deterministas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| djinn-v9g-4B | 4,0B (denso) | 32.768 | 47,47 (automedido) | MIT | GGUF en Hugging Face |
| Qwen3-4B-Base | 4,0B (denso) | 32.768 | 72,99 (oficial) | Apache 2.0 | Pesos abiertos |
| Qwen3-8B-Base | 8,0B (denso) | 32.768 | 76,89 (oficial) | Apache 2.0 | Pesos abiertos |

Frente al Qwen3-4B-Base del que deriva, djinn-v9g-4B sacrifica una parte sustancial de conocimiento general (MMLU 47,47 frente a 72,99) a cambio de un ajuste conversacional en chino, con GSM8K practicamente identico. Frente al Qwen3-8B-Base, el modelo de 4B ofrece la mitad de parametros y un rendimiento inferior en conocimiento amplio, pero con un coste de memoria mucho menor (2,3 GB en Q4_K_M). No se dispone de comparativas con otros modelos ajustados de la misma categoria.

## Limitaciones y advertencias

- Debilidad aritmetica: los errores en calculos de varios pasos son mas frecuentes que en builds de 8B; conviene verificar numericamente las respuestas.
- Conocimiento limitado: el ajuste hacia dialogo en chino reduce de forma notable MMLU (47,47) y CMMLU (34,55) frente al modelo base.
- Estabilidad en salidas largas: con contextos muy largos o instrucciones repetitivas puede repetir o truncar texto; se recomienda limitar la longitud de salida y usar prompts cortos y enfocados.
- Riesgo de alucinacion: el autor advierte de que puede producir informacion inexacta o desactualizada y que no debe usarse como unica base para decisiones medicas, legales o financieras.
- Cobertura de idiomas: solo chino e ingles; no hay soporte documentado de espanol ni de otros idiomas.
- Licencia: los pesos se publican bajo MIT, pero el uso debe respetar tambien los terminos del modelo base Qwen3 (Apache 2.0).
- Estado experimental: es un build compacto de pruebas, sin garantia expresa ni implicita de exactitud, integridad o idoneidad para un proposito concreto.
- Sin soporte documentado de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chad1990/djinn-v9g-4B-q4km
- Informe tecnico de Qwen3 (referencia del modelo base): https://arxiv.org/abs/2505.09388
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
