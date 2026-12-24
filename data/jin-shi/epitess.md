# Jin-Shi/EpiTess

## Resumen

EpiTess es un modelo de segmentación de instancias orientado a microscopía y fenotipado vegetal, desarrollado por Jin-Shi. Su objetivo es separar células contiguas que comparten pared en imágenes de epidermis foliar, devolviendo una máscara por estoma o célula pavimentosa sobre la rejilla de píxeles original. No es un modelo de lenguaje, sino un sistema de visión por computador construido sobre SAM 2.1 Hiera-B+.

Técnicamente adapta el backbone SAM 2.1 Hiera-B+ en dos etapas: una primera fase con LoRA y un HF-Adapter para aprender características de microscopía, y una segunda con TopoDec (intercambio de información entre prompts vecinos) y Simplex-Cap (penalización de masa de probabilidad sobrante en píxeles compartidos). En inferencia, ScaleGate decide cuándo añadir propuestas en mosaico y una competición por píxel asigna cada píxel cubierto a una única instancia.

El repositorio de Hugging Face ocupa 4,8 GB e incluye deltas de adaptadores, checkpoints de etapa 2 y pesos del detector MixScale-Prompter (YOLO11s-seg). Requiere el paquete Python `epitess` y el backbone oficial de SAM 2.1; no es cargable con un pipeline genérico de Transformers. Su relevancia actual radica en que aborda un problema difícil (células densamente empaquetadas) con un enfoque de adaptación paramétricamente eficiente sobre un modelo fundacional de segmentación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 Hiera-B+ adaptado con LoRA, HF-Adapter, TopoDec y Simplex-Cap; detector auxiliar MixScale-Prompter basado en YOLO11s-seg |
| Parametros totales | no disponible (el repo pesa 4,8 GB; el backbone Hiera-B+ es la base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de imagen; documentación en inglés y chino) |
| Licencia | other / mixed-upstream-terms (ver enlace de términos en la model card) |
| Formato de pesos | checkpoints PyTorch `.pt` (deltas de adaptadores y pesos de detector); requiere pesos base SAM 2.1 en `.pt` |

## Arquitectura y entrenamiento

EpiTess parte del backbone SAM 2.1 Hiera-B+ (variantes adicionales para Hiera-Tiny y MicroSAM ViT-B LM). La adaptación al dominio de microscopía se realiza en dos etapas: la etapa 1 aprende características de microscopía mediante LoRA y un HF-Adapter (`stage1_hf.pt`, compartido entre las semillas de Hiera-B+); la etapa 2 incorpora TopoDec, un módulo que permite a prompts vecinos intercambiar información, y Simplex-Cap, que penaliza el exceso de masa de probabilidad en píxeles compartidos por células adyacentes. En inferencia, ScaleGate decide cuándo añadir propuestas en mosaico y una competición por píxel resuelve la asignación final de cada píxel a una instancia.

Se publican checkpoints de etapa 2 para Hiera-B+ con tres semillas (`seed42.pt`, `seed123.pt`, `seed2026.pt`), un checkpoint conjunto para Hiera-Tiny, adaptadores LoRA y TopoDec para MicroSAM ViT-B, y adaptadores específicos para LIVECell (líneas celulares BT474 y MCF7). El conjunto de datos asociado es EpiBench. No se detallan en la información disponible el número de tokens, la composición del dataset ni si se empleó RLHF/DPO (no aplica a un modelo de segmentación).

## Capacidades

- Segmentación de instancias de células densamente empaquetadas en imágenes de microscopía.
- Separación de células vecinas que comparten pared (estomas y células pavimentosas de epidermis foliar).
- Segmentación guiada por cajas (prompts `bbox_xyxy`) con clases 0 (estomas) y 1 (células pavimentosas).
- Refinamiento interactivo por clic con caché de embeddings de imagen.
- Procesamiento automático de carpetas mediante MixScale-Prompter (detector YOLO11s-seg + ScaleGate).
- Salida por instancia con `class_id`, `score` y máscara COCO en formato RLE.
- Soporte para múltiples backbones: Hiera-B+, Hiera-Tiny, MicroSAM ViT-B y adaptadores LIVECell (BT474, MCF7).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Fenotipado de epidermis foliar: medir área, perímetro y densidad de estomas y células pavimentosas a partir de imágenes de microscopía, usando cajas por célula o MixScale-Prompter para lotes completos.
- Análisis de densidad estomática en estudios de fisiología vegetal: procesar carpetas de imágenes de hojas y obtener recuentos por instancia con máscaras RLE para análisis morfométrico posterior.
- Segmentación interactiva asistida: un investigador marca una caja o un clic sobre una célula y el modelo refina la máscara con embeddings cacheados, útil para anotación semi-automática de datasets.
- Conteo celular en cultivos (LIVECell): usando los adaptadores BT474 o MCF7 y el punto de entrada `infer_livecell.py` para segmentar líneas celulares en placas.
- Control de calidad de anotaciones: comparar máscaras predichas con anotaciones manuales para detectar errores en datasets de fenotipado.
- Reproducción de benchmarks: ejecutar la configuración `inference_paper.yaml` sobre EpiBench para validar resultados frente al artículo.
- Integración en pipelines de análisis de imágenes: invocar el CLI o el paquete Python `epitess` desde scripts que generen un JSON por imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 4,8 GB entre checkpoints y deltas, y el backbone SAM 2.1 Hiera-B+ se descarga aparte. El ejemplo de la model card admite ejecución en CPU (`device="cpu"`), aunque el comando de carpeta requiere CUDA.
- GPU recomendadas: no disponible; el CLI de procesamiento de carpetas exige un dispositivo CUDA.
- ¿Cabe en GPU de consumo? No se especifica; el tamaño del backbone Hiera-B+ y los adaptadores sugiere que es viable en GPU de consumo con VRAM suficiente, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue: paquete Python `epitess` (Python 3.10+, PyTorch 2.5+), CLI del repositorio, y scripts `tools/infer_livecell.py`. No es compatible con pipelines genéricos de Transformers.
- Latencia y throughput estimados: no disponible.
- Dependencias: PyTorch y torchvision compatibles, backbone oficial SAM 2.1 descargado con verificación SHA-256, y extras `.[hub,sam2,yolo]` (o `.[microsam]` para MicroSAM).

