# freakyskittle/DualDet-v3-9B-GGUF

## Resumen

DualDet-v3-9B-GGUF es una conversión a formato GGUF del detector de texto generado por IA DualDet-v3-9B, desarrollado originalmente por Karsten Palmer para EcoGPT y publicado en el Hub por el usuario freakyskittle. El modelo base es un backbone Qwen3.5-9B-Base fusionado con 248 actualizaciones LoRA y cuantizado a Q8_0 para ejecutarse localmente con llama.cpp y NumPy, sin necesidad de PyTorch ni de descargar el modelo base por separado.

El modelo resuelve una tarea de clasificación de texto en inglés: estimar si un documento ha sido escrito por un humano o generado por IA. A diferencia de un modelo generativo convencional, el GGUF solo aporta un vector oculto por token; la puntuación final se obtiene mediante un script incluido (`score_gguf.py`) que aplica el pooling original, tres cabezas de clasificación y coeficientes de calibración en FP32.

Su relevancia radica en que permite ejecutar localmente un detector de IA de ~9.000 millones de parámetros con cuantización Q8_0 (8,88 GiB) sobre CPU o GPU integrada, manteniendo las cabezas de clasificación en precisión completa para no degradar la calibración. La licencia es EcoGPT Attribution v1.0, que exige atribución prominente a EcoGPT en cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (backbone de texto con proyección de vocabulario Qwen; incluye proyecciones GatedDeltaNet alpha y beta en FP16) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.535 tokens por documento (se añade un token de fin); límite de entrada de 4.000 palabras o 24.000 unidades de código UTF-16 |
| Tipos de cuantizacion | Q8_0 (archivo GGUF de 8,88 GiB); cabezas de clasificación en FP32 (256 MiB); proyecciones GatedDeltaNet alpha/beta en FP16 |
| Idiomas soportados | inglés (en) |
| Licencia | ecogpt-attribution-v1.0 (los pesos originales Qwen3.5-9B-Base permanecen bajo Apache 2.0) |
| Formato de pesos | GGUF (Q8_0) + `heads.safetensors` (FP32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B-Base como backbone de texto y le fusiona 248 actualizaciones LoRA para producir el modelo DualDet-v3-9B-Merged en BF16. La conversión a GGUF se realizó directamente desde BF16 con llama.cpp (commit cf24317be), manteniendo las pequeñas proyecciones GatedDeltaNet alpha y beta en FP16 y las cabezas de clasificación en FP32 para preservar la calibración. El GGUF contiene el backbone de texto fusionado y la proyección de vocabulario original de Qwen; el detector utiliza únicamente los estados ocultos.

La arquitectura de detección añade tres cabezas de clasificación sobre el pooling de los estados ocultos: dos estiman resultados de detectores externos (`p_gz5_human` y `p_pg41_human`) y una tercera estima las tres clases de origen (`origin_probs`). La puntuación `p_human` toma el mínimo de las dos estimaciones externas y aplica umbrales calibrados: `human` a partir de 0,70, `ai` por debajo de 0,35 y `mixed` en el intervalo intermedio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de texto en inglés para estimar si un documento es de origen humano o generado por IA.
- Estimación de tres clases de origen mediante `origin_probs`.
- Estimación de dos resultados de detectores externos (`p_gz5_human` y `p_pg41_human`) ejecutados localmente.
- Puntuación calibrada con etiquetas `human`, `mixed` y `ai` según umbrales definidos.
- Ejecución local con llama.cpp y NumPy, sin PyTorch ni descarga del modelo base.
- Procesamiento de documentos de hasta 4.000 palabras o 24.000 unidades de código UTF-16, con truncado a 1.535 tokens y token de fin añadido.
- Inferencia por CPU con memory mapping por defecto, y soporte de offload parcial a GPU integrada mediante Vulkan (por ejemplo `--gpu-layers 3`).
- No es un modelo conversacional: abrirlo en un cliente de chat no produce puntuaciones de detección.

## Casos de uso

- Moderación de contenido en plataformas editoriales: el modelo puede puntuar artículos enviados por usuarios y clasificarlos como `human`, `mixed` o `ai` antes de la revisión humana, procesando documentos de hasta 4.000 palabras por pasada.
- Verificación de trabajos académicos: integrado en un pipeline que lea ensayos en inglés y aplique el umbral `p_human` para marcar casos sospechosos, siempre como indicio complementario y no como evidencia única.
- Auditoría de contenidos en medios: análisis por lotes de textos publicados para detectar posibles generaciones automáticas, aprovechando la ejecución local sin envío de datos a servicios externos.
- Investigación sobre detección de IA: el modelo expone `origin_probs` y las estimaciones de dos detectores externos, lo que permite estudiar la calibración y comparar umbrales en corpus propios.
- Filtrado de datasets de entrenamiento: clasificación de grandes volúmenes de texto en inglés para separar muestras humanas de generadas antes de construir un corpus de entrenamiento.
- Despliegue en entornos con privacidad estricta: al ejecutarse con llama.cpp y NumPy en CPU o GPU integrada, el detector puede operar en máquinas sin GPU dedicada y sin conexión a servicios en la nube.
- Integración en pipelines de revisión editorial: el script `score_gguf.py` acepta archivos o entrada estándar y devuelve puntuaciones estructuradas, lo que facilita su inclusión en flujos automatizados de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comprobaciones de compatibilidad: dos ejecuciones con Vulkan coincidieron con las etiquetas BF16 en cuatro pasajes de prueba, con una diferencia absoluta máxima en `p_human` de 0,0099 con 24 capas descargadas a GPU y de 0,0149 con tres capas. El autor indica explícitamente que estas comprobaciones no establecen la precisión de detección ni cubren el límite completo de entrada.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo GGUF Q8_0 ocupa 8,88 GiB, más 256 MiB para los pesos FP32 de las cabezas, más memoria para la inferencia y espacio para otros procesos.
- GPU recomendadas: no se especifican GPU dedicadas; el flujo por defecto es CPU con memory mapping.
- GPU de consumo: puede ejecutarse en GPU integrada con offload parcial mediante Vulkan (por ejemplo `--gpu-layers 3`), dejando margen de RAM porque pesos, buffers de GPU y aplicaciones compiten por la misma memoria. El script desactiva por defecto las subidas asíncronas de Vulkan.
- Opciones de despliegue: llama.cpp con soporte Qwen3.5 y `--load-mode mmap` (el autor usó el commit cf24317be), a través del servidor temporal en loopback que arranca `score_gguf.py`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualDet-v3-9B-GGUF | ~8,95 mil millones | 1.535 tokens por documento | Detección de texto IA (inglés) | ecogpt-attribution-v1.0 | GGUF Q8_0 en Hugging Face |
| DualDet-v3-9B-Merged | ~8,95 mil millones | no disponible | Detección de texto IA (inglés) | ecogpt-attribution-v1.0 | BF16 en Hugging Face |
| ecogpt/dualdet-v3-9b | no disponible | no disponible | Detección de texto IA | EcoGPT Attribution | Hugging Face (original) |
| Qwen3.5-9B-Base | ~9 mil millones | no disponible | Modelo base generativo | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones pueden ser erróneas y no deben usarse como única evidencia de autoría o de mala conducta.
- La cuantización puede alterar un veredicto en casos límite.
- Solo evalúa documentos en inglés.
- Límite de entrada: rechaza entradas vacías, de más de 4.000 palabras o de más de 24.000 unidades de código UTF-16; el detector trunca a 1.535 tokens.
- No es un modelo conversacional: abrir el GGUF en un cliente de chat no produce puntuaciones de detección.
- La licencia ecogpt-attribution-v1.0 exige atribución prominente a EcoGPT y a `ecogpt/dualdet-v3-9b` en uso comercial y no comercial, y conservar la licencia al redistribuir derivados.
- Los pesos originales Qwen3.5-9B-Base siguen bajo Apache 2.0; EcoGPT no patrocina ni respalda esta conversión.
- En GPU integrada, pesos, buffers de GPU y aplicaciones compiten por la misma RAM; hay que dejar margen y empezar con offload pequeño.
- Las comprobaciones de compatibilidad publicadas (cuatro pasajes) no establecen la precisión de detección ni cubren el límite completo de entrada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/freakyskittle/DualDet-v3-9B-GGUF
- Modelo base fusionado: https://huggingface.co/freakyskittle/DualDet-v3-9B-Merged
- Detector original de EcoGPT: https://huggingface.co/ecogpt/dualdet-v3-9b
- Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- EcoGPT: https://ecogpt.com
- Perfil del autor original: https://huggingface.co/karsten-ml
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/tree/cf24317bea431b807dc93319d74c61bed6e20aff
