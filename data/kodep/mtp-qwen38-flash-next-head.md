# Kodep/mtp-qwen38-flash-next-head

## Resumen

Este repositorio no contiene un modelo generativo completo, sino un conjunto de cabezales MTP (multi-token prediction) autocontenidos en formato GGUF, junto con la herramienta de manipulación binaria usada para generarlos. El autor, Kodep, los publica como complemento para habilitar la decodificación especulativa con el build oficial de llama.cpp (b13001) sobre el modelo Qwen3.8-Flash-Next de Unsloth, en sus variantes de cuantización UD-IQ4_XS (v3) y UD-Q4_K_XL (v3.1).

El problema que resuelve es concreto: el borrador MTP autocontenido original incluía `token_embd.weight` pero carecía de `output.weight`, de modo que llama.cpp caía al embedding de entrada como sustituto del LM head. Como en el modelo objetivo el LM head está destado (`output.weight` en IQ4_XS frente a `token_embd.weight` en Q8_0), los logits del borrador se calculaban contra la matriz equivocada y la tasa de aceptación caía a 0,00000, reduciendo el rendimiento de ~42 t/s a ~21,2 t/s.

La corrección consiste en inyectar por bytes el tensor `output.weight` del modelo objetivo dentro del GGUF del borrador. Con el cabezal corregido, la tasa de aceptación sube a 0,778 (77 de 99 tokens) y el rendimiento alcanza 59,4 t/s, un ~40 % por encima de la línea base sin MTP. El repositorio ocupa 8,1 GB y tiene 73 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal MTP (multi-token prediction) para decodificacion especulativa sobre un transformer objetivo; no es un modelo autonomo |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | No definida por el cabezal; el script de servidor de referencia usa `-c 262144` sobre el modelo objetivo |
| Tipos de cuantizacion | Q8_0 para los cabezales MTP; el modelo objetivo se usa en UD-IQ4_XS (v3) y UD-Q4_K_XL (v3.1) |
| Idiomas soportados | Ingles (`en` segun la model card); no disponibles otros |
| Licencia | `other` / `upstream-qwen-gguf-license`, heredada de unsloth/Qwen3.8-Flash-Next-GGUF |
| Formato de pesos | GGUF (34 tensores en el cabezal corregido, incluyendo `token_embd.weight` y `output.weight`) |

## Arquitectura y entrenamiento

Los artefactos son cabezales MTP en GGUF destinados a la decodificación especulativa con el tipo de borrador `draft-mtp` de llama.cpp. Cada cabezal se asocia a un `output.weight` concreto del modelo objetivo: el cabezal estable v3 se generó contra el shard 2 de la cuantización UD-IQ4_XS (00002-of-00003) y el experimental v3.1 contra el shard 2 de UD-Q4_K_XL (00002-of-00004). El cabezal corregido contiene 34 tensores en total, con `token_embd.weight` y `output.weight` presentes, lo que evita el fallback de llama.cpp al embedding de entrada cuando `model.output` es nulo.

No hay entrenamiento ni ajuste fino involucrado: la técnica es cirugía binaria a nivel de bytes sobre el archivo GGUF mediante `inject_output_weight.py`, que copia el tensor `output.weight` del modelo objetivo al borrador sin modificar ni el borrador de entrada ni el modelo objetivo. La herramienta anterior, `inject_token_embd.py`, añadía `token_embd.weight` al borrador. El fork de llama.cpp b11098 evitaba el problema prestando en tiempo de ejecución el `output.weight` del objetivo (`qwen4exp_shared_model(..., "output.weight")`), ruta que el build oficial b13001 no implementa.

## Capacidades

- Decodificación especulativa con el build oficial de llama.cpp (b13001) mediante `--spec-type draft-mtp`.
- Aceptación de borradores MTP: 77 de 99 tokens aceptados (0,778) en la verificación del cabezal v3.
- Aceleración del throughput de generación: de ~42 t/s (sin MTP) a 59,4 t/s con el cabezal corregido.
- Compatibilidad con el servidor `llama-server` y su script de lanzamiento `v3-server.sh`, que usa por defecto el cabezal corregido como `MTP_PACK`.
- Soporte de razonamiento configurable en el servidor de referencia (`--reasoning on`, `reasoning_effort` en `medium`, `--reasoning-budget -1`, `--reasoning-preserve`).
- Soporte multimodal en el objetivo mediante `--mmproj mmproj-F16.gguf` y `--image-min-tokens 1024` (la multimodalidad pertenece al modelo objetivo, no al cabezal).
- No es un modelo conversacional ni generativo por sí mismo: no tiene capacidades propias de tool calling, agentes, matemáticas o generación de texto independiente.

## Casos de uso

