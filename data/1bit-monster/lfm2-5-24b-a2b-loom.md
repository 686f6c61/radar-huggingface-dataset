# 1bit-MONSTER/lfm2.5-24b-a2b-loom

## Resumen

`1bit-MONSTER/lfm2.5-24b-a2b-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) que envuelve el checkpoint GGUF `LFM2.5-24B-A2B-UD-Q4_K_XL.gguf` del repositorio `unsloth/LFM2.5-24B-A2B-GGUF`, derivado del modelo LFM2.5-24B-A2B de LiquidAI. No es un modelo nuevo ni un fine-tune: es una distribucion optimizada para servir el GGUF sin modificar sobre GPU integrada AMD Radeon 8060S del sistema Ryzen AI Max+ 395 ("Strix Halo").

El problema que aborda es el despliegue local de un modelo de ~24.000 millones de parametros totales con ~2.000 millones activos (arquitectura MoE) en hardware de memoria unificada, mediante el runtime `loom-serve` de HRX/ROCm. El autor publica mediciones propias frente a llama.cpp ROCm: +5 % en decodificacion con prompt corto (100,7 frente a 95,7 tok/s), +15 % con contexto de 2k (99,2 frente a 85,9 tok/s), +8 % con 32k (74,7 frente a 69,2 tok/s) y mejoras de prefill de entre +32 % y +68 %.

Su relevancia ahora es doble: por un lado, muestra el estado de los runtimes alternativos a llama.cpp sobre Strix Halo; por otro, el autor advierte explicitamente de que la cuantizacion empaquetada (UD-Q4_K_XL) queda por debajo de su umbral de calidad (85,4 % de coincidencia top-1 y KLD medio de 0,0941 frente al GGUF BF16 de referencia), por lo que recomienda usar el GGUF de precision completa si se busca calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del modelo base LFM2.5-24B-A2B; el paquete es un contenedor Loom sobre GGUF |
| Parametros totales | 24B (segun la denominacion del modelo base) |
| Parametros activos | 2B (denominacion A2B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (se miden escenarios de 2k y 32k tokens) |
| Tipos de cuantizacion | UD-Q4_K_XL en el paquete; en el ladder medido aparecen tambien Q8_0, Q3_K_M y BF16 |
| Idiomas soportados | no disponible |
| Licencia | `other` con `license_name: lfm1.0` (LFM 1.0 de LiquidAI) |
| Formato de pesos | GGUF (empaquetado en un paquete Loom con `model.json` y programas `.loom`) |

## Arquitectura y entrenamiento

El artefacto es un paquete Loom generado sobre el checkpoint `LFM2.5-24B-A2B-UD-Q4_K_XL.gguf` de `unsloth/LFM2.5-24B-A2B-GGUF`, sin modificar. El modelo subyacente, LFM2.5-24B-A2B, es un transformer con mezcla de expertos de 24B parametros totales y 2B activos. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La contribucion tecnica del paquete no esta en el entrenamiento, sino en la ejecucion: el runtime `loom-serve` lleva a cabo `--pool_backing=fixed` (reserva fija del pool de memoria) y espera activa en las completaciones de GPU con `completion_spin_ns=4294967295`. Tambien se documenta que en el GGUF no hay cabecera MTP ni drafter para este modelo concreto, por lo que la decodificacion especulativa no esta disponible en ninguna de las dos mediciones comparadas.

Un dato relevante es el propio ladder de calidad medido por el autor con `llama-perplexity --kl-divergence` (fork de llama.cpp `345dbad3c`, solo CPU, `-ngl 0 -t 4`, 16 ventanas de 512 tokens de `wikitext-2-raw`): el BF16 de referencia (47,96 GB, PPL 18,8096 ± 0,98342) sirve de logits de referencia; Q8_0 (25,49 GB) obtiene KLD 0,0405 y 90,25 ± 0,47 % de mismo top-1; el UD-Q4_K_XL del paquete (14,88 GB) obtiene KLD 0,0941 y 85,37 ± 0,55 %; y un Q3_K_M generado localmente (11,46 GB) cae a KLD 0,3487 y 72,25 ± 0,70 %. Ningun fichero del repositorio alcanza el umbral del 95 % fijado por el autor.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions` en el puerto 8080 de `loom-serve`).
- Razonamiento y generacion en modelos MoE con 2B parametros activos y 24B totales.
- Contexto largo: se miden y reportan escenarios de decodificacion y prefill con 2k y 32k tokens.
- Servicio concurrente: se reporta rendimiento agregado con 4 flujos paralelos.
- Capacidades de codigo, matematicas, tool calling, function calling, agentes, capacidades multilingues, modo thinking, vision o audio: no disponibles en la informacion proporcionada.
- No hay decodificacion especulativa habilitada (el GGUF no incluye cabeza MTP ni drafter para este modelo).

