# loom-draft/unsloth-Qwen3.5-2B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-2B-loom` es un paquete de despliegue para el runtime AMD Loom (proyecto hrx-system de ROCm) que empaqueta el checkpoint GGUF `Qwen3.5-2B-UD-Q4_K_XL.gguf` de Unsloth, derivado del modelo Qwen3.5-2B. No es un modelo entrenado desde cero ni un fine-tune: es una conversión de formato generada con la herramienta `loom-port`, que traduce el GGUF a programas `.loom` y una tarjeta `model.json` para ejecutar el modelo sobre GPUs AMD (en concreto Strix Halo, gfx1151).

El interes del paquete es de infraestructura: permite servir Qwen3.5-2B con una API compatible con OpenAI (`/v1/chat/completions`) sin depender de llama.cpp, con un pool de memoria fijo y espera activa de finalizaciones de GPU. Es un borrador (draft) publicado el 15 de diciembre de 2026, con 46 descargas y 0 likes, y el propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo: hace falta compilar `loom-serve` desde un commit concreto de loom-port.

Al tratarse de un paquete de runtime sobre un GGUF ajeno, la mayor parte de las especificaciones del modelo base (parametros, contexto de entrenamiento, datos, benchmarks) no estan documentadas en la informacion disponible; la ficha refleja lo que el paquete declara y marca explicitamente lo que falta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B; el paquete solo declara el GGUF de origen) |
| Parametros totales | no disponible (el nombre indica 2B; no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de Unsloth, cuantizacion dinamica Q4) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `weights.loom` + `tokenizer.json` + `llm_config.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Pipeline declarado | image-text-to-text (el paquete Loom no soporta entrada de imagen) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3.5-2B ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es el pipeline de empaquetado: `loom-port` (commit `c78994a957`) genera, sin LLM en el bucle, los programas `.loom` a partir del GGUF `Qwen3.5-2B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.5-2B-GGUF` (revision `f6d5376`), compilados contra ROCm/hrx-system `4804a0259e` con backports de runtime.

El paquete declara las siguientes caracteristicas de runtime: API estilo OpenAI, contexto de 40.960 tokens, 1 peticion concurrente, maximo de 4.096 tokens de salida, y soporte de espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). Tool calling, modo de razonamiento y muestreo aparecen como "not determined"; decodificacion especulativa y "reasoning effort" como "not applicable"; entrada de imagen como no soportada por Loom (aunque el modelo upstream si la tiene).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante `/v1/chat/completions` (formato OpenAI).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y prompts extensos.
- Tool calling / function calling: estado "not determined" en la tarjeta; no hay evidencia registrada de que funcione.
- Razonamiento / thinking mode: estado "not determined"; no hay evidencia registrada.
- Entrada de imagen: no soportada por el runtime Loom, pese a que el modelo upstream la admite.
- Entrada/salida de audio: no aplicable.
- Multilingue: no disponible (idiomas no declarados).
- Concurrencia: limitada a 1 peticion simultanea.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined"; la puerta `sampling` no tiene ejecucion registrada.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: desplegar un asistente conversacional con API compatible con OpenAI en un Ryzen AI Max+ 395, usando `loom-serve` con pool de memoria fijo para evitar crecimiento elastico de memoria.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, resumir o extraer informacion de contratos, informes o transcripciones sin enviar datos a la nube.
- Evaluacion de la pila Loom frente a llama.cpp: usar el paquete como banco de pruebas para las puertas de correctitud (`golden`, `compare`, `kl`, `sampling`, `agent`) y comparar tokens greedy y log-probs contra la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de integraciones OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (SDK de OpenAI, frameworks de agentes) al endpoint local cambiando solo la URL base.
- Despliegue en entornos con requisitos de licencia permisiva: el paquete y el modelo base se publican bajo MIT, lo que facilita su uso comercial y su redistribucion interna.
- Inferencia de un solo usuario en estacion de trabajo: con 1 peticion concurrente y 4.096 tokens de salida maxima, encaja en escenarios de asistencia personal (redaccion, resumen, preguntas sobre codigo) donde no se necesita throughput agregado.
- Base para portar otros GGUF a Loom: el repositorio sirve como referencia de estructura (`model.json`, `program/*.loom`, `weights.loom`, `tokenizer.json`, `info.json`, `REPORT.md`) para generar paquetes equivalentes con `loom-port`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que ninguna de las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint es un GGUF UD-Q4_K_XL de un modelo de 2B, pero el paquete no publica cifras de memoria.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el runtime ROCm/hrx-system.
- Compatibilidad con GPU consumer NVIDIA: no documentada; el paquete esta generado contra el backend AMD de Loom (`amdgpu://`).
- Cabe en GPU consumer: no confirmado para el paquete Loom; para el GGUF de origen no hay datos en esta informacion.
- Opciones de despliegue:
  - Lemonade: `lemonade pull loom-draft/unsloth-Qwen3.5-2B-loom` (el autor advierte de que las versiones publicadas de Lemonade y hrx-loom 0.3.0 aun no pueden servirlo).
  - `loom-serve` compilado desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
  - Descarga con `loom-fetch huggingface:loom-draft/unsloth-Qwen3.5-2B-loom:chat --output=Qwen3.5-2B`.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han vuelto a realizar.

## Comparativa con modelos similares

No hay datos de rendimiento del paquete que permitan una comparativa cuantitativa. A nivel estructural, la alternativa directa es el propio GGUF de origen servido con llama.cpp, y el paquete de Unsloth como distribucion del checkpoint.

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.5-2B-loom` | no disponible (nombre indica 2B) | 40.960 tokens por peticion | sin mediciones registradas | MIT | Hugging Face, 46 descargas, runtime draft |
| `unsloth/Qwen3.5-2B-GGUF` (origen) | no disponible | no disponible | no disponible | no disponible en esta informacion | Hugging Face |
| Qwen3.5-2B servido con llama.cpp | no disponible | no disponible | referencia usada por las puertas de correctitud | no disponible | llama.cpp |

## Limitaciones y advertencias

- Runtime en borrador: el autor indica que hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit especifico de loom-port.
- Sin evidencia de correctitud: ninguna de las puertas (`golden`, `compare`, `kl`, `sampling`, `agent`, etc.) tiene ejecucion registrada en Strix Halo; no hay garantia documentada de que la salida coincida con llama.cpp.
- Tool calling y modo de razonamiento sin determinar: no se debe asumir que funcionen en produccion sin validarlos.
- Sin soporte de imagen en Loom, aunque el modelo upstream la admite: el pipeline declarado es image-text-to-text, pero la tarjeta marca la entrada de imagen como no soportada.
- Concurrencia limitada a 1 peticion: no apto para servir a multiples usuarios simultaneos sin escalado horizontal.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`), inferior al contexto de 40.960 tokens.
- Idiomas no declarados: no hay confirmacion del soporte multilingue del modelo base en esta informacion.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo de 2B, cabe esperar limitaciones propias de su escala, pero no hay datos que lo confirmen.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-2B y del GGUF de Unsloth, no detallada aqui.
- Dependencia de hardware AMD: el paquete esta generado para `amdgpu://` (gfx1151); no hay ruta documentada para NVIDIA u otros backends.
- Los resultados de busqueda web sobre "Loom" corresponden a productos no relacionados (grabador de pantalla, marca de ropa) y no aportan informacion tecnica sobre este paquete.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-2B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
