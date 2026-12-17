# fodorad/exordium-weights

## Resumen

`fodorad/exordium-weights` no es un modelo de lenguaje generativo, sino un repositorio espejo (mirror) de pesos de terceros que utiliza el proyecto **exordium** (https://github.com/fodorad/exordium). El repositorio agrupa checkpoints de modelos de visión por computador orientados al análisis de personas: estimación de pose y expresiones faciales (FAb-Net), seguimiento de iris (MediaPipe Iris), estimación de mirada (L2CS-Net, Gaze-LLE/Gazelle), reconocimiento de unidades de acción facial (OpenGraphAU con backbone Swin), estimación de orientación de cabeza (6DRepNet y 6DRepNet360), reconocimiento facial (AdaFace) y reconocimiento de emociones en audio (emotion2vec).

El propósito del repositorio es garantizar la disponibilidad de estos checkpoints cuando las fuentes originales cambian o desaparecen, sin relicenciar nada: cada peso mantiene la licencia de su autor original. El tamaño total del repositorio es de 5,6 GB y la librería declarada es `exordium`, una librería propia del autor del mirror.

Es relevante ahora porque muestra un patrón de infraestructura habitual en proyectos open source de visión: la dependencia de pesos dispersos en múltiples repositorios con licencias heterogéneas (MIT, Apache-2.0, CC BY-NC 4.0 y licencias específicas de proyecto), lo que obliga a los integradores a auditar cuidadosamente los términos de uso, especialmente en el caso de MARLIN, restringido a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo de modelos de visión: CNNs (FAb-Net, 6DRepNet, AdaFace), transformers de visión (Swin-Tiny, ViT en MARLIN, DINOv2 en Gazelle), redes de mirada (L2CS-Net) y modelo de audio (emotion2vec) |
| Parametros totales | No disponible (depende de cada checkpoint; el repo completo ocupa 5,6 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (procesamiento visual y de audio, no lingüístico) |
| Licencia | Mixta: MIT, Apache-2.0, CC BY-NC 4.0 (MARLIN), licencias de proyecto original y datos de investigación (6DRepNet360) |
| Formato de pesos | `.pth` (PyTorch), `.pkl`, `.safetensors`, `.pt` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: redistribuye checkpoints ya entrenados por sus autores originales. Cada entrada corresponde a una arquitectura distinta:

- **FAb-Net** (Wiles et al., BMVC 2018): red convolucional auto-supervisada para estimar pose y expresiones faciales a partir de vídeo.
- **MediaPipe Iris** (Google, Apache-2.0): modelo de seguimiento de iris y landmarks oculares.
- **L2CS-Net** (Abdelrahman et al., 2022, MIT): red convolucional para estimación de dirección de mirada.
- **Gazelle / Gaze-LLE** (Ryan et al., CVPR 2025, MIT): decoder sobre backbone DINOv2 (ViT-B/14 y ViT-L/14) para estimación de mirada en imágenes.
- **OpenGraphAU / ME-GraphAU** (Luo et al., 2022): reconocimiento de unidades de acción facial en dos etapas, con backbone Swin-Tiny (Liu et al., ICCV 2021, MIT).
- **6DRepNet y 6DRepNet360** (Hempel et al., ICIP 2022 / IEEE TIP 2024, MIT): estimación de orientación de cabeza en 6 grados de libertad; la variante 360 se entrenó con 300W-LP y CMU Panoptic (datos de investigación).
- **AdaFace** (Kim et al., CVPR 2022, MIT): reconocimiento facial con backbones IR-18, IR-50 e IR-101.
- **emotion2vec** (Ma et al., 2023): reconocimiento de emociones en audio, bajo licencia FunASR.

No hay información sobre datos de entrenamiento, número de tokens, RLHF/DPO ni innovaciones de decodificación, ya que no se trata de modelos de lenguaje.

## Capacidades

- Estimación de pose y expresión facial a partir de vídeo (FAb-Net).
- Seguimiento de iris y landmarks oculares (MediaPipe Iris).
- Estimación de dirección de mirada en imágenes (L2CS-Net, Gazelle/Gaze-LLE).
- Reconocimiento de unidades de acción facial (OpenGraphAU con Swin-Tiny).
- Estimación de orientación de cabeza en 6DoF (6DRepNet y 6DRepNet360).
- Reconocimiento facial mediante embeddings (AdaFace IR-18/50/101).
- Reconocimiento de emociones en audio (emotion2vec).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser modelos de lenguaje.

## Casos de uso

- **Análisis de atención en entornos educativos o de investigación**: combinando Gazelle/Gaze-LLE y L2CS-Net se puede estimar hacia dónde mira un sujeto en una imagen o vídeo, útil para estudios de atención visual.
- **Análisis de expresión facial para investigación en psicología**: OpenGraphAU permite detectar unidades de acción facial (FACS) en vídeo, adecuado para estudios conductuales con backbone Swin-Tiny.
- **Reconocimiento facial en control de acceso**: AdaFace IR-18/50/101 genera embeddings faciales para verificación 1:1 o identificación 1:N en pipelines de acceso.
- **Estimación de orientación de cabeza en conducción o ergonomía**: 6DRepNet y 6DRepNet360 permiten estimar la pose de la cabeza en 6 grados de libertad para monitorizar atención del conductor.
- **Análisis de emociones en audio para investigación**: emotion2vec clasifica emociones en grabaciones de voz, útil en estudios de interacción humana o análisis de llamadas.
- **Seguimiento ocular en interfaces**: MediaPipe Iris proporciona landmarks de iris para prototipos de interacción sin contacto.
- **Análisis de pose facial en vídeo**: FAb-Net estima pose y expresión facial a partir de secuencias de vídeo para estudios de movimiento facial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende de cada checkpoint. Los modelos pequeños (L2CS-Net, 6DRepNet, AdaFace IR-18, MediaPipe Iris) caben en GPUs consumer de 4-8 GB. Los backbones ViT-L/14 (Gazelle) y AdaFace IR-101 requieren más VRAM (estimación orientativa de 2-6 GB por checkpoint en FP32).
- GPU recomendadas: cualquier GPU con soporte CUDA; RTX 3060/4060 en adelante para los modelos pequeños; A100/H100 no son necesarias para estos tamaños.
- Cabe en GPU consumer: sí, para la mayoría de checkpoints individuales.
- Opciones de despliegue: PyTorch (los pesos son `.pth`, `.pkl`, `.safetensors`, `.pt`), integrados a través de la librería `exordium` del autor del mirror. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser modelos de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Categoría | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| fodorad/exordium-weights | Mirror de pesos de visión | Mixta (MIT, Apache-2.0, CC BY-NC 4.0) | Hugging Face | Agrupa checkpoints de terceros; no entrena modelos propios |
| Repositorios originales (FAb-Net, L2CS-Net, Gazelle, OpenGraphAU, 6DRepNet, AdaFace, emotion2vec) | Modelos individuales | Según autor | GitHub y HF | Fuente original; el mirror existe para garantizar disponibilidad |
| MediaPipe (Google) | Suite de visión | Apache-2.0 | Google / GitHub | Incluye Iris; distribución oficial y mantenida |

No hay modelos comparables directos en el mismo formato agregado; la comparación natural es con los repositorios originales de cada checkpoint.

## Limitaciones y advertencias

- **Licencias heterogéneas y restrictivas**: MARLIN está bajo CC BY-NC 4.0 (solo uso no comercial); 6DRepNet360 se entrenó con CMU Panoptic, datos de uso exclusivamente investigador; emotion2vec usa la licencia FunASR; FAb-Net y OpenGraphAU remiten a la licencia de su proyecto original. Es imprescindible auditar cada archivo antes de uso comercial.
- **No es un modelo de lenguaje**: no tiene capacidades de generación de texto, razonamiento, código ni tool calling.
- **Riesgo de sesgo**: los modelos de reconocimiento facial (AdaFace) y de emociones (emotion2vec) pueden presentar sesgos demográficos y culturales conocidos en sus dominios.
- **Alucinación**: no aplica en el sentido de modelos de lenguaje, pero sí hay riesgo de falsos positivos en detección de unidades de acción, mirada o emociones.
- **Dependencia de terceros**: el mirror no garantiza actualizaciones ni parches de seguridad de los pesos originales.
- **Retirada de archivos**: el autor indica que eliminará archivos a petición de los autores originales, lo que puede romper pipelines que dependan de este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/fodorad/exordium-weights
- Repositorio exordium: https://github.com/fodorad/exordium
- FAb-Net: https://github.com/oawiles/FAb-Net
- MediaPipe: https://github.com/google/mediapipe
- L2CS-Net: https://github.com/Ahmednull/L2CS-Net
- Gazelle / Gaze-LLE: https://github.com/fkryan/gazelle
- OpenGraphAU: https://github.com/lingjivoo/OpenGraphAU
- Swin Transformer: https://github.com/microsoft/Swin-Transformer
- 6DRepNet: https://github.com/thohemp/6DRepNet
- 6DRepNet360: https://github.com/thohemp/6DRepNet360
- MARLIN: https://github.com/ControlNet/MARLIN
- AdaFace: https://github.com/mk-minchul/AdaFace
- emotion2vec: https://github.com/ddlBoJack/emotion2vec
