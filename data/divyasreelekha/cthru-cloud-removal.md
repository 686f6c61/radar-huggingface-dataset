# Divyasreelekha/cthru-cloud-removal

## Resumen

C-THRU Cloud Removal es un modelo de eliminación de nubes en imágenes ópticas de satélite, publicado en Hugging Face por el usuario Divyasreelekha bajo el identificador `Divyasreelekha/cthru-cloud-removal`. Se trata de la fase 4 del proyecto C-THRU, una red `SARConditionedUNet` (variante `unet_opt_mask`, con `in_channels=4`) que reconstruye la superficie terrestre en zonas cubiertas por nubes utilizando información condicional de radar de apertura sintética (SAR). El modelo se distribuye en formato ONNX y ocupa aproximadamente 0,2 GB en el repositorio.

El problema que resuelve es la pérdida de información en imágenes ópticas satelitales cuando hay nubosidad, un cuello de botella habitual en teledetección, monitorización agrícola y respuesta ante desastres. Al condicionar la reconstrucción con datos SAR (que atraviesan las nubes), el modelo puede generar una estimación de la escena óptica subyacente. La relevancia actual radica en que permite pipelines de observación de la Tierra más continuos, aunque el modelo es un artefacto de investigación con métricas limitadas a una única escena de validación.

La información pública disponible es escasa: no hay pipeline declarado, no se especifican idiomas ni parámetros, y las métricas proceden de una sola escena (Scene 108, época 42). El repositorio incluye una demo Gradio (`app.py`) para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SARConditionedUNet (variante `unet_opt_mask`, `in_channels=4`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una U-Net condicionada por SAR (`SARConditionedUNet`), con configuración `unet_opt_mask` y 4 canales de entrada (`in_channels=4`). La entrada de 4 canales sugiere la concatenación de canales ópticos y de radar, aunque la model card no detalla la composición exacta de esos canales ni la resolución de entrada. El sufijo `opt_mask` indica que la red opera con una máscara de nubosidad que guía la reconstrucción.

No se han publicado datos sobre el número de tokens, composición del dataset de entrenamiento, número de épocas totales ni si se empleó RLHF/DPO (no aplica en un modelo de visión). Las únicas métricas reportadas corresponden a la validación en la Scene 108, época 42: `val_loss=0.10712`, `val_comp_psnr_cloud=28.8 dB` y `val_comp_ssim_cloud=0.7782`. No se describe ninguna innovación técnica adicional más allá de la condicionalidad SAR.

## Capacidades

- Reconstrucción de imágenes ópticas de satélite bajo nubosidad mediante información SAR condicional.
- Generación de una estimación de la escena óptica subyacente a partir de la máscara de nubes y los datos de radar.
- Inferencia en formato ONNX, apta para despliegue en entornos con runtime ONNX (CPU o GPU).
- Demo interactiva mediante Gradio (`app.py`, SDK 4.44.0).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni modo de pensamiento.

## Casos de uso

- Monitorización agrícola continua: el modelo permite estimar la superficie cultivada en parcelas cubiertas por nubes combinando la imagen óptica parcial con el canal SAR, reduciendo los huecos en series temporales de índices de vegetación.
- Respuesta ante desastres: en escenarios de inundaciones o incendios con cobertura nubosa, la reconstrucción óptica condicionada por SAR facilita la evaluación visual de la zona afectada cuando las imágenes ópticas directas no son utilizables.
- Control de calidad de pipelines de teledetección: puede integrarse como módulo de preprocesado para rellenar huecos nubosos antes de aplicar clasificadores de cobertura del suelo.
- Investigación en fusión óptico-SAR: sirve como línea base reproducible (licencia MIT, pesos ONNX) para comparar métodos de eliminación de nubes condicionados por radar.
- Prototipado con demo Gradio: el `app.py` incluido permite validar visualmente la reconstrucción sobre escenas de prueba sin montar infraestructura propia.
- Despliegue ligero en entornos edge o servidores sin GPU dedicada: al distribuirse en ONNX y ocupar 0,2 GB, puede ejecutarse con ONNX Runtime en CPU para pruebas de concepto.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son las métricas de validación de la Scene 108 en la época 42:

| Metrica | Valor |
|---|---|
| val_loss | 0.10712 |
| val_comp_psnr_cloud | 28.8 dB |
| val_comp_ssim_cloud | 0.7782 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni métricas sobre conjuntos de validación más amplios que una única escena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB en ONNX, por lo que la huella en memoria es reducida, pero no se especifica el tamaño de entrada ni el pico de memoria en inferencia.
- GPU recomendadas: no disponible. Al ser un modelo ONNX de tamaño reducido, es plausible su ejecución en GPU consumer (por ejemplo, RTX 3060 o superiores) y en CPU, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del artefacto (0,2 GB), aunque no está verificado en la información disponible.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); demo Gradio incluida (`app.py`, SDK 4.44.0). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de eliminación de nubes ópticas condicionada por SAR con los que establecer una comparativa cuantitativa. Los datos disponibles (parámetros, contexto, benchmarks, licencia) son insuficientes para construir una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| C-THRU Cloud Removal | no disponible | no aplica (visión) | PSNR 28.8 dB / SSIM 0.7782 (Scene 108) | MIT | Hugging Face (ONNX) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Métricas limitadas a una única escena de validación (Scene 108, época 42): no hay evidencia de generalización a otras regiones, sensores o condiciones atmosféricas.
- No se documenta la composición del dataset de entrenamiento ni su cobertura geográfica, lo que impide evaluar sesgos por región o tipo de terreno.
- Riesgo de alucinación visual: al reconstruir la superficie bajo nubes, el modelo puede generar detalles plausibles pero incorrectos en zonas totalmente ocultas.
- No se especifican los canales de entrada (composición exacta de los 4 canales) ni la resolución esperada, lo que dificulta la integración reproducible en producción.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta.
- No hay información sobre sesgos conocidos, limitaciones de idioma (no aplica) ni caveats adicionales de producción más allá de los indicados.
- El repositorio fue creado y actualizado el 2026-12-17, sin historial de mantenimiento posterior documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Divyasreelekha/cthru-cloud-removal
- Repositorio fuente en GitHub: https://github.com/Deeven-Seru/cthru
