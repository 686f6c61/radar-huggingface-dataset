# loom-draft/mradermacher-Cyber-Ornith-1.5-9B-OBLITERATED-i1-loom

## Resumen

`loom-draft/mradermacher-Cyber-Ornith-1.5-9B-OBLITERATED-i1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `mradermacher/Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF`, en su variante cuantizada `i1-Q4_K_M`. No es un modelo entrenado por el autor del repositorio, sino un empaquetado de inferencia que traduce el grafo del GGUF original a programas ejecutables sobre el runtime `hrx-system` de ROCm, orientado a aceleradores AMD.

El objetivo del paquete es servir el modelo con la pila `loom-serve` (y, opcionalmente, Lemonade) exponiendo una API compatible con OpenAI en `/v1/chat/completions`. El modelo subyacente tiene 9B parametros segun indica el nombre del checkpoint; el repo pesa 0,0 GB en el momento de la consulta y no se han publicado mediciones de rendimiento ni resultados de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, etc.), todas marcadas como "not yet re-measured".

Su relevancia es acotada: se trata de un borrador de runtime (la propia tarjeta advierte de que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlo) y no de una release estable. Es util como referencia tecnica para quien experimente con el ecosistema Loom sobre GPU AMD Strix Halo (gfx1151), no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base; no se documenta en la tarjeta) |
| Parametros totales | 9B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (variante `i1-Q4_K_M` del GGUF base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `weights.loom`) |

Otros datos de la tarjeta: concurrencia maxima de 1 peticion simultanea, `max_tokens` de salida fijado en 4.096 por el preset, API OpenAI-style `/v1/chat/completions`, esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`.

## Arquitectura y entrenamiento

La tarjeta no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: no hay datos sobre tipo de transformer, atencion, numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF, DPO). Lo unico documentado es el empaquetado: `loom-port` (commit `40c6eb6cf9`) genera los programas `.loom` a partir del GGUF sin modificar el checkpoint, compilando contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime propios.

La innovacion tecnica del paquete es el propio runtime Loom: ejecucion nativa de los kernels generados sobre GPU AMD, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No consta decodificacion especulativa (marcada como "not applicable"), ni entrada de imagen o audio ("not applicable").

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia de que funcione.
- Razonamiento / modo thinking: estado "not determined"; `reasoning effort` no aplica.
- Muestreo (temperature, top_k, seed, etc.): estado "not determined".
- Vision: no aplica. Audio: no aplica.
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Evaluacion del runtime Loom en hardware AMD: el paquete sirve para probar `loom-serve` sobre una GPU Strix Halo (gfx1151) con un modelo de 9B en Q4_K_M y medir latencia, uso de memoria y estabilidad frente a llama.cpp, que es la referencia declarada en las puertas de correccion.
- Integracion con Lemonade: el flujo documentado (`lemonade pull ...`) permite desplegar el modelo como endpoint local en un entorno de escritorio AMD, util para prototipos de asistentes conversacionales de un solo usuario.
- Desarrollo de clientes OpenAI-compatibles: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede conectar cualquier SDK de OpenAI para validar prompts y plantillas de chat contra un backend local.
- Pruebas de cuantizacion Q4_K_M: util para comparar calidad de salida de una cuantizacion de 4 bits en un modelo de 9B frente a otras variantes del mismo checkpoint base.
- Banco de pruebas de correccion numerica: las puertas `golden`, `compare`, `kl` y `logits` estan disenadas para comparar token a token y probabilidades frente a llama.cpp, por lo que el paquete encaja en un pipeline de validacion de kernels generados.
- Experimentacion con contexto largo: con 40.960 tokens por peticion se pueden probar tareas de resumen o recuperacion sobre documentos extensos en un entorno local, siempre que se acepte la ausencia de mediciones de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones en Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) carecen de ejecucion registrada. No hay datos de MMLU, HumanEval, GSM8K ni comparativas de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un modelo de 9B en Q4_K_M, lo que en la practica implica del orden de 5-6 GB de pesos, pero la tarjeta no publica cifras de memoria del preset.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unico dispositivo mencionado en la documentacion de rendimiento.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete; el runtime es especifico de ROCm/AMD (`--device=amdgpu://`).
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descarga, y Lemonade (`lemonade pull`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Nota de version: las releases publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (sin mediciones registradas).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos, y el paquete es especifico del runtime Loom sobre AMD, por lo que no hay alternativas directamente equivalentes documentadas. Como referencia interna, la propia tarjeta cita llama.cpp como implementacion de referencia para las pruebas de correccion, pero sin cifras publicadas.

## Limitaciones y advertencias

- Estado de borrador: la tarjeta advierte de que es un "draft runtime" y que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlo todavia.
- Cero mediciones: ninguna puerta de correccion tiene evidencia registrada; no hay garantia documentada de que la salida coincida con llama.cpp.
- Repo vacio en el momento de la consulta: tamano del repo 0,0 GB, 0 descargas y 0 likes; no se puede verificar el contenido real de los archivos.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined".
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor multiusuario.
- Salida limitada a 4.096 tokens por el preset `max_tokens`.
- Sin soporte de vision ni audio.
- Idiomas soportados no documentados; no se puede asumir calidad multilingue.
- Licencia MIT en el paquete, pero la licencia y condiciones del checkpoint base (`mradermacher/Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF`) y del modelo original no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Dependencia de una compilacion concreta de `loom-serve` desde un commit especifico, lo que complica la reproducibilidad en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Cyber-Ornith-1.5-9B-OBLITERATED-i1-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Cyber-Ornith-1.5-9B-OBLITERATED-i1-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: las busquedas web devolvieron resultados sobre Loom (la herramienta de grabacion de video de Atlassian) y Loom (marca de ropa francesa), no relacionados con este proyecto de IA.
