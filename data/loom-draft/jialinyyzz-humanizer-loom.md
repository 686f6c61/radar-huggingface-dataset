# loom-draft/jialinyyzz-humanizer-loom

## Resumen

`loom-draft/jialinyyzz-humanizer-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF cuantizado en Q4_K_M de `jialinyyzz/humanizer` (un modelo de 12B parámetros según el nombre del fichero `humanizer-12b-Q4_K_M.gguf`) como programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` en el commit `85a695125d` sin intervención de un LLM en el proceso.

El objetivo es ejecutar ese GGUF sobre GPUs AMD con el stack ROCm/hrx-system, en concreto el APU Ryzen AI Max+ 395 «Strix Halo» (gfx1151), exponiendo una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`. Es relevante porque ilustra el ecosistema emergente de paquetes portables para hardware AMD, aunque se trata de un borrador: el runtime publicado (hrx-loom 0.3.0 y Lemonade) todavía no puede servirlo y las mediciones de rendimiento y corrección no se han vuelto a medir.

El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base `jialinyyzz/humanizer`; no se detalla en la información proporcionada) |
| Parametros totales | 12B (según el nombre del fichero `humanizer-12b-Q4_K_M.gguf`; no confirmado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Modelo base | `jialinyyzz/humanizer` @ `2e57b65` |
| Generador del paquete | loom-port `85a695125d`, contra ROCm/hrx-system `cffb8e5e85` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: la ficha del paquete Loom solo documenta el empaquetado. Se sabe que el checkpoint de origen es `jialinyyzz/humanizer` en su variante `humanizer-12b-Q4_K_M.gguf`, un GGUF cuantizado en Q4_K_M de un modelo de 12B parámetros, y que el paquete se genera a partir de ese fichero sin modificar los pesos.

La innovación técnica del paquete no está en el modelo sino en el runtime: `loom-port` compila programas `.loom` específicos para el dispositivo AMD objetivo (gfx1151) y `loom-serve` los ejecuta con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente y un `REPORT.md` con la metodología de medición.

## Capacidades

- Generación de texto y conversación multi-turno a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición.
- Hasta 4.096 tokens de salida por respuesta (límite del preset).
- Concurrencia limitada a una petición simultánea.
- Tool calling: no aplicable según la ficha del paquete.
- Razonamiento / modo thinking: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo de origen sí la soporta.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo de origen sí las soporta.
- Muestreo (temperatura, top_k, semilla): estado no determinado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de modelos sobre hardware AMD Strix Halo: el paquete permite medir el rendimiento de un GGUF de 12B en Q4_K_M sobre el APU Ryzen AI Max+ 395 con el stack ROCm/hrx-system, sin depender de CUDA.
- Prototipado de aplicaciones con API OpenAI: `loom-serve` expone `/v1/chat/completions`, de modo que un cliente existente puede apuntar a `http://127.0.0.1:8080` cambiando únicamente la URL base y el nombre del modelo.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, el modelo puede resumir o analizar documentos extensos en una sola pasada, aunque con una sola petición concurrente.
- Desarrollo de kernels y validación de portabilidad: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `kl`, `compare`) que permiten comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF.
- Integración con Lemonade: el comando `lemonade pull loom-draft/jialinyyzz-humanizer-loom` está previsto como vía de instalación, aunque el runtime publicado todavía no puede servir estos programas.
- Banco de pruebas para el ecosistema Loom: al ser un paquete borrador generado con `loom-port`, sirve para validar el flujo de generación, empaquetado y servicio antes de que llegue una release estable de hrx-loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha indica explícitamente que los resultados para este paquete «aún no se han vuelto a medir» en Strix Halo (gfx1151), y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como «not yet re-measured». Una puerta sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 12B parámetros en Q4_K_M, la estimación habitual ronda los 7-8 GB de pesos, más KV cache para 40.960 tokens de contexto; la ficha no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), con memoria unificada del APU.
- GPU recomendadas: no disponible; el paquete está orientado específicamente a AMD con ROCm/hrx-system, no a NVIDIA.
- Despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`), o Lemonade (`lemonade pull`), aunque el runtime publicado no puede servir estos programas todavía.
- Runtime alternativo: es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (no se han vuelto a medir).
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `loom-draft/jialinyyzz-humanizer-loom` | 12B (según nombre del fichero) | 40.960 tokens | MIT | Paquete Loom borrador, solo AMD/Strix Halo |
| `jialinyyzz/humanizer` (GGUF original) | 12B (según nombre del fichero) | no disponible | no disponible en la información proporcionada | GGUF estándar, ejecutable con llama.cpp |
| Otros modelos de 12B en Q4_K_M | 12B | variable | variable | no disponible |

No se dispone de datos de rendimiento comparativos publicados para este paquete, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un borrador de runtime: hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Las mediciones de rendimiento y las puertas de corrección no se han vuelto a medir en Strix Halo; no hay evidencia de que la salida coincida con llama.cpp.
- Concurrencia de una sola petición: no es adecuado para cargas con múltiples usuarios simultáneos.
- La ficha del paquete no documenta sesgos, riesgo de alucinación ni idiomas soportados del modelo base; esa información debe consultarse en `jialinyyzz/humanizer`.
- Loom no soporta entrada de imagen ni audio, aunque el modelo de origen sí lo hace: esas capacidades se pierden en este paquete.
- Tool calling, modo thinking y decodificación especulativa no son aplicables en este paquete.
- El muestreo (temperatura, top_k, semilla) está marcado como «no determinado».
- Licencia MIT según la ficha, pero conviene verificar la licencia del checkpoint base antes de uso comercial en producción.
- El repositorio ocupa 0.0 GB y no registra descargas ni likes; es un artefacto experimental sin validación de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/jialinyyzz-humanizer-loom
- Modelo base: https://huggingface.co/jialinyyzz/humanizer
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sistema ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
