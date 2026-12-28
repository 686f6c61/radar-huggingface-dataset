# layeda/resunetpp-polyp

## Resumen

`layeda/resunetpp-polyp` es un modelo de segmentación semántica de pólipos en imágenes de colonoscopia, desarrollado por el usuario layeda y publicado en Hugging Face el 24 de diciembre de 2026. Emplea la arquitectura UNet++ con un codificador ResNet34 preentrenado en ImageNet y fue entrenado sobre el conjunto de datos Kvasir-SEG (1.000 imágenes), etiquetando cada píxel como `polyp` o `background`.

El modelo resuelve la tarea de delineado automático de pólipos colorrectales en fotogramas de colonoscopia, un problema habitual en investigación sobre imagen médica y diagnóstico asistido por ordenador. Su relevancia radica en que muestra el efecto del preentrenamiento en el rendimiento con pocos datos: con tan solo 70 imágenes de entrenamiento (10 % de Kvasir-SEG) alcanza un Dice de 0,807 frente a 0,614 de una U-Net entrenada desde cero.

Se trata de un modelo de investigación y uso educativo, no validado clínicamente y no apto para diagnóstico, cribado ni decisiones sobre pacientes. El repositorio ocupa 0,1 GB y contiene pesos PyTorch en formato `.pth` (no safetensors). No es un modelo de lenguaje: no tiene contexto, cuantización ni capacidades textuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet++ con codificador ResNet34 (UNet++ / ResNet34) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch; no se documenta cuantización) |
| Idiomas soportados | no disponible (modelo de segmentación de imágenes; sin capacidades de lenguaje) |
| Licencia | other (datos Kvasir-SEG solo para investigación y educación; uso comercial no permitido sin permiso escrito) |
| Formato de pesos | PyTorch `.pth` (state_dict; no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo es una red UNet++ (`smp.UnetPlusPlus`, `encoder_name="resnet34"`, `in_channels=3`, `classes=1`) implementada con `segmentation_models_pytorch`. El codificador ResNet34 está preentrenado en ImageNet y la salida es un mapa de un único canal al que se aplica una sigmoide. La entrada es una imagen RGB redimensionada a 128 x 128, escalada a [0, 1] y normalizada con media y desviación típica de ImageNet.

El entrenamiento usa Kvasir-SEG (1.000 imágenes: 700 de entrenamiento, 150 de validación y 150 de prueba). La receta emplea lotes de 32, optimizador AdamW (tasa de aprendizaje 1e-4, weight decay 1e-4), pérdida combinada BCE + Dice con peso 0,5 para BCE y semilla 42. Se aplicó early stopping con paciencia 20, delta mínimo 0,001 y máximo 120 épocas; esta ejecución se detuvo en la época 51. Las aumentaciones incluyen volteos horizontal y vertical, rotación hasta 20 grados y jitter de brillo, contraste y saturación.

## Capacidades

- Segmentación binaria píxel a píxel de pólipos en imágenes de colonoscopia (clase `polyp` frente a `background`).
- Procesamiento de imágenes RGB de entrada; requiere redimensionado a 128 x 128 y normalización ImageNet.
- Salida como mapa de probabilidad de un canal, con sigmoide para obtener la máscara final.
- Extrapolación de preentrenamiento en ImageNet: rendimiento razonable con muy pocos datos de entrenamiento (70 imágenes).
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni multimodalidad de lenguaje.
- No dispone de modo de pensamiento ni capacidades de audio o vídeo documentadas.

## Casos de uso

- Investigación en segmentación médica: servir como línea base reproducible (semilla 42, receta documentada) para comparar codificadores o pérdidas en Kvasir-SEG.
- Docencia en visión por computador: ejemplo de UNet++ con codificador preentrenado frente a U-Net desde cero, con la tabla comparativa ya publicada.
- Estudio del efecto del tamaño del conjunto de entrenamiento: el modelo cubre el punto de 700 imágenes (100 %) dentro de una curva que incluye 70 (10 %) y 350 (50 %).
- Prototipado de pipelines de imagen endoscópica: punto de partida para pipelines de preprocesado (resize a 128 px, normalización) y postprocesado de máscaras en entornos de laboratorio.
- Evaluación de métricas de segmentación: uso del checkpoint para calcular Dice en las 150 imágenes de prueba de Kvasir-SEG y validar implementaciones de evaluación.
- Aprendizaje por transferencia en investigación: comparar el beneficio del preentrenamiento ImageNet respecto a entrenar desde cero en la misma tarea.

## Benchmarks y rendimiento

Dice en las 150 imágenes de prueba de Kvasir-SEG, según la model card:

| Imagenes de entrenamiento | ResNet34-UNet++ (ImageNet) | U-Net (desde cero) |
|---|---|---|
| 70 (10 %) | 0,807 | 0,614 |
| 350 (50 %) | 0,866 | 0,768 |
| 700 (100 %) | 0,856 (este modelo) | 0,817 |

La model card advierte de que los dos modelos difieren tanto en arquitectura como en preentrenamiento, por lo que la diferencia no puede atribuirse solo a la arquitectura. Los resultados proceden de una única semilla aleatoria. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card. El repositorio ocupa 0,1 GB y los pesos son de un ResNet34-UNet++ con entrada de 128 x 128, vector de dimensiones típico de modelos compactos.
- GPU recomendadas: no disponible. Con una entrada de 128 x 128 y un codificador ResNet34, la inferencia es viable en GPU de consumo (por ejemplo, RTX 3060 o RTX 4090) por el tamaño reducido del modelo; el fabricante no documenta requisitos.
- Cabe en GPU de consumo: presumiblemente sí, dado el tamaño del checkpoint (0,1 GB); no se documenta VRAM mínima.
- Opciones de despliegue: PyTorch (ejemplo oficial con `segmentation_models_pytorch` y `hf_hub_download`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Preentrenamiento | Dice (test Kvasir-SEG) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `layeda/resunetpp-polyp` | UNet++ + ResNet34 | ImageNet | 0,856 (700 imágenes de entrenamiento) | other (restricciones del dataset) | Hugging Face |
| U-Net desde cero (referencia del propio autor) | U-Net | Desde cero | 0,817 (700 imágenes de entrenamiento) | no disponible | citado en la model card |

No se dispone en la información proporcionada de otros modelos comparables de segmentación de pólipos publicados en Hugging Face o en la literatura; no disponible.

## Limitaciones y advertencias

- No apto para uso clínico: no está validado clínicamente, no es un dispositivo médico y no debe usarse para diagnosticar, cribar ni tomar decisiones sobre pacientes.
- Resultados procedentes de una única semilla aleatoria (42); no se informa de variabilidad entre ejecuciones.
- Sin pruebas entre conjuntos de datos: el rendimiento en imágenes de otros hospitales o dispositivos es desconocido.
- Las imágenes se redimensionan a 128 px, por lo que pueden perderse pólipos pequeños y bordes finos.
- Licencia `other`: Kvasir-SEG es solo para investigación y educación; el uso comercial no está permitido sin permiso escrito. Toda publicación que use el conjunto debe citar el artículo de Jha et al. (2020).
- No se documentan sesgos, tasas de alucinación ni rendimiento fuera de la tarea de segmentación binaria de pólipos.
- Riesgo de sobreajuste al dominio de Kvasir-SEG y a su protocolo de preprocesado (resize 128 px, normalización ImageNet).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/layeda/resunetpp-polyp
- Fuente del conjunto de datos Kvasir-SEG: https://datasets.simula.no/kvasir-seg/
- Artículo de referencia: Jha D., Smedsrud P.H., Riegler M.A., Halvorsen P., de Lange T., Johansen D., Johansen H.D. *Kvasir-SEG: A Segmented Polyp Dataset.* International Conference on Multimedia Modeling, 2020.
