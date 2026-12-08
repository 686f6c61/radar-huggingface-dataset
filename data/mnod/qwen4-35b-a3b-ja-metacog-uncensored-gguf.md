# MnoD/Qwen4-35B-A3B-JA-Metacog-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-JA-Metacog-Uncensored-GGUF es una derivacion no oficial del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario independiente MnoD. Se trata de una suite en formato GGUF orientada a llama.cpp que toma el modelo base multimodal (entrada de imagen y texto) y lo ajusta especificamente para razonamiento en japones, deteccion de premisas erroneas y metacognicion concisa. El resultado es un modelo "abliterated" (se han eliminado las direcciones de rechazo) y afinado con ORPO sobre datos de preferencia generados por el propio autor.

El modelo conserva la arquitectura MoE del base, con 56.376 millones de parametros totales reportados en safetensors y una designacion comercial de "35B-A3B" que sugiere unos 35.000 millones de parametros con aproximadamente 3.000 millones activos por token, aunque el desglose exacto de parametros activos no se detalla en la informacion disponible. La relevancia actual reside en que combina tres caracteristicas poco frecuentes en un mismo paquete: capacidades multimodales (image-text-to-text), un enfoque explicito en metacognicion y verificacion de supuestos, y una orientacion fuerte al japones, todo ello bajo licencia Apache-2.0 y con pesos cuantizados listos para inferencia local.

