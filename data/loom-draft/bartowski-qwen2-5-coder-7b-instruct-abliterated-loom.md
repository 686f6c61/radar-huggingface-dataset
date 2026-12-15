# loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF`, en su variante cuantizada Q4_K_M. No es un modelo entrenado desde cero: es un artefacto de compilación que traduce el GGUF original a programas Loom ejecutables sobre GPUs AMD mediante el runtime `hrx-loom` (ROCm/hrx-system). El autor es `loom-draft` y la generación se realizó con `loom-port` en modo automático, sin intervención de un LLM en el bucle.

El modelo subyacente es Qwen2.5-Coder-7B-Instruct en su versión "abliterated", una variante de la familia Qwen2.5-Coder de 7.000 millones de parámetros orientada a generación de código y con las capas de rechazo eliminadas. Este paquete Loom está pensado específicamente para hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y expone una API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia es limitada y experimental: se trata de un runtime en estado de borrador (`loom-draft`) que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir, y cuyas mediciones de rendimiento y puertas de corrección aún no se han vuelto a medir en Strix Halo. Resulta útil únicamente como artefacto de evaluación del ecosistema Loom sobre GPUs AMD, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder, modelo base); empaquetado como programas Loom generados |
| Parametros totales | 7B (según el nombre del modelo base; no se detalla en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`program/*.loom`, `weights.loom`, `model.json`, `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md`) derivado de GGUF Q4_K_M |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. La variante "abliterated" es un ajuste que elimina las direcciones de rechazo en las capas del modelo, lo que modifica su comportamiento ante peticiones que el modelo original rechazaría. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

El artefacto Loom en sí no implica entrenamiento adicional: es una traducción del GGUF Q4_K_M a programas Loom generados por `loom-port` (commit `40c6eb6cf9`), compilados contra ROCm/hrx-system (`4804a0259e`) con backports del runtime. El paquete incluye `model.json` y `model.json.lock` con los hashes SHA-256 de los ficheros fuente, verificados por `loom-fetch`, y un `REPORT.md` que documenta cómo se midieron los valores de la tarjeta. El servidor `loom-serve` expone la API OpenAI-style y admite los parámetros `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generación de texto y código (capacidad heredada de Qwen2.5-Coder-7B-Instruct).
- API compatible con OpenAI en `/v1/chat/completions`.
- Contexto de 32.768 tokens por petición y hasta 4.096 tokens de salida.
- Concurrencia de 1 petición simultánea.
- Tool calling: no determinado en la ficha del autor.
- Razonamiento / thinking: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no determinado.
- Entrada/salida de audio: no determinado.
- Muestreo: no determinado.
- Multilingüismo: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Evaluación del runtime Loom sobre Strix Halo: ejecutar el paquete con `loom-serve` en un Ryzen AI Max+ 395 para validar el pipeline `loom-port` y comparar su salida con la referencia de llama.cpp sobre el mismo GGUF. Es el uso principal declarado en la tarjeta.
- Generación de código en entornos AMD locales: el modelo base Qwen2.5-Coder-7B-Instruct está orientado a tareas de programación y el paquete permite servirlo vía API OpenAI-style en una GPU AMD integrada, útil para asistencia de código en estaciones de trabajo sin GPUs NVIDIA.
- Integración con clientes compatibles con OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que hablen ese protocolo, siempre que se asuma la limitación de 1 petición concurrente.
- Pruebas de puertas de corrección: la tarjeta define puertas `golden`, `compare`, `kl`, `consistency`, `agent`, `sampling`, `logits` y `decision` frente a llama.cpp; el paquete sirve para ejecutarlas cuando se vuelvan a medir en Strix Halo.
- Prototipado de despliegue con Lemonade: el flujo `lemonade pull` permite descargar el paquete, aunque la tarjeta advierte que la versión publicada de Lemonade todavía no puede servirlo.
- Experimentación con modelos "abliterated": para investigadores que estudian el efecto de eliminar capas de rechazo en modelos de código, este paquete ofrece una ruta de ejecución reproducible con hashes verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "aún no se han vuelto a medir", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta.
- VRAM estimada: no disponible en la información proporcionada; el checkpoint de origen es Q4_K_M de un modelo de 7B, lo que en GGUF suele rondar los 4-5 GB, pero el paquete Loom no declara el consumo.
- GPU recomendadas: Strix Halo (gfx1151) es la única plataforma mencionada; no se indican A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible (el runtime apunta a `amdgpu://`).
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descarga, Lemonade (`lemonade pull`). vLLM, llama.cpp, Ollama y TGI no se mencionan para este paquete.
- Latencia y throughput: no disponibles; la tarjeta no incluye mediciones.
- Nota de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom` | 7B | 32.768 | Paquete Loom (desde GGUF Q4_K_M) | MIT | Hugging Face (0 descargas, 0 likes) |
| `bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF` | 7B | no disponible en la ficha | GGUF | MIT (según modelo base) | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (original) | 7B | 32.768 (según familia Qwen2.5) | safetensors / GGUF | Apache 2.0 (según familia Qwen2.5) | Hugging Face |

La comparativa se limita al modelo base GGUF y a la variante original de Qwen2.5-Coder-7B-Instruct; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre ellos.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; requiere compilación manual de `loom-serve`.
- Sin mediciones: todas las puertas de corrección y los resultados de rendimiento en Strix Halo figuran como "not yet re-measured".
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en producción con múltiples usuarios.
- Salida máxima de 4.096 tokens por petición (preset `max_tokens`).
- Tool calling, entrada de imagen, audio y muestreo figuran como "not determined": no hay evidencia de que funcionen correctamente.
- La variante "abliterated" elimina capas de rechazo, lo que puede aumentar el riesgo de generar contenido dañino o inapropiado; debe evaluarse antes de cualquier uso expuesto a usuarios.
- Riesgo de alucinación inherente a modelos de 7B, no cuantificado en la información disponible.
- Idiomas soportados no declarados.
- Licencia MIT declarada en la tarjeta, pero el modelo base Qwen2.5-Coder tiene su propia licencia (Apache 2.0 según la familia); conviene verificar la compatibilidad antes de uso comercial.
- Hardware objetivo muy específico (AMD Strix Halo, gfx1151); no hay evidencia de funcionamiento en otras GPUs.
- El paquete no incluye datos de sesgos conocidos ni de evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-abliterated-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
