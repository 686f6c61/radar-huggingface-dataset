# loom-draft/AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom

## Resumen

AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom es un paquete de inferencia en formato Loom (`.loom` y `model.json`) publicado por el usuario `loom-draft` sobre el checkpoint GGUF `AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF` en cuantizacion Q8_0. El paquete no contiene pesos nuevos ni un modelo entrenado desde cero: es una adaptacion generada automaticamente con la herramienta `loom-port` (commit `c78994a957`) para ejecutar el GGUF original en el runtime Loom sobre GPU AMD (ROCm/hrx-system), con especial atencion a los aceleradores Strix Halo.

El modelo subyacente pertenece a la familia FLUX-3-Image-Klein-pup, un modelo de generacion de imagen de la familia FLUX, en su variante "Uncensored" y con el sufijo "pup". Sin embargo, el paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`) con un preset de chat, contexto de 40.960 tokens y 4.096 tokens maximos de salida, y la propia model card indica que la entrada de imagen no esta soportada por Loom aunque el modelo original si la tenga.

Su relevancia es fundamentalmente de infraestructura: demuestra la portabilidad de checkpoints GGUF a un runtime alternativo a llama.cpp sobre hardware AMD, con mediciones publicadas frente a llama.cpp ROCm en runners Strix Halo a 85 W. El repositorio tiene 135 descargas, 0 likes y un tamano de 0,0 GB en el momento de la consulta, y se trata de un runtime en estado de borrador (draft) que no puede servirse con versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin compilar desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de generacion de imagen de la familia FLUX; el paquete Loom expone un preset de chat) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (GGUF de origen) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0) empaquetado como programa `.loom` + `model.json` |
| Modelo base | AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | Loom sobre ROCm/hrx-system (AMD) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo base en la documentacion proporcionada: no se indican numero de parametros, tipo de transformer, datos de entrenamiento, numero de tokens vistos ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento. El nombre sugiere un modelo de difusion de la familia FLUX (generacion de imagen), pero no se aporta detalle tecnico verificable.

Lo que si esta documentado es la capa de empaquetado Loom: los programas `.loom` se generaron con `loom-port` (commit `c78994a957`), compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime, y el propio autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Se requiere compilar `loom-serve` desde ese commit con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. El paquete se sirve con `--pool_backing=fixed` (memoria reservada por adelantado) y, para las mediciones publicadas, con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo concreto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia limitada a una peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Razonamiento con esfuerzo configurable: no aplica.
- Decodificacion especulativa: no aplica (sin cabezal MTP ni drafter para este modelo).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada/salida de audio: no aplica.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de portabilidad de GGUF a runtimes alternativos: usar el paquete para medir el rendimiento de Loom frente a llama.cpp ROCm con el mismo GGUF, mismo runner y mismos prompts, tal como hace el propio autor en sus benchmarks. Es adecuado porque el paquete incluye la configuracion exacta de servidor y las condiciones de medida reproducibles.
- Pruebas de inferencia en AMD Strix Halo: desplegar `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed` para validar el funcionamiento del runtime ROCm en aceleradores de memoria unificada a 85 W. Es el escenario para el que se genero el paquete.
- Integracion en pipelines con API OpenAI-compatible: usar el endpoint `/v1/chat/completions` como sustituto de un servidor compatible con OpenAI en herramientas que ya consumen ese protocolo, con la limitacion de una sola peticion concurrente.
- Experimentacion con el modelo base sin censura: el checkpoint de origen es la variante "Uncensored" de FLUX-3-Image-Klein-pup, por lo que el paquete sirve como via de acceso a ese checkpoint en entornos AMD, siempre que se respeten las politicas de contenido aplicables.
- Prototipado de inferencia con contexto largo: el preset admite hasta 40.960 tokens, lo que permite probar cargas de documentos extensos (los benchmarks miden prefill de 32.000 tokens) en un entorno de desarrollo.
- Analisis de rendimiento de prefill y decode: los datos publicados de tok/s en decodificacion (24,8 tok/s con prompt corto) y prefill (1.135,8 tok/s con documento de 1k) permiten dimensionar cargas de trabajo y comparar con llama.cpp antes de invertir en despliegue.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1410` sobre un runner AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF, los mismos prompts y sin barrido de ajustes. Valores en tokens por segundo:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 24,8 | -1 % |
| Decode tok/s, contexto 2k | 24,5 | -2 % |
| Decode tok/s, contexto 32k | 21,8 | -2 % |
| Prefill tok/s, documento 1k | 1.135,8 | +8 % |
| Prefill tok/s, documento 2k | 1.164,1 | +5 % |
| Prefill tok/s, documento 8k | 1.141,2 | +0 % |
| Prefill tok/s, documento 16k | 1.038,8 | -4 % |
| Prefill tok/s, documento 32k | 910,6 | -8 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplica | No aplica |

