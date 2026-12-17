# fastforks/sam-hq-vit-l-fp16

## Resumen

`sam-hq-vit-l-fp16` es una conversión a FP16 del checkpoint HQ-SAM ViT-L, un modelo de segmentación de imágenes de alta calidad desarrollado por Lei Ke y colaboradores sobre la arquitectura SAM (Segment Anything Model) de Meta AI. No es un modelo de lenguaje ni un transformer generativo: es un modelo de visión cuyo objetivo es producir máscaras de segmentación precisas a partir de indicaciones (puntos, cajas o máscaras) proporcionadas por el usuario.

El repositorio, publicado por el usuario `fastforks`, no entrena ni modifica el modelo original: extrae los 507 tensores del checkpoint `sam_hq_vit_l.pth` de `lkeab/hq-sam` y convierte parte de los pesos a FP16, manteniendo el codificador de indicaciones (prompt encoder) y el decodificador de máscaras en FP32 para preservar los resultados de inferencia. El tamaño del archivo resultante es de 647,51 MB frente a los 1254,76 MB del checkpoint plano original, lo que reduce aproximadamente a la mitad el espacio en disco y el ancho de banda de memoria.

La relevancia de esta ficha es acotada: se trata de un artefacto de distribución para el runtime FastForks, con licencia Apache 2.0, validado únicamente en una NVIDIA RTX 5060 Ti en modos CUDA FP16. No hay datos de benchmarks, idiomas ni casos de uso documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L (Vision Transformer Large) con prompt encoder y mask decoder, base SAM / HQ-SAM |
| Parametros totales | no disponible (el checkpoint contiene 507 tensores; no se indica el recuento de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; no hay ventana de contexto textual) |
| Tipos de cuantizacion | FP16 para pesos seleccionados; FP32 retenido en `mask_decoder` y `prompt_encoder` |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas documentadas) |
| Licencia | Apache 2.0 (con avisos de licencia original de SAM y HQ-SAM) |
| Formato de pesos | safetensors (`sam-hq-vit-l-fp16.safetensors`), 647,51 MB |
| Modelo base | lkeab/hq-sam (checkpoint `sam_hq_vit_l.pth`, 1254,87 MB) |
| Libreria | fastforks |
| Tamano del repo | 0,6 GB |
| Fecha de conversion | 2026-12-17 |
| SHA-256 esperado | `29633b78ba47846d0c8e9bcc9327b9dc02d1e4220ac0186965102300bb246d33` |

## Arquitectura y entrenamiento

El modelo subyacente es HQ-SAM ViT-L, una variante de SAM (Segment Anything Model) de Meta AI que sustituye el decodificador de máscaras original por un decodificador de alta calidad con un token de calidad (HQ output token) y una ruta de fusión de características globales y locales. El backbone es un Vision Transformer Large, y el pipeline completo consta de tres componentes: image encoder (ViT-L), prompt encoder (puntos, cajas, máscaras) y mask decoder. El prompt encoder y el mask decoder se mantienen en FP32 en esta conversión para no degradar la precisión de las máscaras generadas.

No hubo reentrenamiento ni ajuste fino en esta conversión: el autor de la ficha extrae los 507 tensores del checkpoint original y aplica una conversión selectiva a FP16 mediante los scripts `flatten_checkpoint.py` y `convert_fp16.py` del repositorio FastForks (commit `47dd4043046cfa45de29d74bea052a6264776a14`). La validación se realizó en una NVIDIA RTX 5060 Ti, comparando los tensores materializados y las salidas de referencia entre el checkpoint original y el convertido: en modo `portable` (579 tensores, 1 llamada de referencia) y en modo `kernels` (531 tensores, 1 llamada de referencia) los resultados fueron idénticos. No se documentan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque el modelo no es generativo y esta información no aparece en la model card proporcionada.

## Capacidades

