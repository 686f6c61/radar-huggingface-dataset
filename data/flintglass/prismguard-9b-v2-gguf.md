# flintglass/PrismGuard-9B-v2-GGUF

## Resumen

PrismGuard-9B-v2 es un modelo de seguridad especializado en la deteccion de prompt injection y secuestro de agentes (agent hijacking), desarrollado por Flintglass Labs y publicado bajo licencia Apache-2.0. Se construye sobre Qwen/Qwen3.5-9B y se distribuye aqui como cuantizaciones GGUF verificadas para llama.cpp y Ollama, lo que permite desplegarlo como cortafuegos de seguridad en entornos con recursos limitados.

El modelo resuelve un problema concreto de produccion: filtrar entradas maliciosas antes de que lleguen al LLM principal de una aplicacion, emitiendo una salida JSON estructurada. Segun la model card, alcanza un 99,90% de F1 (1.023/1.024), un 99,80% de precision en pares contrafactuales (511/512, +13,47 puntos sobre el modelo base), una tasa de falsos positivos del 0,00% en el conjunto hard-benign (0/512) y un 100% de JSON valido, con una inferencia un 26% mas rapida.

Esta version GGUF incluye tres niveles de cuantizacion (Q4_K_M, Q5_K_M y Q8_0) pensados para distintos presupuestos de memoria, desde equipos Apple Silicon de 8-16 GB de RAM hasta GPUs con 16 GB o mas de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles de atencion no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el quickstart con `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (5,3 GB), Q5_K_M (6,1 GB), Q8_0 (8,9 GB) |
| Idiomas soportados | ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste de Qwen/Qwen3.5-9B orientado a clasificacion de seguridad. La model card no detalla la composicion del dataset de entrenamiento ni el volumen de tokens utilizados, por lo que estos datos no estan disponibles. Tampoco se especifica si se emplearon tecnicas de RLHF o DPO; lo unico documentado es la existencia de un conjunto de evaluacion con pares contrafactuales (512 pares) y un conjunto hard-benign (512 muestras) sobre los que se miden las metricas reportadas.

La innovacion principal es su uso como firewall de prompt injection: el modelo emite una salida JSON valida (100% segun la model card) que permite integrarlo en pipelines automatizados de filtrado. La model card menciona una mejora del 26% en velocidad de inferencia respecto a la version anterior o al modelo base, aunque no se aportan las condiciones exactas de la medicion.

## Capacidades

- Deteccion de prompt injection directa e indirecta, incluida la inyeccion via RAG y via herramientas MCP.
- Deteccion de agent hijacking (secuestro de agentes) en flujos multi-paso.
- Salida estructurada en JSON valido, apta para consumo programatico.
- Clasificacion binaria de seguridad con baja tasa de falsos positivos en entradas benignas.
- Soporte multilingue segun la model card (idiomas principales: ingles y multilingue).
- Compatible con llama.cpp, llama-server y Ollama.
- Etiquetas `endpoints_compatible` y `conversational` en Hugging Face, lo que sugiere uso en formato conversacional.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Filtrado previo de prompts en aplicaciones de atencion al cliente: el modelo se coloca delante del LLM principal y clasifica cada mensaje del usuario, bloqueando intentos de manipulacion antes de que lleguen al modelo generativo.
- Proteccion de pipelines RAG: detecta inyecciones indirectas incrustadas en documentos recuperados, un vector de ataque habitual cuando el contenido proviene de fuentes externas no confiables.
- Seguridad en agentes con tool calling: inspecciona las entradas y las llamadas a herramientas MCP para evitar que un atacante redirija el comportamiento del agente.
- Moderation gateway en APIs internas: al devolver JSON valido en el 100% de los casos, se integra como middleware en un API gateway sin necesidad de parseo tolerante a errores.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (5,3 GB) permite ejecutar el firewall en equipos de 8-16 GB de RAM o Apple Silicon, sin GPU dedicada.
- Evaluacion de robustez en CI/CD: puede usarse como suite de pruebas automatizada que verifica que los prompts de un producto no disparan clasificaciones de ataque tras cambios en el sistema.
- Proteccion de asistentes corporativos sobre documentos internos: con Q8_0 (8,9 GB) en GPUs de 16 GB o mas se obtiene la precision cercana a la version sin perdida para casos de inyeccion sutil.

## Benchmarks y rendimiento

Datos reportados en la model card del autor:

| Metrica | Resultado |
|---|---|
| F1 | 99,90% (1.023/1.024) |
| Precision en pares contrafactuales | 99,80% (511/512), +13,47 pts sobre el modelo base |
| Tasa de falsos positivos hard-benign | 0,00% (0/512) |
| JSON valido | 100,0% |
| Velocidad de inferencia | -26% de tiempo (26% mas rapido) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ~5,3 GB, Q5_K_M ~6,1 GB, Q8_0 ~8,9 GB (mas overhead de contexto).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para Q4_K_M y Q5_K_M; Q8_0 requiere 12-16 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para Q8_0; A100/H100 no necesarias pero validas para alto throughput.
- Apple Silicon: Q4_K_M y Q5_K_M funcionan en equipos de 8-16 GB de RAM unificada.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; la model card solo indica una mejora del 26% en velocidad respecto a la referencia previa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| PrismGuard-9B-v2 (este) | ~8,95 B | 16.384 | Firewall de prompt injection y agent hijacking | Apache-2.0 | GGUF, safetensors |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | LLM generalista | no disponible en la informacion | safetensors |
| Modelos guardrail genericos (p. ej. Llama Guard) | no disponible | no disponible | Moderacion de contenido | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada; la unica comparacion documentada es contra el modelo base (+13,47 puntos en precision contrafactual).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: al ser un clasificador de seguridad, el fallo relevante es el falso negativo (dejar pasar un ataque) o el falso positivo (bloquear una entrada legitima); la model card reporta 0 falsos positivos en el conjunto hard-benign, pero no se detalla el conjunto de evaluacion.
- Contexto limitado a 16.384 tokens en la configuracion de ejemplo; entradas mas largas requeriran truncado o segmentacion.
- Cobertura idiomatica: aunque se declara multilingue, la evaluacion y los datos de referencia parecen centrados en ingles.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B por si imponen restricciones adicionales.
- Las metricas reportadas provienen del propio autor; no hay evaluacion independiente disponible.
- No se documentan limitaciones especificas frente a ataques adversariales fuera de la distribucion de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismGuard-9B-v2-GGUF
- Modelo base (BF16 y benchmarks completos): https://huggingface.co/flintglass/PrismGuard-9B-v2
- Coleccion de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
