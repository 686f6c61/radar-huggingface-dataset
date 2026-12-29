# 1bit-MONSTER/qwen3.5-27b-loom

## Resumen

qwen3.5-27b-loom es un paquete de despliegue con formato Loom (archivos `.loom` y una tarjeta `model.json`) generado por el usuario 1bit-MONSTER a partir del checkpoint GGUF `Qwen3.5-27B-UD-Q4_K_XL.gguf` del repositorio `unsloth/Qwen3.5-27B-GGUF`. No es un modelo entrenado desde cero, sino un empaquetado optimizado del Qwen3.5-27B en cuantización UD-Q4_K_XL (17,62 GB) preparado para el servidor `loom-serve` sobre hardware AMD, en concreto una APU Ryzen AI Max+ 395 «Strix Halo» con gráficos Radeon 8060S.

El paquete resuelve la necesidad de ejecutar un modelo de 27.000 millones de parámetros en una APU con memoria unificada, aprovechando decodificación especulativa DFlash (profundidad 3) y un pool de memoria fijo. La tarjeta incluye una selección de cuantización medida contra la referencia BF16 (PPL 7,7279 ± 0,31205 en wikitext-2-raw): el UD-Q4_K_XL es la cuantización más pequeña que supera el umbral del 95 % de coincidencia en el token top-1, con un 95,83 ± 0,31 % y una divergencia KL media de 0,0103.

