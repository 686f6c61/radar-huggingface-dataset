# loom-draft/ttindall-Qwen3.8-27B-Defiance-Uncensored-MTP-loom

## Resumen

`loom-draft/ttindall-Qwen3.8-27B-Defiance-Uncensored-MTP-loom` es un paquete de ejecución para el runtime AMD Loom, no un modelo entrenado desde cero. El repositorio empaqueta el checkpoint GGUF `Qwen3.8-27B-Defiance-Uncensored-IQ4_XS.gguf` de `ttindall/Qwen3.8-27B-Defiance-Uncensored-MTP-GGUF` en forma de programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` (sin LLM en el bucle de generación).

El interés del paquete es de infraestructura: permite servir el modelo sobre GPUs AMD mediante `loom-serve` y la API compatible con OpenAI `/v1/chat/completions`, con una ventana de 40.960 tokens por petición y un máximo de 4.096 tokens de salida. El objetivo declarado es el hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Se trata de un *draft runtime*: los programas se generaron con el commit `85a695125d` de `loom-port` sobre ROCm/hrx-system `cffb8e5e85`, y ni hrx-loom 0.3.0 ni Lemonade pueden servirlos todavía sin compilar `loom-serve` desde ese mismo commit. El repositorio tiene 0 descargas y 0 likes, y el tamaño publicado es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete solo distribuye programas Loom y la configuración `llm_config.json` del checkpoint base) |
| Parametros totales | 27B (según el nombre del checkpoint base; no verificado en los metadatos) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | IQ4_XS (GGUF); el paquete Loom no redistribuye pesos cuantizados adicionales |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` + `weights.loom`, generados a partir de un GGUF IQ4_XS; incluye `tokenizer.json`, `llm_config.json`, `model.json` y `model.json.lock` |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna del checkpoint base en la documentación disponible: el paquete Loom es una capa de compilación y ejecución, y no describe capas, mecanismo de atención ni datos de entrenamiento. El nombre del checkpoint (`Qwen3.8-27B-Defiance-Uncensored-MTP`) sugiere un modelo de la familia Qwen con 27.000 millones de parámetros y soporte de *multi-token prediction* (MTP), pero estos datos no están confirmados en los ficheros del repositorio.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El único dato técnico verificable es que el paquete se genera con `loom-port` a partir del GGUF `IQ4_XS` sin modificar el checkpoint, y que la generación de programas se hizo sin LLM en el bucle. La tarjeta indica además que la decodificación especulativa no aplica (`not applicable`) en esta configuración.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, con 4.096 tokens máximos de salida (límite del preset `max_tokens`).
- Concurrencia: 1 petición simultánea.
- Tool calling: estado "not determined" en la matriz de características del autor.
- Razonamiento / modo thinking: estado "not determined".
- *Reasoning effort*: estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada y salida de audio: estado "not determined".
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "not determined".
- Multilingüismo: no disponible.
- Decodificación especulativa: no aplicable.

## Casos de uso

- Servicio local de chat sobre Strix Halo: el paquete está pensado para ejecutarse en un AMD Ryzen AI Max+ 395 con `loom-serve` y exponer un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptar el código.
- Integración con Lemonade: el flujo documentado (`lemonade pull loom-draft/ttindall-Qwen3.8-27B-Defiance-Uncensored-MTP-loom`) facilita desplegar el modelo en entornos que ya usan ese servidor, aunque la tarjeta advierte de que la versión publicada aún no puede servir estos programas.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición se pueden resumir o analizar contratos, informes o expedientes de decenas de miles de palabras en una sola llamada, siempre que se respete el límite de 4.096 tokens de salida.
- Evaluación de runtimes alternativos: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que permiten comparar Loom frente a llama.cpp sobre el mismo GGUF, útil para equipos que validan motores de inferencia en AMD.
- Reproducción de entornos de desarrollo: al fijar versiones de `loom-port`, `hrx-system` y los ficheros fuente con SHA-256 en `model.json.lock`, el paquete sirve para reproducir exactamente una build concreta en máquinas de laboratorio.
- Pruebas de integración de API: el endpoint `/v1/chat/completions` con un único request concurrente es adecuado para tests de integración de clientes, pipelines de prompts y validación de contratos de API antes de pasar a un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para Strix Halo "not yet re-measured" y que todas las puertas de corrección aparecen como "not yet re-measured", por lo que no hay evidencia registrada de rendimiento ni de fidelidad numérica frente a llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. El checkpoint es de 27B en cuantización IQ4_XS, pero el paquete no publica cifras de memoria.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el dispositivo `amdgpu://` en `loom-serve`.
- GPU recomendadas: no disponible; no se documentan NVIDIA ni otras AMD.
- Compatibilidad con GPU de consumo: no confirmada. El único hardware mencionado es el SoC Strix Halo.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de `loom-port`) y Lemonade; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Ajustes de ejecución documentados: `completion_spin_ns=4294967295` (espera activa de completions en GPU, consume CPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/ttindall-Qwen3.8-27B-Defiance-Uncensored-MTP-loom | 27B (según nombre) | 40.960 tokens | No disponible | MIT | Paquete Loom para AMD Strix Halo |
| ttindall/Qwen3.8-27B-Defiance-Uncensored-MTP-GGUF | 27B (según nombre) | no disponible | No disponible | MIT (según este paquete) | GGUF IQ4_XS, modelo base |
| Qwen3.8-27B genérico | 27B (según nombre) | no disponible | No disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un *draft runtime*: los programas requieren un `loom-serve` compilado desde el commit `85a695125d` de `loom-port`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en producción con múltiples usuarios.
- Límite de 4.096 tokens de salida por petición, fijado por el preset `max_tokens`.
- La entrada de imagen no está soportada por Loom aunque el modelo upstream sí la soporte.
- Tool calling, modo thinking, *reasoning effort*, audio y muestreo figuran como "not determined": no hay garantía de que funcionen.
- Todas las puertas de corrección (`golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) están sin medir, por lo que no hay evidencia de que la salida coincida con llama.cpp.
- El nombre del checkpoint incluye "Uncensored", lo que sugiere que el ajuste elimina o relaja filtros de seguridad del modelo original; no se documenta el alcance de esa modificación ni sus implicaciones para uso en producción.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinación del checkpoint base.
- La licencia MIT se declara en los metadatos del paquete, pero no se aclara si cubre también los términos del checkpoint upstream.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño publicado es 0,0 GB, lo que indica que los ficheros pueden no estar subidos o que el paquete está incompleto.
- El ejemplo de `curl` usa el identificador `HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF`, distinto del checkpoint base declarado, lo que puede provocar confusión al configurar clientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ttindall-Qwen3.8-27B-Defiance-Uncensored-MTP-loom
- Checkpoint base GGUF: https://huggingface.co/ttindall/Qwen3.8-27B-Defiance-Uncensored-MTP-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
