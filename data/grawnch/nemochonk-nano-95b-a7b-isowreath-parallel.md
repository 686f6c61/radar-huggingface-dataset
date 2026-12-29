# Grawnch/NemoChonk-Nano-95B-A7B-IsoWreath-Parallel

## Resumen

NemoChonk-Nano-95B-A7B-IsoWreath-Parallel es un paquete de borradores (*drafters*) para decodificación especulativa publicado por Grawnch, diseñado para acelerar la inferencia de la familia de modelos MoE NemoChonk-Nano-95B-A7B de Mistral. No es un modelo generativo autónomo: contiene cabezas de predicción paralela enmascarada (*IsoWreath-Parallel*) y un árbol de especulación (`LiteTree-6`) que se acoplan a un modelo objetivo cuantizado (por ejemplo, `3.01bpw-Weave`) para proponer tokens verificados en un solo paso.

El interés actual reside en la eficiencia bajo memoria limitada: el autor reporta hasta 266,8 tok/s en VRAM completa con paridad bit-exacta frente a la inferencia sin especulación, y mejoras del 16,2-16,9 % en tok/s en el régimen de *offload* de 24 GiB. Incluye además un prefetcher de expertos del router (`router_prefetch_head.safetensors`), orientado a arquitecturas Blackwell (SM120) y a cuantizaciones de muy baja precisión (`SWZ4_G32`).

Se trata de un repositorio experimental y muy reciente (creado el 20 de diciembre de 2026), con 63 descargas y sin likes, por lo que su madurez en producción y su ecosistema de soporte están por consolidar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafters especulativos paralelos enmascarados de difusión de bloques (*IsoWreath-Parallel v2/v3*) sobre un transformer MoE objetivo; el drafter raíz tiene 5 capas, `d=2048`, `I=3072` y cuantización `SWZ4_G32` |
| Parametros totales | No disponible como número exacto; el drafter se describe por tamaño en disco: cuerpo activo de 79,0 MiB (`5L Chain`), 119,81 MiB (`LiteTree-6`) y 325 MiB (`8L v3` con `LiteTree-6`); el repo ocupa 2,3 GB |
| Parametros activos | No disponible (se indica como MoE A7B en el nombre, sin cifra explícita en la información) |
| Longitud de contexto | No disponible (no se especifica ventana del modelo objetivo ni del drafter) |
| Tipos de cuantizacion | `SWZ4_G32` (borradores); los pesos objetivos referenciados usan `3.51 bpw` NVFP4 Slip-Knot, `3.01 bpw` QTIP-V3 y `1.74/2.25/3.01 bpw` Weave |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `license: other`) |
| Formato de pesos | `safetensors` (`isowreath_par_swz4.safetensors`, `router_prefetch_head.safetensors`) con `config.json` y directorios de bundle |

## Arquitectura y entrenamiento

El componente central es un *drafter* de decodificación especulativa de una pasada paralela mediante difusión de bloques con máscara (*IsoWreath-Parallel v2*, variante de 5 capas, `d=2048`, `I=3072`, `SWZ4_G32`), complementado con un bloque `Carry-8`, una lista corta de 64K tokens y un `CandidateSelector` de 128 dimensiones que reside en L2 y ocupa 79,0 MiB de cuerpo activo. La variante `v3` aumenta a 8 capas con `d=3072` y alta temperatura de muestreo (*high-tau*), a costa de un bundle de 325 MiB.

Sobre esa base se añade `LiteTree-6`, un árbol de especulación con `tree_nodes=6`, `rank=64` y `hidden=256` que se exporta como bundle limpio de 119,81 MiB (con el selector de 128 MiB eliminado) y se acompaña de un prefetcher de expertos del router de 4,06 MiB (`Mode-1` y `Mode-1.5`, este último con NVFP4 al 71,3 % de recuperación). El modo `litetree_offload_auto` selecciona automáticamente `LiteTree-6` cuando hay *offload* activo y mantiene la cadena `5L Chain-4` en VRAM completa. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Aceleración de decodificación especulativa con paridad bit-exacta (`0.0-ULP`) respecto a la inferencia sin especulación en modo codicioso (5/5 en las pruebas del autor).
- Predicción paralela de bloques enmascarados de un solo paso (*IsoWreath-Parallel*).
- Especulación mediante árbol (`LiteTree-6`) con selección adaptativa según el régimen de memoria.
- Prefetch de expertos del router (`router_prefetch_head.safetensors`) para reducir latencia de acceso a expertos durante *offload*.
- Optimización explícita para GPU Blackwell (SM120) y para cuantizaciones de 1,74 a 3,51 bpw.
- Compatible con un objetivo MoE de tipo Mistral-5 (`NemoChonk-Nano-95B-A7B`).
- No se mencionan capacidades de generación autónoma, visión, audio, tool calling ni razonamiento multilingüe: el artefacto es un módulo de aceleración, no un chat model.

