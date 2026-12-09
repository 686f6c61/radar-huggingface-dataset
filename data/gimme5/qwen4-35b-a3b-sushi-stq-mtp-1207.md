# gimme5/Qwen4-35B-A3B-Sushi-STQ-MTP-1207

## Resumen

Qwen4-35B-A3B-Sushi-STQ-MTP-1207 es un parche de pesos publicado por el usuario gimme5 que actualiza la capa MTP (multi-token prediction) del modelo Qwen4-35B-A3B de Qwen para su uso con Sushi, un motor de inferencia nativo escrito en Zig y Metal para Apple Silicon. No es un modelo completo: es un conjunto de tensores (un banco de expertos STQ y 61 tensores densos de MTP) que se injertan sobre los packs cuantizados Qwen4-35B-A3B-Sushi-STQ del usuario beamster, en sus variantes de 2,25, 3, 4 y 8 bits por peso.

El objetivo es mejorar la decodificación especulativa que Sushi implementa mediante MTP, reduciendo el número de rondas necesarias para generar una secuencia y aumentando el número de borradores aceptados por ronda. El parche se construye a partir de la actualización oficial 1207 de Qwen (commit c93e56b8, 7-8 de diciembre de 2026), que solo modifica la capa borrador MTP y deja intactos los pesos del modelo principal.

Es relevante para quienes ejecutan Qwen4-35B-A3B en Mac con Sushi y quieren acelerar la generación sin tocar el modelo base ni cambiar de motor. El repositorio ocupa 2,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parche de pesos MTP para el modelo base Qwen4-35B-A3B (MoE, segun el nombre A3B); el parche en si contiene un banco de expertos STQ y tensores densos de MTP |
| Parametros totales | 35B en el modelo base (denominacion); el parche no incluye el modelo completo |
| Parametros activos | 3B en el modelo base (denominacion A3B); no aplica al parche |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ (trellis) a 2,25, 3, 4 y 8 bits por peso; tensores densos en 8-bit affine con group_size=64; normas y pesos de puerta en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mtp-0.safetensors, mtp-dense.safetensors, model-trunk.safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun indica su denominacion. El parche no entrena nada nuevo: redistribuye los pesos de la capa MTP publicados por Qwen en la actualizacion 1207, que solo cambia la capa borrador y deja el resto del modelo sin modificar.

Tecnicamente, el parche contiene un banco de expertos STQ (mtp-0.safetensors, 9 tensores, 406.586.848 bytes) codificado con codebook pair1, K=4, ventana de 16, pin-pass de 64, Hessiano identidad y orden de empaquetado .trellis; y 61 tensores densos, de norma y de puerta (mtp-dense.safetensors) codificados con las reglas nativas writeQwenTrunk de Sushi (8-bit affine, group_size=64, normas retenidas con +1, puertas e inyeccion en BF16). Incluye ademas un tronco completo actualizado (model-trunk.safetensors, 1.929.143.176 bytes) para reemplazo directo en los packs de 4 y 8 bpw, y un script graft_mtp_stq.py que valida nombres, formas, dtypes, metadatos e indices antes de injertar los tensores y crear una copia de seguridad con marca temporal.

La innovacion principal es el uso de decodificacion especulativa mediante MTP: la capa borrador propone varios tokens por ronda y el modelo principal los verifica, de modo que un mejor borrador reduce el numero de rondas. El parche fue generado con los modulos nativos de codificacion de Sushi (src/encoder/convert.zig y src/encoder/pack.zig).

## Capacidades

- Actualizacion de la capa MTP para decodificacion especulativa en Sushi, con aumento del numero de borradores aceptados por ronda.
- Compatibilidad drop-in con los packs STQ de 2,25, 3, 4 y 8 bpw de beamster.
- Validacion e injerto automatizado mediante graft_mtp_stq.py, con modo --dry-run, directorio de copia de seguridad y opcion --no-backup.
- Verificacion de integridad mediante SHA256SUMS para los cuatro ficheros del repositorio.
- No aporta capacidades generativas nuevas: hereda las del modelo base Qwen4-35B-A3B (generacion de texto, razonamiento y codigo, segun el uso observado en las pruebas locales).
- Soporte de tool calling, agentes, vision, audio o multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia local en Mac: aplicar el parche sobre un pack 4 bpw con Sushi permite pasar de 69,8 a 78,9 tok/s en prompts de codigo y de 75,0 a 82,9 tok/s en matematicas, segun la observacion del autor.
- Despliegue de asistentes de codigo en Apple Silicon: con 36 rondas frente a 64 en el prompt de codigo y 3,86 borradores aceptados por ronda frente a 1,73, el modelo resulta mas adecuado para autocompletado interactivo en un Mac de 32 GB con el pack 4 bpw.
- Razonamiento matematico por pasos: el aumento de rondas de 78 a 30 y de borradores aceptados de 1,17 a 4,63 reduce la latencia en cadenas de razonamiento largas, util para tutoria o resolucion de problemas.
- Sustitucion controlada en produccion: el script crea copia de seguridad con marca temporal y admite --dry-run, lo que permite validar el injerto antes de aplicarlo en un entorno con packs ya desplegados.
- Actualizacion de packs existentes sin re-descargar el modelo: al reemplazar solo mtp-0.safetensors y, en 4 y 8 bpw, model-trunk.safetensors, se evita volver a descargar los pesos completos.
- Verificacion de integridad en pipelines: los checksums SHA256 y la validacion de formas y dtypes del script permiten integrar el parche en un proceso automatizado de actualizacion de artefactos.
- Experimentacion con decodificacion especulativa: util para comparar profundidades de borrador (w1 a w6) y ajustar la configuracion de MTP en Sushi.

