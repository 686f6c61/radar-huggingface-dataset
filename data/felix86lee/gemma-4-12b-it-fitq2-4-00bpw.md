# felix86lee/Gemma-4-12B-it-FITQ2-4.00bpw

## Resumen

Gemma-4-12B-it-FITQ2-4.00bpw es una cuantizacion de `google/gemma-4-12B-it` publicada por el usuario felix86lee, disenada exclusivamente para el motor de inferencia Hyangdan (`HD_SM86`) sobre GPUs NVIDIA de arquitectura SM86, en concreto la RTX 3090 de 12 GB. El paquete incluye el modelo principal cuantizado con el metodo FITQ 2.0 en modo FULL a una media de 4.00 bits por peso y un borrador MTP (multi-token prediction) derivado de `google/gemma-4-12B-it-assistant` que permite decodificacion especulativa sin consumo adicional de KV cache.

El objetivo es mantener residente una ventana de contexto de 256K tokens (262.144) en una unica RTX 3090, ocupando 9,46 GiB de VRAM con un tiempo de arranque de 5,08 s. El autor reporta una degradacion de perplejidad del +3,09% frente a BF16, un 90,78% de coincidencia Top-1 y una aceleracion con MTP que situa el throughput entre 175 y 337 tok/s segun la tarea, frente a unos 96 tok/s en modo autorregresivo puro.

Es relevante porque combina tres piezas poco habituales: una cuantizacion mixta de 8 bits en embeddings y head con 3,757 bpw en MLP, decodificacion especulativa integrada con el borrador oficial de Google y soporte declarado de contexto largo (NIAH 32K con 3/3 aciertos) en hardware de consumo. La contrapartida es la dependencia total del motor HD_SM86, que no es un runtime generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4) con head MTP y drafter de decodificacion especulativa |
| Parametros totales | 3.392.465.872 segun metadatos del Hub (el nombre del repo indica 12B; discrepancia no resuelta) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K), `max_ctx=262144` |
| Tipos de cuantizacion | FITQ 2.0 FULL, media 4.00 bpw; atencion 4,874 bpw, MLP 3,757 bpw, embedding 8,0 bpw, head 8,0 bpw; drafter en `fq4` |
| Idiomas soportados | No disponibles (el autor reporta evaluaciones en coreano e ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `hd_sm86`, tag `gemma4_unified`); repo de 10,1 GB |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, un transformer de la familia Gemma 4 en version instruida. Sobre esa base, el autor aplica FITQ 2.0 en modo FULL, descrito como cuantizacion post-entrenamiento con Fisher completo, `H_out` DP completo, 1 haz de busqueda y una fase de "heal" de 60 pasos. La configuracion usa `exact_trunk=0` y `plain8_trunk=1`, con precision de 8 bits en embeddings y head y precision mixta en el tronco, lo que da un total de 6,998 GiB para los pesos. No se documentan datos de preentrenamiento, numero de tokens, composicion del dataset ni si el modelo base recibio RLHF o DPO; esa informacion corresponde a la model card de Google, no a esta cuantizacion.

El componente diferencial es el drafter MTP incluido en `drafter/` (212,9 MB, 212.926.464 bytes, SHA-256 `9e75ef681beb7acb2f7eb77927f72891d444809239bf06f39f142585f65f3338`), derivado de `google/gemma-4-12B-it-assistant` y cuantizado con FITQ 2.0 `fq4` (B128, 23 capas `fq4` y 25 exactas, `K=4` por defecto). El borrador no anade coste de KV cache y el autor reporta que la salida en modo MTP coincide en un 100% de IDs con la generacion autorregresiva, es decir, la aceleracion es sin perdida de fidelidad en la trayectoria de tokens.

## Capacidades

- Generacion de texto y razonamiento en modo "Thinking ON", con mediciones especificas en categorias de math, reasoning, json, pattern, code, random, prose y literature.
- Generacion de codigo, con throughput medido de 313 tok/s en prompts cortos de codigo (337 tok/s con K=6).
- Soporte de tool calling / function calling: el autor reporta 4/4 llamadas correctas con 0 defectos.
- Razonamiento de multiples pasos y modo de pensamiento activable.
- Contexto largo de hasta 256K tokens con recuperacion verificada en NIAH 32K (3/3 PASS).
- Decodificacion especulativa integrada mediante drafter MTP con `K` configurable.
- Capacidades multilingues: no detalladas; solo hay evidencia de evaluaciones en coreano e ingles.

## Casos de uso

