# aidevgen/Lemon-Qwen4-35B-A3B-GGUF

## Resumen

Lemon-Qwen4-35B-A3B-GGUF es una cuantizacion GGUF en dos shards derivada del modelo base Qwen/Qwen4-35B-A3B, publicada por aidevgen el 15 de diciembre de 2026. Se trata de una cuantizacion uniforme a Q5_K de los 413 tensores densos que se leen siempre (bloques 0-39, cabeza de salida y mixer final, originalmente en Q8_0), dejando intactos los expertos enrutados del modelo MoE. El resultado es un artefacto de aproximadamente 34 GB (22,82 GB + 11,52 GB) pensado para inferencia en CPU con llama.cpp, ik_llama.cpp o el motor propio de aidevgen.

El modelo es relevante como ejemplo de ingenieria de cuantizacion selectiva para arquitecturas MoE: en lugar de cuantizar todo el modelo, solo se degradan los tensores que se activan en cada token, mientras que los expertos enrutados conservan su precision original. aidevgen documenta el compromiso exacto entre perdida de calidad (KLD medio de 0,0690 frente al fichero original) y ganancia de velocidad (18,55-18,6 tok/s frente a 14,62 tok/s en un Ryzen 9 5900X, un +27%).

Sin embargo, la propia model card marca este fichero como **superseded y no recomendado para produccion**. Fue el fichero CPU por defecto de aidevgen durante un periodo del 6 de diciembre de 2026 y fue sustituido el mismo dia por Mango, una receta mixta Q4_K/Q5_K que resulto mas rapida (19,51-20,34 tok/s) y con mejor precision medida (96,0% frente a 96,0%, sin perdida medible). Lemon se mantiene publico unicamente por transparencia investigadora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura GGUF `qwen4exp`), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, pero la model card no lo confirma) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K en los 413 tensores densos; expertos enrutados sin recuantizar (shard 2 es un hardlink a los datos originales) |
| Idiomas soportados | ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (`license: other`) |
| Formato de pesos | GGUF (2 shards: 22,82 GB + 11,52 GB; repo de 34,3 GB) |

## Arquitectura y entrenamiento

Lemon no es un modelo entrenado desde cero, sino una recuantizacion del modelo base Qwen/Qwen4-35B-A3B. La arquitectura subyacente es un transformer con mezcla de expertos (MoE), identificada en los ficheros GGUF como `qwen4exp`. La intervencion de aidevgen consiste en re-cuantizar de forma uniforme 413 tensores densos que se leen siempre (bloques 0-39, cabeza de salida y mixer final), originalmente en Q8_0, a Q5_K. Los expertos enrutados no se tocan: el segundo shard es un hardlink a los datos originales sin modificar, no una copia recuantizada de forma independiente.

El build interno de esta cuantizacion se denomina `dense_q5_k` en las notas de investigacion de aidevgen. Existio un fichero hermano de la misma pasada, `dense_q6_k`, que cuantizaba esos mismos tensores a Q6_K, pero fue descartado del conjunto de trabajo de aidevgen; solo Lemon sobrevive como el punto Q5_K de esta familia. La model card no aporta datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos detalles quedan como no disponibles.

## Capacidades

- Generacion de texto conversacional: la model card etiqueta el fichero como `conversational` y `text-generation`.
- Inferencia de arquitectura MoE: el modelo se ejecuta con los expertos enrutados a precision original y solo los tensores densos degradados a Q5_K.
- Decodificacion especulativa: las mediciones de velocidad se realizaron con "MTP 1 ahead" (multi-token prediction con un token de anticipacion) sobre ik_llama.cpp.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a traves de interfaces compatibles con endpoints de inferencia.
- Uso en CPU y GPU: el fichero esta pensado para llama.cpp (b12969 o superior), ik_llama.cpp y el motor de aidevgen; tambien se midio en una RTX 3060 de 12 GB.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Investigacion de cuantizacion selectiva en MoE: el fichero permite reproducir el experimento de comparar Q5_K uniforme en tensores densos frente al modelo original en Q8_0, con metricas documentadas (KLD 0,0690, same-top-token 89,96%, ratio de PPL 1,0063).
- Evaluacion de calidad de cuantizaciones en CPU: util para validar pipelines de evaluacion con la prueba de 300 preguntas (95,7% frente a 96,0%) y comparar metodologias de gate de integracion.
- Benchmarking de velocidad de decodificacion especulativa: sirve como referencia para medir el efecto de MTP 1 ahead sobre ik_llama.cpp en procesadores de escritorio (Ryzen 9 5900X).
- Despliegue experimental en entornos sin GPU: con unos 34 GB de descarga, puede ejecutarse en CPU con llama.cpp b12969 o superior para pruebas de generacion de texto en ingles.
- Reproducibilidad de pipelines de investigacion: al mantenerse publico para transparencia, permite auditar por que se descarto frente a Mango (receta Q4_K/Q5_K).
- Integracion como comparador en estudios sobre perdida de calidad por cuantizacion: el presupuesto de perdida de aidevgen (~0,10 en KLD) y la prueba de McNemar (p = 1,0) ofrecen una referencia metodologica concreta.
- Pruebas de rendimiento en GPU consumer: se documento su perfil max-speed en una RTX 3060 12 GB (65,0 tok/s), util para comparar cuantizaciones en tarjetas de gama media.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD medio frente al original (held-out) | 0,0690 |
| Same-top-token | 89,96% |
| Ratio de PPL | 1,0063 |
| Prueba de 300 preguntas | 95,7% (original: 96,0%; -0,33 puntos; IC 95% [-1,67, +1,00]; McNemar p = 1,0) |
| Velocidad CPU (ik_llama.cpp + MTP 1 ahead, Ryzen 9 5900X) | 18,55-18,6 tok/s (original: 14,62 tok/s, +27%) |
| Velocidad GPU perfil max-speed (RTX 3060 12 GB) | 65,0 tok/s (Cherry: 66,3 tok/s) |
| Velocidad GPU perfil exact (informativo) | 59,8 tok/s |

