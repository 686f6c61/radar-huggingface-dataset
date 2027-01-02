# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen
Este repositorio contiene una variante modificada de Qwen4-35B-A3B en formato MLX, cuantizada a 6 bits en los expertos y publicada por el usuario CreeJee. Se trata de un merge en un solo paso que combina el esqueleto `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` con dos LoRA correctivos (Baguvics langleak-fix y LPFchan Multilingual-Fix v3.2) y con una ortogonalizacion de rechazos Heretic v3 derivada de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`. El resultado es un modelo multimodal de tipo imagen-texto a texto con arquitectura Qwen4 MoE, pensado para ejecucion local en Apple Silicon mediante el runtime oMLX/Splash de CreeJee.

El modelo conserva la estructura 35B-A3B (35 mil millones de parametros totales, 3 mil millones activos por token), aunque es-alcance del recuento de parametros no esta verificado por el autor. La cuantizacion es 6 bits en los expertos enrutados y en PLE, con tronco, cabeza y MTP en 8 bits, y ocupa 48,7 GB en el repositorio (~45,4 GiB en 10 shards), con una residencia en memoria de aproximadamente 28,7 GiB si se activa la descarga a SSD del PLE con `qwen4_ple_ssd_offload: true`. La relevancia actual radica en que combina un ajuste multilingue y un explicitad de seguridad reducido en una unica distribucion lista para inferencia local en Macs de 48 a 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (modelo mixto de expertos, etiqueta de arquitectura `qwen4_moe`) con componentes MTP, PLE y vision |
| Parametros totales | 35B (recuento declarado; no verificado por el autor) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e 6 bits en expertos y PLE; 8 bits en tronco, cabeza y MTP; generacion en FP32 de los tensores BF16 fusionados; formato MLX |
| Idiomas soportados | no disponible; la model card referencia un ajuste "multilingual-fix" y la etiqueta `korean` |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX, 10 shards, ~45,4 GiB en disco |

## Arquitectura y entrenamiento
La arquitectura es Qwen4 MoE con 35B de parametros totales y 3B activos, con cabecera y capas auxiliares de tipo MTP (multi-token prediction) y PLE, y soporte de vision por la etiqueta `vision` y por la pipeline `image-text-to-text`. El esqueleto es el repositorio `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp`, con cuantizacion de 6 bits en los expertos y PLE, 8 bits en el tronco, la cabeza y el MTP, y 10 shards en disco.

El entrenamiento del modelo base no se detalla en la model card. El proceso de construccion descrito es un merge de un solo paso sobre tensores BF16: se fusionan 44 tensores BF16 de la ortogonalizacion Heretic v3 (capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados) junto con Baguvics langleak-fix con escala 1,0 y LPFchan Multilingual-Fix v3.2 con rango 37 y escala 0,80 en `lm_head`. El resultado se cuantiza en un paso a 8 bits (gs=64) y se parchean 132 tensores; el coseno minimo de los pesos tras la cuantizacion es 0,999932 (media 0,999956). El repositorio incorpora un archivo de verificacion estatico (`verification/mlx_heretic_oQ6e_mtp_static_verify.json`).

## Capacidades
- Generacion de texto y razonamiento en modo thinking y en modo no-thinking, con parametros de muestreo recomendados distintos para cada modo.
- Procesamiento de entrada imagen-texto a texto (`image-text-to-text`), con pipeline multimodal segun las etiquetas `vision`.
- Capacidades multilingues reforzadas por el ajuste LPFchan Multilingual-Fix v3.2 y por la fusion langleak-fix.
- Decodificacion especulativa mediante DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) y MTP.
- Soporte de agentes: la model card recomienda ajustes de muestreo especificos para el modo thinking/agent.
- Cumplimiento de rechazos de seguridad reducido o eliminado (variante "Heretic v3"), segun el propio aviso de la model card.
- Etiquetas think segun la model card, con modos thinking y no-thinking diferenciados.

## Casos de uso
- Escritura creativa sin restricciones de contenido en local: la model card indica que este modelo esta destinado a escritura creativa y experimentacion controlada, y que sus rechazos de seguridad se han reducido, lo que lo hace adecuado cuando se necesita generar material sin filtros incorporados.
- Agentes en Apple Silicon: la combinacion de MTP y DFlash2 permite decodificacion especulativa, lo que acelera ciclos de razonamiento multi-paso y tool calling en Macs con 48 a 64 GB.
- Atencion al cliente o asistentes multilingues: el ajuste Multilingual-Fix v3.2 degrada menos el rendimiento en idiomas distintos al ingles, lo que ayuda en conversaciones multi-turno con usuarios en varios idiomas.
- Procesamiento de imagenes locales: al soportar entrada imagen-texto, puede usarse para describir capturas, transcribir documentos escaneados o responder preguntas sobre capturas de pantalla en un Mac sin GPU discreta.
- Evaluacion de alineacion y seguridad: la model card lo distribuye como material de investigacion para evaluar como se comportan los modelos despues de eliminar o atenuar rechazos.
- Generacion de codigo en local: al usar 35B totales con solo 3B activos, la generacion de codigo se mantiene baja en consumo de memoria activa aunque cargue 45,4 GiB en disco.
- Experimentacion academica en MLX: util para investigadores que quieran prototipar sobre MLX/oMLX y comparar contra otros formatos (GGUF, Radiance) publicados por el mismo autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory: 45,4 GiB en disco y aproximadamente 28,7 GiB residentes con `qwen4_ple_ssd_offload: true`; sin ese flag, la residencia deberia acercarse al tamano en disco (no especificado en la model card).
- Mac recomendados: 48 a 64 GB de memoria unificada; el autor indica que la carga es viable tambien en Macs de 16 a 32 GB si se activa `qwen4_ple_ssd_offload`.
- GPU: al ser MLX, esta pensado para Apple Silicon; no se documenta suporte para GPU NVIDIA o AMD en este repositorio (existen variantes GGUF y Radiance ROCm publicadas por el mismo autor).
- Despliegue: oMLX/Splash con `splash serve ... --kv-format int8`, `trust_remote_code: true` y decodificacion especulativa con `RadixArk/Qwen4-35B-A3B-Dflash2`.
- Latencia y throughput: no disponibles; la model card no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repositorio (Heretic Multilingual-Fix MLX oQ6e-mtp) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX, 6 bits | Merge de Heretic v3 + Multilingual-Fix + langleak-fix; rechazos reducidos |
| mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp | 35B / 3B | no disponible | no disponible | MLX | Esqueleto base sin fine-tuning de rechazos ni correcciones multilingues |
| CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance (IQ2R-V4-MTP, IQ3R-V4-MTP, IQ4R-V4-MTP) | 35B / 3B | no disponible | no disponible | ROCm (GGUF/Radiance) | Mismo modelo base para AMD ROCm |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF | 35B / 3B | no disponible | no disponible | GGUF | Variante sin Heretic, formato GGUF |

## Limitaciones y advertencias
- Es una variante "uncensored/abliterated": la model card advierte de que los rechazos integrados estan sustancialmente reducidos o eliminados, y ofrece el modelo "AS IS" para investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada. El usuario asume toda la responsabilidad sobre las salidas.
- El modelo esta orientado a investigacion y requiere politicas de uso claras si se integra en productos: sin salvaguardas nativas, cualquier filtro debera implementarse en la capa de aplicacion.
- El recuento de parametros no esta verificado por el autor; conviene no fiarse a ciegas de la etiqueta 35B-A3B para calcular presupuestos de memoria.
- No se documenta la longitud de contexto soportada, asi que no se recomienda su uso en aplicaciones con ventanas largas sin medirlo.
- Al ser un formato MLX y depender de oMLX/Splash con `trust_remote_code`, la ejecucion esta restringida a Apple Silicon y al runtime del autor; no es portable directamente a vLLM, llama.cpp o TGI.
- Los idiomas soportados no estan detallados; la etiqueta `korean` y el nombre "Multilingual-Fix" indican presencia de coreano y correcciones multilingues, pero no hay lista cerrada.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que el modelo se ofrece solo para investigacion y experimentacion controlada; conviene revisar la compatibilidad legal antes de usarlo en produccion.

## Enlaces
- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Esqueleto base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- Modelo base sin Heretic: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Derivado Heretic v3: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo de decodificacion especulativa DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variantes ROCm Radiance: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Variantes oMLX unificadas: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Unsloth: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variante GGUF Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Variantes Multilingual-Fix MLX/Splash: oQ3e-mtp (https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp), oQ5e-mtp (https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp), oQ6e-mtp (https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp), oQ8e-mtp (https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp)
- Donaciones del autor: https://buymeacoffee.com/creejee
