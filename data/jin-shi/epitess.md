# Jin-Shi/EpiTess

## Resumen

EpiTess es un snapshot privado de investigación de Jin-Shi orientado a segmentación de instancias en imágenes de microscopía celular. Se construye sobre la familia SAM 2.1 (Segment Anything Model 2.1) con un backbone Hiera B+ y adaptadores específicos por etapa, y se acompaña del conjunto de datos EpiBench. El repositorio en Hugging Face ocupa 4.8 GB y contiene pesos parciales junto con un manifiesto de exportaciones con digests SHA-256.

El modelo resuelve el problema de segmentación de células en líneas celulares concretas (BT474 y MCF7), empleando adaptadores de dominio y detectores específicos para cada línea. No es un modelo de propósito general: es una instantánea de investigación con requisitos de descarga autenticada y verificación de integridad, y no está pensado para publicación ni para uso en producción sin revisión de derechos.

La relevancia actual radica en su enfoque modular: combina un backbone fundacional de segmentación (SAM 2.1) con adaptadores ligeros por línea celular y etapas de entrenamiento, lo que permite reutilizar representaciones preentrenadas en tareas de microscopía con pocos datos adicionales. La licencia es mixta y hereda términos de múltiples componentes upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera B+ y adaptadores por etapa (Stage 1 adapter, Stage 2 seeds) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | Mixta: código del proyecto MIT; SAM 2.1 y SAM Apache-2.0; MicroSAM MIT; Ultralytics AGPL-3.0 o comercial; LIVECell sujeto a sus términos de datos |
| Formato de pesos | Checkpoints nativos PyTorch (.pt); manifiesto con digests SHA-256 |

## Arquitectura y entrenamiento

EpiTess se basa en SAM 2.1 con backbone Hiera B+, al que se añaden adaptadores específicos: un adaptador de Stage 1 y tres semillas de Stage 2. Para las líneas celulares BT474 y MCF7 se emplean detectores emparejados y dos adaptadores por línea celular. El componente MicroSAM TopoDec requiere un inicializador LoRA correspondiente. La segmentación de instancias se realiza sobre imágenes de microscopía, con el conjunto de datos EpiBench como referencia.

El entrenamiento se organiza en etapas (Stage 1 y Stage 2) con semillas controladas, y el archivo de investigación incluye inicializadores externos en `backbones/`, checkpoints de comparación en `baselines/` y variantes controladas en `ablations/`. Los hashes se registran en `research_weights.json`. Cuando los digests originales y subidos difieren, las rutas de entrenamiento se reducen a nombres base; el almacenamiento de tensores se verificó byte a byte. No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Segmentación de instancias en imágenes de microscopía celular.
- Adaptación de dominio por línea celular (BT474, MCF7) mediante adaptadores específicos.
- Segmentación guiada por prompts, heredada de la familia SAM 2.1.
- Integración con detectores emparejados por línea celular.
- Soporte de inicializadores LoRA para el componente MicroSAM TopoDec.
- Verificación de integridad de pesos mediante digests SHA-256.
- No dispone de capacidades de generación de texto, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Segmentación de células BT474 en ensayos de imagen: el modelo emplea el adaptador específico de BT474 y el detector emparejado para delimitar instancias celulares en placas de microscopía, aprovechando el backbone Hiera B+ preentrenado en SAM 2.1.
- Segmentación de células MCF7 en estudios de proliferación: se usa el adaptador de MCF7 junto con su detector correspondiente para cuantificar células individuales en imágenes de cultivo.
- Análisis de morfología celular en investigación: la segmentación de instancias permite extraer métricas de forma y área por célula, útil en estudios de fenotipado.
- Reutilización de representaciones fundacionales: el backbone SAM 2.1 con adaptadores ligeros permite adaptar el modelo a nuevas líneas celulares con datos limitados, reduciendo el coste de entrenamiento frente a entrenar desde cero.
- Comparación de variantes controladas: los checkpoints en `ablations/` y `baselines/` permiten evaluar el impacto de cada adaptador y semilla en un entorno de investigación reproducible.
- Integración en pipelines de análisis de imagen: los checkpoints nativos PyTorch pueden cargarse en entornos aislados con el software original para procesar lotes de imágenes de microscopía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 4.8 GB, pero no se detalla el tamaño de cada checkpoint ni el pico de memoria en inferencia.
- GPU recomendadas: no disponible. Al estar basado en SAM 2.1 con Hiera B+, se espera compatibilidad con GPU NVIDIA con suficiente VRAM para el backbone, pero no se especifica.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PyTorch en un entorno aislado con el software original; descarga autenticada con `python -m tools.download_weights --repo-id Jin-Shi/EpiTess sam2_1_hiera_bplus/seed42.pt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|
| EpiTess | Segmentación de instancias en microscopía | SAM 2.1 Hiera B+ con adaptadores | Mixta (MIT, Apache-2.0, AGPL-3.0, términos de datos) | Snapshot privado, descarga autenticada |
| SAM 2.1 | Segmentación fundacional | Hiera | Apache-2.0 | Público |
| MicroSAM | Segmentación en microscopía | SAM | MIT (código); pesos según registro upstream | Público |
| Cellpose | Segmentación celular | Propia | Según términos de Cellpose | Público |

EpiTess se diferencia de SAM 2.1 y MicroSAM por incorporar adaptadores específicos por línea celular y etapas de entrenamiento controladas, pero su disponibilidad es restringida y su licencia es más compleja al heredar términos de Ultralytics (AGPL-3.0) y de LIVECell.

## Limitaciones y advertencias

- Snapshot privado de investigación: el autor indica explícitamente que se mantenga privado y no se publique sin verificar derechos de cada componente.
- Licencia mixta: el código del proyecto es MIT, pero los pesos heredan términos de SAM 2.1 (Apache-2.0), MicroSAM (MIT), Ultralytics (AGPL-3.0 o comercial) y LIVECell (términos de datos). El uso comercial requiere revisar cada componente.
- Restricciones de uso comercial: la presencia de componentes AGPL-3.0 (Ultralytics) puede condicionar el despliegue comercial.
- Checkpoints nativos pueden contener objetos Python serializados: se recomienda cargarlos con el software original en un entorno aislado y verificar procedencia.
- Entradas pendientes: el manifiesto indica que algunas entradas no tienen archivo de pesos en el repositorio y deben descargarse desde un checkout autenticado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica (modelo de visión), pero la calidad de segmentación depende de la línea celular y del adaptador correspondiente.
- Limitaciones de contexto o idioma: no aplica; el modelo está restringido a tareas de microscopía y a las líneas celulares para las que existen adaptadores.
- Caveat para producción: no está pensado para producción; es una instantánea de investigación con requisitos de verificación de integridad y derechos.

## Enlaces

- Hugging Face: https://huggingface.co/Jin-Shi/EpiTess
- Términos: https://huggingface.co/Jin-Shi/EpiTess#terms
- Dataset EpiBench: https://huggingface.co/datasets/Jin-Shi/EpiBench
- SAM 2.1: https://github.com/facebookresearch/sam2/blob/main/LICENSE
- SAM: https://github.com/facebookresearch/segment-anything/blob/main/LICENSE
- MicroSAM: https://github.com/computational-cell-analytics/micro-sam
- Ultralytics: https://www.ultralytics.com/license
- LIVECell: https://github.com/sartorius-research/LIVECell
- Cellpose: https://github.com/MouseLand/cellpose
- Mask2Former: https://huggingface.co/facebook/mask2former-swin-base-coco-instance
- torchvision: https://github.com/pytorch/vision
- StomataQuant: https://zenodo.org/records/18934358