- Segmentación de imágenes de alta calidad a partir de indicaciones: puntos, cajas delimitadoras y máscaras de entrada.
- Generación de máscaras de segmentación con bordes refinados gracias al diseño HQ-SAM (HQ output token y fusión de características).
- Segmentación zero-shot de objetos no vistos durante el entrenamiento, heredada de la arquitectura SAM.
- Inferencia en CUDA FP16 con selección automática de esta copia convertida cuando se descarga un modelo FP16 para CUDA.
- Compatibilidad con los modos `portable` y `kernels` del runtime FastForks.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües, visión generativa, audio ni modo de razonamiento extendido.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el modelo recibe puntos o cajas del usuario y devuelve máscaras precisas, lo que permite recortes y selecciones de alta calidad en editores gráficos.
- Anotación automática de datasets de visión por computador: con indicaciones mínimas (una caja por objeto) se generan máscaras de alta calidad que aceleran el etiquetado de imágenes para entrenar otros modelos.
- Segmentación médica asistida: el refinamiento de bordes de HQ-SAM es adecuado para delimitar estructuras en imágenes médicas cuando se dispone de indicaciones del especialista.
- Análisis de imágenes satelitales y aéreas: segmentación de edificios, parcelas o masas de agua a partir de cajas o puntos de referencia, con bordes más limpios que SAM estándar.
- Control de calidad industrial: detección y delimitación de defectos superficiales en piezas mediante indicaciones puntuales sobre la región sospechosa.
- Segmentación de vídeo por propagación de máscaras: combinado con un tracker externo, las máscaras iniciales generadas por el modelo sirven como semilla para el seguimiento de objetos a lo largo de fotogramas.
- Integración en pipelines de visión en producción con runtime FastForks: la copia FP16 reduce el uso de memoria a aproximadamente la mitad respecto al checkpoint original, lo que facilita el despliegue en GPUs con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validación de equivalencia funcional en una NVIDIA RTX 5060 Ti: en modo `portable` (579 tensores, 1 llamada de referencia) y en modo `kernels` (531 tensores, 1 llamada de referencia), los tensores materializados y las salidas de referencia fueron idénticos entre el checkpoint original y la copia FP16. No se proporcionan métricas como mIoU, Dice o latencias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 647,51 MB en FP16 (frente a 1254,76 MB del checkpoint plano original), por lo que la VRAM necesaria es aproximadamente la del modelo más las activaciones del ViT-L y del decodificador, no cuantificadas en la información disponible.
- GPU recomendadas: no disponible; la única GPU mencionada en la validación es una NVIDIA RTX 5060 Ti.
- Cabe en GPU de consumo: sí, según la validación realizada en una RTX 5060 Ti en modos CUDA FP16.
- Opciones de despliegue: runtime FastForks (versión que liste este archivo en la model card); para precisión completa debe usarse el checkpoint original de `lkeab/hq-sam`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/sam-hq-vit-l-fp16` | no disponible (507 tensores, 647,51 MB en FP16) | no aplica (vision) | validacion de equivalencia en RTX 5060 Ti; sin benchmarks publicados | Apache 2.0 | Hugging Face, runtime FastForks |
| `lkeab/hq-sam` (checkpoint original) | no disponible (1254,87 MB) | no aplica (vision) | referencia de HQ-SAM; sin datos en la informacion disponible | licencia original SAM / HQ-SAM | Hugging Face |
| SAM (Meta AI) ViT-L | no disponible | no aplica (vision) | no disponible en la informacion proporcionada | licencia original SAM | repositorio oficial de Meta AI |

La comparativa se limita al modelo base y a SAM original, ya que la información disponible no incluye otros modelos de segmentación comparables con datos verificables.

## Limitaciones y advertencias

- La conversión a FP16 es selectiva: el prompt encoder y el mask decoder permanecen en FP32, por lo que no se debe asumir que todos los tensores estén en media precisión.
- La validación se realizó en una única GPU (RTX 5060 Ti) y con una sola llamada de referencia por modo; no hay evidencia de equivalencia en otras GPU ni en otros modos de ejecución.
- No se han publicado benchmarks de calidad de segmentación para esta copia convertida; para precisión completa el autor recomienda usar los pesos originales.
- El modelo no es generativo ni lingüístico: no soporta texto, código, tool calling ni agentes, y no tiene idiomas documentados.
- Restricciones de licencia: se aplica Apache 2.0 para la conversión, pero también la licencia original de SAM y la model card de HQ-SAM; deben revisarse ambos documentos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado.
- Las imágenes de entrenamiento y las anotaciones están excluidas del repositorio.
- El uso requiere una versión de FastForks que liste este archivo en la model card; no se garantiza compatibilidad con otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sam-hq-vit-l-fp16
- Modelo base: https://huggingface.co/lkeab/hq-sam
- Model card de HQ-SAM: https://huggingface.co/lkeab/hq-sam/blob/09b02a333b37772133eff3997bdba997867374b7/README.md
- Checkpoint original: https://huggingface.co/lkeab/hq-sam/resolve/09b02a333b37772133eff3997bdba997867374b7/sam_hq_vit_l.pth
- Licencia original de SAM: https://github.com/facebookresearch/segment-anything#license
- Licencia original de HQ-SAM: https://raw.githubusercontent.com/SysCV/sam-hq/e696978d60352dc9a26b12631cd91781502c6546/LICENSE
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Convertidor fijado: https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py