Metodologia resumida: valores medianos de 3 sesiones; Loom cronometrado por el cliente y llama.cpp por su servidor; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin drafting en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. Roofline no calculado. Medido el 2026-12-17 en el runner X2-LA03-S01-D03, Linux, con `loom-serve` del commit `c78994a957` de loom-port (hrx-system `4804a02`). No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Hardware objetivo: GPU AMD con ROCm, en particular aceleradores Strix Halo (memoria unificada). Las mediciones se hicieron en un runner AMD DevLab Dispatch Strix Halo con limite de potencia de 85 W.
- VRAM estimada: no disponible. El checkpoint es Q8_0, pero no se indica el numero de parametros ni el tamano de los pesos en el repositorio (0,0 GB reportados).
- GPU recomendadas: no disponible mas alla de la referencia a Strix Halo. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `c78994a957` de loom-port) o Lemonade (`lemonade pull`), con la advertencia de que las versiones publicadas no sirven estos programas todavia. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: 24,8 tok/s de decode con prompt corto y 1.135,8 tok/s de prefill con documento de 1k en Strix Halo a 85 W, segun la tabla anterior. Con `completion_spin_ns=4294967295` se usa CPU en espera activa mientras hay trabajo en GPU.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | llama.cpp ROCm b1410 (mismo GGUF) | Checkpoint GGUF de origen |
|---|---|---|---|
| Formato | `.loom` + `model.json` | GGUF Q8_0 | GGUF Q8_0 |
| Runtime | Loom / hrx-loom | llama.cpp | llama.cpp, Loom u otros |
| Contexto | 40.960 tokens | 65.536 tokens configurados (`-c 65536`) | No disponible |
| Decode (prompt corto) | 24,8 tok/s | ~25,0 tok/s (margen -1 %) | No disponible |
| Prefill (1k) | 1.135,8 tok/s | ~1.051 tok/s (margen +8 %) | No disponible |
| Licencia | MIT | MIT (llama.cpp) | MIT (segun el paquete) |
| Disponibilidad | 135 descargas, 0 likes | Ampliamente disponible | Repositorio AtomicChat |

No se dispone de datos para comparar con otros modelos de generacion de imagen de tamano o categoria similares.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- La entrada de imagen no esta soportada por Loom, aunque el modelo original si la tenga; el paquete se expone como preset de chat.
- Concurrencia de una sola peticion: no apto para cargas con multiples usuarios simultaneos sin escalado externo.
- Tool calling, razonamiento, modo thinking y muestreo figuran como "no determinado" en la model card.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence": no hay evidencia publicada de que los kernels generados coincidan con la implementacion de referencia de llama.cpp.
- El modelo base es una variante "Uncensored": conviene revisar las politicas de contenido aplicables antes de usarlo en produccion.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni datos de entrenamiento del modelo base.
- La licencia MIT se declara en el paquete; no se detallan restricciones adicionales del checkpoint de origen.
- El repositorio reporta 0,0 GB de tamano, por lo que no se puede verificar el peso real de los artefactos desde los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom
- Modelo base: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch run 49990512135): https://github.com/loom-fun/loom-port/actions/runs/49990512135

Nota: las busquedas web devolvieron unicamente resultados sobre Loom (la aplicacion de grabacion de pantalla) y la marca de ropa Loom, sin relacion con este runtime de inferencia; no se han incluido por no ser relevantes.