- Acelerar la inferencia de Qwen3.8-Flash-Next en llama.cpp: sustituir el borrador MTP roto por el cabezal corregido eleva el rendimiento de 21,2 t/s a 59,4 t/s con el build oficial b13001, sin necesidad de parchear llama.cpp.
- Despliegue de servidor de chat de alto rendimiento: usar `v3-server.sh` con `-np 1 -fa on -ngl 99 -c 262144` y el cabezal corregido como `--spec-draft-model` para servir conversaciones con contexto de 262.144 tokens a mayor velocidad.
- Evaluación comparativa de configuraciones de decodificación especulativa: el repositorio incluye `bench-results.jsonl` y `ABCD.md` para reproducir la matriz de comparación entre MTP desactivado, borrador sin cabezal y borrador corregido.
- Integración en pipelines de CI que validen builds de llama.cpp: el flag `--check` de `inject_output_weight.py` permite verificar estructuralmente que un borrador contiene `output.weight` antes de adoptarlo.
- Reparación de cabezales MTP para otras cuantizaciones del mismo modelo: ejecutar `inject_output_weight.py` apuntando al shard que contenga `output.weight` (shard 2 en ambos casos documentados) genera un cabezal válido para la nueva cuantización.
- Investigación sobre decodificación especulativa en Apple Silicon: la verificación documentada se realizó en macOS con Apple Silicon (Studio), con `predicted_per_second` de 59,39 y `draft_n_accepted` de 77 sobre 99.
- Pruebas de adopción del cabezal v3.1: el artefacto experimental permite medir si la reparación aplicada al re-cuantizado UD-Q4_K_XL supera la puerta de calidad y velocidad frente al setup v3 estable.

## Benchmarks y rendimiento

| Configuracion | t/s | draft_n | draft_n_accepted | Aceptacion |
|---|---|---|---|---|
| MTP OFF (linea base) | ~42 | — | — | — |
| MTP ON, borrador sin cabezal (roto) | 21,2 | 3520 | 0 | 0,00000 |
| MTP ON, borrador con cabezal (corregido) | 59,4 | 99 | 77 | 0,778 |

Verificación en servidor en vivo (Studio, macOS, Apple Silicon): `predicted_per_second` 59,39, `draft_n` 99, `draft_n_accepted` 77. El cabezal v3.1 solo se ha verificado estructuralmente (`--check`), no ha pasado la puerta de calidad y velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el cabezal en aislamiento; el repositorio ocupa 8,1 GB y el recuento de parámetros no está verificado, por lo que no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El consumo real lo determina el modelo objetivo Qwen3.8-Flash-Next en UD-IQ4_XS o UD-Q4_K_XL, no el cabezal.
- GPU recomendadas: no disponibles en la información proporcionada. La verificación documentada se hizo en Apple Silicon (macOS), con `-ngl 99` en el script de servidor, lo que indica descarga completa de capas a GPU.
- Opciones de despliegue: `llama-server` de llama.cpp (build b13001) con `--spec-type draft-mtp`, `--spec-draft-n-max 2` y `--spec-draft-model` apuntando al cabezal; `--load-mode mmap`, `-fa on`, `-ctk q8_0 -ctv q8_0`.
- Latencia y throughput: 59,4 t/s con el cabezal corregido frente a ~42 t/s sin MTP y 21,2 t/s con el borrador roto, en la configuración de referencia (`-c 262144`, `--spec-draft-n-max 2`).

## Comparativa con modelos similares

| Alternativa | Tipo | Ventaja | Limitacion |
|---|---|---|---|
| Fork de llama.cpp b11098 (`qwen4exp_shared_model`) | Runtime parcheado | Presta `output.weight` del objetivo en tiempo de ejecucion sin modificar el borrador | Requiere un fork no oficial; el build oficial b13001 no tiene esa ruta |
| Borrador MTP autocontenido original | Cabezal MTP | Incluye `token_embd.weight` | Sin `output.weight`; aceptacion 0,00000 y throughput a la mitad |
| Cabezal v3.1 de este repo | Cabezal MTP experimental | Reparacion aplicada al re-cuantizado UD-Q4_K_XL | Solo verificado estructuralmente; pendiente de la puerta de calidad y velocidad |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto por sí mismo ni tiene capacidades conversacionales, de tool calling o de razonamiento propias.
- El cabezal está acoplado a una cuantización concreta del objetivo: el v3 corresponde a UD-IQ4_XS y el v3.1 a UD-Q4_K_XL; usar el cabezal equivocado reproduce el fallo de aceptación nula.
- El cabezal v3.1 es experimental y no ha superado la puerta de calidad y velocidad; el autor recomienda medirlo antes de adoptarlo y contempla eliminarlo sin afectar al v3 estable.
- La licencia es `other` con nombre `upstream-qwen-gguf-license` y enlace a unsloth/Qwen3.8-Flash-Next-GGUF; las condiciones de uso comercial dependen de esa licencia upstream y no están detalladas en la información disponible.
- Idioma documentado únicamente inglés (`en`); el resto de idiomas no está disponible.
- La verificación se realizó en un único entorno (macOS, Apple Silicon, Studio) con `-np 1`; el rendimiento en otras GPU o con mayor paralelismo no está documentado.
- El recuento de parámetros del repositorio no está verificado; no deben extraerse conclusiones de tamaño o VRAM a partir de él.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible, al no tratarse de un modelo generativo autónomo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kodep/mtp-qwen38-flash-next-head
- Modelo base (v3): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Modelo base (v3.1): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF-v3.1
- Licencia upstream: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
