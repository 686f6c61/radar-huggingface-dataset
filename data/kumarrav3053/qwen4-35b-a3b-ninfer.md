# kumarrav3053/qwen4-35b-a3b-ninfer

## Resumen

Qwen4-35B-A3B NInfer MTP es un artefacto de despliegue derivado del modelo base Qwen/Qwen4-35B-A3B, empaquetado por el usuario kumarrav3053 en el formato propietario de la herramienta NInfer (version ninfer-v3). No se trata de un modelo entrenado desde cero ni de un fine-tune con nuevos pesos: es una conversion del checkpoint original de Qwen a un contenedor optimizado para inferencia con decodificacion especulativa basada en MTP (multi-token prediction) y n-gramas. El unico fichero del repositorio es `qwen4_35b_a3b_mtp.ninfer`, de 43,0 GB, con componentes `text,ngram,mtp`.

El modelo base es un MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token (la nomenclatura A3B lo indica), lo que lo situa en la categoria de modelos eficientes en computo de inferencia. El interes practico de este artefacto es que documenta una configuracion validada en una unica RTX 4090 de 24 GB con contexto de 256K, usando residencia de expertos en host y verificacion especulativa sin perdida, alcanzando 90,2 tok/s en generacion corta y 107,9 tok/s en codigo.

La relevancia es acotada: cero descargas y cero likes en el momento de la consulta, licencia Apache 2.0 heredada del base y dependencia total del runtime NInfer, que no es un formato estandar de la industria. Resulta util como referencia de configuracion para quien quiera reproducir el pipeline, no como sustituto del checkpoint original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada de Qwen4-35B-A3B); artefacto empaquetado con MTP y n-gram speculative decoding |
| Parametros totales | 35 000 millones (aprox., segun nomenclatura del modelo base) |
| Parametros activos | 3000 millones (aprox., segun nomenclatura A3B) |
| Longitud de contexto | 262 144 tokens en la configuracion validada |
| Tipos de cuantizacion | no disponible (el artefacto usa `kv-dtype=rk4v4` para KV cache, no cuantizacion de pesos documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario de NInfer, 43,0 GB); el checkpoint original en safetensors permanece en Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B totales y 3B activos. El artefacto aqui publicado no modifica los pesos: aplica la receta `qwen3_8_flash_next` de NInfer con componentes `text,ngram,mtp`, e incorpora un checkpoint de n-gramas como fuente adicional (`--source ngram=<ckpt>`). El componente MTP anade cabezas de prediccion multi-token que actuan como modelo borrador para decodificacion especulativa; el componente n-gram permite drafting basado en coincidencias de secuencias. La verificacion especulativa se describe como lossless, es decir, la salida es identica a la del modelo sin especulacion.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF o DPO) en la informacion proporcionada. Tampoco se documenta si el base emplea attention linear, atencion completa o alguna variante hibrida. La innovacion tecnica destacable del artefacto es el empaquetado conjunto de texto, n-gramas y MTP en un unico contenedor, junto con la configuracion de residencia de expertos en host (`expert-residency=host`) que permite ejecutar un MoE de 35B en una GPU de 24 GB.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B; no se documentan capacidades adicionales en el artefacto.
- Generacion de codigo: la configuracion validada reporta throughput especifico para codigo (107,9 tok/s), lo que sugiere uso previsto en tareas de programacion.
- Decodificacion especulativa MTP: soporta `spec=mtp` con `draft-tokens=2`, acelerando la generacion sin alterar la salida.
- Drafting por n-gramas: componente `ngram` incluido, aunque en la configuracion validada se desactiva (`ngram-draft-tokens=0`).
- Contexto largo: hasta 262 144 tokens con `kv-dtype=rk4v4`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible; el artefacto solo incluye componentes de texto, n-gramas y MTP.

## Casos de uso