## Casos de uso

- Inferencia local en equipos con Ryzen AI Max+ 395 (Strix Halo): el paquete esta generado y medido para esa GPU integrada, de modo que un desarrollador puede servir el modelo sin GPU discreta dedicada, con 14,88 GB de fichero y memoria unificada del sistema.
- Asistente de chat conversacional autohospedado: `loom-serve` expone un endpoint compatible con la API de OpenAI, por lo que se puede conectar directamente a clientes existentes sin adaptar codigo de aplicacion.
- Procesamiento de documentos de hasta 32k tokens: los datos de prefill (2.897,4 tok/s con 32k en Loom frente a 1.720,5 tok/s de llama.cpp) son el escenario donde el paquete muestra mayor ventaja, adecuado para resumen y extraccion de informacion sobre documentos extensos.
- Evaluacion comparativa de runtimes: el paquete incluye una metodologia reproducible (mismo GGUF, misma maquina, misma sesion, mismos prompts) que sirve como referencia para medir el rendimiento de Loom frente a llama.cpp ROCm en hardware Strix Halo.
- Entornos de desarrollo y pruebas de modelos MoE: dado su caracter de artefacto de investigacion con 191 descargas, es util para experimentar con cuantizaciones de un MoE de 24B/2B y para comparar el ladder de calidad (KLD y mismo top-1) frente a BF16.
- Servicio multi-cliente pequeño: los 4 flujos en paralelo (216,5 tok/s agregados en Loom frente a 157,5 en llama.cpp) permiten atender un grupo reducido de usuarios concurrentes en un solo nodo.
- Rigurosidad de calidad en prototipos: el aviso explicito del autor sobre el 85,37 % de coincidencia top-1 hace que este paquete solo sea recomendable en prototipos o tareas tolerantes a degradacion, no en produccion sensible a fidelidad; para produccion, el propio autor remite al GGUF en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos publicados son mediciones de calidad de cuantizacion y de rendimiento del runtime.

Calidad de cuantizacion frente al BF16 de referencia (16 ventanas x 512 tokens de wikitext-2-raw, CPU, `llama-perplexity --kl-divergence`):

| Fichero | Tamano | KLD medio vs BF16 | Mismo top-1 |
|---|---|---|---|
| `LFM2.5-24B-A2B-BF16.gguf` (referencia) | 47,96 GB | 0,0000 | 100,00 % (frente a sus propios logits) |
| `LFM2.5-24B-A2B-Q8_0.gguf` | 25,49 GB | 0,0405 | 90,25 ± 0,47 % (bajo el umbral del 95 %) |
| `LFM2.5-24B-A2B-UD-Q4_K_XL.gguf` (paquete) | 14,88 GB | 0,0941 | 85,37 ± 0,55 % (bajo el umbral del 95 %) |
| `LFM2.5-24B-A2B-local-Q3_K_M.gguf` (vecino inferior) | 11,46 GB | 0,3487 | 72,25 ± 0,70 % (bajo el umbral del 95 %) |

Rendimiento Loom frente a llama.cpp ROCm (AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04, mismo GGUF y mismos prompts):

| Metrica | llama.cpp | Loom | Margen | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 95,7 | 100,7 | +5 % | 132,2 | 76 % |
| Decode tok/s, contexto 2k | 85,9 | 99,2 | +15 % | 129,2 | 77 % |
| Decode tok/s, contexto 32k | 69,2 | 74,7 | +8 % | 95,8 | 78 % |
| Prefill tok/s, documento 1k | 2.290,6 | 3.015,2 | +32 % | 9.896,2 | 30 % |
| Prefill tok/s, documento 2k | 2.155,7 | 3.284,0 | +52 % | 9.805,4 | 33 % |
| Prefill tok/s, documento 8k | 2.248,0 | 3.406,9 | +52 % | 9.294,1 | 37 % |
| Prefill tok/s, documento 16k | 1.999,9 | 3.277,5 | +64 % | 8.689,9 | 38 % |
| Prefill tok/s, documento 32k | 1.720,5 | 2.897,4 | +68 % | 7.690,0 | 38 % |
| 4 flujos, decode agregado tok/s | 157,5 | 216,5 | +37 % | 523,2 | 41 % |
| Decodificacion especulativa | n/a | n/a | n/a | n/a | n/a |

