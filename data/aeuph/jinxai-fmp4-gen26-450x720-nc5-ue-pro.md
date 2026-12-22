# AEUPH/jinxai-fmp4-gen26-450x720-nc5-ue-pro

## Resumen

`AEUPH/jinxai-fmp4-gen26-450x720-nc5-ue-pro` es un adaptador de tipo LoRA publicado por el usuario AEUPH bajo licencia Apache 2.0, orientado a la generacion de video de alta frecuencia de fotogramas a resolucion nativa 450x720. Segun la model card, se ha entrenado sobre una instancia de Vultr con GPU NVIDIA A16 a partir de seis videos `.mp4` con la palabra clave `gen26_motion_clips`, sin redimensionado, sin recorte y sin limite de fotogramas (4106 fotogramas decodificados reales).

El artefacto principal es `adapter.nc5ue_pro.safetensors` (16,13 MB), acompanado de una variante FP16 compatible con Tensor.Art (`tensorart_compatible_fp16_lora.safetensors`, 16,01 MB). El autor reporta una perdida de validacion en conjunto reservado que pasa de 0,000017 a 0,000009 (-49,19 %) con `val_cos=1.00000`.

Su relevancia es limitada pero concreta: se trata de un adaptador muy pequeno, de nicho, con cero descargas y cero likes en el momento de la consulta, y con un repositorio de 0,0 GB. No hay informacion sobre el modelo base sobre el que se aplica el LoRA, por lo que su evaluacion practica exige consultar la model card y el Space asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base no especificado; la model card no detalla la arquitectura del modelo subyacente |
| Parametros totales | No disponible (el adaptador pesa 16,13 MB en `adapter.nc5ue_pro.safetensors`; no se indica el rango ni el numero de parametros del LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se distribuye una variante FP16 (`tensorart_compatible_fp16_lora.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter.nc5ue_pro.safetensors`, `tensorart_compatible_fp16_lora.safetensors`) |

## Arquitectura y entrenamiento

La model card describe un adaptador LoRA entrenado sobre una GPU NVIDIA A16 en Vultr, usando como unico corpus seis videos `.mp4` alojados en la raiz `F:/` que comparten la palabra clave `gen26_motion_clips`. El preprocesado se declara como resolucion nativa exacta 450x720, con cero redimensionado, cero recorte y cero limite de fotogramas, lo que da un total de 4106 fotogramas decodificados reales.

No se especifica el modelo base, el rango del LoRA, la tasa de aprendizaje, el numero de pasos, la funcion de perdida ni si hubo etapas de ajuste adicionales. El unico dato cuantitativo de entrenamiento es la evolucion de la perdida de validacion en conjunto reservado: de 0,000017 a 0,000009 (-49,19 %), con una similitud coseno de validacion de 1.00000. El autor etiqueta el resultado como compatible con Tensor.Art y como parte de la familia `jinxai` / `nc5-ue-pro`.

## Capacidades

- Generacion de video de alta frecuencia de fotogramas a resolucion nativa 450x720, segun la model card.
- Preservacion de resolucion nativa sin redimensionado ni recorte durante el entrenamiento (zero-resize, zero-crop).
- Procesamiento sin limite de fotogramas en el corpus de entrenamiento (4106 fotogramas decodificados).
- Compatibilidad declarada con Tensor.Art mediante la variante FP16 del LoRA.
- Integracion en el Space de estudio en vivo `jinxai-wan-nc5-ue-pro-video-studio`.
- No se documentan capacidades de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, modo thinking ni audio.
- Soporte multilingue: no disponible.

## Casos de uso

- Post-procesado de video generado con modelos Wan: el LoRA se aplicaria sobre el modelo base para reforzar el movimiento de alta frecuencia de fotogramas en clips de 450x720, aprovechando que el entrenamiento se hizo a resolucion nativa sin reescalado.
- Flujos de trabajo en Tensor.Art: la variante `tensorart_compatible_fp16_lora.safetensors` permitiria cargar el adaptador directamente en la plataforma sin conversion adicional de pesos.
- Experimentacion en el Space de estudio: el Space `jinxai-wan-nc5-ue-pro-video-studio` sirve como entorno de prueba para evaluar el efecto del adaptador sobre el modelo base antes de integrarlo en un pipeline propio.
- Investigacion sobre adaptadores de bajo rango en video: el caso es util como referencia metodologica de un LoRA de 16 MB entrenado sobre un corpus muy pequeno (6 videos, 4106 fotogramas) con resolucion fija.
- Reproduccion de estilo de movimiento: al estar entrenado con la palabra clave `gen26_motion_clips`, el adaptador podria emplearse para inducir patrones de movimiento similares a los del corpus original en nuevas generaciones.
- Pruebas de compatibilidad de formatos: permite validar la carga de safetensors FP16 en distintas herramientas de inferencia de video antes de desplegar adaptadores mayores.

## Benchmarks y rendimiento

La unica metrica publicada por el autor es la perdida de validacion en conjunto reservado:

| Metrica | Valor inicial | Valor final | Variacion |
|---|---|---|---|
| Perdida de validacion (held-out) | 0,000017 | 0,000009 | -49,19 % |
| Similitud coseno de validacion (`val_cos`) | No disponible | 1.00000 | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FVD, VBench u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 16,13 MB, pero el consumo real depende del modelo base sobre el que se aplique, que no se especifica.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una NVIDIA A16 en Vultr, pero no se indica el hardware de inferencia recomendado.
- Cabe en GPU de consumo: no se puede determinar sin conocer el modelo base; el adaptador en si ocupa 16,13 MB y cabria en cualquier GPU.
- Opciones de despliegue: carga de LoRA en safetensors; compatibilidad declarada con Tensor.Art. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria, ni datos del modelo base sobre el que opera el adaptador.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido: seis videos y 4106 fotogramas, lo que limita la generalizacion del adaptador a otros dominios de movimiento.
- Resolucion fija: el entrenamiento se realizo exclusivamente a 450x720 nativo; no hay evidencia de comportamiento a otras resoluciones.
- Modelo base no especificado: sin conocer el modelo subyacente no se pueden estimar requisitos de VRAM, contexto ni rendimiento real.
- Perdida de validacion extremadamente baja (0,000009): conviene verificar que no refleje sobreajuste al conjunto reservado, dado el tamano del corpus.
- Sin descargas ni likes en el momento de la consulta: no existe validacion de la comunidad sobre el artefacto.
- Riesgo de alucinacion y sesgos conocidos: no documentados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no se especifican restricciones adicionales.
- Idiomas soportados: no disponibles, lo que impide evaluar el comportamiento multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEUPH/jinxai-fmp4-gen26-450x720-nc5-ue-pro
- Space de estudio en vivo: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
