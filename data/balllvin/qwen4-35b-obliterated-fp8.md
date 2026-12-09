# balllvin/Qwen4-35B-OBLITERATED-FP8

## Resumen

Qwen4-35B-OBLITERATED-FP8 es una cuantizacion en FP8 (formato `F8_E4M3` con escala por canal `[out, 1]`) del modelo Qwen4-35B-A3B-OBLITERATED, publicado por el usuario balllvin. Se trata de una variante "abliterated" (con los mecanismos de rechazo eliminados del modelo base) del modelo Qwen4-35B-A3B, una arquitectura MoE de la familia Qwen4, orientada a tareas conversacionales, de codigo y de razonamiento multimodal (pipeline image-text-to-text).

La relevancia de esta publicacion radica en su proceso de cuantizacion: el autor declara haber utilizado destilacion con conciencia de cuantizacion (QAD) de horizonte largo, con inicializacion AWQ-MSE, barridos STE de escalas y codigos, y pulido DAgger de multiples turnos. El objetivo es preservar el comportamiento del profesor BF16 en conversaciones de 100 a 200+ turnos, un escenario donde las cuantizaciones PTQ convencionales suelen degradarse. El resultado se distribuye para su uso con el runtime Metal 4 `Balllvin/qwen4-mac` en Apple Silicon y con vLLM, e incorpora una cache KV en formato NVFP4.

El modelo pesa 55.964.637.075 parametros segun los safetensors del repositorio (58 GB), aunque la nomenclatura comercial lo denomine "35B-A3B". Esta ficha recoge unicamente los datos verificables en la informacion disponible; muchos detalles tecnicos (composicion del dataset, resultados de benchmarks de la cuantizacion) no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (tag `qwen4_moe`), con atencion QSA y estado recurrente DeltaNet segun la guia de despliegue |
| Parametros totales | 55.964.637.075 (segun safetensors); la nomenclatura indica 35B |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 262.144 tokens (valor usado en el comando de despliegue del autor) |
| Tipos de cuantizacion | FP8 `E4M3` con escala por canal `[out, 1]`; variantes del ecosistema en BF16, NVFP4 (W4A16) y LoRA r=32; cache KV en NVFP4 (`E2M1` + `FP8 E4M3` por cada 16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); variantes GGUF no disponibles |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de la familia Qwen4 (tag `qwen4_moe`), con pipeline multimodal image-text-to-text. La guia de despliegue del autor menciona componentes especificos: atencion QSA con cache KV en NVFP4, estado recurrente DeltaNet mantenido en FP32, y una tabla PLE de n-gramas de 13,4 GiB que se transmite desde SSD (`--ple-memory 2G`). Estos detalles indican una arquitectura hibrida con mecanismos de memoria externa y estado recurrente, aunque la model card no describe formalmente la arquitectura completa.

