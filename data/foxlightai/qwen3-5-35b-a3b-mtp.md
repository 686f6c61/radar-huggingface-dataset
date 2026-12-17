# FoxlightAI/qwen3-5-35b-a3b-mtp

## Resumen

FoxlightAI/qwen3-5-35b-a3b-mtp es un sidecar de decodificacion especulativa basado en prediccion multi-token (MTP) derivado de Qwen/Qwen3.5-35B-A3B. Lo publica FoxlightAI mediante su herramienta skulk-weights-publisher 0.1.0 y contiene unicamente las cabezas MTP extraidas del modelo base, no un modelo autonomo. El repositorio ocupa 1,7 GB y los pesos se distribuyen en bf16 sin cuantizar.

Su funcion es servir como drafter especulativo para el modelo objetivo Qwen/Qwen3.5-35B-A3B dentro del runtime Skulk: el sidecar propone tokens candidatos que el modelo grande verifica, acelerando la generacion sin alterar la distribucion de salida. La precision completa de las cabezas es deliberada, ya que la tasa de aceptacion del borrador depende directamente de ella. Un unico sidecar sirve para todas las cuantizaciones del modelo objetivo.

Es relevante porque desacopla el mecanismo de aceleracion del checkpoint principal: los usuarios pueden cuantizar el modelo grande (por ejemplo a 4 bits) y mantener el drafter en bf16, con un artefacto ligero y versionado por revision del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de prediccion multi-token (MTP) extraidas de un transformer MoE (modelo base Qwen3.5-35B-A3B) |
| Parametros totales | no disponible (repo de 1,7 GB en bf16; no se detalla el desglose de parametros de las cabezas) |
| Parametros activos | no disponible (el modelo base es A3B, pero no se especifica para el sidecar) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | bf16 sin cuantizar (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3.5-35B-A3B) |
| Formato de pesos | safetensors (archivo mtp.safetensors) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado desde cero, sino un extracto de las cabezas de prediccion multi-token del checkpoint Qwen/Qwen3.5-35B-A3B (revision 2508b2437e382c605eb0fc52b83f5545960f6b4a). Estas cabezas predicen varios tokens futuros en paralelo y actuan como borrador en un esquema de decodificacion especulativa: el modelo objetivo valida las propuestas y acepta las coincidencias, reduciendo el numero de pasos de decodificacion autoregresiva.

La extraccion se realizo con skulk-weights-publisher 0.1.0 y el artefacto se etiqueta como mtp-sidecar dentro del ecosistema Skulk. No se publican datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni sobre el procedimiento de extraccion mas alla de la herramienta y la revision de origen. Los pesos se conservan en bf16 porque la precision del drafter condiciona la tasa de aceptacion especulativa.

## Capacidades

- No genera texto de forma autonoma: requiere cargarse junto al modelo objetivo Qwen/Qwen3.5-35B-A3B.
- Aceleracion de inferencia mediante decodificacion especulativa MTP (propuesta de multiples tokens por paso).
- Compatible con cualquier cuantizacion del modelo objetivo, al existir un unico sidecar por modelo base.
- Carga automatica mediante el shard downloader de Skulk desde el catalogo de Skulk Weights Publisher.
- No se declaran capacidades de tool calling, agentes, vision, audio ni multilingues propias del sidecar.
- No dispone de modo de razonamiento ni etiquetas think propias.

## Casos de uso

- Servicio de chat de baja latencia: cargar el sidecar junto a Qwen3.5-35B-A3B en Skulk para reducir el tiempo por token en respuestas interactivas, aprovechando que el drafter en bf16 mantiene alta la tasa de aceptacion.
- Despliegue cuantizado en produccion: servir el modelo objetivo en 4 u 8 bits para ahorrar VRAM y mantener el sidecar en bf16, de modo que la aceleracion no se degrade por la cuantizacion del borrador.
- Generacion de codigo en pipelines de CI/CD: acelerar la generacion de parches o tests con el modelo base mientras el sidecar reduce la latencia en salidas largas y estructuradas.
- Procesamiento por lotes de documentos: aumentar el throughput agregado en tareas de resumen o extraccion sobre ventanas de contexto largas, donde la decodificacion especulativa compensa el coste de verificacion.
- Evaluacion comparativa de tecnicas de aceleracion: usar el sidecar como referencia reproducible de MTP frente a otros metodos (draft models independientes, decodificacion especulativa clasica) sobre la misma revision del modelo base.
- Integracion en entornos de investigacion: experimentar con el runtime Skulk y el catalogo de sidecars para medir tasas de aceptacion y ganancias de velocidad sin reentrenar cabezas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se declaran tasas de aceptacion del drafter ni ganancias de throughput medidas.

## Requisitos de hardware

- VRAM adicional para el sidecar: aproximadamente 1,7 GB en bf16, sumados a los requisitos del modelo objetivo Qwen3.5-35B-A3B (no disponibles en la informacion proporcionada).
- El sidecar no se ejecuta de forma independiente; la GPU debe poder alojar el modelo objetivo en la cuantizacion elegida mas el espacio del drafter.
- GPU recomendadas: no disponible para el modelo base en esta ficha; el sidecar en si es ligero y no impone requisitos propios mas alla de los 1,7 GB.
- Cabe en GPU de consumo solo en la medida en que el modelo objetivo cuantizado quepa; el sidecar anade una huella modesta.
- Opciones de despliegue: runtime Skulk (carga mtp.safetensors junto al modelo objetivo y lo obtiene del catalogo de Skulk Weights Publisher). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | FoxlightAI/qwen3-5-35b-a3b-mtp | Draft model independiente (p. ej. modelo pequeno de la misma familia) | Decodificacion especulativa clasica con n-gramas |
|---|---|---|---|
| Tipo de artefacto | Sidecar MTP extraido del modelo base | Modelo completo separado | Sin artefacto adicional |
| Parametros | no disponible (repo de 1,7 GB) | Depende del modelo elegido | No aplica |
| Contexto | Heredado del modelo base (no declarado) | El del draft model | El del modelo objetivo |
| Precision | bf16 sin cuantizar | Habitualmente cuantizable | No aplica |
| Licencia | apache-2.0 | Variable | No aplica |
| Disponibilidad | Publicado en Hugging Face, integrado en Skulk | Amplia | Integrada en varios runtimes |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: cargarlo sin Qwen/Qwen3.5-35B-A3B en la revision compatible no produce inferencia util.
- Vinculado a la revision 2508b2437e382c605eb0fc52b83f5545960f6b4a del modelo base; cambios de revision pueden invalidar la compatibilidad de las cabezas.
- Solo se publica en bf16; no hay versiones cuantizadas del sidecar, lo que anade 1,7 GB de VRAM frente a un drafter cuantizado.
- Dependencia del runtime Skulk: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, lo que limita su uso fuera de ese ecosistema.
- Sin benchmarks ni tasas de aceptacion publicadas: la ganancia real de velocidad no esta cuantificada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.
- Licencia apache-2.0 heredada del modelo base; para uso comercial deben revisarse los terminos completos del modelo de origen.
- No se declaran idiomas soportados ni sesgos conocidos; cualquier evaluacion de sesgo o alucinacion debe hacerse sobre el modelo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FoxlightAI/qwen3-5-35b-a3b-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/LICENSE
- Runtime Skulk: https://github.com/Foxlight-Foundation/Skulk
