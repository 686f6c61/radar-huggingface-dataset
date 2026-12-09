# mlboydaisuke/Qwen3-0.6B-wo4-float-repro-LiteRT

## Resumen

Este repositorio no contiene un modelo destinado a uso general, sino un caso de prueba reproducible para un fallo de la librería LiteRT-LM de Google AI Edge. El artefacto principal es un bundle `.litertlm` de 315.697.136 bytes generado a partir de Qwen/Qwen3-0.6B mediante `litert-torch` 0.9.3 y `ai-edge-quantizer` 0.8.0, con la receta de cuantización `weight_only_wi4_afp32`. El autor, mlboydaisuke, lo publica para documentar el issue #2716 del repositorio google-ai-edge/LiteRT-LM.

El problema que reproduce es un SIGSEGV (EXC_BAD_ACCESS, KERN_INVALID_ADDRESS en 0x0) al ejecutar `litert-lm run <bundle> --backend gpu` en macOS sobre Apple M4 Max, con litert-lm 0.17.1 y 0.18.0. El fallo se localiza en `_platform_memmove+52` y `EmbeddingLookupOperationParser::Parse(...)+1888`, es decir, en el parser de la operación de embedding lookup del grafo con dequantización explícita. En CPU el mismo bundle termina con exit 0.

