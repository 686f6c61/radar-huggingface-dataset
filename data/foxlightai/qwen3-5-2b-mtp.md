# FoxlightAI/qwen3-5-2b-mtp

## Resumen

FoxlightAI/qwen3-5-2b-mtp es un artefacto auxiliar de decodificacion especulativa (MTP sidecar) derivado de Qwen/Qwen3.5-2B y publicado por FoxlightAI. No es un modelo independiente: contiene unicamente las cabezas de prediccion multi-token (multi-token prediction, MTP) que utiliza el runtime Skulk para acelerar la inferencia del modelo objetivo Qwen/Qwen3.5-2B mediante decodificacion especulativa.

El sidecar se publica en precision completa (bf16, sin cuantizar), ya que la precision del drafter determina la tasa de aceptacion de los tokens propuestos. Al ser un unico sidecar por modelo base, sirve para todas las cuantizaciones del modelo objetivo. El repositorio ocupa 0,1 GB y se publica bajo licencia Apache 2.0, heredada sin cambios de Qwen/Qwen3.5-2B.

Su relevancia es practica: permite activar decodificacion especulativa sobre Qwen3.5-2B sin necesidad de un modelo drafter separado de menor tamano, reduciendo la latencia de generacion en despliegues con Skulk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de prediccion multi-token (MTP) para decodificacion especulativa; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el repo ocupa 0,1 GB en bf16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-2B) |
| Tipos de cuantizacion | bf16 sin cuantizar (unico formato publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo `mtp.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un sidecar MTP extraido de Qwen/Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`) mediante la herramienta `skulk-weights-publisher 0.1.0`. Contiene las cabezas de prediccion multi-token que, cargadas junto al modelo objetivo, permiten a Skulk proponer varios tokens por paso y verificarlos contra el modelo base, acelerando la generacion.

No se dispone de informacion sobre el entrenamiento de las cabezas MTP, el numero de tokens utilizados, la composicion del dataset ni si hubo tecnicas de alineacion (RLHF/DPO). Tampoco se detalla la arquitectura interna del modelo base Qwen3.5-2B en la informacion proporcionada.

## Capacidades

- Decodificacion especulativa multi-token para el modelo objetivo Qwen/Qwen3.5-2B.
- Compatible con todas las cuantizaciones del modelo objetivo (un sidecar por modelo base).
- No es un modelo generativo autonomo: no puede usarse standalone para generar texto.
- Las capacidades de generacion, razonamiento, codigo, tool calling, agentes y multilingues dependen exclusivamente del modelo base Qwen/Qwen3.5-2B y no se detallan en la informacion disponible.
- No se documentan capacidades especiales (vision, audio, modo thinking) en el sidecar.

## Casos de uso

- Aceleracion de inferencia en produccion con Skulk: cargar `mtp.safetensors` junto a Qwen/Qwen3.5-2B para reducir la latencia por token mediante decodificacion especulativa, especialmente en cargas interactivas donde el tiempo hasta el primer token y el throughput importan.
- Servicio de chat de baja latencia: el sidecar permite proponer varios tokens por paso de verificacion, adecuado para aplicaciones conversacionales que requieren respuestas rapidas con el modelo base de 2B.
- Despliegue en hardware con recursos limitados: al servir a todas las cuantizaciones del modelo objetivo, permite mantener decodificacion especulativa activa incluso cuando el modelo base se ejecuta cuantizado (por ejemplo, en GPU de consumo).
- Pipelines de generacion por lotes: mejora el throughput agregado en tareas de generacion masiva donde el cuello de botella es la decodificacion autorregresiva.
- Integracion en el catalogo de Skulk Weights Publisher: el sidecar se descarga automaticamente mediante el shard downloader de Skulk, facilitando su inclusion en flujos de despliegue automatizados.
- Evaluacion comparativa de decodificacion especulativa: sirve como referencia para medir tasas de aceptacion y ganancias de latencia frente a otros esquemas de drafting sobre Qwen3.5-2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM adicional del sidecar: aproximadamente 0,1 GB en bf16 (tamano del repositorio), sumada a la VRAM requerida por el modelo base Qwen/Qwen3.5-2B en la cuantizacion elegida.
- GPU recomendadas: no disponibles de forma especifica; el sidecar es ligero y puede acompanar al modelo base en GPU de consumo (por ejemplo, RTX 4090) o en GPU de datacenter (A100, H100) segun la cuantizacion del modelo objetivo.
- Cabe en GPU de consumo: si, el sidecar por si solo ocupa ~0,1 GB; el requisito total depende del modelo base.
- Opciones de despliegue: Skulk (runtime que carga el sidecar junto al modelo objetivo). No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoxlightAI/qwen3-5-2b-mtp | Sidecar MTP para decodificacion especulativa | No disponible (~0,1 GB en bf16) | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B | Modelo base generativo | 2B (segun nombre) | No disponible | Apache 2.0 | Hugging Face |
| Otros sidecars MTP de FoxlightAI | Sidecar MTP por modelo base | No disponible | No disponible | Apache 2.0 | No disponible |

No se dispone de informacion sobre alternativas equivalentes de decodificacion especulativa para Qwen3.5-2B en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo standalone: no puede generar texto por si mismo; requiere Qwen/Qwen3.5-2B y el runtime Skulk.
- Solo es compatible con el modelo objetivo y la revision indicados (`Qwen/Qwen3.5-2B`, revision `15852e8c16360a2fea060d615a32b45270f8a8fc`).
- Se publica en bf16 sin cuantizar; no hay versiones cuantizadas del sidecar.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma propias del sidecar; estos dependen del modelo base.
- La licencia Apache 2.0 se hereda del modelo base; se recomienda revisar la model card de Qwen/Qwen3.5-2B para los terminos completos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria documentada.
- No se documentan benchmarks ni metricas de tasa de aceptacion del drafter.

## Enlaces

- Hugging Face: https://huggingface.co/FoxlightAI/qwen3-5-2b-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Repositorio Skulk: https://github.com/Foxlight-Foundation/Skulk
