# loom-draft/AtomicChat-LFM3-1.7B-Uncensored-loom

## Resumen

AtomicChat-LFM3-1.7B-Uncensored-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario loom-draft a partir del checkpoint GGUF sin modificar `AtomicChat/LFM3-1.7B-Uncensored-GGUF` (concretamente el fichero `LFM3-1.7B-Uncensored-AD-Q4_K_M.gguf`). No es un modelo entrenado desde cero ni un fine-tune nuevo: es una conversión de formato orientada a ejecutar el modelo base sobre GPUs AMD mediante el runtime hrx-loom y el ecosistema Lemonade.

El modelo subyacente es LFM3-1.7B en su variante "Uncensored", un transformer de aproximadamente 1.700 millones de parámetros con cuantización Q4_K_M. El paquete se etiqueta específicamente para Strix Halo (APUs AMD de gama alta con memoria unificada) y declara una ventana de contexto de 40.960 tokens por petición, con 1 petición concurrente y un máximo de 4.096 tokens de salida según el preset.

Su relevancia es de nicho pero práctica: permite ejecutar un modelo de 1.7B en hardware AMD Strix Halo con un servidor compatible con la API de OpenAI (`/v1/chat/completions`) y con rendimiento medido frente a llama.cpp ROCm. Es un artefacto en estado de borrador (runtime draft), por lo que su uso en producción requiere compilar `loom-serve` desde un commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, modelo base LiquidAI/LFM3-1.7B); detalles internos no disponibles |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF `LFM3-1.7B-Uncensored-AD-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json`) |
| Peticiones concurrentes | 1 |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (amdgpu) |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El paquete no aporta información sobre la arquitectura interna del modelo base más allá de su nombre (LFM3, familia de LiquidAI) y su tamaño de 1.7B parámetros. Tampoco documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. La variante "Uncensored" indica que el checkpoint base de AtomicChat ha sido ajustado para reducir rechazos, pero no se especifica la metodología de ese ajuste en la información disponible.

La innovación técnica del artefacto no está en el modelo sino en el runtime: los programas `.loom` se generan con la herramienta loom-port (commit `85a695125d`) contra ROCm/hrx-system (commit `cffb8e5e85`), sin intervención de un LLM en el bucle de generación. El servidor `loom-serve` expone una API compatible con OpenAI y soporta opciones de ajuste como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (memoria preasignada). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno.
- Capacidad de tool calling: no determinada en la información disponible.
- Razonamiento / modo thinking: no determinado en la información disponible.
- Razonamiento con esfuerzo variable (reasoning effort): no aplicable.
- Decodificación especulativa: no aplicable (sin drafter ni cabezal MTP).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (sampling): no determinado en la información disponible.
- Concurrencia: 1 petición simultánea.
- Salida máxima: 4.096 tokens por petición según el preset.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptar el código.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto se pueden resumir o extraer información de contratos, informes o expedientes de decenas de páginas sin salir del equipo.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware local, los datos no salen de la máquina, lo que encaja en flujos con datos sensibles.
- Prototipado de aplicaciones de chat sobre GPU AMD: el servidor compatible con OpenAI permite integrar el modelo en frameworks de agentes o interfaces de chat para validar ideas antes de escalar a modelos mayores.
- Evaluación comparativa de runtimes (Loom frente a llama.cpp ROCm): el paquete incluye mediciones reproducibles de decode y prefill que sirven para decidir qué motor usar en un despliegue concreto.
- Tareas de chat de baja latencia en un único usuario: con 1 petición concurrente y un modelo de 1.7B cuantizado a Q4_K_M, es adecuado para uso interactivo individual más que para servicio multiusuario.
- Integración en pipelines de desarrollo con Lemonade: el comando `lemonade pull` simplifica la descarga y el arranque, útil para equipos que ya usan ese ecosistema.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD DevLab Dispatch Strix Halo (límite de potencia de 85 W), comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 149,2 | +1 % |
| Decode tok/s, contexto de 2k | 144,4 | +2 % |
| Decode tok/s, contexto de 32k | 115,3 | +2 % |
| Prefill tok/s, documento de 1k | 5660,9 | +1 % |
| Prefill tok/s, documento de 2k | 5197,9 | -2 % |
| Prefill tok/s, documento de 8k | 3083,9 | -40 % |
| Prefill tok/s, documento de 16k | 1906,0 | -58 % |
| Prefill tok/s, documento de 32k | 1053,5 | -74 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodología: mediana de 6 sesiones, con 3 muestras para decode_32k y prefill_8k, 4 muestras para decode_2k y una muestra para el resto; Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp ROCm `-ngl 99 -cram 0 -c 65536 -np 1`. Medido el 2026-12-19 en un runner X2-LA05-S01-D01. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) × 100 %. No hay datos de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de 1.7B en Q4_K_M ocupa del orden de 1 GB de pesos, pero el paquete no publica cifras de memoria.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), según los runners de AMD DevLab usados en las mediciones.
- Compatibilidad con GPU consumer: no se documenta soporte para NVIDIA ni para GPUs AMD discretas; el paquete está etiquetado para `strix-halo` y `amdgpu`.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/AtomicChat-LFM3-1.7B-Uncensored-loom`) y descarga con `loom-fetch`.
- Runtime alternativo: llama.cpp ROCm se usa como referencia de rendimiento, pero el paquete `.loom` en sí requiere hrx-loom.
- Nota de runtime: las versiones publicadas hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: 149,2 tok/s de decode en prompt corto, 115,3 tok/s a 32k de contexto y 1053,5 tok/s de prefill a 32k en Strix Halo a 85 W (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AtomicChat-LFM3-1.7B-Uncensored-loom | 1.7B | 40.960 tokens | MIT | Loom (`.loom` + `model.json`) | Runtime draft para AMD Strix Halo; rendimiento medido frente a llama.cpp ROCm |
| AtomicChat/LFM3-1.7B-Uncensored-GGUF | 1.7B | no disponible | MIT | GGUF (Q4_K_M) | Checkpoint base sin modificar; ejecutable con llama.cpp y otros motores GGUF |
| LiquidAI/LFM3-1.7B | 1.7B | no disponible | no disponible | no disponible | Modelo original de LiquidAI citado como identificador en la API del paquete |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de estos modelos entre sí.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Corrección sin verificar: las puertas de calidad `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantía publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por preset, lo que restringe su uso como servicio multiusuario.
- Sin decodificación especulativa ni cabezal MTP, por lo que no se puede acelerar la generación con drafting.
- El rendimiento de prefill cae hasta un 74 % frente a llama.cpp en documentos de 32k tokens, por lo que no es la mejor opción para cargas con prompts muy largos.
- La variante "Uncensored" reduce los rechazos del modelo base; conviene evaluar el riesgo de contenido inapropiado y sesgos antes de usarla en aplicaciones de cara al público.
- Riesgo de alucinación propio de un modelo de 1.7B: no hay datos publicados de evaluación que permitan acotarlo.
- Idiomas soportados no disponibles; no se puede asumir un buen rendimiento en castellano sin probarlo.
- Licencia MIT: permite uso comercial, pero el modelo base y los componentes de hrx-loom pueden tener condiciones adicionales no detalladas en la información disponible.
- Compatibilidad restringida a hardware AMD Strix Halo; no se documenta soporte para NVIDIA ni para otras GPUs AMD.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-LFM3-1.7B-Uncensored-loom
- Modelo base en Hugging Face: https://huggingface.co/AtomicChat/LFM3-1.7B-Uncensored-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50521882258
