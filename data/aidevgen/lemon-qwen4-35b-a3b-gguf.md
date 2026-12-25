# aidevgen/Lemon-Qwen4-35B-A3B-GGUF

## Resumen

Lemon-Qwen4-35B-A3B-GGUF es una cuantización GGUF en dos shards derivada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario aidevgen. Su particularidad es que re-cuantiza de forma uniforme los 413 tensores densos que se leen siempre (bloques 0-39, cabeza de salida y mixer final, originalmente en Q8_0) a Q5_K, dejando intactos los expertos enrutados del modelo MoE. El resultado pesa unos 34 GB (22,82 GB + 11,52 GB) y se distribuye bajo la licencia aidevgen-community-license-1.0.

El propio autor la marca explícitamente como **superseded**: fue el fichero CPU publicado por aidevgen el 2026-12-06 y se sustituyó ese mismo día por Mango, que resulta más rápido con una precisión igual o superior. Se mantiene pública únicamente por transparencia de investigación, no como recomendación de uso. Aun así, conserva interés técnico como punto de referencia Q5_K dentro de la familia de cuantizaciones de Qwen4-35B-A3B y como ejemplo de metodología de evaluación (KL, PPL, accuracy con McNemar).

La relevancia actual es, por tanto, documental y comparativa: permite entender el compromiso velocidad/precisión de las distintas recetas (Q5_K denso frente a la mezcla Q4_K/Q5_K de Mango o la variante GPU Cherry) y reproducir las mediciones del autor en CPU y GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura GGUF `qwen4exp`), transformer con expertos enrutados y tensores densos siempre leídos |
| Parámetros totales | 56.376.690.560 (metadatos del Hub) |
| Parámetros activos | A3B según el nombre del modelo base; cifra exacta no disponible |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantización | Q5_K en los 413 tensores densos siempre leídos; expertos enrutados sin re-cuantizar (shard 2 es un hardlink a los datos originales); cuantización original de los expertos no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | aidevgen-community-license-1.0 (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF en 2 shards (22,82 GB + 11,52 GB; repo de 34,3 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con tensores densos que se leen en cada paso (bloques 0-39, cabeza de salida y mixer final) y expertos enrutados que solo se activan parcialmente. Lemon no reentrena nada: es una cuantización post-entrenamiento que baja los 413 tensores densos de Q8_0 a Q5_K, mientras que los expertos enrutados permanecen en su formato original (el shard 2 enlaza directamente a los datos sin modificar). Existe un hermano de la misma pasada, `dense_q6_k`, que cuantizaba esos mismos tensores a Q6_K y fue descartado del conjunto de trabajo; Lemon sobrevive como el punto Q5_K de la familia.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, el uso de RLHF/DPO ni innovaciones de entrenamiento del modelo base en la información proporcionada. Como innovaciones del proceso de cuantización, la model card cita el uso de matrices de importancia (`imatrix` en los tags) y la evaluación mediante decodificación especulativa MTP con 1 token por delante, además de un conjunto de variables de entorno (`AIDEV_*`) y perfiles (`exact`, `exact_fast`) del motor aidevgen para acelerar la inferencia en CPU.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a preguntas: el autor reporta un 95,7 % de acierto en un test de 300 preguntas frente al 96,0 % del fichero original.
- Compatible con endpoints (`endpoints_compatible`) y con plantillas Jinja (`--jinja` en el ejemplo de ejecución).
- Ejecutable en llama.cpp (b12969 o superior), ik_llama.cpp y el motor aidevgen.
- Soporte de decodificación especulativa MTP (1 token adelantado) en el flujo recomendado de CPU.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de investigación sobre cuantización: permite verificar las métricas publicadas (KLD 0,0690, mismo top-token 89,96 %, ratio de PPL 1,0063, accuracy 95,7 %) y comparar recetas Q5_K frente a Q4_K/Q5_K en un MoE de 56,4 mil millones de parámetros.
- Inferencia local en CPU sin GPU: con ik_llama.cpp y MTP 1 adelantado rinde 18,55-18,6 tok/s en un Ryzen 9 5900X, frente a 14,62 tok/s del fichero original, lo que lo hace viable para prototipos en estaciones de trabajo sin acelerador.
- Servidor HTTP local de pruebas: el ejemplo del autor arranca `llama-server.exe` en `127.0.0.1:8080` con CORS restringido a localhost, útil para integrar un endpoint compatible con OpenAI en desarrollos internos.
- Evaluación comparativa de familias de cuantización: sirve como línea base Q5_K al medir el impacto de bajar a Mango (mezcla Q4_K/Q5_K) o subir a Cherry (perfil GPU), con deltas de precisión y velocidad cuantificados.
- Validación de pipelines de decodificación especulativa: el fichero se ha probado con MTP 1 adelantado, por lo que es un banco de pruebas para ajustar variables `AIDEV_*` (fusión de puertas, hoisting, skipping de máscaras) y perfiles `exact`/`exact_fast`.
- Formación y auditoría de metodología: al estar marcado como superseded y conservarse por transparencia, documenta un caso real de decisión entre variantes con puertas de calidad estadística (intervalo de confianza del 95 % e McNemar p = 1,0).

## Benchmarks y rendimiento

| Métrica | Lemon (Q5_K denso) | Fichero original | Mango (Q4_K/Q5_K) | Cherry (GPU) |
|---|---|---|---|---|
| KLD medio vs. original | 0,0690 | — | no disponible | no disponible |
| Mismo top-token | 89,96 % | — | no disponible | no disponible |
| Ratio de PPL | 1,0063 | — | no disponible | no disponible |
| Accuracy 300 preguntas | 95,7 % | 96,0 % (-0,33 pts; IC 95 % [-1,67, +1,00]; McNemar p = 1,0) | 96,0 % (+0,00 pts) | no disponible |
| Velocidad CPU (Ryzen 9 5900X, ik_llama.cpp + MTP 1) | 18,55-18,6 tok/s | 14,62 tok/s (+27 %) | 19,51-20,34 tok/s | no aplica |
| Velocidad GPU (RTX 3060 12 GB), perfil `max-speed` | 65,0 tok/s | no disponible | no disponible | 66,3 tok/s |
| Velocidad GPU, perfil `exact` | 59,8 tok/s (solo informativo) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero completo ocupa unos 34 GB en disco; en CPU se ejecuta con `-ngl 0` y `-ot "per_layer_token_embd.weight=CPU"`, de modo que el peso debe caber en memoria del sistema. El autor lo ejecuta con `-c 8192 -np 1`.
- GPU de referencia en las mediciones: RTX 3060 de 12 GB, donde alcanza 65,0 tok/s con perfil `max-speed`. Es decir, sí cabe en una GPU de consumo, aunque la model card no detalla la distribución de capas utilizada.
- GPU recomendadas: no disponibles en la información proporcionada; las pruebas citadas se limitan a RTX 3060 12 GB.
- Opciones de despliegue: llama.cpp (b12969 o superior), ik_llama.cpp, el motor aidevgen (v1.2.4 o superior para `--dld-profile exact_fast`, `exact` en v1.2.3) y el lanzador oficial para Windows y Linux. No se menciona vLLM, Ollama ni TGI.
- Throughput medido: 18,55-18,6 tok/s en CPU (Ryzen 9 5900X) y 65,0 tok/s en GPU (RTX 3060 12 GB, perfil `max-speed`). Latencia no disponible.
- Nota de perfiles: `exact` exige salida idéntica bit a bit, algo incompatible con una cuantización con pérdida, por lo que el dato de 59,8 tok/s es solo informativo.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño repo | Accuracy (300 preg.) | Velocidad CPU | Velocidad GPU | Licencia | Estado |
|---|---|---|---|---|---|---|---|
| Lemon | Q5_K denso | 34,3 GB | 95,7 % | 18,55-18,6 tok/s | 65,0 tok/s (`max-speed`) | aidevgen-community-license-1.0 | Superseded |
| Mango | Q4_K + Q5_K en hyper-connection | no disponible | 96,0 % | 19,51-20,34 tok/s | no disponible | no disponible | Recomendado CPU |
| Cherry | No disponible | no disponible | no disponible | no disponible | 66,3 tok/s (`max-speed`) | no disponible | Recomendado GPU |
| Durian | No disponible | no disponible | no disponible | no disponible | no disponible | no disponible | Variante uncensored |
| Kiwi | 1 bit | no disponible | no disponible | no disponible | no disponible | no disponible | Variante 1-bit |
| Ternberry | Ternaria | no disponible | no disponible | no disponible | no disponible | no disponible | Variante ternaria |
| Qwen4-35B-A3B (original) | 34 GB en GGUF de referencia | no disponible | 96,0 % | 14,62 tok/s | no disponible | licencia del modelo base, no disponible | Modelo base |

Todas las variantes comparten el mismo modelo base (Qwen/Qwen4-35B-A3B, 56,4 mil millones de parámetros); la diferencia está en la receta de cuantización y el hardware objetivo.

## Limitaciones y advertencias

- Estado superseded: el autor indica explícitamente que no se recomienda para producción y que el lanzador no lo selecciona por defecto. Debe usarse Mango (CPU) o Cherry (GPU).
- Cuantización con pérdida: KLD medio de 0,0690 y una caída de 0,33 puntos porcentuales en accuracy; no es apto para perfiles que exijan salida byte a byte idéntica al original.
- El shard 2 es un hardlink a los datos originales de expertos enrutados, no una copia re-cuantizada; conviene verificar la integridad de ambos shards al descargar.
- Idiomas: solo inglés según los metadatos; no hay evidencia de calidad en castellano u otros idiomas.
- Longitud de contexto: no documentada en la información proporcionada; el ejemplo de ejecución limita a 8192 tokens.
- Licencia: aidevgen-community-license-1.0 (etiqueta `other`); no se dispone del texto de la licencia ni de las condiciones exactas de uso comercial, por lo que hay que revisar el fichero LICENSE antes de cualquier despliegue comercial.
- El perfil `exact_fast` usado en los comandos recomendados requiere aidevgen engine v1.2.4 o superior y no se garantiza que devuelva las mismas respuestas que `exact` para este fichero concreto: el propio autor indica que no se probó con él.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible; el tag `research` refuerza que no es un artefacto validado para producción.
- Versión mínima de llama.cpp: b12969 o superior; versiones anteriores pueden no cargar la arquitectura `qwen4exp`.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Motor aidevgen (última release): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Web del autor: https://aidevgen.org
- Mango (CPU, recomendado): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (GPU, recomendado): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Kiwi (1-bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Ternberry (ternary): https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