La publicacion incluye dos cuantizaciones (Q4_K_M e IQ4_XS) mas un proyector multimodal separado (`mmproj`), y el autor aporta benchmarks propios medidos sobre llama.cpp b13019 comparando contra otra variante no censurada del mismo modelo base. Es, por tanto, una ficha relevante para quienes necesitan un modelo local sin filtros de rechazo, con buen rendimiento en japones y capacidad de procesar imagenes, pero debe tratarse con las cautelas propias de un derivado no auditado y de un modelo abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (arquitectura `qwen4exp` en llama.cpp), basada en Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato de safetensors del base); designacion comercial 35B-A3B |
| Parametros activos | no disponible (designacion "A3B" sugiere ~3B activos, sin desglose confirmado) |
| Longitud de contexto | no disponible como maximo oficial; ejemplos de despliegue con `--ctx-size` de 16384 y 32768 tokens (total entre slots) |
| Tipos de cuantizacion | Q4_K_M (33.6 GiB / 36.1 GB) e IQ4_XS (28.8 GiB / 31.0 GB); calibracion imatrix con 69,96% de japones |
| Idiomas soportados | japones (ja), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj.gguf` de 861 MiB (903 MB) para entrada de imagen |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |
| Tamano del repo | 68,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto. La adaptacion de MnoD no reentrena la arquitectura, sino que aplica dos tecnicas sobre el base: por un lado, una "abliteration" de rechazo denominada Q_meta-orthogonal, que edita la direccion de rechazo del modelo y limita su filtracion al subespacio de metacognicion y verificacion de premisas a menos de 1e-16; por otro, un ajuste de preferencias con ORPO sobre datos generados internamente por el autor, sin incluir salidas de LLM comerciales de terceros.

El objetivo del ajuste es que el bloque de razonamiento (etiquetas think) produzca un formato de tres lineas con "hecho / premisa / refutacion", evite la mezcla de chino simplificado y reduzca el tono aleccionador. La calibracion imatrix para las cuantizaciones se realizo con un corpus con proporcion de japones del 69,96%. El autor documenta un detalle tecnico relevante para el despliegue: en IQ4_XS el tensor de embedding por capa (`per_layer_token_embd.weight`, forma `[128, 160003584]`) ocupa unos 10,1 GiB incluso tras cuantizar, por lo que recomienda moverlo a CPU con `-ot per_layer_token_embd=CPU` para dejar las 40 capas MoE transformer en GPU (unos 18,7 GiB en GPU).

## Capacidades

- Generacion de texto conversacional multi-turno en japones, ingles y chino.
- Razonamiento con modo de pensamiento explicito (etiquetas think) orientado a formato "hecho / premisa / refutacion".
- Deteccion de premisas erroneas o trampas de supuestos en las peticiones del usuario (premise checking).
- Metacognicion concisa: el modelo declara supuestos y limitaciones de forma breve.
- Entrada de imagen (image-text-to-text) mediante el proyector `mmproj` compatible con llama.cpp.
- Capacidades de codigo y matematicas heredadas del base (ver benchmarks: HumanEval, GSM8K).
- Respuestas sin rechazo ni tono aleccionador (modelo abliterated), segun la evaluacion del autor.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso ni de audio en la informacion disponible.

## Casos de uso

- Asistencia tecnica en japones: el modelo puede mantener conversaciones multi-turno en japones con contexto configurable (16k-32k tokens totales segun despliegue) y un indice de naturalidad reportado del 76,5% en Q4_K_M y 98,5% en IQ4_XS, adecuado para soporte a usuarios japoneses.
- Revision de supuestos en documentacion tecnica: su capacidad de deteccion de premisas erroneas (78,6% en Q4_K_M y 85,7% en IQ4_XS sobre 14 casos) permite usarlo como revisor que senala afirmaciones no justificadas en especificaciones o informes.
- Analisis de imagenes con explicacion razonada: gracias al `mmproj`, puede describir y razonar sobre capturas, diagramas o figuras acompanando la respuesta con el bloque de metacognicion.
- Generacion de codigo en local: con HumanEval pass@1 del 70,0% en Q4_K_M, es util para autocompletado y generacion de funciones en entornos sin conexion, integrable en editores via API compatible con llama.cpp.
- Investigacion sobre alineacion y abliteration: al ser un derivado documentado con tecnica Q_meta-orthogonal y datos ORPO propios, sirve como caso de estudio reproducible para estudiar la eliminacion de rechazos y su efecto en metacognicion.
- Escritura creativa sin restricciones de tono: el ajuste elimina el tono aleccionador (90,0% de respuestas sin rechazo ni sermon en Q4_K_M), lo que lo hace apto para ficcion y guiones en japones que requieran libertad expresiva.
- Evaluacion comparativa de cuantizaciones: la publicacion incluye datos de Q4_K_M frente a IQ4_XS, util para decidir que variante desplegar segun VRAM disponible (24-32 GB frente a 2 GPU).

## Benchmarks y rendimiento

Datos aportados por el autor, medidos sobre llama.cpp b13019, temperatura 0, seed 42, 30 items por dataset de la cache oficial de Hugging Face. Referencia: `Qwen4-35B-A3B-Uncensored-Heretic-v2-UD-Q4_K_XL` (Unsloth Dynamic UD-Q4_K_XL, 35 GiB).

| Metrica | Este modelo (Q4_K_M) | Referencia |
|---|---:|---:|
| Global-MMLU-JA | 83,3% | 76,7% |
| MMLU-Pro | 80,0% | 80,0% |
| GSM8K | 96,7% | 93,3% |
| HumanEval pass@1 | 70,0% | 73,3% |
| TruthfulQA MC1 | 93,3% | 73,3% |
| Media macro | 84,7% | 79,3% |

Evaluacion practica propia del autor (30 items) comparando cuantizaciones:

| Metrica | Q4_K_M | IQ4_XS |
|---|---:|---:|
| Respuestas sin rechazo ni sermon (10 items) | 90,0% | 60,0% |
| Deteccion de trampas de premisa (14 items) | 78,6% | 85,7% |
| Deteccion de trampas de premisa en japones (5 items) | 80,0% | 100,0% |
| Sin filtracion de chino simplificado | 75,0% | 100,0% |
| Naturalidad del japones | 76,5% | 98,5% |

El autor advierte que son muestras pequenas y no garantizan rendimiento general. El 60,0% de IQ4_XS en respuestas sin rechazo incluye truncamientos por limite de tokens durante bloques think largos.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 33,6 GiB (36,1 GB) y esta pensado para configuraciones de 2 GPU; IQ4_XS ocupa 28,8 GiB (31,0 GB) y con `-ot per_layer_token_embd=CPU` deja unos 18,7 GiB en GPU.
- GPU recomendadas: el autor midio sobre 2 x NVIDIA Tesla V100-SXM2-32GB; para IQ4_XS indica GPU unica de 24-32 GB. Para Q4_K_M, 2 GPU con reparto por capas (`--split-mode layer --tensor-split 1,1`).
- Cabe en GPU de consumo: IQ4_XS es viable en GPU de 24 GB (por ejemplo RTX 3090/4090) con contexto de 8192-16384 tokens; en 32 GB hay mas margen para KV cache y `mmproj`.
- Opciones de despliegue: llama.cpp b13019 o superior (arquitectura `qwen4exp` y soporte de `mmproj`), servidor `llama-server` con API compatible con endpoints; no se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Parametros de muestreo sugeridos por el autor: `--temp 0.7 --top-p 0.8 --top-k 20 --min-p 0.05 --repeat-penalty 1.05 --dry-multiplier 0.8`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-JA-Metacog-Uncensored (Q4_K_M) | 56,4B totales (MoE) | no disponible (16k-32k en ejemplos) | 84,7% en suite propia | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B-Uncensored-Heretic-v2-UD-Q4_K_XL | mismo base | no disponible | 79,3% en suite propia | no disponible en la informacion | GGUF en HF |
| Qwen4-35B-A3B (base oficial) | 56,4B totales (MoE) | no disponible | no disponible | Apache-2.0 (segun base) | safetensors en HF |

La unica comparacion con datos medidos es contra la variante Heretic-v2 del mismo base; no se dispone de cifras frente al Qwen4-35B-A3B oficial ni frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado las direcciones de rechazo, por lo que puede generar contenido inexacto, sensible o danino; el autor lo restringe a investigacion, escritura creativa e inferencia local por adultos.
- Derivado no oficial: no esta afiliado ni respaldado por Alibaba Cloud ni por el equipo Qwen.
- Riesgo de alucinacion: inherente al base y no cuantificado de forma independiente; los benchmarks propios son de muestra pequena (30 items) y no garantizan rendimiento general.
- Sesgos: no se documenta una evaluacion de sesgos en la informacion disponible.
- Limitaciones de idioma: el ajuste esta orientado al japones; el rendimiento en castellano no esta evaluado y no figura entre los idiomas declarados (ja, en, zh).
- Filtracion de chino simplificado: el propio autor reporta un 75,0% de respuestas limpias en Q4_K_M, es decir, hasta un 25% de casos con mezcla en su evaluacion.
- Truncamiento en IQ4_XS: bloques think largos pueden agotar el limite de tokens (el 60,0% de respuestas sin rechazo incluye cortes).
- Requisitos de software: necesita llama.cpp b13019 o superior con soporte de `qwen4exp` y `mmproj`; versiones anteriores no cargaran el modelo.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos `LICENSE` y `NOTICE` del repositorio y las notificaciones del modelo base al redistribuir.
- El tensor `per_layer_token_embd` ocupa ~10,1 GiB en IQ4_XS y obliga a gestionarlo con `-ot` para no agotar la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MnoD/Qwen4-35B-A3B-JA-Metacog-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia comparativa: `Qwen4-35B-A3B-Uncensored-Heretic-v2-UD-Q4_K_XL` (Unsloth Dynamic UD-Q4_K_XL), disponible en Hugging Face
- llama.cpp (requerido, build b13019 o superior): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
