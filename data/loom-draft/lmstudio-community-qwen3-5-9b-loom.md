# loom-draft/lmstudio-community-Qwen3.5-9B-loom

## Resumen

`loom-draft/lmstudio-community-Qwen3.5-9B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `lmstudio-community/Qwen3.5-9B-GGUF`, en concreto la cuantizacion `Qwen3.5-9B-Q4_K_M.gguf`. No es un modelo entrenado por el autor: es un artefacto de empaquetado que permite ejecutar el modelo base Qwen3.5-9B de 9.000 millones de parametros sobre GPUs AMD mediante el runtime `hrx-loom` (ecosistema Loom/ROCm), orientado especificamente a hardware AMD Strix Halo.

El interes practico del paquete es el rendimiento medido en inferencia sobre Strix Halo a 85 W: frente a llama.cpp ROCm `b1412` con el mismo GGUF, Loom iguala la decodificacion (39,8 tok/s en prompt corto, 32,5 tok/s con 32k de contexto) y mejora el prefill entre un 48 % (documento de 1k) y un 4 % (documento de 32k). Es, por tanto, una alternativa de runtime, no un modelo nuevo.

La relevancia es acotada y experimental: el propio autor lo etiqueta como "draft runtime", ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia y hay que compilar `loom-serve` desde un commit concreto de `loom-port`. El repo tiene 166 descargas, 0 likes y un tamano de 0,0 GB, lo que sugiere que el peso real no esta subido o se referencia externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen3.5-9B; el paquete no la documenta) |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.5-9B-Q4_K_M.gguf) empaquetado en programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Modelo base | lmstudio-community/Qwen3.5-9B-GGUF |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura del modelo subyacente ni sobre su entrenamiento: la model card solo describe el proceso de empaquetado. Los programas `.loom` se generan con `loom-port` (commit `85a695125d`), sin LLM en el bucle, a partir del GGUF sin modificar, y se compilan contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime de loom-port. No hay datos de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la informacion disponible.

Lo destacable en el plano tecnico es el runtime: soporte de espera activa para completions de GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y asignacion de pool de memoria fija (`--pool_backing=fixed`) en lugar de crecimiento elastico. La model card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda descartada (`n/a`).

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y salida maxima de 4.096 tokens.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; el campo "reasoning effort" figura como no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter para este GGUF).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "no determinado".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion del paquete.

## Casos de uso

- Evaluacion de runtimes alternativos en AMD Strix Halo: el paquete sirve para medir decodificacion y prefill de Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas condiciones (85 W, runners DevLab Dispatch), lo que permite decidir que motor desplegar en equipos con esa APU.
- Procesado de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.026-1.594 tok/s segun el tamano del documento, es adecuado para resumir o extraer informacion de contratos, informes o expedientes que no deben salir de la maquina.
- Asistente de chat de un solo usuario en escritorio: la configuracion de 1 peticion concurrente y 4.096 tokens de salida encaja con un uso interactivo personal, no con servicio multiusuario.
- Prototipado de integraciones OpenAI-compatible: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede apuntar un SDK de OpenAI existente al endpoint local para probar flujos de aplicacion sin reescribir el cliente.
- Banco de pruebas de cuantizacion Q4_K_M: permite comparar la calidad y la velocidad de la cuantizacion Q4_K_M del modelo base en hardware AMD antes de comprometerse con un despliegue en produccion.
- Reproduccion de benchmarks de inferencia: la model card documenta el setup exacto (argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`, mediana de 3 sesiones, fuente en la ejecucion 50582936790 de DevLab Dispatch), lo que facilita replicar las cifras en otro equipo.
- Integracion via Lemonade: `lemonade pull loom-draft/lmstudio-community-Qwen3.5-9B-loom` permite instalar el paquete en el flujo de Lemonade, aunque el autor advierte de que las versiones publicadas todavia no pueden servirlo.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `b1412` sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,8 | +1 % |
| Decode tok/s, contexto 2k | 39,0 | +0 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1.575,4 | +48 % |
| Prefill tok/s, documento 2k | 1.594,6 | +43 % |
| Prefill tok/s, documento 8k | 1.503,6 | +34 % |
| Prefill tok/s, documento 16k | 1.333,9 | +24 % |
| Prefill tok/s, documento 32k | 1.026,5 | +4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Notas de metodologia: valores medianos de 3 sesiones (4 muestras para `decode_2k`, una muestra para el resto); margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate; sin barrido de ajuste en ninguno de los dos motores; Loom cronometrado por el cliente y llama.cpp por su servidor; roofline no calculado. Medicion del 2026-12-20 en el runner X2-LA03-S04-D01.

No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni resultados publicados de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`), todas marcadas como "sin evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Para un modelo de 9B en Q4_K_M, la estimacion habitual ronda los 6-7 GB de pesos, pero el paquete no publica cifra propia.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), dispositivo usado en todas las mediciones (`amdgpu://`).
- GPU recomendadas: no se documentan otras; el runtime se invoca con `--device=amdgpu://`, por lo que el soporte esta orientado a AMD.
- Cabe en GPU de consumo: no confirmado; el unico hardware validado es Strix Halo.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 39,8 tok/s de decode en prompt corto, 32,5 tok/s con 32k de contexto y 1.026-1.594 tok/s de prefill segun el documento, todo en Strix Halo a 85 W con espera activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-loom (este paquete) | 9B | 40.960 tokens (preset Loom) | 39,8 tok/s decode, 1.594 tok/s prefill en Strix Halo | MIT | Hugging Face, runtime draft |
| lmstudio-community/Qwen3.5-9B-GGUF (modelo base) | 9B | no disponible | Referencia de la comparativa (llama.cpp ROCm `b1412`) | MIT | Hugging Face |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 9B | 65.536 tokens (`-c 65536`) | Base de comparacion: Loom empata en decode y supera en prefill entre 4 % y 48 % | MIT (herramienta) | Publico |

La comparativa se limita al mismo modelo y al mismo GGUF servido por dos motores; no hay datos en la informacion disponible para comparar con otros modelos de 9B de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es obligatorio compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de correccion: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "no determinado".
- Sin soporte de imagen en Loom, aunque el modelo upstream la tenga.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens: no apto para cargas multiusuario sin cambios en el preset.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter para este modelo.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en equipos compartidos puede ser un problema.
- Sesgos y riesgo de alucinacion: no documentados en la model card; al ser un empaquetado del modelo base, hereda los del upstream, que no se detallan.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue desde esta ficha.
- Licencia MIT declarada en el paquete; conviene verificar que se mantiene compatible con la licencia del modelo base antes de uso comercial.
- Repo de 0,0 GB: el peso real del GGUF no parece estar alojado en este repositorio, por lo que la descarga puede depender de recursos externos.
- Los resultados de rendimiento provienen de runners DevLab Dispatch concretos y pueden variar entre sesiones (ruido de ±3 % declarado por el autor).

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.5-9B-loom
- Modelo base: https://huggingface.co/lmstudio-community/Qwen3.5-9B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50582936790