## Casos de uso

- Aceleración de servidores de inferencia LLM: integrando el drafter con `wv-serve >= v2.0.1` sobre un objetivo `NemoChonk-Nano-95B-A7B` cuantizado a 3,01 bpw, el autor reporta 243,30 tok/s de media frente a 191,35 tok/s sin especulación, con paridad greedy bit-exacta.
- Despliegue en GPU de consumo con memoria limitada: en régimen de *offload* a 24 GiB, `LiteTree-6` aporta +16,2 % (T=0,0) y +16,9 % (T=1,0) de rendimiento en tok/s, útil para ejecutar modelos MoE de gran tamaño en equipos con 24 GB de VRAM.
- Configuraciones dual-GPU con DDR4: el bundle se ha probado con 25,3 GiB de VRAM más memoria del sistema y `--turbo-offload`, alcanzando 123,27 tok/s (1,515× frente a la versión v1.6.3).
- Edición de código interactiva: en T=1,0 el modo `LiteTree-6` en VRAM completa reporta un 21,5 % más de velocidad en la tarea `code_edit` (237,5 tok/s), adecuado para copilotos con baja latencia percibida.
- Generación de JSON/llamadas a herramientas en producción: el benchmark con `[TOOL_CALLS]` alcanza 330,11 tok/s de pico, lo que interesa en pipelines de agentes con muchas llamadas estructuradas.
- Evaluación comparativa de técnicas de decodificación especulativa: permite reproducir el factorial `5L` vs `8L` × `Chain` vs `LiteTree-6` sobre cinco dominios (`think_aime`, `think_sys`, `code_edit`, `prose`, `tool_json`) para medir `tau` y paridad de tokens.
- Investigación en cuantización extrema: sirve como banco de pruebas para combinaciones de NVFP4, QTIP-V3 y SWZ4_G32 en modelos MoE de 95B con 7B activos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el objetivo `WV-v8.2` 3,51 bpw NVFP4 Slip-Knot con 168 KB de `Cinch Gate v2`, suite de cinco dominios de 512 tokens:

| Régimen | Bundle drafter | VRAM tras warm-up | T=0,0 (tau, ms/rd) | T=1,0 (tau, ms/rd) |
|---|---|---:|---:|---:|
| Offload 24 GiB | `5L v2` Chain (base) | 24.151 MiB | 175,7 tok/s (2,265; 12,90) | 158,8 tok/s (2,005; 12,76) |
| Offload 24 GiB | `5L v2 + LiteTree-6` (Mode-1) | 24.155 MiB | 204,2 tok/s (2,521; 12,35) | 185,6 tok/s (2,285; 12,33) |
| Offload 24 GiB | `5L v2 + LiteTree-6` (Mode-1.5 NVFP4) | 24.167 MiB | 196,0 tok/s (2,521; 12,87) | 179,2 tok/s (2,285; 12,76) |
| Offload 24 GiB | `8L v3 + LiteTree-6` | 24.227 MiB | 203,2 tok/s (2,643; 13,03) | 179,0 tok/s (2,339; 13,05) |
| VRAM completa (96 GiB) | `--no-spec --mtp off` | 51.440 MiB | 234,5 tok/s (1,000; 4,26) | no disponible |
| VRAM completa (96 GiB) | `5L v2` Chain | 51.543 MiB | 266,8 tok/s (2,239; 8,39) | 223,2 tok/s (2,024; 9,30) |
| VRAM completa (96 GiB) | `5L v2 + LiteTree-6` | 51.445 MiB | 267,2 tok/s (2,534; 9,48) | 222,5 tok/s (2,276; código 237,5) |
| VRAM completa (96 GiB) | `8L v3 + LiteTree-6` | 51.735 MiB | 251,9 tok/s (2,552; 10,14) | 215,7 tok/s (2,346; 10,88) |

Resultados complementarios sobre `3.01bpw-Weave` (`WV-v8.1` QTIP-V3, `wv_runtime v1.6.4`):