- Despliegue de un MoE de 35B en una unica RTX 4090: la configuracion validada (`expert-residency=host`, `expert-cache-mib=14336`, `host-cache-mib=16384`) permite servir el modelo con 24 GB de VRAM y 16 GB de cache en host, util para laboratorios con hardware consumer.
- Generacion de codigo interactiva: con 107,9 tok/s en tareas de codigo y contexto de 256K, encaja en asistentes de programacion que necesitan mantener ficheros y repositorios completos en contexto.
- Procesamiento de documentos largos: la ventana de 262 144 tokens permite analisis de contratos, informes o bases de codigo extensas en una sola pasada, sin chunking agresivo.
- Reproduccion de pipelines de conversion: el repositorio documenta el comando exacto de rebuild (`python3 -m tools.convert ...`), lo que sirve como referencia para empaquetar otros checkpoints de Qwen con NInfer.
- Benchmarking de decodificacion especulativa: la comparativa medida (71,0/71,6 tok/s sin MTP frente a 90,2/107,9 tok/s con MTP) permite evaluar el impacto de MTP en hardware sm_89.
- Servicio de inferencia de baja concurrencia: con `max-concurrency=1` y `prefill-chunk=4096`, adecuado para entornos de un solo usuario o demos, no para serving multiusuario de alta carga.
- Archivado y respaldo de artefactos: el propio autor lo etiqueta como `backup`, de modo que sirve como copia verificable (SHA-256 documentado) de una build concreta de NInfer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El unico dato de rendimiento es el throughput medido en la configuracion validada:

| Metrica | Sin MTP | Con MTP |
|---|---|---|
| Generacion corta (tok/s) | 71,0 | 90,2 |
| Codigo (tok/s) | 71,6 | 107,9 |
| VRAM aproximada | no disponible | ~87,3 % de 24 GB |

Hardware: NVIDIA RTX 4090, 24 GB, sm_89; contexto 256K; MTP width 2.

## Requisitos de hardware

- VRAM estimada: 24 GB en la configuracion validada, con residencia de expertos en host; los expertos enrutados superan los 24 GB si se mantienen en dispositivo, por lo que `expert-residency=host` es obligatorio.
- Memoria host: `host-cache-mib=16384` (16 GB) y `expert-cache-mib=14336` (14 GB) en la configuracion de referencia.
- GPU recomendadas: RTX 4090 (validada). Para A100, H100 u otras no hay datos publicados; el artefacto se compilo con `NINFER_IMAGE_ARCH=sm89`.
- Cabe en GPU consumer: si, en RTX 4090 de 24 GB con la configuracion indicada.
- Opciones de despliegue: exclusivamente el runtime NInfer (`iamwavecut/ninfer-all`, rama `dev/qwen4-dense`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 90,2 tok/s en generacion corta y 107,9 tok/s en codigo con MTP; 71,0 y 71,6 tok/s sin MTP. `max-concurrency=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B NInfer MTP (este) | 35B totales / 3B activos | 262 144 | `.ninfer` | Apache 2.0 | Repo con 0 descargas; requiere NInfer |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en esta ficha | safetensors | Apache 2.0 | Checkpoint oficial en Hugging Face |
| Alternativas MoE de ~30-40B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del artefacto ni del base en la informacion proporcionada, por lo que no es posible comparar rendimiento numerico con alternativas. La comparativa se limita a formato, licencia y requisitos de runtime.

## Limitaciones y advertencias

- El artefacto no es un modelo nuevo: cualquier limitacion del base Qwen4-35B-A3B (sesgos, alucinacion, cobertura idiomatica) se hereda sin cambios.
- Dependencia total del runtime NInfer, una herramienta no estandar; no hay conversion documentada a GGUF, safetensors ni otros formatos de despliegue.
- `expert-residency=host` implica trafico PCIe y dependencia de la memoria RAM del host; el rendimiento puede degradarse con hosts lentos o poca RAM.
- `max-concurrency=1` limita el uso a un solo flujo simultaneo; no apto para serving multiusuario sin reconfiguracion no documentada.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado en diciembre de 2026; no hay evidencia de validacion por terceros mas alla de la del autor.
- El SHA-256 del artefacto esta documentado, pero no se ofrece verificacion independiente de la build.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el uso queda condicionado por los terminos del runtime NInfer y por la licencia del checkpoint base.
- No se especifican idiomas soportados; no asumir cobertura multilingue sin verificar contra el modelo base.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/kumarrav3053/qwen4-35b-a3b-ninfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime NInfer: `iamwavecut/ninfer-all` (rama `dev/qwen4-dense`, commit `799b3c74ca9bb125f99821d7cb8b9ad816d487c5`)
- Paper, blog o demo del artefacto: no disponible
- Resultados de benchmarks: no disponible