Las cifras se midieron antes de la version v1.2.5 del motor de aidevgen. En comparacion, Mango (Q4_K/Q5_K) alcanzo 19,51-20,34 tok/s en la misma CPU con 96,0% en la prueba de 300 preguntas, y Cherry alcanzo 66,3 tok/s en la RTX 3060 en el perfil max-speed. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 34,3 GB y la model card reporta ejecucion en una GPU de 12 GB (RTX 3060) cuando la cuantizacion se carga con el perfil adecuado, si bien no se detalla el desglose de VRAM.
- GPU recomendadas: se documento una RTX 3060 de 12 GB; el modelo se distribuye como fichero orientado a CPU.
- Cabe en GPU consumer: si, al menos en una RTX 3060 de 12 GB segun las pruebas de aidevgen.
- Opciones de despliegue: llama.cpp b12969 o superior, ik_llama.cpp, motor de aidevgen (v1.2.4 o superior para los comandos avanzados con `--dld-profile exact_fast`) y `llama-server` (con `-ctk f16 -ctv f16` para precision de 16 bits en la memoria de chat).
- Latencia y throughput estimados:
  - CPU (Ryzen 9 5900X, ik_llama.cpp + MTP 1 ahead): 18,55-18,6 tok/s.
  - GPU (RTX 3060 12 GB, perfil max-speed): 65,0 tok/s; perfil exact: 59,8 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CPU (Ryzen 9 5900X) | Accuracion 300 preguntas | Licencia | Estado |
|---|---|---|---|---|---|---|
| Lemon (este, Q5_K denso) | 56,38B pesos completos | no disponible | 18,55-18,6 tok/s | 95,7% | aidevgen-community-license-1.0 | Superseded |
| Mango (Q4_K/Q5_K mixto) | no disponible | no disponible | 19,51-20,34 tok/s | 96,0% | no disponible | Recomendado CPU |
| Cherry (GPU, Q-?) | no disponible | no disponible | no disponible | no disponible | no disponible | Recomendado GPU |
| Qwen/Qwen4-35B-A3B (original) | 56,38B pesos completos | no disponible | 14,62 tok/s | 96,0% | no disponible | Base |

Cherry alcanzo 66,3 tok/s en la RTX 3060 12 GB (perfil max-speed), frente a los 65,0 tok/s de Lemon en el mismo perfil. El modelo base original sirve como referencia de calidad (96,0% en la prueba de 300 preguntas, KLD 0 respecto a si mismo) y de velocidad en CPU (14,62 tok/s). No hay datos de comparativas con otros modelos de terceros de tamano o categoria similares.

## Limitaciones y advertencias

- **Superseded y no recomendado para produccion**: la propia model card indica explicitamente que este fichero esta sustituido por Mango y que no debe usarse en produccion; se conserva solo por transparencia investigadora.
- **Cuantizacion con perdida**: Lemon es una cuantizacion lossy (KLD medio 0,0690, ratio de PPL 1,0063, -0,33 puntos en la prueba de 300 preguntas). El perfil "exact" del motor de aidevgen requiere salida byte a byte identica, por lo que Lemon no es apto para ese perfil.
- **Charla con precision reducida**: desde la v1.2.5 del motor de aidevgen, todos los perfiles excepto `exact` usan memoria de chat de 4 bits, lo que puede alterar la redaccion de las respuestas (se puede forzar 16 bits con `--chat-bits 16` o `-ctk f16 -ctv f16` con `llama-server`).
- **Idioma**: solo ingles segun los metadatos (`language: en`).
- **Riesgo de alucinacion y sesgos**: no documentados en la informacion disponible; al ser una cuantizacion de un modelo base, pueden persistir los sesgos del modelo Qwen4 original.
- **Dependencia de versiones concretas**: el fichero necesita llama.cpp b12969 o superior; los comandos avanzados requieren aidevgen engine v1.2.4 o superior, y las mediciones de la model card se hicieron antes de la v1.2.5.
- **Licencia**: aidevgen-community-license-1.0 con `license: other`; las restricciones exactas de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el fichero LICENSE del repositorio.
- **Dos shards**: es necesario descargar ambas partes (22,82 GB + 11,52 GB) en la misma carpeta; el segundo shard es un hardlink a los datos sin modificar, lo que puede afectar a la portabilidad del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine (ultima release: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest)
- Web de aidevgen: https://aidevgen.org
- Modelo base: Qwen/Qwen4-35B-A3B (referencia en el campo `base_model`)
- Alternativa recomendada en CPU: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Alternativa recomendada en GPU: https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante sin censura: https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante 1-bit: https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Variante ternaria: https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