| Método | Cuerpo activo en GPU | T=0,0 media | tau empírica | Pico `[TOOL_CALLS]` | Paridad greedy |
|---|---:|---:|---:|---:|---|
| `--no-spec` (CUDA Graph de 40 capas) | 0 MiB | 191,35 tok/s | 1,000 | no disponible | Referencia |
| `IsoWreath-Parallel v2` (Carry-8 + Selector-128, b=4) | 79,0 MiB | 243,30 tok/s | 3,056 | 330,11 tok/s | 5/5 bit-exacta (0,0-ULP) |
| Dual-GPU consumo (25,3 GiB + DDR4 + `--turbo-offload`) | 79,0 MiB | 123,27 tok/s | 3,046 | no disponible | +0,0889 ΔKLD en ALL-10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Drafter raíz `5L Chain`: cuerpo activo de 79,0 MiB fijado en L2; requiere muy poca VRAM adicional sobre el modelo objetivo.
- Bundle `LiteTree-6`: 119,81 MiB más 4,06 MiB de prefetcher (`Mode-1`); en VRAM completa se midieron 51.445 MiB tras warm-up frente a 51.543 MiB del `5L Chain` (98 MiB menos).
- Bundle `8L v3 + LiteTree-6`: 325 MiB; supera los 96 MiB de L2 y pasa a transmisión desde HBM, con 51.735 MiB en VRAM completa.
- GPU objetivo declaradas: Blackwell SM120 en los benchmarks; el autor menciona también configuraciones dual-GPU de consumo (25,3 GiB) con DDR4.
- Regímenes de memoria probados: 96 GiB de VRAM completa y 24 GiB con `--vram-budget-gb 24`.
- Opciones de despliegue: `wv-serve` (v2.0.1 o superior) con `wv_runtime >= v1.6.4` y `--slipknot-elastic on`; soporte de offload automático con `litetree_offload_auto`.
- Rendimiento observado: 266,8 tok/s (VRAM completa, T=0,0), 204,2 tok/s (offload 24 GiB, T=0,0), 123,27 tok/s (dual-GPU de consumo con `--turbo-offload`).
- No se indican requisitos para `llama.cpp`, Ollama, vLLM ni TGI; el formato `safetensors` y los flags específicos sugieren dependencia del runtime propietario `wv-serve`.

## Comparativa con modelos similares

| Aspecto | NemoChonk-Nano-95B-A7B-IsoWreath-Parallel (paquete drafter) | `Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave` (modelo base) | Diccionarios MTP/EAGLE estándar en la familia Mistral (referencia genérica) |
|---|---|---|---|
| Tipo | Drafters especulativos + prefetcher de router | Checkpoint MoE cuantizado de 1,74 bpw | Drafters especulativos integrados en el modelo |
| Tamaño | 79-325 MiB de drafter; repo de 2,3 GB | Checkpoint completo | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | Hasta 267,2 tok/s (T=0,0) con paridad 0,0-ULP | Depende del runtime y del drafter aplicado | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` | `mistral-5-ecosystem-open-weight-license` | Variable |
| Disponibilidad | 63 descargas, creado en diciembre de 2026 | Publicado por el mismo autor | Amplia |

No se dispone de datos comparativos de modelos con benchmarks independientes; la comparación se limita a los artefactos de la misma familia referenciados en la model card.

## Limitaciones y advertencias

- La model card no documenta sesgos, comportamientos alucinatorios ni evaluación de seguridad del modelo objetivo; al tratarse de un módulo de aceleración, su calidad de salida depende íntegramente del modelo verificado.
- Los benchmarks se publican en una única plataforma (Blackwell SM120) y con configuraciones muy específicas de `wv-serve`; no hay mediciones en hardware de otros fabricantes ni en runtimes estándar.
- La paridad `0.0-ULP` solo está verificada en modo greedy; en T=1,0 no se garantiza la reproducción idéntica y el autor reporta desviaciones como `+0,0889` ΔKLD en configuraciones dual-GPU.
- El bundle `8L v3` supera la L2 de 96 MiB y pasa a transmisión desde HBM, con latencia superior (`ms/rd` de 10,14 frente a 8,39 en `5L`); su mayor `tau` no se traduce en mayor tok/s.
- El idioma y la cobertura multilingüe no están documentados.
- La licencia `mistral-5-ecosystem-open-weight-license` impone términos del ecosistema Mistral-5 para uso comercial; deben revisarse antes del despliegue.
- El software es experimental y apareció apenas 8 días antes de la última actualización; el soporte depende del runtime `wv-serve`, sin integración documentada en vLLM, llama.cpp u Ollama.
- Los conjuntos de benchmarks son pequeños (512 tokens por dominio en cinco tareas), por lo que las cifras de `tau` y tok/s pueden variar con cargas reales y prompts más largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-IsoWreath-Parallel
- Checkpoint `3.01bpw-Weave`: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-Weave
- Checkpoint `2.25bpw-Weave`: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave
- Checkpoint `1.74bpw-Weave`: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave
- Modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Páginas de papers, blogs, repositorios y demos: no disponibles en la información proporcionada.
