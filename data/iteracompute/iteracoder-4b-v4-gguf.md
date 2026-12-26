# IteraCompute/IteraCoder-4B-v4-GGUF

## Resumen

IteraCoder-4B-v4-GGUF es la distribucion cuantizada en formato GGUF del modelo IteraCompute/IteraCoder-4B-v4, un modelo de 4 326 350 848 parametros (aproximadamente 4,3 B) orientado a generacion de codigo, tool calling y agentes de programacion, desarrollado por IteraCompute a partir del modelo base Qwen/Qwen3.5-4B.

El modelo se ha entrenado mediante destilacion de un modelo profesor y un pipeline de tres etapas que combina rsLoRA+ SFT, un ajuste ORPO ligero y RLVR con KL sobre 96 tareas de programacion. La model card declara un 63,89 % de Pass@1, un 100,00 % de Tool-Use y una mejora de velocidad de 1,22x, con el objetivo de ejecutarse en una unica GPU de 4 GB (RTX 3050 o equipos portatiles).

La relevancia de esta release reside en que ofrece pesos cuantizados listos para Ollama, LM Studio y llama.cpp en tres niveles (Q4_K_M, Q6_K y Q8_0), con licencia Apache 2.0 y soporte declarado de ingles y chino, lo que facilita su despliegue local en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen/Qwen3.5-4B; arquitectura exacta no detallada en la model card |
| Parametros totales | 4 326 350 848 (aproximadamente 4,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo: 11,0 GB; Q4_K_M 2685,4 MiB, Q6_K 3398,0 MiB, Q8_0 4397,0 MiB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only heredada de Qwen/Qwen3.5-4B, aunque la model card no detalla el numero de capas, cabezas de atencion, mecanismo de atencion ni parametros de contexto. El peso total de 4 326 350 848 parametros corresponde al checkpoint IteraCompute/IteraCoder-4B-v4 antes de la cuantizacion.

El entrenamiento consta de tres etapas segun la model card: destilacion desde un modelo profesor, SFT con rsLoRA+, un paso de alineacion ORPO ligero y un refuerzo RLVR con penalizacion KL sobre 96 tareas. Esta release GGUF es una conversion cuantizada del checkpoint original y se distribuye con el tag `base_model:quantized`, sin reentrenamiento adicional. La model card menciona tambien la reduction del uso de etiquetas think en variantes relacionadas, aunque no se aporta una cifra concreta para esta version v4.

## Capacidades

- Generacion de texto y codigo en ingles y chino.
- Resolucion de tareas de programacion con evaluacion tipo Pass@1 (63,89 % declarado).
- Tool calling / function calling con una tasa declarada de 100,00 % de exito en la evaluacion del autor.
- Modo conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Soporte de agentes mediante tool use y razonamiento de varios pasos, segun los tags `tool-use` y `coding`.
- Ejecucion local en Ollama y llama.cpp mediante los perfiles GGUF suministrados.
- Compatible con endpoints tipo OpenAI (tag `endpoints_compatible`).
- Capacidades de vision o audio: no disponible (no se declaran).
- Capacidades multilingues adicionales fuera de en y zh: no disponible.

## Casos de uso

- **Autocompletado y generacion de codigo en IDE local**: el modelo puede integrarse en extensiones o en un servidor local compatible con la API de OpenAI, con el perfil Q4_K_M de 2,62 GiB para equipos de 4 GB de VRAM.
- **Agentes de desarrollo con tool calling**: gracias a la tasa de tool use declarada, puede orquestar llamadas a funciones en flujos de varios pasos, por ejemplo, para consultar repositorios, ejecutar pruebas o editar archivos desde un agente local.
- **Asistente de programacion en escritorio con Ollama**: la instalacion con `ollama run hf.co/IteraCompute/IteraCoder-4B-v4-GGUF:Q4_K_M` permite disponer de un asistente conversacional de codigo sin salida a la nube.
- **Integracion en pipelines de CI/CD**: puede emplearse para generar parches, resumir errores de compilacion o redactar mensajes de commit en un runner con GPU modesta o en un contenedor con llama.cpp.
- **Generacion de tests unitarios y refactorizacion**: admite instrucciones conversacionales y puede convertir funciones en pruebas o refactorizar fragmentos en ingles y chino, util para equipos que trabajan con documentacion en ambos idiomas.
- **Prototipado de herramientas para entornos con GPU de 4 GB**: su tamano cuantizado y su objetivo declarado de ejecutarse en RTX 3050 o laptop lo hacen adecuado para laboratorios o puestos de trabajo sin aceleradores de gama alta.
- **Traduccion y asistencia bilingue tecnica**: con soporte de en y zh, puede asistir en la documentacion y comentarios de codigo en proyectos bilingues.

## Benchmarks y rendimiento

| Benchmark | IteraCoder-4B-v4-GGUF |
|---|---|
| Pass@1 (agregado declarado) | 63,89 % |
| Tool-Use | 100,00 % |
| Mejora de velocidad declarada | 1,22x |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |

No se han publicado resultados desglosados por benchmark (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Las cifras anteriores proceden de la model card y corresponden al checkpoint base antes de la cuantizacion; su traslado exacto a Q4_K_M, Q6_K y Q8_0 no se documenta.

## Requisitos de hardware

- **VRAM para inferencia**: Q4_K_M ocupa 2685,4 MiB (2,62 GiB); Q6_K ocupa 3398,0 MiB (3,32 GiB); Q8_0 ocupa 4397,0 MiB (4,29 GiB). A estas cifras debe sumarse la memoria de la KV cache y del runtime, cuyo valor no se especifica.
- **GPU objetivo**: la model card apunta a una GPU de 4 GB (RTX 3050 o portatil). Q4_K_M deberia caber en 4 GB con margen ajustado; Q6_K y Q8_0 requieren entorno a 4 a 6 GB.
- **GPU de gamas superiores**: no se documentan pruebas en RTX 4090, A100 ni H100; el modelo esta disenado para hardware de consumo.
- **Mac y CPU**: no se especifican requisitos para Apple Silicon; la model card de la familia menciona 8 GB en variantes hermanas, pero no para esta ficha.
- **Opciones de despliegue**: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-4B-v4-GGUF:Q4_K_M`), llama.cpp/llama-cli (`llama-cli -hf IteraCompute/IteraCoder-4B-v4-GGUF:Q4_K_M -cnv`), LM Studio (etiqueta explicita) y librerias GGUF con soporte de endpoints compatibles con OpenAI.
- **Latencia y throughput**: la model card afirma una mejora de 1,22x respecto a la linea base del autor, pero no se publican cifras absolutas de tokens por segundo ni latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-v4-GGUF | 4,33 B | no disponible | 63,89 % Pass@1, 100 % Tool-Use | Apache 2.0 | HF (GGUF) |
| IteraCoder-4B-v2 | no disponible | no disponible | 69,4 % Pass@1, 2,58x mas rapido | no disponible | HF, 2,62 GiB GGUF |
| IteraCoder-9B-v2 | no disponible (familia 9 B) | no disponible | 91,7 % Pass@1, 91,7 % SWE, 83,3 % Math | no disponible | HF, 5,43 GiB GGUF |
| IteraCoder-2B-v2 | no disponible (familia 2 B) | no disponible | 47,2 % Pass@1 | no disponible | HF, 1,23 GiB GGUF |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | HF (modelo base) |

Las cifras de la fila IteraCoder-4B-v4-GGUF corresponden al autor del modelo. Los resultados de Pass@1 no son estrictamente comparables entre releases porque la model card indica conjuntos de tareas distintas (96 tareas RLVR en v4 frente a 48 en el 9B). No se dispone de comparativas frente a modelos de terceros como Qwen2.5-Coder-3B, Llama-3.2-3B-Instruct o Gemma-2-2B en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks (63,89 % Pass@1, 100 % Tool-Use) son autoresportados por IteraCompute; no se aportan scripts de evaluacion ni conjuntos de test publicos.
- La model card no detalla la longitud de contexto, la arquitectura interna ni los datos de entrenamiento, por lo que no es posible evaluar el riesgo de perdida de calidad en contextos largos.
- El soporte linguistico declarado se limita a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion Q4_K_M introduce degradacion respecto al modelo en precision completa; el impacto no se cuantifica en la model card.
- Riesgo de alucinacion de codigo y de APIs no verificado; conviene validar todo resultado antes de llevarlo a produccion.
- Sesgos: no disponibles; la model card no aporta analisis de sesgo ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial con las obligaciones habituales (aviso de licencia y de cambios). La procedencia del modelo base se cita como Qwen/Qwen3.5-4B, cuyos terminos y datos de entrenamiento deben revisarse por separado, ya que no se documentan en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que no permite inferir un uso en produccion ni la tasa de fallos observada.
- No se declara soporte de vision, audio ni de capacidades multimodales; no asumirlas.
- La model card incluye gran cantidad de material promocional del ecosistema del autor (API, IteraBot, otras releases); los datos citados de otras versiones no deben tomarse como verificado en esta release.

## Enlaces

- [Hugging Face: IteraCompute/IteraCoder-4B-v4-GGUF](https://huggingface.co/IteraCompute/IteraCoder-4B-v4-GGUF)
- [Modelo base: IteraCompute/IteraCoder-4B-v4](https://huggingface.co/IteraCompute/IteraCoder-4B-v4)
- [Modelo base de Qwen: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Coleccion IteraCoder Adaptive Family](https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb)
- [Coleccion de cuantizaciones NVFP4 y MXFP4](https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775)
- [Organizacion IteraCompute en Hugging Face](https://huggingface.co/IteraCompute)
- [Repositorio IteraCoder-4B-adaptive](https://github.com/IteraCompute/iteracoder-4b-adaptive)
- [Repositorio qwen4-35b-a3b-quant](https://github.com/IteraCompute/qwen4-35b-a3b-quant)
- [Repositorio agent-skills-mcp](https://github.com/IteraCompute/agent-skills-mcp)
- [IteraBot Releases](https://github.com/IteraCompute/IteraBot-Releases)
- [IteraCompute: catalogo de modelos](https://iteracompute.com/models/)
- [IteraCompute: documentacion de API](https://iteracompute.com/docs.html)
- [IteraCompute: pricing](https://iteracompute.com/pricing/)
- [IteraCompute: Auto Routing](https://iteracompute.com/auto/)
- [IteraBot](https://iteracompute.com/harness/)
- [IteraBot en Microsoft Store](https://apps.microsoft.com/detail/9MT45W3LQC6N)
