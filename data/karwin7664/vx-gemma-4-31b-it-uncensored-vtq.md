# karwin7664/VX-Gemma-4-31B-it-Uncensored-VTQ

## Resumen

VX-Gemma-4-31B-it-Uncensored-VTQ es un conjunto de pesos GGUF cuantizados de forma nativa para el runtime VoltaXceed-Dense (`vxd`), derivado de `llmfan46/gemma-4-31B-it-uncensored-heretic-v1`, una variante "uncensored" (abliterada) de Gemma 4 31B instruct. Lo publica el usuario de Hugging Face `karwin7664` y esta pensado para ejecutarse en GPU con cuantizacion agresiva (VTQ) y decodificacion especulativa mediante un drafter DFlash de 5 capas y bloque 16.

El modelo resuelve el problema de desplegar un modelo denso de ~30.700 millones de parametros en GPUs de 16-24 GB de VRAM sin perder coherencia: la variante VTQ_T3P5 ocupa 12,05 GiB (unos 3,65 bits por peso) y la VTQ_T4 ocupa 14,76 GiB (4,13 bpw, SQNR 22,3 dB). Con el drafter DFlash se reportan velocidades de hasta 247,69 tok/s en una V100 de 16 GB, frente a 30,52 tok/s en autoregresivo puro.

Su relevancia actual es practica: demuestra un flujo de cuantizacion especifica para un runtime (no GGUF generico de llama.cpp) con verificacion sin perdidas de la decodificacion especulativa y checksums SHA-256, orientado a entornos de investigacion que necesitan modelos sin filtros de contenido en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4); runtime VoltaXceed-Dense (`vxd`) |
| Parametros totales | 30.697.345.340 (~30,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de arranque con `--ctx 32768`) |
| Tipos de cuantizacion | VTQ_T3P5 (FFN ~3,65 bpw) y VTQ_T4 (uniforme ~4,13 bpw, SQNR 22,3 dB); drafter DFlash en VTQ_T4 |
| Idiomas soportados | Ingles y coreano verificados en pruebas; el resto no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizacion nativa VTQ para `vxd`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Gemma 4 en su variante instruct de 31B parametros, sobre el que se ha aplicado un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para producir la version uncensored/heretic de `llmfan46`. El repositorio no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos no estan disponibles.

La innovacion tecnica del repositorio no esta en el entrenamiento sino en el empaquetado: cuantizacion VTQ (VoltaXceed Tensor Quantization) con precision mixta (FFN en T3P5 y atencion/cabeza en T4) y un drafter de decodificacion especulativa DFlash de 5 capas con bloque 16, incluido en el propio repo (`gemma4_31b_it_dflash_vtq_t4.gguf`, 756 MiB). El autor declara verificacion end-to-end en GPU fisica de la generacion coherente en ingles y coreano y de la verificacion especulativa sin perdidas, con sumas de comprobacion en `SHA256SUMS.txt`.

## Capacidades

- Generacion de texto en ingles y coreano con coherencia verificada; el resto de idiomas no esta documentado.
- Generacion de codigo: los benchmarks internos incluyen tareas de `binary_search` y JSON libre, con throughput alto en modo especulativo.
- Salida estructurada (JSON) y tareas de formato estricto.
- Decodificacion especulativa sin perdidas mediante el drafter DFlash incluido, con factores de aceleracion E[tau] de 2,12 a 14,17 segun el tipo de tarea.
- Modo "uncensored": los pesos han sido modificados para reducir los rechazos del modelo instruct original.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Generacion de codigo en local sobre GPU de gama alta consumer: con VTQ_T4 (14,76 GiB) cabe completo en una RTX 3090 de 24 GB y, junto al drafter DFlash, alcanza 124,58 tok/s en tareas de codigo, suficiente para asistentes de autocompletado o generacion de funciones en un flujo de desarrollo individual.
- Procesamiento de salida estructurada (JSON) en pipelines internos: el modelo rinde 113,12 tok/s en generacion de JSON libre con DFlash, lo que lo hace viable para extraccion de campos y transformacion de datos por lotes en entornos sin API externa.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterada, sirve para estudiar el efecto de la eliminacion de direcciones de rechazo en modelos Gemma y comparar comportamientos frente al modelo instruct original.
- Despliegue en hardware legacy (V100 16 GB): la variante VTQ_T3P5 (12,05 GiB) permite servir un modelo de 31B con contexto de 32K en una sola V100, un escenario habitual en clusters academicos con GPUs antiguas.
- Generacion de prosa y documentacion tecnica en coreano: las pruebas del autor reportan 36,60 tok/s en prosa coreana con DFlash, adecuado para resumenes y redaccion asistida en ese idioma.
- Evaluacion de decodificacion especulativa: el repositorio incluye un drafter y benchmarks reproducibles (suite `sparkDash` y `sparkDash-KO`), por lo que es un banco de pruebas util para medir el impacto de E[tau] en throughput real.
- Servidor local compatible con endpoints: la etiqueta `endpoints_compatible` y el comando `vxd serve` permiten exponer el modelo como API HTTP en el puerto 8080 para integrarlo en aplicaciones internas.