- Atencion al cliente con historial extenso: el modelo mantiene residentes 262.144 tokens en 9,46 GiB, de modo que se puede cargar un historial conversacional completo mas documentacion de producto sin truncar, con throughput sostenido superior a 200 tok/s en modo MTP.
- Programacion asistida en IDE o CLI: con 253,66 tok/s en tareas de codigo y 313,13 tok/s en prompts cortos, la latencia percibida es compatible con autocompletado interactivo sobre una unica RTX 3090.
- Automatizacion de agentes con herramientas: el soporte de tool calling con 4/4 de exito y el modo con razonamiento habilitado permiten pipelines de varios saltos donde el modelo encadena busquedas, ejecuciones y llamadas a API.
- Analisis de repositorios o documentos largos en local: los 256K de contexto y el prefill frio sostenido (5.847 tok/s a 256K, -1,11% desde 32K) hacen viable procesar ficheros completos o contratos extensos en una estacion de trabajo.
- Generacion estructurada de JSON: los 261,94 tok/s medidos en la categoria json indican que la salida estructurada para relleno de formularios o extraccion de datos es uno de los modos mas eficientes del modelo.
- Investigacion reproductible de cuantizacion: el paquete publica metricas de calidad detalladas (PPL, KL, RevKL, Top-1) frente a BF16, lo que permite auditar el coste de una cuantizacion de 4,00 bpw frente al modelo de referencia.
- Inferencia offline en puesto de trabajo sin nube: al invocar `ds-server --model-path <model_dir> --drafter-path <model_dir>/drafter`, todo el stack corre en una RTX 3090 de 12 GB con 5,08 s de arranque, adecuado para escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 match frente a referencia | 90,78% |
| HC flip | 0,806% |
| Perplejidad | 15,318 frente a 14,859 en BF16 (+3,09%) |
| KL mean | 0,15663 (p99 2,7731) |
| RevKL | 0,15390 |
| VRAM a 256K | 9,46 GiB (9.690 MiB) |
| Tiempo de arranque | 5,08 s |
| Autorregresivo (baseline) | 95,7 a 96,2 tok/s |
| MTP prompt corto | code 313,13 (K=6: 337,17); ko_qa 196,95; ko_prose 175,82 tok/s |
| SpeedBench (Thinking ON) | math 305,81; reasoning 270,86; json 261,94; pattern 253,94; code 253,66; random 241,96; prose 226,20; literature 209,68 tok/s |
| Hard 131K | 248,09 tok/s |
| Prefill frio 4K a 256K | 6.240 -> 5.912 -> 5.848 -> 5.847 tok/s (32K a 256K: -1,11%) |
| Generacion continua 0 a 4.096 | 349,27 tok/s (caida -3,97%) |
| Frontera 4K a 256K, bloque de 512 | round_ms +3,83% (163,43 tok/s) |
| NIAH 32K | 3/3 PASS |
| Tool use | 4/4, 0 defectos |
| Coincidencia de IDs AR == MTP | 100% |

No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de SpeedBench son mediciones de throughput del propio autor, no puntuaciones de calidad.

## Requisitos de hardware

- VRAM: 9,46 GiB (9.690 MiB) para el modelo a 256K de contexto; los pesos suman 6,998 GiB y el drafter 212,9 MB (203 MiB) sin KV adicional.
- GPU objetivo: NVIDIA SM86, en concreto RTX 3090 de 12 GB; el tag `sm86` y el nombre del repositorio lo restringen a esa arquitectura.
- No es ejecutable en GPUs AMD, Apple Silicon ni tokens SM distintos de SM86 con el motor indicado.
- Motor de despliegue: exclusivamente `HD_SM86` (repositorio `https://github.com/Felix-lee86/HD_SM86`), mediante `ds-server`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque 5,08 s; prefill frio de 5.847 a 6.240 tok/s segun longitud; decodificacion de 95,7 a 96,2 tok/s en autorregresivo y de 175,82 a 337,17 tok/s con MTP segun tarea y valor de K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-4.00bpw | 12B (3.392.465.872 en metadatos) | 262.144 | FITQ 2.0, 4.00 bpw | PPL 15,318; MTP 176-337 tok/s | No disponible | Hugging Face, motor HD_SM86 |
| google/gemma-4-12B-it (BF16) | 12B | 262.144 en el cuantizado; no confirmado en el original | BF16 | PPL 14,859 | No disponible | Hugging Face |
| Gemma-4-12B-it FITQ en otro bpw | 12B | 262.144 | FITQ 2.0 con otra media de bits | No disponible | No disponible | No confirmado |

No se dispone de datos publicados en la informacion proporcionada para comparar con cuantizaciones GGUF/Q4_K_M, AWQ, GPTQ u otros runtimes de la misma familia. Tampoco hay cifras de modelos comparables de 12B en el material revisado.

## Limitaciones y advertencias

- Dependencia total de un motor propietario: sin `HD_SM86` y `ds-server` los pesos no son utilizables, ya que el formato es la libreria `hd_sm86`/`gemma4_unified` y no GGUF estandar.
- Restriccion de hardware: solo SM86 (RTX 3090); no hay soporte declarado para otras arquitecturas NVIDIA ni para aceleradores no NVIDIA.
- Licencia no disponible en el Hub: no puede asumirse uso comercial sin verificar la licencia del modelo base `google/gemma-4-12B-it` y los terminos del autor.
- Discrepancia de parametros: los metadatos del Hub indican 3.392.465.872 parametros mientras que el nombre del repositorio y la model card hablan de 12B. Conviene verificarlo antes de planificar capacidad de memoria.
- Riesgo de alucinacion inherente a modelos generativos: la cuantizacion a 4,00 bpw agrava la fuga de fidelidad (perplejidad +3,09%, Top-1 90,78%, con un 9,22% de tokens en los que la distribucion de referencia no coincide), especialmente en tareas de precision factual y matematica.
- La mayoria de las metricas de rendimiento (Throughput, SpeedBench, NIAH, tool use) son autoreportadas por el autor, con un unico commit de referencia (`43ef3ce`) y sin evaluacion independiente; el numero de descargas en el momento del registro es 0, lo que indica ausencia de validacion por terceros.
- Contexto largo declarado de 256K, pero la verificacion publicada de recuperacion es NIAH 32K; no hay evidencia reportada de recuperacion fiable a 128K o 256K.
- Idiomas: no se declaran los idiomas soportados; las pruebas detalladas se centran en coreano e ingles, por lo que el comportamiento en castellano no esta verificado.
- El drafter esta vinculado a una version concreta (SHA-256 publicada); sustituirlo sin recalibrar invalidaria las garantias de coincidencia del 100% con la trayectoria autorregresiva.

## Enlaces

- Hugging Face: https://huggingface.co/felix86lee/Gemma-4-12B-it-FITQ2-4.00bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Borrador MTP base: https://huggingface.co/google/gemma-4-12B-it-assistant
- Motor y repositorio publico: https://github.com/Felix-lee86/HD_SM86
