# loom-draft/ISTA-DASLab-Qwen3.8-27B-GSQ-RCO-loom

## Resumen

`loom-draft/ISTA-DASLab-Qwen3.8-27B-GSQ-RCO-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF`, en su cuantización `IQ3_S`. No es un modelo entrenado por `loom-draft`: el autor publica únicamente los artefactos de compilación y el runtime asociado para ejecutar ese GGUF en GPUs AMD mediante el stack `hrx-loom` / `hrx-system`.

El paquete está orientado a hardware AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y expone una API compatible con OpenAI (`/v1/chat/completions`) a través de `loom-serve`. Su interés radica en que permite servir un modelo de 27B en cuantización de 3 bits sobre una APU con memoria unificada, sin depender de llama.cpp, con un preset de 40.960 tokens de contexto por petición y 4.096 tokens máximos de salida.

Se trata de un borrador de runtime: los programas se generaron con el commit `85a695125d` de `loom-port` contra `ROCm/hrx-system` `cffb8e5e85`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos sin recompilar `loom-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base `Qwen3.8-27B-GSQ-RCO`; el paquete solo contiene programas Loom generados) |
| Parametros totales | 27B (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom) |
| Tipos de cuantizacion | IQ3_S (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`.loom` / `weights.loom`) generado desde GGUF `IQ3_S`; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

Otros datos del repositorio: 220 descargas, 0 likes, tamaño de repo 0,0 GB (los pesos se referencian desde el checkpoint base), creado el 2026-12-17 y actualizado el 2026-12-19. Pipeline no disponible.

## Arquitectura y entrenamiento

El paquete no documenta arquitectura ni entrenamiento propios: es una compilación de inferencia. `loom-port` traduce el grafo del GGUF `Qwen3.8-27B-GSQ-RCO-IQ3_S.gguf` a programas `.loom` ejecutables sobre el runtime `hrx-system` de AMD, con kernels generados y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) o elástico. La generación se realizó sin LLM en el bucle, según la model card.

Los detalles de arquitectura del transformer subyacente (número de capas, cabezas, tipo de atención, datos de entrenamiento, uso de RLHF/DPO) no están disponibles en la información proporcionada y deben consultarse en la ficha del checkpoint base `ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF`. La decodificación especulativa está marcada como «no aplicable» en este paquete.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida (límite del preset `max_tokens`).
- Concurrencia: 1 petición simultánea.
- Tool calling: estado «no determinado» en la model card.
- Razonamiento / modo thinking y esfuerzo de razonamiento: estado «no determinado».
- Muestreo (temperature, top_k, seed, penalizaciones): estado «no determinado».
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local sobre Strix Halo: el paquete sirve un modelo de 27B en IQ3_S con 40.960 tokens de contexto, adecuado para un asistente personal que mantiene documentos largos en contexto sin salir de la APU.
- Procesamiento de documentos extensos en local: con 40k tokens de ventana se pueden resumir o extraer información de contratos, informes o expedientes de decenas de páginas en una sola petición.
- Integración en herramientas compatibles con la API de OpenAI: al exponer `/v1/chat/completions`, clientes y SDK existentes pueden apuntar a `http://127.0.0.1:8080` sin cambios de código, útil para prototipos y pruebas de integración.
- Evaluación comparativa de runtimes: el paquete incluye puertas de corrección (`golden`, `kl`, `compare`, `sampling`, `logits`, entre otras) pensadas para contrastar Loom frente a llama.cpp sobre el mismo GGUF, lo que lo hace útil en proyectos de validación de backends de inferencia.
- Experimentación con cuantización de 3 bits en memoria unificada: permite medir calidad y latencia de IQ3_S en un equipo de escritorio con GPU integrada AMD, un escenario poco cubierto por los stacks habituales.
- Desarrollo de kernels y portabilidad a ROCm: los programas `.loom` generados y el `REPORT.md` sirven como referencia reproducible para quien trabaje en `loom-port` o en `hrx-system`.
- Servicio de un solo usuario en estación de trabajo: con concurrencia 1 y `completion_spin_ns=4294967295` (espera activa), encaja en flujos interactivos de un único operador más que en servidores multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo en la información disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) «no se han vuelto a medir» para este paquete, y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como «not yet re-measured», es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El checkpoint es de 27B en IQ3_S, pero el paquete no publica cifras de memoria; el preset usa `--pool_backing=fixed`, que reserva el pool por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), con memoria unificada; el dispositivo se selecciona con `--device=amdgpu://?completion_spin_ns=4294967295`.
- Otras GPU: no se documentan. No hay datos de compatibilidad con A100, H100 ni RTX 4090.
- Despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`, aunque para este borrador hay que compilarlo desde el commit `85a695125d` de `loom-port` con Bazel) o Lemonade (`lemonade pull loom-draft/ISTA-DASLab-Qwen3.8-27B-GSQ-RCO-loom`, con la salvedad de que las versiones publicadas aún no sirven estos programas).
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han vuelto a realizar.
- Concurrencia máxima: 1 petición simultánea.

## Comparativa con modelos similares

No hay datos de rendimiento ni de arquitectura del checkpoint base en la información proporcionada, por lo que no es posible una comparativa cuantitativa fiable. A modo de referencia estructural:

| Aspecto | Este paquete (Loom, IQ3_S) | Checkpoint base GGUF (`ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF`) | Runtime genérico llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF `IQ3_S` | GGUF `IQ3_S` |
| Licencia | MIT | no disponible | según el checkpoint |
| Contexto | 40.960 tokens por petición | no disponible | según configuración |
| Hardware objetivo | AMD Strix Halo (gfx1151) | multiplataforma | multiplataforma |
| Estado | Borrador de runtime, gates sin medir | publicado | maduro |
| API | OpenAI-compatible vía `loom-serve` | según runtime | según runtime |

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Todas las puertas de corrección figuran como «not yet re-measured»: no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp en este paquete.
- La cuantización IQ3_S es agresiva (3 bits); no se publican métricas de degradación de calidad frente al modelo en precisión completa.
- Tool calling, razonamiento, esfuerzo de razonamiento y muestreo están marcados como «no determinados»: no deben asumirse en producción sin verificación previa.
- La entrada de imagen no está soportada por Loom, aunque el modelo upstream sí la tiene.
- Concurrencia limitada a 1 petición: no apto para servir a múltiples usuarios simultáneos.
- El límite de salida del preset es de 4.096 tokens; respuestas más largas requieren ajustar la configuración.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; dependen del modelo base.
- Licencia MIT en el paquete; la licencia y condiciones del checkpoint base deben verificarse por separado antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ISTA-DASLab-Qwen3.8-27B-GSQ-RCO-loom
- Checkpoint base: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit usado para generar: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
