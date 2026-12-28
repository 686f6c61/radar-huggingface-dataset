# AntonBaron/Qwen4-35B-A3B-16GB-Mac-GGUF

## Resumen

Qwen4-35B-A3B-16GB-Mac-GGUF es una cuantizacion GGUF del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario AntonBaron y disenada especificamente para ejecutar el modelo en Macs de 16 GB de memoria unificada (Apple Silicon M1/M2 en adelante). La propuesta tecnica es inusual: en lugar de comprimir todos los tensores de forma agresiva, mantiene los expertos enrutados en 4,5-5,5 bits (IQ4_XS para gate/up, Q5_K para down) y todo lo demas en Q8_0, con una receta "calibration-free" sin imatrix ni GPTQ y sin rotacion Hadamard.

El modelo base tiene 56.376.690.560 parametros totales y una arquitectura MoE con tres mil millones de parametros activos por token (segun el nombre A3B). El repositorio ocupa 44,4 GB, repartidos en una parte principal de 22,4 GB y una tabla n-gram (PLE) de 21,8 GB que se lee bajo demanda desde el SSD. La licencia es Apache-2.0.

Su relevancia ahora es practica: demuestra que un MoE de 56B puede servirse en un Mac de 16 GB con un motor modificado (Splash 1.9.2 con soporte GPU Apple8) que mantiene aproximadamente el 29 % de los expertos en memoria y lee el resto del SSD, alcanzando 24-29 tokens/s en modo exacto y 27-43 tokens/s en modo `--fast`, con KL divergencia frente a Q8_0 de 0,033 a 0,065 nats por token segun idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 3B (indicado en el nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (gate/up experts), Q5_K (down experts), Q8_0 (resto de tensores y tabla n-gram PLE) |
| Idiomas soportados | no disponible (la model card incluye evaluaciones en ru, en y codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos nativos de llama.cpp, sin imatrix ni GPTQ) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 56,4B parametros totales y aproximadamente 3B activos por token. La cuantizacion de AntonBaron conserva los expertos enrutados de las capas feed-forward en precision reducida (IQ4_XS en `ffn_gate_exps` y `ffn_up_exps`, Q5_K en `ffn_down_exps`) mientras mantiene en Q8_0 todos los demas tensores, incluida la tabla n-gram PLE, copiada byte a byte del GGUF Q8_0 de unsloth. No se usa datos de calibracion (sin imatrix, sin GPTQ) ni rotacion Hadamard: la version rotada H128-M2 ofrecia una KL divergencia casi identica (0,064 vs 0,065 en ruso, 0,033 en codigo), por lo que se descarto.

La innovacion principal no esta en el entrenamiento sino en el esquema de despliegue: el repositorio incluye una aplicacion (`app/`, modificada a partir de Splash 1.9.2, Apache-2.0, con el soporte GPU Apple8 del PR #767) que sirve una pagina de chat y una API compatible con OpenAI en `http://127.0.0.1:8000`. El motor mantiene en memoria alrededor del 29 % de los expertos y lee el resto desde el SSD; en modo exacto se usan todos los expertos a los que enruta cada token, y en modo `--fast` los tokens draft esperan solo a sus dos expertos mas pesados. Datos de entrenamiento del modelo base: no disponibles.

## Capacidades

- Generacion de texto conversacional (pipeline y datasets etiquetados como conversacionales; la aplicacion incluida expone chat y API OpenAI-compatible).
- Inferencia MoE con enrutado de expertos por token, en modo exacto o aproximado (`--fast`).
- Evaluacion verificada en ruso, ingles y codigo mediante perplejidad y KL divergencia frente a los logits del Q8_0.
- Ejecucion local en Macs de 16 GB con streaming de expertos desde SSD.
- Soporte de API compatible con OpenAI (`http://127.0.0.1:8000`) para integracion programatica.
- Capacidades de tool calling, agentes, razonamiento, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un Mac de 16 GB: el instalador `install.sh` y el comando `qwen4` descargan el modelo y levantan un chat web con API OpenAI-compatible sin compilacion manual ni permisos de administrador.
- Desarrollo de aplicaciones con punto de conexion local: la API en `http://127.0.0.1:8000` permite sustituir llamadas a servicios en la nube en prototipos y herramientas internas que corran en un Mac.
- Evaluacion de cuantizaciones sin calibracion: util como referencia reproducible para medir el coste en calidad (perplejidad +1,0 % en ruso, +0,7 % en ingles y codigo frente a Q8_0) de recetas calibration-free.
- Investigacion sobre offloading SSD-memoria en MoE: el reparto 29 % en memoria / 71 % en SSD y los datos de throughput (24-29 tok/s exacto, 27-43 tok/s con `--fast`) sirven para estudiar arquitecturas de streaming de expertos.
- Generacion y analisis de codigo en local: la evaluacion en codigo muestra una KL divergencia de 0,033 nats/token frente al Q8_0, la mas baja de las tres lenguas medidas, lo que sugiere degradacion minima en codigo.
- Entornos con requisitos de privacidad o sin conectividad: al ejecutarse totalmente en local con pesos Apache-2.0, el modelo es apto para procesar texto que no puede salir de la maquina, con la salvedad de que solo es texto y la model card indica que no se ha medido en un Mac de 16 GB real.

## Benchmarks y rendimiento

Metricas publicadas en la model card (`llama-perplexity -c 512 --chunks 40`, KL divergencia en nats por token frente a los logits del Q8_0):

| Metrica | Este archivo | H128-M2 (rotado, misma receta) | unsloth UD-Q4_K_XL (imatrix, 24,7 GB) |
|---|---|---|---|
| KL divergencia, ruso | 0,065 | 0,064 | 0,059 |
| KL divergencia, ingles | 0,053 | no disponible | no disponible |
| KL divergencia, codigo | 0,033 | 0,033 | 0,023 |
| Perplejidad frente a Q8_0 | +1,0 % (ru), +0,7 % (en), +0,7 % (codigo) | no disponible | no disponible |

Rendimiento de generacion medido en una simulacion (M5 Max limitado a un M2 Pro: SSD de 5 GB/s, tiempo GPU extra por capa, 11,1 GB de modelo): 24-29 tokens/s en modo exacto, 27-43 tokens/s con `--fast`, y 25-41 tokens/s si se eleva el limite de memoria cableada de la GPU (`sudo sysctl iogpu.wired_limit_mb=13312`). No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card advierte de que no se ha medido todavia en un Mac de 16 GB real.

## Requisitos de hardware

- VRAM/memoria unificada: disenado para 16 GB de memoria unificada en Apple Silicon; la parte principal ocupa 22,4 GB y la tabla n-gram 21,8 GB, por lo que la mayor parte se lee desde el SSD.
- GPU: Apple Silicon M1/M2 en adelante con GPU Apple8, macOS 26.4+; la simulacion realizada usa un M5 Max artificialmente ralentizado.
- Almacenamiento: descarga de 45 GB en el primer arranque; el rendimiento depende principalmente de la velocidad del SSD (5 GB/s en la simulacion).
- Cabe en GPU consumer: si, en Macs con Apple Silicon; no hay datos para GPUs NVIDIA/AMD en esta informacion.
- Despliegue: aplicacion empaquetada `qwen4` (basada en Splash 1.9.2 modificado, con API OpenAI-compatible en localhost:8000); los tags incluyen `llama.cpp` y `gguf`, pero no se documenta compatibilidad concreta con vLLM, Ollama ni TGI.
- Latencia y throughput: 24-29 tok/s exacto y 27-43 tok/s con `--fast` en la simulacion; nota de la model card de que no se ha medido en un 16 GB real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este archivo (AntonBaron, 16GB-Mac) | 56,4B totales / 3B activos | no disponible | GGUF (IQ4_XS/Q5_K/Q8_0) | Apache-2.0 | Calibration-free, sin rotacion; KL 0,065/0,053/0,033 (ru/en/codigo) |
| AntonBaron H128-M2-GGUF | mismos que el base | no disponible | GGUF | Apache-2.0 | Misma receta con rotacion Hadamard; KL 0,064 (ru), 0,033 (codigo) |
| unsloth UD-Q4_K_XL (Qwen4-35B-A3B) | mismos que el base | no disponible | GGUF (imatrix) | Apache-2.0 | 24,7 GB; KL 0,059 (ru), 0,023 (codigo) |
| unsloth Q8_0 (Qwen4-35B-A3B) | mismos que el base | no disponible | GGUF Q8_0 | Apache-2.0 | Referencia de los logits usados para la KL; fuente de todos los tensores no-expertos |

## Limitaciones y advertencias

- Solo texto: la model card indica explicitamente "Text only"; cualquier capacidad multimodal no esta soportada.
- No se ha probado en un Mac de 16 GB real; todas las cifras de rendimiento provienen de una simulacion.
- El rendimiento depende criticamente del SSD y de macOS (26.4+); con menos memoria cableada disponible entran menos expertos en RAM.
- El modo `--fast` sacrifica precision al esperar solo a los dos expertos mas pesados por token.
- Degradacion medible frente a Q8_0: +1,0 % de perplejidad en ruso y +0,7 % en ingles y codigo; frente a la cuantizacion con imatrix de unsloth, la KL es peor en ruso (0,065 vs 0,059) y codigo (0,033 vs 0,023).
- Requiere 45 GB de disco para la descarga; la tabla n-gram (21,8 GB) se lee desde SSD, lo que puede penalizar el rendimiento con almacenamiento lento.
- El ajuste `sudo sysctl iogpu.wired_limit_mb=13312` requiere permisos de administrador, aplica hasta reiniciar y reduce la memoria disponible para macOS.
- Licencia Apache-2.0 permite uso comercial; la aplicacion incluida deriva de Splash 1.9.2 (Apache-2.0) con el parche de PR #767, cuyo uso debe verificarse conforme a los terminos de dicha licencia.
- Sin datos sobre sesgos, riesgo de alucinacion, idiomas oficialmente soportados ni contexto maximo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AntonBaron/Qwen4-35B-A3B-16GB-Mac-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion Q8_0 de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante H128-M2: https://huggingface.co/AntonBaron/Qwen4-35B-A3B-H128-M2-GGUF
- Splash (motor base): https://github.com/incoai/splash
- Instalador: https://huggingface.co/AntonBaron/Qwen4-35B-A3B-16GB-Mac-GGUF/resolve/main/app/install.sh
