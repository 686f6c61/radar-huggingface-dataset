# aidevgen/Lemon-Qwen4-35B-A3B-GGUF

## Resumen

Lemon-Qwen4-35B-A3B-GGUF es una cuantizacion GGUF de dos shards derivada del modelo base Qwen/Qwen4-35B-A3B, publicada por aidevgen. El archivo re-cuantiza de forma uniforme los 413 tensores densos que se leen siempre (bloques 0-39, cabeza de salida y mixer final, originalmente en Q8_0) a Q5_K, dejando intactos los expertos enrutados del modelo MoE. El resultado son aproximadamente 34 GB de pesos (22,82 GB + 11,52 GB) con arquitectura `qwen4exp`.

Su relevancia es fundamentalmente metodologica y de transparencia: el autor lo marca explicitamente como SUPERSEDED y no recomendado para produccion. Fue el archivo CPU publicado brevemente el 2026-12-06 y se sustituyo el mismo dia por Mango (receta mixta Q4_K/Q5_K), que resulto mas rapido con igual o mejor precision medida. Se mantiene publico para documentar que se probo y por que no fue la eleccion final.

La ficha describe el archivo tal como se publico; para cargas de trabajo reales el propio autor remite a Mango (CPU), Cherry (GPU) o Durian (sin censura).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura GGUF `qwen4exp`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el comando de ejemplo usa `-c 8192`) |
| Tipos de cuantizacion | Q5_K en los 413 tensores densos; expertos enrutados sin re-cuantizar (shard 2 es hardlink de los datos originales) |
| Idiomas soportados | en |
| Licencia | aidevgen-community-license-1.0 (`license: other`) |
| Formato de pesos | GGUF (2 shards, ~34 GB en total) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 56,38 mil millones de parametros totales. De la model card se deduce que el modelo contiene un grupo de tensores "hyper-connection", un tensor `per_layer_token_embd.weight` y un mixer final, ademas de 413 tensores densos siempre activos repartidos en los bloques 0-39. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La intervencion de aidevgen es exclusivamente de cuantizacion: re-cuantiza esos 413 tensores densos de Q8_0 a Q5_K y deja los expertos enrutados sin tocar. El shard 2 es un hardlink a los datos originales de expertos enrutados, no una copia re-cuantizada de forma independiente. El archivo se ejecuta con decodificacion especulativa MTP (multi-token prediction) de 1 token por delante, con vocabulario de borrador `draft_vocab_65536.txt`, y una pila de optimizaciones propias del engine de aidevgen (`AIDEV_*`) sobre ik_llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline `text-generation` y el tag `conversational`.
- Razonamiento y respuesta a preguntas: el autor reporta una evaluacion de 300 preguntas con 95,7 % de acierto.
- Ejecucion local en CPU sin GPU (`-ngl 0`, `-dev none`), con decodificacion especulativa MTP.
- Compatibilidad con endpoints (`endpoints_compatible`) y plantillas Jinja (`--jinja`).
- Soporte de matrices de importancia (tag `imatrix`).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre cuantizacion MoE: el archivo sirve como punto de referencia Q5_K para comparar curvas de perdida (KLD, PPL) frente a recetas mixtas como Mango o Q6_K, gracias a que se publican metricas exactas de calidad.
- Reproduccion de mediciones de rendimiento en CPU: permite replicar los 18,55-18,6 tok/s medidos en un Ryzen 9 5900X con ik_llama.cpp y MTP, y contrastarlos con los 14,62 tok/s del archivo original.
- Estudio de decodificacion especulativa: el comando documentado con `--spec-type draft-mtp --spec-draft-n-max 1` y `draft_vocab_65536.txt` sirve como caso practico de MTP sobre un MoE cuantizado.
- Auditoria de integridad de artefactos: el uso de hardlinks para el shard de expertos enrutados es un ejemplo real de como separar datos re-cuantizados de datos originales en un repo GGUF.
- Servidor local de chat en ingles: `llama-server` con `-c 8192`, `-np 1` y `--jinja` expone una API compatible con endpoints en `127.0.0.1:8080`, util para pruebas de integracion en un entorno de desarrollo.
- Evaluacion de gates de calidad: las metricas publicadas (KLD medio 0,0690, same-top-token 89,96 %, ratio PPL 1,0063, McNemar p = 1,0) sirven de plantilla para definir criterios de aceptacion de variantes cuantizadas.