El interés del repositorio es, por tanto, de depuración de toolchains de despliegue on-device: sirve para verificar la corrección de LiteRT-LM y de la ruta de cuantización int4 con salida float32, no como modelo para aplicaciones. El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros de Alibaba Qwen, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B), exportado a grafo LiteRT con dequantización explícita |
| Parametros totales | 0,6 mil millones (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens de caché en el export (`--cache_length=1024`); prefill de 128 tokens (`--prefill_lengths=128`) |
| Tipos de cuantizacion | `weight_only_wi4_afp32` (pesos int4, activaciones float32); el repo menciona como comparación `dynamic_wi8_afp32` y `dynamic_wi4_afp32` |
| Idiomas soportados | no disponible (heredados de Qwen3-0.6B; no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El bundle se genera con el comando `python -m litert_torch.generative.export_hf Qwen/Qwen3-0.6B <out dir> --quantization_recipe=weight_only_wi4_afp32 --prefill_lengths=128 --cache_length=1024`. El grafo resultante es la forma de dequantización explícita: en la etapa `prefill_128` hay 1.493 operaciones, de las cuales 192 son DEQUANTIZE con entradas int4, y la tabla de EMBEDDING_LOOKUP es la salida float32 de una de ellas. Esa estructura es la que desencadena el fallo en el backend GPU.

No hay información sobre el entrenamiento del modelo base en la documentación proporcionada: no se detallan tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El único cambio respecto al export original es la sección `LlmMetadata` del bundle, reempaquetada el 2026-10-14 para corregir la plantilla de chat (la anterior fallaba con `tried to use + operator on unsupported types string and sequence` y renderizaba turnos vacíos en litert-lm 0.18.0). El tokenizador y el grafo son idénticos byte a byte al export, por lo que el crash en GPU se mantiene.

## Capacidades

- El artefacto no está pensado para uso funcional; su capacidad es reproducir de forma determinista un fallo del runtime LiteRT-LM en GPU.
- Ejecución en CPU funcional: exit 0 en litert-lm 0.17.1 y 0.18.0 con el bundle reempaquetado.
- Ejecución en GPU fallida: SIGSEGV (exit 245) en litert-lm 0.17.1 y 0.18.0 sobre macOS 27.0 / Apple M4 Max.
- Sirve como caso de prueba para validar recetas de cuantización int4 con salida float32 en el exportador `litert-torch`.
- Documenta un segundo problema de runtime: la plantilla de chat lee `messages[0]` sin comprobar que la lista no esté vacía, lo que provoca `Failed to apply template: undefined value` cuando el prefacio tiene herramientas o contexto extra y ningún mensaje.
- Capacidades del modelo base (generación de texto, razonamiento, código, multilingüismo) no se documentan ni se validan en este repositorio; no disponible.

## Casos de uso

- Reproducción de bugs en LiteRT-LM: descargar el bundle y ejecutar `litert-lm run qwen3-0.6b_weight_only_wi4_afp32.litertlm --backend gpu` para confirmar el SIGSEGV descrito en el issue #2716 y verificar correcciones futuras del parser de embedding lookup.
- Validación de recetas de cuantización: comparar el comportamiento de `weight_only_wi4_afp32` frente a `dynamic_wi8_afp32` y `dynamic_wi4_afp32` (que sí terminan con exit 0 en GPU en 0.17.1) para aislar la causa del fallo en la ruta de dequantización explícita.
- Pruebas de regresión en CI de LiteRT: usar el bundle como fixture con hash sha256 conocido (`4cc6201f...6e068ba`) para detectar cambios de comportamiento entre versiones del runtime.
- Depuración de plantillas de chat: emplear el caso del prefacio con herramientas y sin mensajes para validar la robustez de la renderización de plantillas Jinja en LiteRT-LM 0.17.0, 0.18.1 y main.
- Verificación de empaquetado `.litertlm`: comprobar que la sección `LlmMetadata` se actualiza correctamente sin alterar tokenizador ni grafo.
- Análisis forense de crash reports: los ficheros `.ips` adjuntos permiten estudiar la pila de llamadas y la dirección de fallo en macOS ARM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta códigos de salida del runtime (exit 0 en CPU, exit 245 en GPU) y no incluye métricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: el bundle ocupa 315.697.136 bytes (aproximadamente 0,3 GB) en disco; el peso en memoria durante la inferencia no se documenta.
- El crash se ha medido en un Apple M4 Max con macOS 27.0; no hay datos de otras GPU.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) ni si cabe en GPU de consumo; el único backend probado es el GPU de Apple vía Metal en LiteRT-LM.
- Opciones de despliegue: exclusivamente el runtime LiteRT-LM (`litert-lm run`, API Python, API C, Kotlin, Swift y web), con backends `cpu` y `gpu`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Proposito |
|---|---|---|---|---|---|
| mlboydaisuke/Qwen3-0.6B-wo4-float-repro-LiteRT | 0,6 B | 1024 (caché del export) | `.litertlm` | Apache 2.0 | Reproducción de bug |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible en esta ficha | safetensors | Apache 2.0 | Modelo base de propósito general |
| Export `dynamic_wi4_afp32` de Qwen3-0.6B | 0,6 B | mismo export | `.litertlm` | Apache 2.0 | Variante que no provoca el crash en GPU (0.17.1) |

No se dispone de datos de rendimiento comparativo entre estas variantes; la única diferencia documentada es el resultado de ejecución en GPU (SIGSEGV frente a exit 0).

## Limitaciones y advertencias

- El autor indica explícitamente que el bundle es un caso de prueba y no está destinado a uso.
- El backend GPU provoca SIGSEGV en litert-lm 0.17.1 y 0.18.0 sobre macOS 27.0 / Apple M4 Max; no se ha verificado en otras plataformas.
- La plantilla de chat falla con `Failed to apply template: undefined value` cuando el prefacio incluye herramientas o contexto extra y la lista de mensajes está vacía; afecta a `prefillPrefaceOnInit` y a `renderPrefaceIntoString()`.
- El contexto está limitado a 1024 tokens de caché y 128 de prefill por configuración del export.
- No hay información sobre sesgos, alucinación ni calidad multilingüe del modelo base en este repositorio.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero su naturaleza de reproducción de bug lo hace inadecuado para producción.
- Los crash reports tienen las rutas de usuario sustituidas por `/Users/USER`; no contienen datos personales adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3-0.6B-wo4-float-repro-LiteRT
- Issue de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/issues/2716
- Repositorio LiteRT: https://github.com/google-ai-edge/litert
- Commit del bundle original: https://huggingface.co/mlboydaisuke/Qwen3-0.6B-wo4-float-repro-LiteRT/blob/8897b5efd1babebf191fff925b3366119c1a85a6/qwen3-0.6b_weight_only_wi4_afp32.litertlm
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
