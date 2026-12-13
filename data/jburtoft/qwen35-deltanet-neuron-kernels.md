# jburtoft/qwen35-deltanet-neuron-kernels

## Resumen

`jburtoft/qwen35-deltanet-neuron-kernels` es un repositorio de kernels NKI (Neuron Kernel Interface) para AWS Trainium e Inferentia, orientado a implementar la capa Gated DeltaNet de la arquitectura Qwen3.5 sobre aceleradores Neuron. No se trata de un modelo de lenguaje con pesos publicados, sino de un paquete de codigo de bajo nivel que se carga mediante el mecanismo `get_kernel` de Hugging Face para sustituir modulos de PyTorch en un modelo Qwen3.5.

El repositorio esta marcado como **deprecado y vaciado**: todas sus ramas y etiquetas historicas (`v2.0-task007`, `v3.0-training`, `v3.1-batched`) han sido eliminadas deliberadamente del codigo de kernel. El autor redirige a `jburtoft/qwen35-deltanet-tkg-full`, que sustituye a este en todos los ejes funcionales. Por tanto, esta ficha documenta un artefacto retirado, no un modelo utilizable en produccion.

La relevancia de este repositorio es historica y de trazabilidad: explica por que la version anterior fallaba en decodificacion autorregresiva (ignoraba `cache_params`), usaba una recurrencia serial por token con bucle Python sobre `(batch, head)` y presentaba una regresion de `torch.compile` con `B >= 2`. Cualquier evaluacion practica debe realizarse sobre el repositorio sucesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels NKI para la capa Gated DeltaNet de Qwen3.5 sobre Neuron (Trainium/Inferentia) |
| Parametros totales | no disponible (no es un modelo con pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica; paquete de kernels cargado via `get_kernel` / `KernelConfig` |

## Arquitectura y entrenamiento

El repositorio contiene kernels escritos en NKI para ejecutar la capa Gated DeltaNet de Qwen3.5 en hardware Neuron. La implementacion original de este repositorio usaba una recurrencia serial por token con un bucle en Python sobre las dimensiones `(batch, head)`, lo que limitaba el paralelismo y el rendimiento. Ademas, los kernels ignoraban `cache_params`, de modo que la decodificacion autorregresiva no funcionaba correctamente, y existia una regresion de `torch.compile` con lotes de tamano `B >= 2`.

El repositorio sucesor `tkg-full` corrige estos problemas: propaga correctamente el estado recurrente durante la decodificacion, emplea un kernel de prefill paralelo por chunks lanzado en una sola invocacion sobre todos los slices, fusiona el trabajo elementwise (RMS norm con compuerta y cadenas de normalizacion) dentro de los propios kernels y elimina la regresion de `torch.compile`. No se dispone de informacion sobre datos de entrenamiento, numero de tokens ni tecnicas de alineacion, ya que no es un modelo entrenado.

## Capacidades

- Implementacion de la capa Gated DeltaNet para Qwen3.5 sobre AWS Trainium e Inferentia mediante NKI.
- Integracion con el ecosistema de kernels de Hugging Face a traves de `get_kernel` y `KernelConfig` para reemplazo de modulos.
- Soporte de entrenamiento e inferencia en el repositorio sucesor (etiquetas `v3.0-training` y `v3.1-batched` en el historico).
- Prefill paralelo por chunks en el sucesor, con batching sobre todos los slices en un unico lanzamiento.
- Decodificacion autorregresiva funcional unicamente en el repositorio sucesor, no en este.
- No incluye capacidades de generacion de texto, vision, audio, tool calling ni agentes por si mismo; depende del modelo Qwen3.5 anfitrion.

## Casos de uso

- Trazabilidad de migracion: consultar este repositorio para entender que cambios introduce `tkg-full` respecto a la version anterior y por que se retiro el codigo antiguo.
- Auditoria de dependencias: detectar referencias obsoletas a este repositorio en pipelines internos y sustituirlas por `jburtoft/qwen35-deltanet-tkg-full` con `version=14`.
- Documentacion de incidentes: registrar en runbooks que fijar revisiones como `v3.1-batched` en este repositorio ya no devuelve kernels funcionales.
- Formacion interna: usar la comparativa de fallos (cache_params ignorado, recurrencia serial, regresion con `B >= 2`) como caso practico de deprecacion controlada de kernels.
- Validacion de integraciones con `KernelConfig`: comprobar que el reemplazo de `Qwen3_5GatedDeltaNet` apunta al repositorio sucesor y no a este.
- Planificacion de capacidad en Neuron: estudiar las limitaciones descritas (bucle Python sobre `(batch, head)`) para justificar la migracion a prefill por chunks en entornos de entrenamiento con Trainium.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: AWS Trainium e Inferentia (kernels NKI); no aplica a GPU NVIDIA ni a CPU.
- VRAM estimada: no disponible; el consumo depende del modelo Qwen3.5 anfitrion y de la instancia Neuron utilizada.
- GPU recomendadas: no aplica; el repositorio esta disenado para aceleradores Neuron.
- Compatibilidad con GPU de consumo: no; no hay soporte para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: carga mediante `kernels.get_kernel` o `KernelConfig` en el ecosistema de Hugging Face, sobre el runtime de Neuron.
- Latencia y throughput: no disponibles; ademas, la decodificacion autorregresiva no funciona en este repositorio por ignorar `cache_params`.

## Comparativa con modelos similares

| Repositorio | Estado | Decodificacion | Prefill | Fusion elementwise | Licencia |
|---|---|---|---|---|---|
| `jburtoft/qwen35-deltanet-neuron-kernels` (este) | Deprecado y vaciado | Rota (ignora `cache_params`) | Serial por token con bucle Python | No | Apache 2.0 |
| `jburtoft/qwen35-deltanet-tkg-full` | Activo | Funcional | Paralelo por chunks, batched | Si | Apache 2.0 |

No se dispone de informacion sobre otras alternativas de kernels Gated DeltaNet para Neuron en la documentacion proporcionada.

## Limitaciones y advertencias

- Repositorio deprecado y vaciado: ninguna revision, rama o etiqueta contiene codigo de kernel funcional.
- Fijar revisiones historicas como `v2.0-task007`, `v3.0-training` o `v3.1-batched` no restaura el codigo; el vaciado es deliberado.
- La decodificacion autorregresiva estaba rota por no propagar `cache_params`.
- Recurrencia serial por token con bucle Python sobre `(batch, head)`, con impacto negativo en rendimiento.
- Regresion de `torch.compile` con `B >= 2` en la version `v3.1-batched`.
- Sin datos de benchmarks, idiomas ni contexto; no debe evaluarse como modelo de lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido esta vaciado, por lo que no hay codigo que reutilizar.
- Riesgo operativo: pipelines que aun referencien este repositorio fallaran al cargar kernels; es necesario migrar a `tkg-full` con `version=14` y `trust_remote_code=True`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jburtoft/qwen35-deltanet-neuron-kernels
- Repositorio sucesor: https://huggingface.co/kernels/jburtoft/qwen35-deltanet-tkg-full