Su relevancia actual radica en que documenta cifras de rendimiento reproducibles frente a llama.cpp ROCm en el mismo equipo: entre un 13 % y un 17 % más de velocidad de decodificación en contexto corto y 2k, y entre un 57 % y un 65 % más de velocidad de prefill en documentos de 1k a 32k tokens. Es, por tanto, una ficha de referencia para quien quiera desplegar Qwen3.5-27B en Strix Halo con un stack alternativo a llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-27B); el paquete Loom no detalla variantes internas |
| Parametros totales | 27.000 millones (segun el nombre del modelo base Qwen3.5-27B); no se indica si es MoE |
| Parametros activos | no disponible |
| Longitud de contexto | al menos 32k tokens (medido en prefill y decodificación con contexto de ~32k); máximo no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (incluida, 17,62 GB); la escalera de referencia incluye BF16 (53,81 GB en 2 shards), Q8_0 (28,60 GB), Q6_K (22,45 GB), Q5_K_M (19,61 GB) y Q3_K_M (13,51 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`); el GGUF subyacente es `Qwen3.5-27B-UD-Q4_K_XL.gguf`, sha256 `13cb6228…` |

## Arquitectura y entrenamiento

El paquete no aporta información sobre la arquitectura interna de Qwen3.5-27B ni sobre su entrenamiento: no se documentan número de tokens, composición del dataset, ni si hubo RLHF o DPO. Lo que sí se detalla es el procedimiento de cuantización y validación: se parte del GGUF BF16 de `unsloth/Qwen3.5-27B-GGUF` en la revisión `3221f178` (sha256 del shard 1: `c834354ad4ddc2054ac400842ea20d8801bd6718f6cda95baeed6796b5e17e4f`) y se mide cada cuantización con `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw.

La regla de selección declarada es explícita: se elige la cuantización más pequeña que supere el 95 % de coincidencia en el token top-1 con al menos un error estándar de margen. UD-Q4_K_XL cumple con 95,83 ± 0,31 % y KLD media de 0,0103, mientras que Q3_K_M cae a 91,98 ± 0,42 % y queda descartada. Como innovación técnica del stack de ejecución, el paquete habilita decodificación especulativa DFlash con profundidad 3 en las filas de un solo flujo; en la fila de 4 flujos concurrentes se desactiva el drafting en ambos motores para que la comparación sea homogénea.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional: la plantilla de chat admite el parámetro `enable_thinking` (desactivado en el ejemplo de la tarjeta); la tarjeta menciona etiquetas think.
- Procesamiento de prompts largos: se han medido prefill con documentos de hasta 32k tokens.
- Servicio concurrente: 4 flujos en paralelo con 45,8 tok/s agregados en decodificación.
- Decodificación especulativa DFlash (profundidad 3) en modo de un solo flujo.
- Compatibilidad con el ecosistema Loom (`loom-fetch`, `loom-serve`) y con dispositivos AMD vía `amdgpu://`.
- Tool calling, function calling, agentes, visión, audio y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sostener conversaciones multi-turno con prompts de hasta 32k tokens, donde el prefill medido de 418,6 tok/s a 32k reduce el coste de inicializar contextos largos en cada sesión.
- Procesamiento de documentos largos en local: con 418,6 tok/s de prefill en documentos de 32k y 19,8 tok/s de decodificación tras ese contexto, es viable resumir o extraer información de informes extensos en una APU sin GPU dedicada.
- Asistente de código en estación de trabajo: un modelo de 27B en cuantización Q4_K_XL con 17,62 GB de pesos encaja en la memoria unificada de un Ryzen AI Max+ 395, permitiendo autocompletado y generación de código sin depender de la nube.
- Servicio de inferencia multiusuario en un solo equipo: la fila de 4 flujos con 45,8 tok/s agregados frente a 38,2 tok/s de llama.cpp ROCm lo hace adecuado para un pequeño equipo de desarrollo que comparta una máquina Strix Halo.
- Evaluación comparativa de stacks de inferencia: el paquete incluye metodología completa (ventanas, sha256, revisiones, carga de la máquina), por lo que sirve como referencia reproducible para comparar Loom frente a llama.cpp en el mismo hardware.
- Despliegue con memoria acotada: el modo `--pool_backing=fixed` reserva el pool de memoria por adelantado, útil en entornos donde la memoria unificada se comparte con el sistema operativo y otros procesos.
- Investigación de cuantización: la escalera BF16 → Q8_0 → Q6_K → Q5_K_M → Q4_K_XL → Q3_K_M con KLD y coincidencia top-1 permite estudiar el impacto de la cuantización en un modelo de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La tarjeta sí publica una escalera de cuantización medida contra la referencia BF16 en wikitext-2-raw:

| Archivo | Tamano | KLD media vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 (referencia, 2 shards) | 53,81 GB | 0,0000 | 100,00 % |
| Q8_0 | 28,60 GB | 0,0017 | 98,82 ± 0,17 % |
| Q6_K | 22,45 GB | 0,0040 | 97,53 ± 0,24 % |
| Q5_K_M | 19,61 GB | 0,0053 | 96,50 ± 0,29 % |
| UD-Q4_K_XL (paquete) | 17,62 GB | 0,0103 | 95,83 ± 0,31 % |
| Q3_K_M | 13,51 GB | 0,0366 | 91,98 ± 0,42 % (por debajo del umbral) |

Y rendimiento de inferencia en AMD Ryzen AI Max+ 395 con Radeon 8060S:

| Metrica | llama.cpp ROCm | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 22,6 | 26,4 | +17 % |
| Decode tok/s, contexto 2k | 21,1 | 23,9 | +13 % |
| Decode tok/s, contexto 32k | 19,6 | 19,8 | +1 % |
| Prefill tok/s, documento 1k | 311,9 | 488,6 | +57 % |
| Prefill tok/s, documento 2k | 302,5 | 498,1 | +65 % |
| Prefill tok/s, documento 8k | 304,6 | 494,3 | +62 % |
| Prefill tok/s, documento 16k | 293,5 | 467,9 | +59 % |
| Prefill tok/s, documento 32k | 265,3 | 418,6 | +58 % |
| 4 flujos, decode agregado tok/s | 38,2 | 45,8 | +20 % |

Nota metodológica del autor: valores medianos de 1 sesión (4 flujos: mediana de 1); Loom medido por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; en las filas de un flujo Loom usa DFlash de profundidad 3 y llama.cpp ROCm no usa drafting. En la fila de porcentaje de roofline, el autor reporta valores superiores al 100 % (hasta 196 %) en decodificación, lo que indica que la roofline de referencia no es un techo estricto para esa métrica.

## Requisitos de hardware

- VRAM/memoria: el GGUF UD-Q4_K_XL ocupa 17,62 GB de pesos; en una APU de memoria unificada ese es el suelo práctico, más el pool de KV y el estado de ejecución. En GPU dedicada hará falta una tarjeta con al menos 24 GB para dejar margen.
- GPU recomendadas: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (única configuración medida). El paquete está generado específicamente para Strix Halo y el dispositivo se declara como `amdgpu://`.
- Cabe en GPU de consumo: sí en APU con memoria unificada de 32 GB o más; para GPU discreta no hay datos medidos, aunque 17,62 GB de pesos permiten evaluar tarjetas de 24 GB.
- Opciones de despliegue: `loom-serve` (motor nativo del paquete) y llama.cpp ROCm como alternativa comparada. vLLM, Ollama y TGI no están mencionados.
- Latencia y throughput: 26,4 tok/s de decodificación en prompt corto, 23,9 tok/s tras 2k y 19,8 tok/s tras 32k; prefill de 488,6 tok/s (1k) a 418,6 tok/s (32k); 45,8 tok/s agregados con 4 flujos.
- Notas de arranque: con el límite por defecto de 8 MiB de memlock hay que lanzar `loom-serve` bajo `systemd-run --user` con `-p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o subir `ulimit -l`. El ajuste `completion_spin_ns=4294967295` activa espera activa en GPU (consume CPU) y es el usado en las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-27b-loom (UD-Q4_K_XL) | 27B | >=32k | 26,4 tok/s decode, 488,6 tok/s prefill (Strix Halo) | Apache 2.0 | Loom + GGUF en HF |
| unsloth/Qwen3.5-27B-GGUF (BF16) | 27B | no disponible | referencia de calidad (KLD 0,0000) | no disponible | GGUF en HF |
| Qwen3.5-27B Q3_K_M | 27B | no disponible | 91,98 % top-1, no apto segun el autor | no disponible | GGUF en HF |
| llama.cpp ROCm + mismo GGUF | 27B | no disponible | 22,6 tok/s decode, 311,9 tok/s prefill | Apache 2.0 (GGUF) | motor open source |

No hay datos publicados para otros modelos de 27B ni para comparaciones de benchmarks de tareas.

## Limitaciones y advertencias

- El paquete no es un modelo propio: reproduce el GGUF de `unsloth/Qwen3.5-27B-GGUF` sin modificar. Cualquier limitación del modelo base (sesgos, idiomas, alucinación) se hereda íntegramente y no está documentada en la tarjeta.
- UD-Q4_K_XL pierde un 4,17 % de coincidencia en el token top-1 respecto a BF16; la tarjeta no documenta el impacto en tareas de razonamiento o código.
- Todos los datos de rendimiento provienen de una única máquina (Ryzen AI Max+ 395), una sola sesión y una mediana de 1 valor por fila: la varianza no está caracterizada salvo el ±3 % declarado como ruido del mismo runner.
- La comparación con llama.cpp no es simétrica: Loom usa DFlash de profundidad 3 y llama.cpp ROCm no usa drafting en las filas de un flujo. Además, los argumentos del servidor de llama.cpp «not recorded», por lo que la comparación no es totalmente reproducible.
- El porcentaje de roofline superior al 100 % en decodificación sugiere que la roofline calculada no refleja el techo real; no debe usarse como cota de rendimiento.
- Los valores de benchmarks de tareas (MMLU, HumanEval, GSM8K) no están disponibles.
- Restricciones de licencia: Apache 2.0 declarada por el empaquetador, pero la licencia y los términos del modelo base Qwen3.5-27B y del GGUF de unsloth no se detallan en la información proporcionada; conviene verificarlos antes de uso comercial.
- Requiere hardware AMD con `amdgpu://` y el stack `hrx-loom[hf]==0.3.0`; con memlock de 8 MiB el arranque falla salvo que se aplique el workaround con `systemd-run` o se eleve `ulimit -l`.
- El modelo es de 27B y 17,62 GB en Q4_K_XL: no cabe en GPU de consumo de 8-16 GB.
- Idiomas soportados no disponibles en la tarjeta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-27b-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF
- Repositorio ROCm hry-system / Loom: https://github.com/ROCm/hrx-system
- Flujo de generación loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