## Benchmarks y rendimiento

| Metrica | Lemon (Q5_K densos) | Original | Diferencia |
|---|---|---|---|
| KLD medio vs. original | 0,0690 | referencia | dentro del presupuesto ~0,10 |
| Same-top-token | 89,96 % | referencia | no disponible |
| Ratio PPL | 1,0063 | 1,0000 | +0,63 % |
| Precision 300 preguntas | 95,7 % | 96,0 % | -0,33 puntos (IC 95 % [-1,67, +1,00], McNemar p = 1,0) |
| CPU, Ryzen 9 5900X (tok/s) | 18,55-18,6 | 14,62 | +27 % |
| GPU, RTX 3060 12 GB, perfil max-speed (tok/s) | 65,0 | 66,3 (Cherry) | -1,3 |
| GPU, RTX 3060 12 GB, perfil exact (tok/s) | 59,8 | no disponible | informativo, no aplicable a cuantizacion con perdida |

Comparacion interna de la familia, medida por el autor en la misma CPU: Mango alcanzo 19,51-20,34 tok/s con 96,0 % frente a 96,0 % (+0,00 puntos), por lo que Lemon quedo descartado como opcion por defecto en CPU.

## Requisitos de hardware

- VRAM/RAM: el archivo ocupa ~34 GB en disco (22,82 GB + 11,52 GB). En CPU se ejecuta con `-ngl 0`, por lo que el requisito principal es memoria del sistema suficiente para cargar ambos shards y el contexto.
- GPU: en una RTX 3060 de 12 GB el autor midio 65,0 tok/s con perfil max-speed, lo que indica que el archivo puede ejecutarse con descarga parcial de capas en GPU consumer.
- CPU: medido en Ryzen 9 5900X con 8 hilos (`-t 8`), 18,55-18,6 tok/s con MTP.
- Motores de despliegue: llama.cpp b12969 o superior, ik_llama.cpp y el engine de aidevgen (llama-server con `--jinja`). No se mencionan vLLM, TGI ni Ollama.
- Contexto de ejemplo: 8192 tokens, 1 slot (`-np 1`).
- Perfil de uso: el autor lo clasifica como variante de investigacion, no como descarga recomendada; el launcher no lo selecciona automaticamente.

## Comparativa con modelos similares

| Modelo | Receta | CPU (tok/s) | Precision 300 preguntas | Estado |
|---|---|---|---|---|
| Lemon (este archivo) | Q5_K en tensores densos | 18,55-18,6 | 95,7 % (-0,33) | Superseded, no recomendado |
| Mango | Q4_K general + Q5_K en hyper-connection | 19,51-20,34 | 96,0 % (+0,00) | Recomendado para CPU |
| Cherry | Perfil GPU | no disponible | no disponible | Recomendado para GPU |
| Durian | Sin censura | no disponible | no disponible | Variante sin censura |
| Archivo original Qwen4-35B-A3B | Q8_0 en tensores densos | 14,62 | 96,0 % | Referencia |

## Limitaciones y advertencias

- Estado SUPERSEDED: el propio autor indica explicitamente que no se recomienda para produccion.
- Cuantizacion con perdida: reduce la precision en 0,33 puntos en la prueba de 300 preguntas, con un intervalo de confianza que incluye cero; no supera el perfil "exact" de GPU, que exige salida identica byte a byte.
- Solo ingles (`language: en`); no se documenta soporte multilingue.
- Licencia aidevgen-community-license-1.0 (`license: other`): las condiciones de uso comercial no se detallan en la informacion disponible y deben consultarse en el archivo LICENSE.
- Requiere llama.cpp b12969 o superior; versiones anteriores pueden no reconocer la arquitectura `qwen4exp`.
- El shard 2 es un hardlink a los datos originales de expertos enrutados, por lo que la reproducibilidad depende de la disponibilidad del archivo fuente.
- No se documentan sesgos conocidos ni tasas de alucinacion; la evaluacion publicada se limita a 300 preguntas y a metricas de distribucion (KLD, PPL).
- El rendimiento reportado depende de la pila de variables `AIDEV_*` y de MTP; sin ellas las cifras no son comparables.
- No hay datos de parametros activos, longitud de contexto oficial ni soporte de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mango (CPU, recomendado): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (sin censura): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Web del autor: https://aidevgen.org
- Engine y launcher: https://github.com/aiddevgen-dev/aidevgen-engine
- Ultima release del launcher: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
