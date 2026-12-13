# cellmap/nuc-resunet-setup-61

## Resumen

nuc-resunet-setup-61 es un modelo de segmentación 3D de núcleos celulares (etiqueta `nuc`) entrenado sobre imágenes de microscopía electrónica de barrido de doble haz (FIB-SEM) con un tamaño de vóxel isotrópico de 256 nm. Lo desarrolla el proyecto CellMap del Janelia Research Campus (HHMI), y forma parte de la familia de modelos `cellmap-models` orientada a reconstruir conectomas y volúmenes celulares a escala nanométrica. No es un modelo de lenguaje: es una red convolucional 3D pura para visión científica.

La arquitectura es un ResUNet3DValid, un U-Net residual tridimensional con normalización InstanceNorm y convoluciones válidas (sin padding), lo que implica que cada predicción solo cubre la región central del volumen de entrada. Con una entrada de 300×300×300 vóxeles se obtienen 212×212×212 vóxeles de salida, es decir, 88 vóxeles de contexto por eje que se descartan en los bordes. El modelo tiene un único canal de entrada y un único canal de salida, y devuelve logits crudos sobre los que debe aplicarse una sigmoide a posteriori.

Es relevante porque los modelos de segmentación de CellMap se publican como artefactos reproducibles y exportables (PyTorch, TorchScript, ONNX y torch.export), lo que permite integrarlos en pipelines de análisis de imagen científica sin depender del código de entrenamiento original. Este checkpoint concreto corresponde al setup de entrenamiento `exp_mito setup_61` con 20 000 iteraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResUNet3DValid (U-Net residual 3D, InstanceNorm, convoluciones validas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; contexto espacial de 88 voxeles por eje (entrada 300^3, salida 212^3) |
| Tipos de cuantizacion | no disponible (pesos en precision original; exportacion ONNX y TorchScript) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `model.pt2` (torch.export), `model_state_dict.pt` + `model_def.py`, `model.ts` (TorchScript), `model.onnx` + `model.onnx.data`, `metadata.json`, `torch_source.json` |

## Arquitectura y entrenamiento

El modelo es un ResUNet3DValid: un U-Net tridimensional con conexiones residuales, normalización por instancia y convoluciones válidas en lugar de convoluciones con padding. Las convoluciones válidas reducen el volumen en cada capa, de ahí que la salida (212×212×212) sea menor que la entrada (300×300×300) y que el modelo requiera 88 vóxeles de margen por eje para predecir el bloque central. La entrada es un único canal (intensidad de imagen FIB-SEM) normalizado por min-max al rango [-1,1]; la salida es un único canal con logits crudos, sobre los que se aplica sigmoide después del modelo para obtener la probabilidad de núcleo.

El entrenamiento se realizó durante 20 000 iteraciones dentro del setup `exp_mito setup_61`, sobre datos de FIB-SEM con resolución de 256 nm en los tres ejes. La model card no documenta el número de volúmenes de entrenamiento, la composición del dataset, ni si hubo aumentación de datos, funciones de pérdida específicas o ajuste fino posterior. No se menciona RLHF, DPO ni ninguna técnica de alineación, algo esperable en un modelo de segmentación. Tampoco se documentan innovaciones como atención lineal o decodificación especulativa, que no aplican a esta familia.

## Capacidades

- Segmentación semántica 3D de núcleos celulares en volúmenes de microscopía electrónica FIB-SEM a 256 nm de resolución.
- Procesamiento de volúmenes de entrada de 300×300×300 vóxeles con un solo canal de imagen.
- Producción de mapas de probabilidad por vóxel (logits) para la clase `nuc`.
- Exportación a múltiples formatos de inferencia: torch.export, TorchScript y ONNX, lo que facilita el despliegue en entornos Python y en navegador (variante ONNX web publicada aparte).
- Reentrenamiento y ajuste fino a partir del state_dict original y del código del módulo (`model_def.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo de texto.
- No dispone de modo thinking, visión natural, audio ni ninguna capacidad multimodal fuera del dominio de imagen científica.

## Casos de uso

- Segmentación de núcleos en volúmenes FIB-SEM de tejido nervioso: el modelo recibe bloques de 300³ vóxeles y devuelve la máscara de núcleos del bloque central de 212³, lo que permite reconstruir la posición y forma de los núcleos en un conectoma a escala nanométrica.
- Análisis de citoarquitectura en muestras de cortex: al segmentar núcleos de forma consistente, se pueden contar y clasificar células por capa cortical y estudiar su distribución espacial.
- Cuantificación morfológica celular: los mapas de probabilidad permiten calcular volúmenes, esfericidad y orientación de núcleos individuales tras umbralizar la salida sigmoide.
- Integración en pipelines de microscopía de alto rendimiento: la exportación ONNX y TorchScript permite ejecutar la inferencia con onnxruntime o torch.jit en clústeres con GPU, encadenando la segmentación con etapas posteriores de análisis.
- Validación cruzada de segmentaciones manuales: el modelo sirve como referencia automática para detectar discrepancias en anotaciones humanas de núcleos en estudios de neuroanatomía.
- Ajuste fino para nuevos tejidos o resoluciones: al incluir `model_state_dict.pt` y `model_def.py`, un grupo puede reentrenar el modelo con datos propios de otra muestra o tamaño de vóxel, partiendo de un checkpoint ya entrenado en FIB-SEM.
- Despliegue en herramientas web de visualización: la variante ONNX publicada como `cellmap/onnx-web-models/setup_61` permite ejecutar la segmentación en el navegador para inspección interactiva de volúmenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con una entrada de 300³ vóxeles y un U-Net 3D, el consumo depende del número de canales por capa, que no se documenta; se recomienda al menos 8-16 GB de VRAM para bloques de ese tamaño, aunque es una estimación orientativa y no un dato del autor.
- GPU recomendadas: no especificadas. Por el tipo de carga (convoluciones 3D sobre volúmenes grandes), son adecuadas GPU con memoria amplia como A100, H100 o RTX 4090; también GPU de gama media si se reduce el tamaño de bloque.
- Cabe en GPU de consumo: probablemente sí en RTX 3090/4090 y modelos con 24 GB o más, siempre que se ajuste el tamaño del bloque de inferencia; no confirmado por el autor.
- Opciones de despliegue: `cellmap-models` (wrapper oficial), PyTorch nativo, TorchScript (`torch.jit.load`), ONNX Runtime (`onnxruntime.InferenceSession`) y torch.export (`torch.export.load`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada / salida | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuc-resunet-setup-61 | ResUNet3DValid | 300³ / 212³, 1 canal | 256 nm | BSD-3-Clause | Hugging Face (cellmap) |
| Otros modelos `cellmap-models` (p. ej. variantes mito, ER) | ResUNet3D u otras | segun checkpoint | variable | BSD-3-Clause | Hugging Face (cellmap) |
| U-Net 3D genericos de segmentacion EM | U-Net 3D | variable | variable | variable | multiples repositorios |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparación se limita a arquitectura, formato y licencia.

## Limitaciones y advertencias

- Modelo de dominio muy específico: solo segmenta núcleos en imágenes FIB-SEM a 256 nm; no es transferible sin ajuste fino a otras modalidades (microscopía óptica, CT) ni a otras resoluciones.
- Las convoluciones válidas descartan 88 vóxeles por eje: predecir un volumen completo requiere trocearlo en bloques y recomponer la salida, con el coste computacional asociado.
- La salida son logits crudos; es imprescindible aplicar sigmoide después del modelo para obtener probabilidades, tal como indica la model card.
- La normalización de entrada debe ser min-max al rango [-1,1]; usar otra normalización degradará las predicciones.
- No se documentan sesgos, tasas de error, métricas de validación ni curvas de aprendizaje; no hay evidencia publicada de su precisión en este repositorio.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la segmentación: no cuantificado en la informacion disponible.
- Licencia BSD-3-Clause: permite uso comercial y modificación con atribución y sin endorsamiento; conviene revisar los términos completos antes de redistribuir.
- El checkpoint corresponde a 20 000 iteraciones del setup `exp_mito setup_61`; no se especifica si es el mejor checkpoint de la ejecución o uno intermedio.
- Autoría y mantenimiento: Marwan Zouinkhi / proyecto CellMap; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la comunidad de usuarios es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cellmap/nuc-resunet-setup-61
- Repositorio cellmap-models: https://github.com/janelia-cellmap/cellmap-models
- Proyecto CellMap (Janelia): https://www.janelia.org/project-team/cellmap
- Variante ONNX web: https://huggingface.co/cellmap/onnx-web-models (ruta `setup_61`)
