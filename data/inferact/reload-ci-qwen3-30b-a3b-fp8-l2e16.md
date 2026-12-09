# Inferact/reload-ci-Qwen3-30B-A3B-FP8-L2E16

## Resumen

`Inferact/reload-ci-Qwen3-30B-A3B-FP8-L2E16` no es un modelo entrenado para producir respuestas de calidad, sino un checkpoint de pruebas derivado de Qwen3-30B-A3B-FP8. El autor, Inferact, lo ha generado recortando el modelo original de Qwen para que la suite de integración continua de vLLM pueda ejecutar el test de recarga de pesos (`tests/model_executor/model_loader/test_reload_refit.py`) sin necesidad de cargar los 30.000 millones de parámetros completos. Conserva los nombres de tensor, dtypes, diseño de cuantización y valores reales del origen; únicamente se han eliminado capas y expertos.

El recorte deja un modelo de 811.149.824 parámetros (unos 0,81 B) con solo las dos primeras capas del transformer original y 16 de los 128 expertos enrutados por capa MoE. El repositorio ocupa 2,7 GB y los pesos están en safetensors con cuantización FP8, lo que permite validar el flujo de carga y refit de vLLM en hardware modesto. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia es puramente de ingeniería: sirve como fixture reproducible para verificar que el cargador de pesos de vLLM maneja correctamente checkpoints MoE cuantizados en FP8. No debe usarse para inferencia real ni para evaluar calidad, ya que la propia model card lo desaconseja explícitamente ("Not for inference quality").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3 MoE), derivada de Qwen3-30B-A3B |
| Parametros totales | 811.149.824 (recorte de test; el base tiene ~30 B) |
| Parametros activos | no disponible (el base activa ~3 B; el recorte no conserva la topologia completa) |
| Longitud de contexto | no disponible (el base soporta contexto largo; el recorte no lo declara) |
| Tipos de cuantizacion | FP8 (esquema heredado del base Qwen3-30B-A3B-FP8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas conservadas | 2 de 48 |
| Expertos por capa MoE | 16 de 128 enrutados |
| Capas MTP | 0 |
| Tamano del repo | 2,7 GB |

## Arquitectura y entrenamiento

El checkpoint es un recorte estructural del Qwen3-30B-A3B-FP8 original (revisión `d206ba732169f29bb77fbf80fc2c4b81d4d30782`). Se mantienen las dos primeras capas del transformer y 16 de los 128 expertos enrutados de cada capa MoE, con `num_experts` reducido de 128 a 16 y `num_hidden_layers` de 48 a 2. La configuración de cuantización (`quantization_config`) se ha podado para incluir únicamente las capas conservadas, de modo que el layout FP8 sigue siendo fiel al del modelo fuente.

No hay entrenamiento propio: los tensores conservan valores, nombres y dtypes del origen. El propósito es que el test de recarga de pesos de vLLM ejercite rutas reales de carga MoE + FP8 con un coste de memoria y tiempo reducido. El fichero `README.json` del repo registra la revisión fuente y los parámetros del recorte.

## Capacidades

- No es un modelo para generación de texto de calidad: la model card indica explícitamente que no está pensado para calidad de inferencia.
- Sirve como fixture de CI para validar la carga y recarga (refit) de pesos en vLLM.
- Permite probar rutas de código de cuantización FP8 y de arquitectura MoE con tensores reales.
- No se declaran capacidades de tool calling, agentes, visión ni audio.
- No se declaran capacidades multilingües específicas.
- No se declara modo de razonamiento ni etiquetas think.

## Casos de uso

- Integración continua de vLLM: ejecutar `test_reload_refit.py` en pipelines de CI sin cargar el modelo completo, verificando que el cargador de pesos recarga correctamente checkpoints MoE FP8.
- Desarrollo del cargador de pesos: reproducir localmente problemas de carga de tensores MoE cuantizados con nombres y dtypes idénticos a los de producción.
- Validación de refit en despliegues: comprobar el flujo de actualización de pesos en caliente en entornos de staging con hardware limitado.
- Pruebas de regresión de cuantización: verificar que los cambios en el parser de `quantization_config` no rompen checkpoints con listas de inclusión/exclusión podadas.
- Formación de contribuidores: servir como ejemplo mínimo y reproducible de la estructura de un checkpoint MoE FP8 para quien trabaje en el loader de vLLM.
- Depuración de memoria: aislar comportamientos de asignación y liberación de pesos en GPUs pequeñas antes de escalar al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el checkpoint no está destinado a evaluar calidad de inferencia.

## Requisitos de hardware

- VRAM estimada: el repo pesa 2,7 GB en FP8; la carga completa requiere del orden de 3-4 GB de VRAM, muy por debajo del modelo base.
- GPU recomendadas: cualquier GPU con soporte FP8 para las rutas de vLLM; para el test de CI basta una GPU consumer moderna con al menos 8 GB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060/4060 en adelante con soporte de las rutas de cuantización correspondientes.
- Opciones de despliegue: vLLM es el destino principal (test de recarga de pesos); no está pensado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; irrelevantes para su propósito de CI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| Inferact/reload-ci-Qwen3-30B-A3B-FP8-L2E16 | 0,81 B (recorte) | no disponible | Fixture de CI para vLLM | Apache 2.0 |
| Qwen/Qwen3-30B-A3B-FP8 | ~30 B (MoE, ~3 B activos) | no disponible en la informacion | Inferencia real | Apache 2.0 |
| Qwen/Qwen3-30B-A3B | ~30 B (MoE, ~3 B activos) | no disponible en la informacion | Inferencia real (BF16) | Apache 2.0 |

La comparación relevante es con su modelo base: este checkpoint es un subconjunto estructural del mismo, no una alternativa funcional. No se dispone de datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- No apto para inferencia de calidad: el recorte elimina 46 de 48 capas y 112 de 128 expertos, por lo que la salida no es representativa del modelo base.
- Sin datos de benchmarks ni evaluaciones publicadas.
- Idiomas soportados no declarados.
- Longitud de contexto no declarada en el recorte.
- Uso previsto restringido a pruebas de CI y desarrollo del loader de vLLM; no debe desplegarse en producción como modelo de servicio.
- Licencia Apache 2.0 heredada del base, que permite uso comercial, pero el modelo en sí no es funcional para tareas reales.
- Al ser un artefacto de test, puede quedar obsoleto respecto a revisiones futuras del base o del propio vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/Inferact/reload-ci-Qwen3-30B-A3B-FP8-L2E16
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-FP8
- Test de vLLM referenciado en la model card: `tests/model_executor/model_loader/test_reload_refit.py` (repositorio de vLLM: https://github.com/vllm-project/vllm)
