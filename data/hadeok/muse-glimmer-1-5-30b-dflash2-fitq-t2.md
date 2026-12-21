# hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2 es un drafter cuantizado para decodificacion especulativa (speculative decoding) del modelo base Muse-Glimmer-1.5-30B-assistant, publicado por el usuario hadeok. No es un modelo generativo autonomo, sino un componente auxiliar que propone tokens candidatos que el modelo principal verifica en paralelo, acelerando la inferencia sin alterar la salida greedy. El artefacto ocupa 857 MB en disco (0,798 GiB) en formato FITQ 1.0 con cuantizacion trellis `t2` calibrada mediante LDLQ.

La relevancia de esta variante radica en que iguala la tasa de aceptacion de la variante `t4` (6,875 tokens aceptados por paso en configuracion C=1) con un 43 % menos de espacio en disco, lo que libera VRAM suficiente para co-alojar el modelo principal cuantizado `t3` (9,424 GiB) y el drafter (0,798 GiB) en una GPU consumer de 12 GB como la RTX 3060, manteniendo hasta 107.776 tokens de KV cache. El autor reporta 267,63 tok/s en C=4 sobre esa GPU.

El modelo esta pensado para despliegues de inferencia local de bajo presupuesto de VRAM mediante el motor HDLab Lightning, que sustituye el stack habitual de PyTorch/vLLM por un runtime de 61,4 MiB que solo depende de libcudart y libcublasLt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash-2 (arquitectura del modelo base no disponible) |
| Parametros totales | No disponible (no se indica el numero de parametros del drafter; el modelo base se denomina 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica al drafter; el sistema co-alojado soporta hasta 107.776 tokens de KV en 12 GB |
| Tipos de cuantizacion | FITQ 1.0, trellis `t2` con calibracion LDLQ; tensores auxiliares 2D `plain8` sin rotar |
| Idiomas soportados | No disponible (la model card menciona chat coreano en pruebas interactivas) |
| Licencia | Apache-2.0 |
| Formato de pesos | FITQ 1.0 (`drafter.fitq`, TP=1); no safetensors ni GGUF |
| Tamano en disco | 857.106.816 bytes (857 MB / 0,798 GiB) |
| SHA-256 | `2982fab53b1cf5654969f8f6ff474b8f88523759240ae4cb128f56e51b0d4326` |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-assistant (relacion: quantized) |
| Emparejamiento | `muse_glimmer` (`config_sha256=31b40c168a3f00c9`, generico) |

## Arquitectura y entrenamiento

El artefacto es un drafter de decodificacion especulativa de la familia DFlash-2, cuantizado desde el modelo base Muse-Glimmer-1.5-30B-assistant. La cuantizacion emplea FITQ 1.0 con esquema trellis `t2` y calibracion LDLQ (calibrated LDLQ), complementada con tensores auxiliares 2D `plain8` sin rotar, de modo que el runtime no ejecuta ninguna matmul 2D en BF16 ni depende de cuBLASLt. El paquete se distribuye con `TP=1` (tensor parallelism unitario).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. La innovacion tecnica destacable es la calibracion LDLQ: sin ella, el esquema `t2` pierde entre 1,3 y 1,6 tokens aceptados por paso frente a `t4`; con LDLQ, `t2-ldlq` iguala exactamente la aceptacion de `t4` (6,875 / 6,412 / 6,269 / 6,000 tokens por paso en C=1..4) con verificacion greedy 100 % sin perdida (64/64, 128/128, 192/192 y 256/256). Ademas, los codebooks de `t2` pueden mapearse en RAM del host (`host_codebooks=1`, 100,20 MiB), liberando esa memoria de la VRAM.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo principal Muse-Glimmer-1.5-30B verifica en paralelo, con verificacion greedy sin perdida.
- Aceleracion configurable mediante profundidad de borrador (draft depth 15 en las mediciones reportadas) y parametro C de 1 a 4.
- Compatibilidad con el motor HDLab Lightning, que gestiona la co-ubicacion del drafter y el modelo principal cuantizado `t3`.
- Gestion de KV cache de gran tamano: hasta 107.776 tokens en una GPU de 12 GB.
- Ejecucion sin stack PyTorch/vLLM: solo requiere `libcudart` y `libcublasLt`.
- No es un modelo de proposito general: no genera texto de forma autonoma, no soporta tool calling ni agentes por si mismo, y no se documentan capacidades multilingues ni de vision propias.

## Casos de uso

- Inferencia local en GPU de 12 GB: co-alojar el modelo principal `t3` (9,424 GiB) y este drafter (0,798 GiB) en una RTX 3060 permite servir un modelo de 30B con hasta 107.776 tokens de contexto KV, algo inviable con el drafter `t4` (1,393 GiB), que deja solo 13.952 tokens en C=1.
- Servidores de bajo presupuesto de VRAM: el runtime HDLab Lightning ocupa 61,4 MiB en disco y 78-205 MiB de arena `F` en GPU, frente a 6-8 GB de un stack PyTorch/vLLM, lo que reduce el coste de despliegue en entornos con memoria limitada.
- Aceleracion de inferencia interactiva: con C=4 en RTX 3060 se alcanzan 267,63 tok/s (frente a 159,89 tok/s de `t4` en C=1), adecuado para chat interactivo con latencia percibida baja.
- Despliegue en contenedores o entornos embebidos: al no depender de Python, PyTorch, Triton, cuDNN ni NCCL, el artefacto encaja en imagenes minimas de contenedor para servicios de generacion de texto.
- Evaluacion de estrategias de decodificacion especulativa: el repositorio publica comparativas `t2-ldlq` frente a `t2` sin LDLQ y `t4`, util para investigar el compromiso entre tamano del drafter, aceptacion y VRAM disponible para KV cache.
- Integracion en pipelines de generacion con contexto largo: los 107.776 tokens de KV habilitan tareas de resumen o analisis de documentos extensos en hardware consumer, siempre que el modelo principal `t3` y el drafter se ejecuten con HDLab Lightning.

## Benchmarks y rendimiento

Mediciones del autor en RTX 3060 12 GB con modelo principal `t3`, `RhtInt8Kv`, `HDLAB_GLIMMER_HOST_EMBED=1`, `HDLAB_GLIMMER_GRAPH=1`, greedy 64 tokens/usuario y draft depth 15:

| Drafter | Tamano | KV tokens (12 GB) | C=1 tok/s (mean_acc) | C=2 tok/s (mean_acc) | C=3 tok/s (mean_acc) | C=4 tok/s (mean_acc) |
|---|---:|---:|---:|---:|---:|---:|
| `t2-ldlq` (este repo) | 0,798 GiB | 107.776 | 166,70 (6,875) | 222,68 (6,412) | 228,90 (6,269) | 267,63 (6,000) |
| `t2` sin LDLQ (ref) | 0,798 GiB | 100.416 | 122,30 (5,300) | 157,85 (5,000) | 170,46 (4,906) | 199,82 (4,727) |
| `t4` | 1,393 GiB | 13.952 (C=1) / 2.368 (C=3) | 159,89 (6,875) | 193,03 (6,412) | 195,67 (6,269) | OOM (rechazado) |

En la ruta base (`F = 290,00 MiB`, `KV = 100.416 tok`) la aceptacion es identica y el rendimiento es de 152,72 / 198,36 / 200,84 / 235,99 tok/s en C=1..4. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: 0,798 GiB en disco; los codebooks de `t2` pueden residir en RAM del host (100,20 MiB) con `host_codebooks=1`.
- VRAM total del sistema: el drafter se disena para co-alojarse con el modelo principal `t3` (9,424 GiB) en GPUs de 12 GB y 16 GB.
- GPU recomendadas: RTX 3060 12 GB (mediciones publicadas); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer de 12 GB con el modelo principal `t3`; con `t4` el margen de KV se reduce a 13.952 tokens en C=1 y produce OOM en C=4.
- Opciones de despliegue: motor HDLab Lightning (requerido por el formato FITQ 1.0); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 166,70 a 267,63 tok/s en RTX 3060 segun C (ver tabla de benchmarks).
- Overhead del runtime: 61,4 MiB en disco y 78-205 MiB de arena `F` en GPU (aproximadamente 200-350 MiB incluyendo contexto CUDA), frente a 1,0-4,0 GiB de un stack PyTorch/vLLM.

## Comparativa con modelos similares

| Drafter | Tamano | KV tokens (12 GB) | Aceptacion C=1 | Tok/s C=1 | Tok/s C=4 | Licencia |
|---|---:|---:|---:|---:|---:|---|
| `t2-ldlq` (este repo) | 0,798 GiB | 107.776 | 6,875 | 166,70 | 267,63 | Apache-2.0 |
| `t2` sin LDLQ | 0,798 GiB | 100.416 | 5,300 | 122,30 | 199,82 | Apache-2.0 (mismo esquema) |
| `t4` | 1,393 GiB | 13.952 (C=1) | 6,875 | 159,89 | OOM | Apache-2.0 |

No se dispone de comparativas con drafters de otros autores o familias en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Muse-Glimmer-1.5-30B-assistant y el motor HDLab Lightning; no funciona con vLLM, llama.cpp u otros runtimes sin adaptacion.
- En chat interactivo real (`temperature > 0`) la aceptacion es inferior a la de los benchmarks greedy sinteticos, porque la verificacion actual comprueba coincidencia exacta de token-ID en lugar de rechazo-remuestreo probabilistico.
- El formato FITQ 1.0 es propietario del ecosistema HDLab Lightning; la portabilidad a otros motores no esta documentada.
- No se documentan sesgos, idiomas soportados ni evaluaciones de seguridad; la model card menciona chat coreano pero no se especifica cobertura multilingue.
- La licencia Apache-2.0 del drafter y del motor convive con una politica de uso (`USAGE_POLICY.md`) del release upstream que debe revisarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; su madurez y soporte comunitario son limitados.
- Las cifras de rendimiento provienen exclusivamente del autor y de una unica GPU (RTX 3060 12 GB); no hay replicacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante `t4`: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4
- Variante `t3`: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-FITQ-t3
- Motor HDLab Lightning: https://github.com/pora1245/hdlab-lightning
- Politica de uso: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2/blob/main/USAGE_POLICY.md
