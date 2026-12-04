# kabcnd/Kenzan-Inkling2-26B-HexaCore-GGUF

## Resumen

Kenzan-Inkling2-26B-HexaCore es una cuantizacion hibrida quirurgica del modelo base `thinkingmachines/Inkling-2-Mini`, un MoE de 26,07B parametros totales. El autor, kabcnd, distribuye el resultado en formato GGUF con el objetivo explicito de que quepa en un Mac con 16 GB de memoria unificada sin recurrir a swap, comprimiendo el modelo original de 52 GB hasta 9,70 GiB.

El modelo base es un transformer MoE con 24 capas fisicas que se despliegan en 48 capas logicas mediante tres pasadas recursivas sobre un nucleo de 12 capas, con 128 expertos por capa y enrutamiento Top-8 con activacion sigmoide. La build HexaCore combina un backbone en alta precision (Q8_0, F16, F32) con expertos ternarios de 1,58 bits (Q2_0) y una rejilla de seis capas ancla en Q4_0, estabilizada mediante rotaciones Hadamard FWHT-128.

La relevancia actual reside en la tecnica de cuantizacion: demuestra que un MoE de 26B puede ejecutarse en hardware de consumo Apple Silicon con velocidades de 18,8 a 24,2 tokens por segundo, a costa de requerir un runtime parcheado de llama.cpp que no existe en el upstream. Es un artefacto experimental orientado a entusiastas con hardware especifico, no un modelo de proposito general listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo recursivo (24 capas fisicas, 48 capas logicas, 3 pasadas) |
| Parametros totales | 26,07B |
| Parametros activos | Top-8 de 128 expertos por capa (no disponible el conteo exacto de activos) |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa `-c 2048`) |
| Tipos de cuantizacion | Q2_0 (ternaria, 1,58 bits), Q4_0, Q8_0, F16, F32 (mezcla por componente) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 9,70 GiB) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 128 expertos por capa y enrutamiento Top-8 con funcion de activacion sigmoide. La innovacion estructural es el bucle recursivo: un nucleo de 12 capas se recorre tres veces, generando 48 capas logicas efectivas a partir de 24 capas fisicas. Ademas incorpora convoluciones cortas recurrentes (`sconv`), sesgos de posicion relativa, attention sinks y compuertas de mensaje entre pasadas, elementos que rompen la compatibilidad con llama.cpp estandar.

El proceso de cuantizacion del autor, denominado HexaCore, no es uniforme. Los embeddings, RMSNorms, proyecciones de atencion, convoluciones cortas y sesgos permanecen en Q8_0, F16 o F32. Las capas prelude (0-5), las capas impares del nucleo (7, 9, 11, 13, 15, 17) y las capas coda (18-23) usan expertos ternarios Q2_0 destilados con alineacion KL de divergencia en una etapa 2B (LoRA esqueleto con r=16 fusionado). Las seis capas pares del nucleo (6, 8, 10, 12, 14, 16) se anclan en Q4_0 partiendo directamente de los pesos NVFP4 originales, con de-intercalado `Interleave(dim=1)`, para evitar deriva de fase a lo largo de las tres pasadas. La estabilizacion de fase se realiza con rotaciones Hadamard FWHT-128 y escalado AWQ (`inv_s_gu`). No se documentan en la informacion disponible el volumen de tokens de entrenamiento ni si el modelo base paso por RLHF o DPO.

## Capacidades

- Generacion de texto en ingles: el unico idioma declarado es `en`.
- Razonamiento de multiples pasos: la arquitectura de tres pasadas esta disenada explicitamente para descomponer hipotesis (pasada 1), refinarlas (pasada 2) y proyectarlas de forma ortogonal (pasada 3).
- Generacion de codigo: la model card reporta una metrica conjunta "Code+Prose PPL" evaluada sobre 256 tokens, lo que indica cobertura de codigo ademas de prosa.
- Enrutamiento adaptativo por token: el runtime parcheado permite alternar entre el esquema completo `[0,1,2]` y el esquema abreviado `[0,2]` segun el margen de logits del token anterior, con proteccion de los tres primeros tokens generados.
- Modo de estiramiento conformal: la variable `INKLING2_STRETCH=1` habilita un cuarto recorrido `[0,1,1,2]` en tokens dificiles.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de 16 GB: el escenario de diseno principal. El modelo cabe en 9,70 GiB de memoria unificada y ejecuta sin swap en un Mac mini M6 de 16 GB, lo que permite tener un MoE de 26B funcionando en un equipo de gama consumer.
- Prototipado de agentes con razonamiento iterativo: las tres pasadas recursivas y el controlador de fase adaptativo permiten experimentar con esquemas de refinamiento por token, ajustando el equilibrio entre calidad y velocidad mediante variables de entorno.
- Servidor HTTP local de bajo consumo: el binario `llama-server` parcheado expone el modelo en `127.0.0.1:11435` con una sola instancia (`-np 1`), adecuado para asistentes personales o herramientas de escritorio que no requieran concurrencia.
- Evaluacion de tecnicas de cuantizacion ternaria: el repositorio sirve como referencia practica de destilacion KL, rotaciones Hadamard y anclaje selectivo de capas en Q4_0, util para investigadores que estudien compresion de MoE.
- Generacion de codigo y prosa en local: la metrica Code+Prose PPL (5,2664 en esta build) permite usar el modelo para autocompletado y redaccion en ingles dentro de un entorno sin conexion.
- Investigacion sobre enrutamiento adaptativo: las variables `INKLING2_ADAPTIVE_MARGIN` y `INKLING2_GUARD_TOKENS` permiten estudiar el impacto del margen de logits en la calidad de generacion, comparando los esquemas `[0,1,2]`, `[0,2]` y `[0,1,1,2]`.

