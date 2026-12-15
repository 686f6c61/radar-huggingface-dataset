# aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Durian es una cuantizacion GGUF del modelo Qwen4-35B-A3B en su variante "uncensored/abliterated", publicada por aidevgen. Parte del archivo de terceros `Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF` (en cuantizacion IQ3_XXS) y re-cuantiza unicamente sus tensores densos (siempre leidos) con la misma receta de bit-width empleada en la variante Mango del mismo autor, dejando intactos los expertos enrutados y la cabeza de decodificacion especulativa MTP.

El modelo esta pensado para inferencia en CPU con llama.cpp (b12969 o superior), ik_llama.cpp o el motor propio de aidevgen. Su interes practico es doble: ofrece salidas sin alineamiento de seguridad y reduce el consumo de RAM en torno a un 21 % respecto a Mango (25,88 GB residentes frente a 32,76 GB), a costa de una divergencia KL de 0,201 frente al modelo estandar.

El repositorio ocupa 27,4 GB y se distribuye en dos partes GGUF. La arquitectura declarada es `qwen4exp`, de tipo MoE con 8 expertos enrutados por token, y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), con capas DeltaNet/SSM y cabeza MTP de decodificacion especulativa |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible de forma explicita; el modelo usa 8 expertos enrutados por token (7 con el override opcional) |
| Longitud de contexto | No disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | GGUF cuantizado; fuente IQ3_XXS con re-cuantizacion de tensores densos; receta de bit-width no detallada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos archivos, `00001-of-00002` y `00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) que combina atencion con proyecciones DeltaNet (`ssm_out`) y dispone de una cabeza MTP (multi-token prediction) integrada que actua como borrador para decodificacion especulativa de un token por delante. Segun la model card, la edicion de "uncensoring" del modelo abliterated afecta a 78 tensores en las capas 8 a 33: 6 proyecciones de salida de atencion, 20 proyecciones de salida DeltaNet, 26 proyecciones down del experto compartido y 26 proyecciones down de expertos enrutados.

La construccion de Durian re-cuantiza in situ los tensores densos del archivo abliterated con `llama-quantize --allow-requantize`, preservando byte a byte los expertos enrutados y la cabeza MTP (verificado por hash). Este diseno conserva 52 de las 78 ediciones de uncensoring que se habrian perdido al tomar los tensores densos del modelo estandar. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles con arquitectura MoE de activacion dispersa.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (sin evaluacion publicada en esta ficha).
- Salidas sin alineamiento de seguridad (variante abliterated), orientada a casos donde se requiere contenido no filtrado.
- Decodificacion especulativa mediante cabeza MTP integrada, con tasa de aceptacion de borrador de 0,795.
- Inferencia en CPU con llama.cpp (b12969+), ik_llama.cpp y el motor aidevgen.
- Ajuste opcional del numero de expertos activos por token (`expert_used_count=7` de 8) como compromiso velocidad/calidad.
- Soporte de plantilla de chat mediante `--jinja`.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes.

## Casos de uso

- Inferencia local en CPU sin GPU: el modelo cabe en 25,88 GB de RAM residente y alcanza 20,54 tok/s en un Ryzen 9 5900X, lo que permite desplegarlo en estaciones de trabajo o servidores sin acelerador.
- Investigacion sobre alineamiento y seguridad: sirve para estudiar el efecto de la edicion abliterated comparando sus salidas con las de Mango (variante alineada) sobre el mismo prompt.
- Generacion de texto creativo sin filtros editoriales: adecuado para tareas donde el modelo estandar rechaza peticiones por politica de seguridad.
- Entornos con memoria limitada: la reduccion del 21 % de RAM frente a Mango lo hace preferible en maquinas con 32 GB o menos.
- Evaluacion comparativa de cuantizaciones: junto con las otras 8 variantes de aidevgen (Mango, Cherry, Lemon, Lime, Yuzu, Pomelo, Citron, Kiwi) permite medir el impacto de distintas recetas de cuantizacion sobre velocidad, RAM y divergencia KL.
- Prototipado de pipelines de decodificacion especulativa: la cabeza MTP y la tasa de aceptacion de 0,795 lo convierten en un banco de pruebas para tecnicas de draft-and-verify.
- Servidor conversacional local: con `llama-server` y plantilla `--jinja` se puede exponer como endpoint compatible con la API de chat para uso interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son de rendimiento de inferencia, tomados por aidevgen el 2026-12-09 en un Ryzen 9 5900X con CPU:

| Metrica | Durian | Mango (referencia) |
|---|---|---|
| Velocidad (plain) | 20,54 tok/s | 19,86 tok/s |
| Velocidad con `expert_used_count=7` | 21,20 tok/s | No disponible |
| Aceptacion de borrador MTP | 0,795 | 0,797 |
| RAM residente | 25,88 GB | 32,76 GB |
| Divergencia KL vs. modelo estandar | 0,201 | No disponible |
| Tasa de rechazo (refusal) | No medida | No disponible |

## Requisitos de hardware

- VRAM/RAM estimada: 25,88 GB residentes en CPU con la configuracion recomendada; el repo completo ocupa 27,4 GB en disco.
- GPU recomendadas: no se documentan; el modelo esta optimizado para CPU (`-ngl 0` en el ejemplo de ejecucion).
- Cabe en GPU de consumo: no disponible; con 25,88 GB de peso no encaja en GPUs de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: llama.cpp b12969 o superior (`llama-server -hf aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF`), ik_llama.cpp y el motor aidevgen con flags `AIDEV_*`.
- Latencia y throughput: 20,54 tok/s en Ryzen 9 5900X con 8 hilos; 21,20 tok/s con 7 de 8 expertos activos. El autor indica que `-t 8` fue el valor mas rapido en una CPU de 12 nucleos fisicos.
- La variante Kiwi (1 bit UD-IQ1_S) reduce el tamano a unos 21 GB para maquinas con menos RAM, con aproximadamente el triple de perdida de precision que Mango.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Durian (este) | 56,4B totales (MoE, 8 expertos) | No disponible | 20,54 tok/s CPU; 25,88 GB RAM; KL 0,201 | Apache-2.0 | Base abliterated, tensores densos re-cuantizados |
| Mango | Mismo modelo base | No disponible | 19,86 tok/s CPU; 32,76 GB RAM | Apache-2.0 | Variante alineada, misma receta densa |
| Cherry | Mismo modelo base | No disponible | No disponible | Apache-2.0 | Finalista GPU de maxima velocidad |
| Kiwi | Mismo modelo base | No disponible | No disponible | Apache-2.0 | 1 bit (UD-IQ1_S), ~21 GB, ~3x perdida de precision |

## Limitaciones y advertencias

- La edicion abliterated elimina el alineamiento de seguridad: el modelo puede producir contenido que el modelo estandar rechazaria. El autor no ha medido la tasa de rechazo; la model card upstream solo reporta pruebas manuales con rechazos suaves ocasionales en casos limite.
- La divergencia KL de 0,201 frente al modelo estandar es elevada; parte es intencionada (uncensoring) y parte proviene de los expertos IQ3_XXS de menor bit-width. No se ha desglosado la contribucion de cada factor.
- Solo soporta ingles; no hay datos de rendimiento multilingue.
- El override `expert_used_count=7` cambia la salida del modelo; es un compromiso velocidad/calidad, no una mejora gratuita.
- Requiere llama.cpp b12969 o superior; versiones anteriores pueden no cargar la arquitectura `qwen4exp`.
- El modelo se distribuye en dos archivos GGUF que deben descargarse en la misma carpeta.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K); la evaluacion de calidad queda a cargo del usuario.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo abliterated puede implicar riesgos legales o reputacionales segun la jurisdiccion y el caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base (abliterated): https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante alineada Mango: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante GPU Cherry: https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante 1 bit Kiwi: https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Repositorio de resultados: https://github.com/aiddevgen-dev/aidevgen-findings
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Web del autor: https://aidevgen.org