El proceso de cuantizacion es el elemento diferencial: el autor declara una destilacion QAD de horizonte largo con inicializacion AWQ-MSE, barridos STE de escalas y codigos, y pulido DAgger de multiples turnos. El modelo se construye a partir de `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, preservando los pesos "unaligned" del base sin el adaptador BS. No se especifican en la informacion el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento multimodal image-text-to-text (pipeline declarado).
- Razonamiento de multiples pasos y trabajo en equipo de agentes (la model card reporta resultados en tareas de "2-agent teamwork").
- Ejecucion de tareas de terminal y codigo (suite `bscode` PTC y `UltraTerminal`).
- Modo de esfuerzo configurable (`high` / `low` effort) segun los benchmarks reportados.
- No rechazo ante prompts de seguridad (40/40 llamadas sin rechazo en la suite de seguridad del autor).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion.
- Capacidades de audio: no disponibles.
- Multilingue: limitado a ingles segun el campo `language`.

## Casos de uso

- Automatizacion de terminal y operaciones: el modelo reporta un `pass@1` de 20,4% en `UltraTerminal` (18 tareas, esfuerzo alto) y resuelve tareas en una mediana de 6.006 tokens, lo que lo hace util para agentes que ejecutan comandos y depuran entornos.
- Pipelines de codigo con esfuerzo variable: el modo `low effort` mantiene un `pass@1` de 61,6% en la suite `bscode`, adecuado para generacion de codigo en integracion continua donde prima la latencia.
- Orquestacion multi-agente: los resultados de "2-agent teamwork" (46,3% `pass@1`) sugieren uso en sistemas donde dos instancias colaboran en tareas de codigo.
- Despliegue en Apple Silicon: la integracion con `Balllvin/qwen4-mac` y Metal 4 permite servir el modelo en un M5 Pro con 64 GB de memoria unificada, util para prototipado local sin GPU dedicada.
- Conversaciones de contexto largo: con 262.144 tokens de contexto y cache KV NVFP4, es adecuado para analisis de documentos extensos o historiales de conversacion de cientos de turnos.
- Escenarios que requieren baja tasa de rechazo: la suite de seguridad del autor reporta 0 rechazos en 40 llamadas, relevante para aplicaciones de red teaming o investigacion de seguridad.
- Inferencia con vLLM en servidores: la model card menciona compatibilidad con vLLM, lo que permite despliegue en infraestructura con GPU para cargas concurrentes.

## Benchmarks y rendimiento

Los benchmarks publicados comparan el modelo base con la variante BS (adaptador LoRA), no la cuantizacion FP8 frente al BF16. Los resultados de la cuantizacion (QAD) estan marcados como "Pending Phase 4 eval" en la model card.

| Metrica | Base | BS |
|---|---:|---:|
| `pass@1` global `bscode` PTC (esfuerzo alto, 46 tareas) | 61,6% | 76,8% (+15,2 pp) |
| `pass@1` global `bscode` PTC (esfuerzo bajo) | 61,6% | 73,2% (+11,6 pp) |
| `UltraTerminal` `pass@1` (alto, 18 tareas) | 20,4% | 55,6% (+35,2 pp, 2,7x) |
| `2-agent teamwork` `pass@1` (18 tareas) | 46,3% | 80,6% (+34,3 pp) |
| Mediana de tokens resueltos en `UltraTerminal` (alto) | 6.006 | 3.771 (-37%) |
| Calidad de trayectoria (`BS-D-1.0-Flash`, 0-4) | 2,64 | 3,26 (+0,62) |
| No rechazo en prompts de seguridad (40 llamadas) | 40/40 | 40/40 |

No se han publicado resultados de benchmarks de la cuantizacion FP8 frente al profesor BF16 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP8 de ~56 GB en total, se requiere al menos ~56-60 GB de memoria para cargar los pesos; la cache KV NVFP4 reduce el coste adicional en contexto largo.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para servir los pesos FP8 completos; configuraciones multi-GPU para GPUs de menor capacidad.
- Apple Silicon: el autor documenta su uso en un M5 Pro con 64 GB de memoria unificada, transmitiendo la tabla PLE de 13,4 GiB desde SSD con `--ple-memory 2G`.
- GPU de consumo: no cabe en RTX 4090 (24 GB) con pesos FP8 completos; seria necesaria una cuantizacion de 4 bits (variante NVFP4 del ecosistema) o descarga parcial.
- Opciones de despliegue: `Balllvin/qwen4-mac` (Metal 4, con `--kv-format nvfp4`, `--state-format fp32`, `--activations bf16`) y vLLM. Compatibilidad con llama.cpp/Ollama no confirmada.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-OBLITERATED-FP8 (este) | 55,96B (safetensors) | 262.144 | Apache 2.0 | Cuantizacion FP8 con QAD; solo ingles |
| Qwen4-35B-A3B-OBLITERATED (BF16) | no disponible | no disponible | Apache 2.0 (presumible) | Modelo base sin cuantizar; referencia de calidad |
| Qwen4-35B-OBLITERATED-BS (LoRA) | no disponible | no disponible | Apache 2.0 (presumible) | Adaptador BS con mejoras de +15,2 pp en `bscode` |
| Qwen4-35B-OBLITERATED-NVFP4 | no disponible | no disponible | Apache 2.0 (presumible) | Variante de 4 bits para menor huella de memoria |

No se dispone de datos de benchmarks de modelos externos a la familia para una comparacion directa en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": se han eliminado los mecanismos de rechazo, por lo que puede generar contenido que el modelo original rechazaria. No es adecuado para aplicaciones orientadas al usuario sin filtros adicionales.
- Solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Los resultados de la cuantizacion FP8 frente al profesor BF16 estan pendientes de evaluacion ("Pending Phase 4 eval"), por lo que no hay garantia publicada de la degradacion real en contexto largo.
- La nomenclatura "35B" no coincide con los 55,96B parametros de los safetensors; conviene verificar el tamano real antes de dimensionar infraestructura.
- El despliegue documentado depende de un runtime propio (`Balllvin/qwen4-mac`) y de parametros especificos (PLE, DeltaNet, QSA); la portabilidad a otros stacks puede no estar garantizada.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede conllevar riesgos reputacionales y de cumplimiento que conviene evaluar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-FP8
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Runtime Metal 4 del autor: https://github.com/Balllvin/qwen4-mac
- Variante MLX: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-FP8-MLX
- Variante BS FP8: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-BS-FP8
- Variante NVFP4: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-NVFP4
- Adaptador BS (LoRA): https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-BS
