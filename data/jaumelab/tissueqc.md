# JaumeLab/TissueQC

## Resumen

TissueQC es un modelo de segmentación semántica de imágenes de patología digital desarrollado por JaumeLab. Su función es clasificar cada píxel de un tile histológico en una de tres clases (fondo, tejido o artefacto) en una sola pasada hacia delante, lo que permite construir máscaras de tejido limpias y detectar artefactos como pliegues, tinta, desenfoque, marcas de cuchilla, burbujas o residuos sin necesidad de ejecutar un segundo modelo especializado.

Arquitectónicamente es una U-Net con encoder EfficientNet-B0, con 4.509.647 parámetros totales, inicializada a partir de pesos ImageNet (`timm/efficientnet_b0.ra_in1k`) y entrenada sobre imágenes de portaobjetos completos (whole-slide images) procedentes de TCGA y GTEx, con tinciones H&E e inmunohistoquímica. Trabaja a una resolución de 5x (2 µm/px) sobre tiles de 512 x 512 píxeles y es totalmente convolucional, por lo que admite entradas de tamaño variable.

Su relevancia práctica radica en el control de calidad de pipelines de patología computacional: elimina la necesidad de un paso separado de detección de artefactos, reduce el tiempo de procesamiento por portaobjetos (52 s frente a 190 s de un segmentador alternativo en un conjunto de 16 portaobjetos TCGA) y ofrece un rendimiento alto en las métricas declaradas (Dice de tejido 0,98; Dice de artefacto sobre tejido 0,95). La licencia Apache-2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder EfficientNet-B0 (segmentation-models-pytorch) |
| Parametros totales | 4.509.647 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada recomendada 512 x 512 px, múltiplos de 32) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El modelo es una U-Net completamente convolucional con un encoder EfficientNet-B0 preentrenado en ImageNet-1k (`timm/efficientnet_b0.ra_in1k`). El decoder se configura mediante `decoder_channels` definidos en `config.json` y produce tres canales de salida correspondientes a las clases fondo (0), tejido (1) y artefacto (2). La salida se interpreta mediante `argmax` por píxel; un píxel se etiqueta como artefacto cuando esa clase es la más probable, y el autor indica que bajar el umbral sobre la probabilidad de artefacto detecta más artefactos a costa de más falsos positivos.

El entrenamiento se realizó sobre imágenes de portaobjetos completos que incluyen TCGA y GTEx, con tinciones H&E e inmunohistoquímica, a una resolución de 2 µm/px (5x) y tiles de 512 x 512 píxeles. La model card no especifica el número de tokens, el volumen exacto del dataset ni si se emplearon técnicas de ajuste fino adicionales (RLHF/DPO no aplican a este tipo de modelo). La versión actual es v1.1.0, que corrige problemas de la v1.0.0: las áreas de captura Visium vacías y las películas de tinción sobre el vidrio se predicen ahora como fondo, y el tejido cerebral y linfoide denso ya no se clasifican como artefacto.

## Capacidades

- Segmentación semántica por píxel en tres clases: fondo, tejido y artefacto, en una única pasada.
- Detección de artefactos sobre tejido: pliegues, tinta, desenfoque, líneas de cuchilla, burbujas de aire y residuos.
- Generación de dos tipos de máscara a nivel de portaobjetos: máscara por defecto (tejido + artefactos con al menos el 25 % de su borde sobre tejido, con huecos internos rellenados) y máscara con artefactos recortados.
- Relleno de huecos naturales encerrados por tejido y conservación de regiones estrechas (más de 24 µm) o pequeñas (más de 0,005 mm²) para evitar fragmentar la máscara.
- Procesamiento totalmente convolucional, lo que permite tiles de tamaño variable siempre que las dimensiones sean múltiplos de 32.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, ni procesamiento de lenguaje o audio; es exclusivamente un modelo de visión.

## Casos de uso