## Comparativa con modelos similares

| Modelo | Backbone / tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EpiTess | SAM 2.1 Hiera-B+ adaptado (LoRA + TopoDec) | no aplica | other / mixed-upstream-terms | Hugging Face + GitHub (acceso restringido) |
| SAM 2.1 (base) | Hiera-B+ | no aplica | licencia de Meta (ver SAM 2) | Público |
| MicroSAM | ViT-B LM | no aplica | no disponible | Público (base) |
| LIVECell baselines | no disponible | no aplica | no disponible | Público |

No se dispone de datos comparativos de rendimiento entre EpiTess y estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los archivos del Hub son deltas y pesos de detector; no se cargan con un pipeline genérico de Transformers. Es necesario instalar el paquete `epitess` y clonar el repositorio.
- El repositorio de GitHub requiere acceso autorizado (puede devolver 404 sin cuenta autorizada).
- La licencia es `other` con términos mixtos de componentes upstream (`mixed-upstream-terms`); es necesario revisar el enlace de términos antes de uso comercial.
- El modelo está orientado a microscopía de plantas (estomas y células pavimentosas) y a LIVECell; su generalización a otros dominios no está documentada.
- Riesgo de alucinación no aplica como tal, pero sí hay riesgo de errores de segmentación en células con paredes muy tenues o imágenes de baja calidad.
- La documentación está en inglés y chino; no hay guía en castellano.
- El procesamiento automático de carpetas del CLI requiere CUDA.
- No se detallan sesgos conocidos ni límites de resolución en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Jin-Shi/EpiTess
- Términos de licencia: https://huggingface.co/Jin-Shi/EpiTess#terms
- Dataset EpiBench: https://huggingface.co/datasets/Jin-Shi/EpiBench
- GitHub: https://github.com/JnShiftLi/EpiTess
- Guía en inglés: https://github.com/JnShiftLi/EpiTess/blob/main/README.md
- Guía en chino: https://github.com/JnShiftLi/EpiTess/blob/main/README_zh.md
- Guía de reproducción: https://github.com/JnShiftLi/EpiTess/blob/main/docs/REPRODUCIBILITY.md
- Configuración de inferencia del artículo: https://github.com/JnShiftLi/EpiTess/blob/main/configs/inference_paper.yaml
- Model zoo: https://github.com/JnShiftLi/EpiTess/blob/main/docs/MODEL_ZOO.md
- Manifiesto de release: https://huggingface.co/Jin-Shi/EpiTess/blob/main/model_manifest.json
- Checksums: https://huggingface.co/Jin-Shi/EpiTess/blob/main/SHA256SUMS.txt
- Checkpoints Hiera-B+: https://huggingface.co/Jin-Shi/EpiTess/tree/main/sam2_1_hiera_bplus
- Checkpoint Hiera-Tiny: https://huggingface.co/Jin-Shi/EpiTess/tree/main/sam2_1_hiera_tiny
- LoRA y TopoDec para MicroSAM: https://huggingface.co/Jin-Shi/EpiTess/tree/main/microsam_vit_b_topodec
- Adaptadores LIVECell: https://huggingface.co/Jin-Shi/EpiTess/tree/main/livecell
- Entry point LIVECell: https://github.com/JnShiftLi/EpiTess/blob/main/tools/infer_livecell.py
- SAM 2 (repositorio oficial): https://github.com/facebookresearch/sam2#download-checkpoints
- PyTorch: https://pytorch.org/get-started/locally/
