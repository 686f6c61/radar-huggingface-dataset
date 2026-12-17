# loom-draft/mradermacher-Qwen3.5-122B-A10B-Claude-Distill-v2-i1-loom

## Resumen

Este repositorio no contiene un modelo entrenado de forma independiente, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `mradermacher/Qwen3.5-122B-A10B-Claude-Distill-v2-i1-GGUF`, en su variante de cuantización IQ2_S. El paquete lo publica el usuario `loom-draft` y se orienta a la ejecución del modelo sobre GPUs AMD, en concreto el acelerador integrado Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante el runtime `hrx-loom` y el servidor `loom-serve`.

El modelo subyacente es un Qwen3.5 de 122.000 millones de parámetros totales con 10.000 millones activos, lo que indica una arquitectura de mezcla de expertos (MoE), y una variante destilada a partir de trazas de Claude. La relevancia de este repositorio es de infraestructura más que de investigación: demuestra la portabilidad de un GGUF de gran tamaño a un runtime alternativo a llama.cpp con API compatible con OpenAI, aunque el propio autor advierte de que se trata de un runtime en borrador y de que las mediciones de rendimiento y las puertas de corrección aún no se han vuelto a medir.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) según la nomenclatura del modelo base (Qwen3.5-122B-A10B); detalles internos no disponibles |
| Parámetros totales | 122B (según el nombre del modelo base) |
| Parámetros activos | 10B (según el nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (límite del paquete Loom) |
| Tipos de cuantización | IQ2_S (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`program/*.loom`, `weights.loom`) generado desde GGUF IQ2_S |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Runtime | hrx-loom 0.3.0 (con backports de loom-port `c78994a957`) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente corresponde a la familia Qwen3.5 en configuración MoE, con 122.000 millones de parámetros totales y 10.000 millones activos por token, según se deduce del identificador `Qwen3.5-122B-A10B`. La variante `Claude-Distill-v2` indica un proceso de destilación a partir de salidas de Claude, aunque no se dispone de detalles sobre el dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El sufijo `i1` corresponde a la convención de cuantizaciones de mradermacher.

El valor técnico de este repositorio concreto reside en la capa de ejecución: `loom-port` (generador sin LLM en el bucle) traduce el GGUF a programas Loom que ejecuta `hrx-loom` sobre ROCm. El paquete fija el pool de memoria con `--pool_backing=fixed` y permite espera activa de finalizaciones de GPU con `completion_spin_ns=4294967295`. No se documentan innovaciones de decodificación especulativa (marcada como no aplicable) ni de atención lineal.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por petición.
- Salida limitada a 4.096 tokens por respuesta.
- Tool calling: estado "no determinado" en la tarjeta del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el esfuerzo de razonamiento figura como no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la admite.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): no determinado.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Concurrencia: una única petición simultánea.

## Casos de uso

- Inferencia local en equipos con Ryzen AI Max+ 395: el paquete está pensado para ejecutar un MoE de 122B en cuantización IQ2_S sobre la GPU integrada gfx1151, sin depender de llama.cpp.
- Servidor compatible con OpenAI en estación de trabajo: `loom-serve` expone `/v1/chat/completions`, lo que permite conectar clientes y SDK existentes sin adaptar el código.
- Evaluación de runtimes alternativos: útil para comparar la fidelidad numérica de Loom frente a llama.cpp mediante las puertas `golden`, `compare` y `kl` descritas en la tarjeta.
- Pruebas de portabilidad de GGUF a ROCm: el flujo `loom-fetch` + `loom-serve` sirve para validar la conversión de checkpoints GGUF a programas Loom en hardware AMD.
- Experimentación con modelos destilados de gran tamaño en memoria unificada: la cuantización IQ2_S reduce el peso del checkpoint para encajar en el presupuesto de memoria del sistema.
- Integración con Lemonade: el paquete se puede instalar con `lemonade pull`, lo que facilita su uso en entornos de escritorio con esa plataforma.
- Referencia para desarrolladores de kernels: los programas generados y las pruebas `kernel_tests` permiten auditar la corrección de los kernels generados frente a implementaciones de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es un MoE de 122B en cuantización IQ2_S, lo que sitúa el peso en decenas de gigabytes y requiere memoria unificada o VRAM abundante.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU de consumo: el paquete está orientado a Strix Halo; no se documenta soporte para RTX 4090, A100 ni H100.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 con backports de loom-port) o Lemonade mediante `lemonade pull`.
- Compilación alternativa: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `c78994a957` de loom-port.
- Latencia y throughput: no disponibles; las mediciones están pendientes de repetir.
- Concurrencia máxima: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen3.5-122B-A10B-Claude-Distill-v2 IQ2_S Loom) | 122B totales / 10B activos | 40.960 tokens | Loom | MIT | Runtime en borrador, sin mediciones |
| mradermacher/Qwen3.5-122B-A10B-Claude-Distill-v2-i1-GGUF | 122B totales / 10B activos | no disponible | GGUF | MIT | Checkpoint de origen, ejecutable con llama.cpp |
| Qwen3.5-122B-A10B (base) | 122B totales / 10B activos | no disponible | no disponible | no disponible | Modelo original sin destilar |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `c78994a957` y hrx-loom 0.3.0 publicado no puede servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: ninguna puerta de corrección tiene medición registrada en Strix Halo.
- Sin mediciones de rendimiento: no hay comparativa actualizada frente a llama.cpp.
- Tool calling, razonamiento y muestreo sin determinar: su comportamiento en producción no está verificado.
- Sin soporte de imagen: Loom no admite entrada de imagen aunque el modelo original sí.
- Concurrencia limitada a una petición, lo que descarta cargas de producción con múltiples usuarios simultáneos.
- Límite de salida de 4.096 tokens y contexto efectivo de 40.960 tokens por petición.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al tratarse de un modelo destilado de Claude, hereda los sesgos de las trazas de destilación, aunque no se cuantifican.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint de origen y del modelo base Qwen3.5 antes de uso comercial.
- Repositorio sin descargas ni likes en el momento de la consulta y con tamaño de repo de 0,0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-122B-A10B-Claude-Distill-v2-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen3.5-122B-A10B-Claude-Distill-v2-i1-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