## Benchmarks y rendimiento

Resultados reportados por el autor en un Apple Mac mini M6 con 16 GB de memoria unificada:

| Variante | Tamano GGUF | BENCH_12 | Code+Prose PPL (256 tok) | `[0,1,2]` pp128 / tg64 | Skip-P2 `[0,2]` pp128 / tg64 | Swap en 16 GB |
|---|---|---|---|---|---|---|
| Q2_0-Q8_0 (todo 1,58 bits) | 8,09 GiB | 8/12 (66,7%) | 5,3718 | 300,44 / 19,68 t/s | 406,51 / 26,57 t/s | No |
| HexaCore (pines Q4_0 en 6,8,10,12,14,16) | 9,70 GiB | 9/12 (75,0%) | 5,2664 | 286,06 / 18,80 t/s | 384,35 / 24,21 t/s | No |
| Core 6-17 en Q4_0 (nucleo completo 4 bits) | 11,31 GiB | 11/12 (91,7%) | 5,0233 | 278,17 / 8,18 t/s | 375,13 / 13,07 t/s | Si |

En modo adaptativo (`INKLING2_ADAPTIVE=1`, margen 1,1, 3 tokens de guarda), BENCH_12 se completo en 18,75 s, equivalente a 15,36 t/s de extremo a extremo por HTTP incluyendo el prefill. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 9,70 GiB para el archivo GGUF; el autor verifica ausencia de swap en 16 GB de memoria unificada.
- GPU objetivo: Apple Silicon con Metal (validado en Mac mini M6 de 16 GB). No hay datos de funcionamiento en GPU NVIDIA o AMD.
- GPU consumer: el modelo no esta pensado para GPUs discretas; la build se distribuye exclusivamente como binario macOS ARM64.
- Runtime obligatorio: llama.cpp parcheado incluido en `bin/llama-inkling2-metal-macos-arm64.tar.gz`. El llama.cpp upstream no puede cargar estos GGUF por la arquitectura `inkling2`, el estado recurrente `sconv`, los sesgos de distancia relativa, los attention sinks y las rotaciones FWHT-128.
- Throughput medido: 18,80 t/s en generacion con las tres pasadas, 24,21 t/s con Skip-P2, y 15,36 t/s extremo a extremo por HTTP en modo adaptativo.
- Prefill medido: 286,06 t/s con `[0,1,2]` y 384,35 t/s con `[0,2]` sobre `pp128`.
- Contexto de lanzamiento recomendado: `-c 2048` con `-ngl 99 -np 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Inkling2-26B-HexaCore | 26,07B (MoE, Top-8/128) | no disponible | GGUF mixto Q2_0/Q4_0/Q8_0 | Apache 2.0 | Solo Apple Silicon con runtime parcheado |
| Inkling-2-Mini (base) | 26,07B (MoE, Top-8/128) | no disponible | Pesos originales NVFP4 | no disponible | Repositorio original en Hugging Face |
| Variante Q2_0-Q8_0 del mismo autor | 26,07B (MoE) | no disponible | Todo ternario 1,58 bits | Apache 2.0 | GGUF de 8,09 GiB, mismo runtime |
| Variante Core 6-17 Q4_0 | 26,07B (MoE) | no disponible | Nucleo completo 4 bits | Apache 2.0 | GGUF de 11,31 GiB, requiere swap en 16 GB |

No se dispone de datos de benchmarks estandar para comparar con modelos de otras familias de tamano similar.

## Limitaciones y advertencias

- Dependencia de un runtime no oficial: sin el binario parcheado de macOS ARM64 el modelo no carga. Esto excluye Linux, Windows y cualquier despliegue con vLLM, Ollama o TGI estandar.
- Plataforma unica: solo validado en Apple Silicon con Metal; no hay evidencia de funcionamiento en otras GPUs.
- Idioma: unicamente ingles declarado, sin soporte multilingue documentado.
- Perdida de calidad medible: la build HexaCore obtiene 9/12 en BENCH_12 frente a 11/12 de la variante con nucleo completo en Q4_0, y su perplejidad (5,2664) es peor que la de esa variante (5,0233).
- Contexto limitado en la practica: el ejemplo de lanzamiento fija `-c 2048`; no se documenta la ventana maxima real del modelo base.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, con un tamano de repo de 0,0 GB que sugiere que los pesos pueden no estar efectivamente subidos.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser una cuantizacion agresiva de un modelo base sin documentacion de alineacion, se recomienda validacion manual antes de cualquier uso.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de binarios parcheados sin soporte oficial traslada el riesgo de mantenimiento al usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Inkling2-26B-HexaCore-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Prism ML (inspiracion en cuantizacion ternaria): https://huggingface.co/prism-ml
- Donaciones del autor: https://ko-fi.com/kabcpc