## Benchmarks y rendimiento

Resultados publicados por el autor en GPU V100 (mejor de 3 ejecuciones, temperatura 0,0 salvo indicacion):

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] |
|---|---|---:|---:|---:|
| V100 · VTQ_T3P5 (autoregresivo puro) | sparkDash EN Code | 0,0 | 30,52 | 1,00 (base) |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Structured (1→200) | 0,0 | 235,60 | 13,42 |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Code (binary_search) | 0,0 | 149,99 | 8,79 |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Prose (hash-map) | 0,0 | 58,48 | 3,36 |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Free JSON | 0,0 | 113,12 | 6,54 |
| V100 · VTQ_T3P5 + DFlash | sparkDash-KO Structured | 0,0 | 247,69 | 14,17 |
| V100 · VTQ_T3P5 + DFlash | sparkDash-KO Code | 0,0 | 166,87 | 9,81 |
| V100 · VTQ_T3P5 + DFlash | sparkDash-KO Prose | 0,0 | 36,60 | 2,12 |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Code | 0,7 | 89,19 | 8,23 |
| V100 · VTQ_T4 + DFlash | sparkDash EN Code | 0,0 | 124,58 | 7,08 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,05 GiB para VTQ_T3P5, 14,76 GiB para VTQ_T4, mas 756 MiB del drafter DFlash y la cache KV para el contexto configurado (hasta 32K tokens).
- GPU recomendadas: V100 16 GB (VTQ_T3P5 con DFlash y KV de 32K), V100 32 GB o RTX 3090 24 GB (VTQ_T4 con DFlash en VRAM completa).
- Cabe en GPU consumer: si, en RTX 3090 24 GB con VTQ_T4; en tarjetas de 16 GB solo con la variante VTQ_T3P5.
- Opciones de despliegue: runtime propietario VoltaXceed-Dense (`vxd serve --model ... --drafter ... --ctx 32768 --port 8080`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al tratarse de cuantizacion VTQ especifica del runtime.
- Latencia y throughput: segun los datos del autor, de 30,52 tok/s en autoregresivo puro a 247,69 tok/s con DFlash en tareas estructuradas sobre V100; el rendimiento en otras GPUs no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Gemma-4-31B-it-Uncensored-VTQ | ~30,7B denso | 32K | VTQ_T3P5 / VTQ_T4 en GGUF para `vxd` | gemma | Hugging Face, runtime `vxd` |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v1 | ~30,7B denso | no disponible | pesos originales (formato no disponible) | gemma | Hugging Face (modelo base) |
| Gemma 4 31B IT (original) | ~30,7B denso | no disponible | safetensors / GGUF de terceros | gemma | Hugging Face |
| z-lab/gemma-4-31B-it-DFlash | drafter 5L B=16 | no aplica | VTQ_T4 / otros | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no hay datos de rendimiento de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": los pesos han sido modificados para reducir rechazos, por lo que puede generar contenido que el modelo instruct original bloquearia; requiere filtros y politicas de uso propias en produccion.
- Riesgo de alucinacion no evaluado: no hay benchmarks de fidelidad, MMLU ni evaluaciones de seguridad publicadas.
- Idiomas: solo ingles y coreano verificados; el comportamiento en castellano u otros idiomas no esta documentado.
- Licencia `gemma`: impone condiciones de uso (politica de uso prohibido de Google) que deben revisarse antes de cualquier despliegue comercial; la modificacion de pesos no exime de esas condiciones.
- Dependencia de un runtime especifico: los pesos VTQ solo funcionan con VoltaXceed-Dense (`vxd`), lo que limita la portabilidad frente a GGUF estandar.
- Cuantizacion agresiva: VTQ_T3P5 (~3,65 bpw) puede degradar calidad en tareas sensibles; el autor solo reporta SQNR para VTQ_T4 (22,3 dB), no para T3P5.
- Contexto maximo documentado de 32K; no se especifica si el modelo base soporta ventanas mayores.
- Repositorio con 0 likes y 1987 descargas: ecosistema pequeno, sin garantia de mantenimiento ni soporte de la comunidad.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en integraciones que lo requieran.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-31B-it-Uncensored-VTQ
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Runtime VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