## Benchmarks y rendimiento

Observacion local del autor sobre Qwen4-35B-A3B-Sushi-STQ-4bpw con Sushi 1.9.3-dev1 (--mtp --kv-quant 8 --mtp-head-kv-quant, temperatura 0, reasoning_effort=off, semilla 42), tres prompts cortos:

| Prompt | Decodificacion base | Decodificacion con parche | Rondas | Borradores aceptados por ronda |
|---|---:|---:|---:|---:|
| Codigo (175 tok) | 69,8 tok/s | 78,9 tok/s | 64 → 36 | 1,73 → 3,86 (w3 → w6) |
| Matematicas (169 tok) | 75,0 tok/s | 82,9 tok/s | 78 → 30 | 1,17 → 4,63 (w1 → w6) |
| Chat (142 tok) | 56,7 tok/s | 52,2 tok/s | 77 → 76 | 0,84 → 0,87 |

El autor advierte de que son observaciones de una sola ejecucion sobre tres prompts cortos, no una suite completa; la latencia de la sonda del planificador vario en el prompt de chat, mientras que codigo y matematicas saturaron la profundidad de borrador w6. Las respuestas produjeron digests SHA256 identicos antes y despues del parche y terminaron con stop.

## Requisitos de hardware

- VRAM o memoria unificada segun el pack base: 16 GB en streaming o 24 GB residente para 2,25 bpw; 24 GB de Mac para 3 bpw; 32 GB de Mac para 4 bpw; 8 bpw sin cifra disponible.
- Hardware objetivo: Apple Silicon con Metal; el motor Sushi es nativo para macOS y no se documentan otros backends.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el parche esta disenado para el motor Sushi en Apple Silicon.
- Despliegue: motor Sushi (beamivalice/sushi) version 1.9.3-dev1 en las pruebas; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 78,9 tok/s en codigo, 82,9 tok/s en matematicas y 52,2 tok/s en chat con el pack 4 bpw, segun la observacion local citada.
- El repositorio ocupa 2,4 GB, por lo que se necesita espacio adicional para la copia de seguridad que crea el script.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-MTP-1207 (este parche) | 35B totales / 3B activos (base) | no disponible | 78,9 tok/s en codigo con 4 bpw (observacion local) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-Sushi-STQ-4bpw (base sin parche) | 35B totales / 3B activos | no disponible | 69,8 tok/s en codigo | Apache 2.0 | Hugging Face (beamster) |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos para comparar con alternativas de otros fabricantes o tamanos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un pack base Qwen4-35B-A3B-Sushi-STQ de beamster y el motor Sushi; no funciona con vLLM, llama.cpp ni otros motores.
- Las mediciones proceden de tres prompts cortos y una sola ejecucion; no constituyen una evaluacion representativa y el prompt de chat mostro incluso una ligera perdida de velocidad (56,7 a 52,2 tok/s).
- Exclusivo de Apple Silicon: no hay soporte documentado para GPU NVIDIA o AMD.
- El parche modifica ficheros del pack base; sin copia de seguridad se corre el riesgo de dejar el pack inutilizable. El script crea copia por defecto, pero conviene usar --dry-run primero.
- La licencia Apache 2.0 cubre el parche, pero el uso comercial del modelo base queda sujeto a la licencia de Qwen/Qwen4-35B-A3B.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; el parche no altera los pesos del modelo principal, por lo que hereda los del base.
- Idiomas soportados y longitud de contexto: no disponibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente por parte de la comunidad.
- El autor reconoce que la latencia de la sonda del planificador puede variar en prompts cortos, lo que afecta a la ganancia real en conversaciones.

## Enlaces

- Repositorio del parche: https://huggingface.co/gimme5/Qwen4-35B-A3B-Sushi-STQ-MTP-1207
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Sushi: https://github.com/beamivalice/sushi
- Issue de seguimiento: https://github.com/beamivalice/sushi/issues/734
- Perfil de beamster: https://huggingface.co/beamster
- Pack 2,25 bpw: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Pack 3 bpw: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Pack 4 bpw: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Pack 8 bpw: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-8bpw
