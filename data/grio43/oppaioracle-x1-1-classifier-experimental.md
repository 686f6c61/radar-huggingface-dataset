# Grio43/OppaiOracle-X1.1-Classifier-Experimental

## Resumen

OppaiOracle X1.1 Classifier Experimental es un modelo de clasificación de imágenes multi-etiqueta desarrollado por el usuario Grio43, especializado en el etiquetado de ilustraciones de estilo anime. Se trata de un fine-tune del checkpoint Grio43/OppaiOracle-experimental-X1.1, cuyo codificador de imágenes ViT de 448 píxeles permaneció congelado durante el ajuste; únicamente se actualizaron las filas del clasificador correspondientes a 1.157 etiquetas revisadas manualmente. El modelo cuenta con 147,7 millones de parámetros y un vocabulario de salida de 14.994 etiquetas puntuables.

El propósito declarado es asistir a revisores humanos en la corrección de etiquetas de un corpus de anime e ilustración: el modelo señala imágenes que podrían carecer de una etiqueta o portar una incorrecta, de modo que una persona inspeccione el caso antes de modificar el etiquetado. No es un modelo generativo ni un sistema autónomo de corrección; sus puntuaciones están pensadas como priorización de revisión, no como probabilidades calibradas de que una edición sea correcta.

Es relevante ahora porque documenta de forma inusualmente transparente el compromiso entre sensibilidad y falsos positivos de un fine-tune sobre un clasificador heredado, con métricas desglosadas por conjunto y por etiqueta. Su licencia es de uso exclusivamente educativo y su disponibilidad pública es muy reciente, con cero descargas registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de 448 píxeles congelado más cabezal de clasificación multi-etiqueta (denominado oppaioracle_vit) |
| Parametros totales | 147.706.932 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en FP32 (ONNX y safetensors) |
| Idiomas soportados | en (inglés; las etiquetas del vocabulario están en inglés) |
| Licencia | educational-use-only (uso exclusivamente educativo; enlace a LICENSE del modelo base) |
| Formato de pesos | safetensors y ONNX (ambos FP32) |

## Arquitectura y entrenamiento

El modelo es un clasificador multi-etiqueta construido sobre un codificador ViT que procesa imágenes a 448 píxeles. Durante el fine-tune de diciembre de 2026 el codificador permaneció congelado y solo se actualizaron las filas del clasificador correspondientes a las 1.157 etiquetas revisadas, con peso adicional otorgado a las decisiones humanas registradas en los casos en que el modelo padre se equivocaba. El checkpoint exportado corresponde al candidato de la época 6 de la ejecución denominada `reviewed_mistakes`.

El conjunto de fine-tuning comprendió 4.349 imágenes y 97.252 pares imagen-etiqueta con anotación explícita (51.146 marcados como presentes y 46.106 como ausentes). Las 13.837 etiquetas restantes hasta completar las 14.994 puntuables conservan las filas del clasificador padre y carecen de ejemplos en este ajuste. No se documenta el uso de RLHF ni DPO, ni el número de tokens de entrenamiento, dado que se trata de un modelo de visión. La verificación de exportación reportó una concordancia entre ONNX Runtime y PyTorch inferior a 0,00000249 en las 14.996 puntuaciones de salida sobre tres imágenes sintéticas, tanto en inferencia individual como por lotes en CPU.

## Capacidades

- Clasificación multi-etiqueta de imágenes: asigna una puntuación independiente a cada una de las 14.994 etiquetas del vocabulario de salida.
- Etiquetado de ilustraciones de estilo anime: ojos, colores, atributos de personaje y etiquetas generales del corpus de entrenamiento.
- Detección de etiquetas potencialmente ausentes o erróneas para priorizar la revisión humana.
- Puntuación de etiquetas heredadas del modelo padre, aunque sin ejemplos de ajuste para 13.837 de ellas.
- Inferencia en CPU mediante ONNX Runtime o PyTorch con safetensors.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto.
- No dispone de modo de razonamiento, visión general más allá de la clasificación, audio ni capacidades conversacionales.
- Capacidad multilingüe limitada al inglés en el vocabulario de etiquetas.

## Casos de uso

- Curaduría de datasets de anime: el modelo puntúa cada imagen contra 14.994 etiquetas y permite generar una lista ordenada por puntuación para que los revisores inspeccionen primero los casos con mayor probabilidad de etiqueta ausente o errónea.
- Control de calidad de etiquetado existente: comparando la puntuación del modelo con las etiquetas ya asignadas se detectan discrepancias, como una imagen etiquetada como `gen:green_eyes` que el modelo puntúa alto en `gen:aqua_eyes`, para revisión manual.
- Priorización de revisiones en pipelines de anotación: integrado como paso previo a la revisión humana, reduce el volumen de imágenes que un revisor debe examinar al concentrar la atención en las que superan el umbral de 0,70854.
- Auditoría de etiquetas heredadas: al conservar las filas del clasificador padre para 13.837 etiquetas, sirve para comprobar la coherencia de etiquetas no revisadas en el corpus, con la advertencia de que su precisión puede ser menor fuera del conjunto revisado.
- Investigación sobre calibración de clasificadores multi-etiqueta: la documentación desglosada por etiqueta y conjunto (fine-tuning frente a desarrollo) permite estudiar el desplazamiento de puntuaciones y el compromiso entre recall y falsos positivos.
- Despliegue en entornos sin GPU: al distribuirse en ONNX FP32 y ejecutarse en CPU con concordancia verificada frente a PyTorch, es adecuado para procesar lotes de imágenes en servidores sin acelerador.
- Docencia y experimentación educativa: su licencia de uso exclusivamente educativo encaja en cursos sobre visión por computador y etiquetado de datasets, siempre dentro de los términos permitidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí reporta métricas internas sobre la etiqueta `gen:aqua_eyes`, con umbral fijado en 0,70854:

| Conjunto | Etiqueta revisada | Imágenes | Media modelo padre | Media época 6 | Desplazamiento | Marcadas, padre a época 6 |
|---|---|---:|---:|---:|---:|---|
| Fine-tuning | Presente | 345 | 0,6462 | 0,7456 | +0,0993 | 81 a 252 |
| Fine-tuning | Ausente | 142 | 0,5488 | 0,6222 | +0,0734 | 6 a 27 |
| Desarrollo | Presente | 5 | 0,8491 | 0,8712 | +0,0221 | 5 a 5 |
| Desarrollo | Ausente | 31 | 0,2346 | 0,2859 | +0,0513 | 0 a 0 |

En las imágenes de fine-tuning, la detección de ojos aguamarina pasó del 23,5 % al 73,0 % de los positivos revisados, mientras que los falsos positivos subieron del 4,2 % al 19,0 % de los negativos revisados. En el panel de desarrollo de 768 imágenes, la precisión media macro empató con el modelo padre en las 125 etiquetas con ejemplos positivos y negativos. Entre 233 imágenes de fine-tuning con aguamarina presente y verde ausente, el número correctamente marcado para aguamarina sola subió de 34 a 167 (del 14,6 % al 71,7 %, +57,1 puntos porcentuales); en el grupo inverso de 24 imágenes, los falsos positivos de aguamarina subieron de 2 a 9.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 147,7 millones de parámetros en FP32, el peso de los pesos ronda los 0,6 GB; el consumo total depende del tamaño de lote y del codificador ViT a 448 píxeles.
- GPU recomendadas: no se especifican en la información disponible; cualquier GPU con al menos 2-4 GB de memoria libre debería poder ejecutar el modelo en FP32, aunque no hay datos publicados de latencia.
- Cabe en GPU de consumo: sí, por el tamaño del modelo, aunque la model card solo documenta y verifica la inferencia en CPU.
- Opciones de despliegue: ONNX Runtime (CPU) y PyTorch con safetensors (CPU), ambos con script de inferencia incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo confirma concordancia numérica entre ONNX Runtime y PyTorch en CPU, sin cifras de rendimiento.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base del que deriva es Grio43/OppaiOracle-experimental-X1.1, que constituye la referencia directa de comparación interna (mismas 14.994 etiquetas, mismo codificador congelado), pero no se han facilitado datos de terceros alternativos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OppaiOracle X1.1 Classifier Experimental | 147,7 M | no aplica (visión) | educational-use-only | Hugging Face, ONNX y safetensors |
| OppaiOracle-experimental-X1.1 (padre) | no disponible | no aplica (visión) | educational-use-only | Hugging Face |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El umbral heredado de 0,70854 no está calibrado para correcciones automáticas; las puntuaciones no son probabilidades de que una edición propuesta sea correcta.
- El fine-tune incrementó los falsos positivos junto con la sensibilidad: en ojos aguamarina, los negativos marcados pasaron del 4,2 % al 19,0 % en el conjunto de fine-tuning.
- Para 156 etiquetas revisadas el conjunto de ajuste solo contenía ejemplos positivos, lo que puede degradar la precisión en esos casos.
- Las 13.837 etiquetas sin ejemplos de ajuste conservan las filas del clasificador padre y pueden tener menor precisión, especialmente en imágenes de otra fuente o etiquetadas con reglas distintas.
- El panel de desarrollo ofrece evidencia limitada: solo cinco imágenes tenían ojos aguamarina confirmados.
- El modelo está entrenado sobre un corpus específico de anime e ilustración; su comportamiento fuera de ese dominio no está documentado.
- El vocabulario de etiquetas está en inglés y el modelo declara únicamente ese idioma.
- La licencia educational-use-only restringe el uso comercial; debe consultarse el archivo LICENSE del modelo base antes de cualquier despliegue.
- Riesgo de sesgo y de alucinación de etiquetas no cuantificado en la documentación; el propio autor recomienda inspección humana antes de añadir o eliminar etiquetas.
- El modelo no genera texto ni razona: cualquier expectativa de uso conversacional o agéntico queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grio43/OppaiOracle-X1.1-Classifier-Experimental
- Modelo base: https://huggingface.co/Grio43/OppaiOracle-experimental-X1.1
- Licencia (archivo LICENSE del modelo base): https://huggingface.co/Grio43/OppaiOracle-experimental-X1.1/blob/main/LICENSE
- Recuento de etiquetas revisadas (CSV): https://huggingface.co/Grio43/OppaiOracle-X1.1-Classifier-Experimental/blob/main/reviewed_tag_counts.csv
- Vocabulario de salida completo (CSV): https://huggingface.co/Grio43/OppaiOracle-X1.1-Classifier-Experimental/blob/main/all_output_tags.csv
- Pesos ONNX: https://huggingface.co/Grio43/OppaiOracle-X1.1-Classifier-Experimental/blob/main/model.onnx
- Pesos safetensors: https://huggingface.co/Grio43/OppaiOracle-X1.1-Classifier-Experimental/blob/main/model.safetensors
- Script de inferencia: https://huggingface.co/Grio43/OppaiOracle-X1.1-Classifier-Experimental/blob/main/infer.py