Metodologia declarada: valores medianos de una sesion (4 flujos: mediana de 1); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajustes en ninguno de los dos motores; sin drafting en ninguna fila; los argumentos del servidor llama.cpp ROCm no se registraron; un margen dentro de +-3 % se considera empate.

## Requisitos de hardware

- VRAM/memoria: 14,88 GB para el fichero UD-Q4_K_XL del paquete; 47,96 GB para el BF16 de referencia; 25,49 GB para Q8_0 y 11,46 GB para Q3_K_M. La medicion se hizo en memoria unificada de un AMD Ryzen AI Max+ 395 con Radeon 8060S, no en una GPU discreta con VRAM dedicada.
- GPU objetivo del paquete: AMD Radeon 8060S (integrada, arquitectura Strix Halo) mediante ROCm/HRX.
- Otras GPU (A100, H100, RTX 4090): no se reportan datos para este paquete; el autor solo midio en la Radeon 8060S.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve` (bandera `--device=amdgpu://`, `--pool_backing=fixed`); la comparativa se hace contra llama.cpp ROCm. No se documentan vLLM, Ollama ni TGI para este paquete.
- Throughput medido (Loom): 100,7 tok/s en decode corto, 99,2 tok/s a 2k, 74,7 tok/s a 32k; prefill de 3.015,2 a 3.406,9 tok/s entre 1k y 8k y 2.897,4 tok/s a 32k; 216,5 tok/s agregados con 4 flujos.
- Latencia: no se proporciona latencia por peticion (p. ej. time-to-first-token); solo tok/s.

## Comparativa con modelos similares

Comparativa entre variantes del mismo modelo base y motor de ejecucion:

| Elemento | Parametros | Contexto | Calidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, UD-Q4_K_XL) | 24B totales / 2B activos | 2k y 32k medidos; maximo no disponible | KLD 0,0941; 85,37 % top-1 | lfm1.0 | Hugging Face, via `loom-fetch` |
| `LFM2.5-24B-A2B-Q8_0.gguf` | 24B totales / 2B activos | no disponible | KLD 0,0405; 90,25 % top-1 | lfm1.0 | Repo `unsloth/LFM2.5-24B-A2B-GGUF` |
| `LFM2.5-24B-A2B-BF16.gguf` (referencia) | 24B totales / 2B activos | no disponible | 100 % (referencia) | lfm1.0 | Repo `unsloth/LFM2.5-24B-A2B-GGUF` |
| llama.cpp ROCm sirviendo el mismo GGUF UD-Q4_K_XL | 24B totales / 2B activos | 2k y 32k medidos | Mismo fichero GGUF | lfm1.0 | Motor alternativo |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otros autores del mismo tamano o de la misma tarea.

## Limitaciones y advertencias

- El propio autor marca el paquete como "below our quality bar": el UD-Q4_K_XL mide 85,37 % de mismo top-1 y KLD medio de 0,0941 frente al BF16, lejos de su umbral del 95 %. Ningun fichero del repositorio base alcanza ese umbral (el mejor, Q8_0, llega al 90,25 %).
- Recomendacion explicita del autor para tareas de calidad: usar el GGUF en precision completa (BF16, 47,96 GB).
- Licencia `lfm1.0` (etiquetada como `other`): no se detallan en la informacion disponible las condiciones para uso comercial; hay que revisar el texto de la licencia LFM 1.0 antes de desplegar en produccion.
- Requiere el runtime `hrx-loom` en version 0.3.0 y GPU AMD con ROCm; no hay datos de funcionamiento en CUDA ni en Apple Silicon.
- Las mediciones de rendimiento provienen de una unica sesion y una unica maquina (mediana de 1), sin barrido de ajustes y con los argumentos de llama.cpp ROCm sin registrar; deben tratarse como orientativas.
- La decodificacion especulativa no esta disponible (sin cabeza MTP en el GGUF ni drafter para este modelo).
- No se han publicado resultados de benchmarks academicos del modelo, ni informacion sobre sesgos, idiomas soportados o riesgo de alucinacion.
- El numero de descargas (191) y de likes (0) indica un uso muy limitado y poco contraste de la comunidad.
- El paquete no modifica el checkpoint; cualquier limitacion del modelo LFM2.5-24B-A2B en cuanto a idiomas, contexto maximo o alucinacion aplica igualmente.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/1bit-MONSTER/lfm2.5-24b-a2b-loom
- Repositorio del GGUF base: https://huggingface.co/unsloth/LFM2.5-24B-A2B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