- Control de calidad en pipelines de patología digital: el modelo se ejecuta sobre cada tile a 2 µm/px y genera un mapa de clases que permite descartar tiles con pliegues, tinta o desenfoque antes de pasarlos a un modelo diagnóstico, evitando artefactos en las predicciones posteriores.
- Segmentación de tejido para extracción de parches: la máscara por defecto permite seleccionar únicamente regiones con tejido real, excluyendo el vidrio vacío y los artefactos sobre vidrio, lo que reduce el número de parches irrelevantes enviados a modelos de clasificación o a pipelines de foundation models de patología.
- Limpieza de máscaras para análisis espacial (Visium): la versión v1.1.0 predice correctamente como fondo las áreas de captura Visium vacías y las películas de tinción, lo que mejora la delimitación de la región tisular en flujos de transcriptómica espacial.
- Preprocesado en pipelines de investigación con TCGA/GTEx: el modelo se entrenó con esas colecciones y su velocidad (52 s por portaobjetos en 16 portaobjetos TCGA frente a 190 s de un segmentador alternativo) lo hace adecuado para procesar cohortes grandes en una sola GPU.
- Detección de artefactos específicos para auditoría de calidad: al separar la clase artefacto, un laboratorio puede generar informes de calidad por portaobjetos (porcentaje de área con pliegues, tinta o desenfoque) y priorizar la revisión manual de las muestras peor puntuadas.
- Integración en herramientas de anotación o visualización: la salida por píxel puede superponerse sobre el portaobjetos para que patólogos revisen y corrijan máscaras, o para inicializar anotaciones en flujos de trabajo de aprendizaje activo.
- Filtrado previo a modelos fundacionales de patología: al eliminar artefactos y fondo, se reduce el cómputo dedicado a regiones no informativas antes de invocar modelos más grandes y costosos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Dice de tejido (tiles de test reservados) | 0,98 |
| Dice de artefacto sobre tejido (tiles de test reservados) | 0,95 |
| Área predicha como tejido en tiles de vidrio vacío | 0,2 % (0,5 % en v1.0.0) |
| Tiempo por portaobjetos (16 portaobjetos TCGA, una GPU) | 52 s (frente a 190 s del segmentador de tejido HEST, con eliminación de artefactos incluida sin coste extra) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de segmentación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 4,5 M de parámetros, los pesos en fp32 ocupan aproximadamente 18 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 2 GB o más de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; para procesar portaobjetos completos conviene una GPU con buen throughput de convolución (RTX 3090, RTX 4090, A100, H100). El dato de 52 s por portaobjetos se obtuvo en una GPU no especificada.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, etc.), e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: PyTorch con `segmentation-models-pytorch` y `safetensors` (flujo oficial de la model card); exportación a ONNX o TorchScript no documentada pero viable por ser una U-Net estándar. No se publican pesos GGUF ni integraciones con vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: 52 s por portaobjetos completo en el conjunto de 16 portaobjetos TCGA; el coste por tile individual no se detalla, pero al ser una U-Net pequeña el throughput por tile es alto en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TissueQC (JaumeLab) | 4,5 M | Tiles 512 x 512 a 2 µm/px | Dice tejido 0,98; Dice artefacto 0,95; 52 s/portaobjetos | Apache-2.0 | Hugging Face |
| Segmentador de tejido HEST | no disponible | no disponible | 190 s/portaobjetos en el mismo conjunto de 16 TCGA | no disponible | no disponible |
| Otros segmentadores de tejido en patología (p. ej. basados en U-Net o Mask R-CNN) | no disponible | no disponible | no disponible | variable | variable |

La información disponible solo permite comparar con el segmentador de tejido HEST en términos de tiempo de procesamiento; no se aportan datos de parámetros, contexto ni licencia de ese modelo, ni de otras alternativas. No se dispone de comparativas adicionales verificables.

## Limitaciones y advertencias

- Las secciones parcialmente desenfocadas solo se predicen parcialmente como artefacto.
- A veces se dibuja un borde fino de artefacto a lo largo del borde del tejido.
- Los grandes espacios de aire en pulmón se predicen como fondo.
- En tiroides, los bordes oscuros y plegados del coloide suelen predecirse como artefacto.
- Los límites de los artefactos tienden a dibujarse más anchos que el artefacto visible.
- El modelo no ha sido validado para uso diagnóstico; no debe emplearse para decisiones clínicas.
- Riesgo de falsos positivos y falsos negativos en la detección de artefactos según el umbral elegido sobre la probabilidad de la clase artefacto.
- No se documentan sesgos demográficos ni de otro tipo, pero el entrenamiento se limita a TCGA y GTEx con H&E e inmunohistoquímica, por lo que la generalización a otras tinciones, escáneres o poblaciones no está garantizada.
- Licencia Apache-2.0: permite uso comercial y modificación, pero no se ofrece garantía alguna por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JaumeLab/TissueQC
- Versión v1.0.0 (tag `v1.0.0` en el mismo repositorio): https://huggingface.co/JaumeLab/TissueQC/tree/v1.0.0
- Pesos ImageNet del encoder: https://huggingface.co/timm/efficientnet_b0.ra_in1k
- Librería segmentation-models-pytorch: https://github.com/qubvel-org/segmentation_models.pytorch
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos del modelo.
