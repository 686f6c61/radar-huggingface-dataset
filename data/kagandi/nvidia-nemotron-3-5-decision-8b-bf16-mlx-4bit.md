# Kagandi/NVIDIA-Nemotron-3.5-Decision-8B-BF16-mlx-4Bit

## Resumen

Kagandi/NVIDIA-Nemotron-3.5-Decision-8B-BF16-mlx-4Bit es una conversion a formato MLX con cuantizacion de 4 bits del modelo nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, realizada por el usuario Kagandi con mlx-lm 0.31.2. El modelo base es un modelo de decision de NVIDIA de 8B parametros orientado a clasificacion y generacion de salidas estructuradas, con soporte multilingue y etiquetado como fine-tune del checkpoint BF16 original.

La relevancia de esta version radica en que permite ejecutar el modelo en hardware Apple Silicon mediante MLX, reduciendo el peso del repositorio a 4,8 GB frente al BF16 completo. La arquitectura declarada en los metadatos es ministral3, con pipeline de feature-extraction y soporte para motores de inferencia como vLLM, SGLang y MLX.

Al tratarse de una conversion de terceros, no se dispone de informacion detallada sobre datos de entrenamiento, benchmarks ni configuracion de cuantizacion mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ministral3 (segun metadatos de transformers) |
| Parametros totales | 8B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en, multilingual |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card indica que el modelo fue convertido a MLX desde nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 usando mlx-lm 0.31.2. Los metadatos de transformers identifican la arquitectura como ministral3 y el pipeline como feature-extraction, con etiquetas de decision-model, classification y structured-output. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada es la cuantizacion 4-bit en formato MLX, que reduce el tamano del repositorio a 4,8 GB. No hay datos sobre decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto y clasificacion, segun las etiquetas decision-model y classification.
- Generacion de salidas estructuradas (structured-output).
- Soporte multilingue declarado en los metadatos (en, multilingual).
- Compatibilidad con motores de inferencia vLLM, SGLang y MLX.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion de documentos: el modelo puede asignar categorias a textos en ingles y otros idiomas gracias a su etiqueta classification y su soporte multilingue.
- Generacion de salidas estructuradas: util para producir JSON u otros formatos validos en pipelines de extraccion de datos.
- Enrutamiento de decisiones en aplicaciones: puede actuar como modelo de decision para seleccionar acciones o rutas en flujos automatizados.
- Ejecucion local en Apple Silicon: la version MLX 4-bit permite desplegar el modelo en Macs con memoria unificada, sin depender de GPUs NVIDIA.
- Prototipado rapido: el formato MLX y el ejemplo de uso con mlx-lm facilitan pruebas en entornos de desarrollo locales.
- Integracion en servidores de inferencia: compatible con vLLM y SGLang para despliegues en produccion con el checkpoint original o convertido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,8 GB en 4-bit; se requiere memoria suficiente para pesos mas overhead de inferencia (no disponible el dato exacto).
- GPU recomendadas: no disponible; al ser formato MLX, el objetivo principal es Apple Silicon.
- Cabe en consumer GPU: no disponible para GPUs NVIDIA/AMD; en Apple Silicon depende de la memoria unificada del equipo.
- Opciones de despliegue: mlx-lm (formato MLX), vLLM y SGLang (segun etiquetas del modelo base).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion de terceros: el modelo ha sido convertido por Kagandi, no por NVIDIA; no hay garantia de equivalencia con el checkpoint BF16 original.
- Sin benchmarks publicados: no se puede verificar el rendimiento tras la cuantizacion 4-bit.
- Contexto e idiomas: la longitud de contexto no esta documentada y el soporte multilingue no especifica que idiomas concretos.
- Licencia openmdw-1.1: deben revisarse las condiciones de uso comercial antes de desplegar en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Uso previsto: el pipeline feature-extraction y las etiquetas de clasificacion sugieren un uso especifico; no esta documentado como modelo generativo generalista.

## Enlaces

- Hugging Face: https://huggingface.co/Kagandi/NVIDIA-Nemotron-3.5-Decision-8B-BF16-mlx-4Bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
