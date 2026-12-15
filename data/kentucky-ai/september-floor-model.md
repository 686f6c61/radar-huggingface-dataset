# Kentucky-ai/september-floor-model

## Resumen

`Kentucky-ai/september-floor-model` es un repositorio de componentes de modelos de visión por computador orientados a la segmentación de planos de planta (floor plans) en PDF vectorial. Lo publica el usuario Kentucky-ai y no se trata de un modelo único, sino de un paquete de cinco checkpoints originales de la serie "September" que formaban parte de un pipeline combinado de segmentación de suelos (SFG combined floor pipeline). El repositorio ocupa 0,3 GB e incluye el código de carga y verificación, pero no los archivos de pesos, que el autor mantiene en un repositorio privado.

Los componentes cubren tres tareas: segmentación semántica de contexto visual con DeepLabV3 ResNet50 (clases background, wall, fixture, annotation y hatch), segmentación de contexto de muros con SegFormer B2 y clasificadores de características vectoriales serializados con scikit-learn 1.9.0 (clasificador de muros de 36 características, clasificador de sellado de vanos y un veto de no-muro con umbral 0,95). El pipeline completo incluye además construcción de polígonos nativos, etapas de completado de suelos, asignación de propiedad y una aplicación de takeoff, que no están incluidas en esta release.

La relevancia es limitada y de nicho: se trata de un release de investigación/evaluación, sin pesos descargables, sin métricas de precisión publicadas y con licencia restrictiva para el componente derivado de SegFormer (uso solo de investigación/evaluación). No es un modelo de propósito general ni un asistente conversacional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: DeepLabV3 ResNet50 (segmentación semántica), SegFormer B2 (segmentación de muros) y clasificadores scikit-learn (muros, sellado de vanos, veto de no-muro) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | No disponibles (no es modelo de lenguaje) |
| Licencia | `september-component-licenses` (licencia propia); el componente E068 deriva de NVIDIA SegFormer y retiene licencia research/evaluation-only |
| Formato de pesos | No distribuidos en el repositorio (referenciados como `.pt` y `.pkl`; pesos en repositorio privado) |

## Arquitectura y entrenamiento

El repositorio documenta cinco componentes: `roles-e070b.pt` (DeepLabV3 ResNet50 para contexto visual con cinco clases: background, wall, fixture, annotation, hatch), `walls-e068.pt` (SegFormer B2 para segmentación de contexto de muros), `wall_v0_noband.pkl` (clasificador vectorial de muros con 36 características), `seal_v0.pkl` (clasificador de sellado de vanos emparejados) y `expanded_head.pkl` (veto de no-muro sobre contexto visual, con clasificador de muros congelado). Las características que recibe el clasificador de no-muro son agregados de segmento (`role_wall`, `role_fixture`, `role_annotation`, `role_hatch`, `role_wall_frac`), no las probabilidades crudas de las cinco clases. Los umbrales documentados son 0,95 para el veto, 0,35 para admisión de muro y 0,5 para admisión de sellado.

El preprocesado visual exige RGB, normalización ImageNet, escala física de 32 píxeles por pie, teselas de 1024 píxeles y stride de 768. Los mapas de muro y de roles usan agregación de solapamiento distinta, de modo que una pasada directa sobre la imagen no reproduce una hoja completa. Los clasificadores se serializaron con scikit-learn 1.9.0. No se publican datos de entrenamiento: el autor indica explícitamente que no se distribuyen dibujos privados, etiquetas, arrays de entrenamiento, geometría exportada ni capturas de revisión de clientes. No hay información sobre número de tokens, composición del dataset ni si hubo RLHF/DPO (no aplica a modelos de visión de este tipo).

## Capacidades

- Segmentación semántica de contexto visual en planos: fondo, muro, elemento fijo (fixture), anotación y tramado (hatch).
- Segmentación de contexto de muros mediante SegFormer B2.
- Clasificación vectorial de muros a partir de 36 características de segmento.
- Clasificación de sellado de vanos emparejados.
- Veto de no-muro sobre el contexto visual con umbral configurable (0,95 por defecto).
- Verificación de integridad mediante SHA-256 de cada checkpoint en `MANIFEST.json`.
- Carga de checkpoints mediante `load_original.py` (funciones `load_classifier`, `load_visual`, `score_named_features`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye construcción de polígonos nativos, completado de suelos, asignación de propiedad ni aplicación de takeoff.

## Casos de uso

- Extracción de muros en planos de planta vectoriales: usar `walls-e068.pt` (SegFormer B2) sobre teselas de 1024 píxeles con stride 768 para obtener mapas de contexto de muro que alimenten etapas posteriores de vectorización.
- Clasificación de segmentos candidatos a muro: aplicar `wall_v0_noband.pkl` sobre las 36 características de segmento para discriminar muros reales frente a otros elementos, con umbral de admisión de 0,35.
- Detección de vanos y sellado de puertas: emplear `seal_v0.pkl` para clasificar pares de vanos y decidir si deben sellarse, con umbral de admisión de 0,5.
- Filtrado de falsos positivos de muro: usar `expanded_head.pkl` como veto de no-muro sobre el contexto visual (umbral 0,95) antes de aceptar un segmento como muro.
- Investigación en segmentación de planos: los checkpoints se publican como activos de investigación/evaluación para reproducir experimentos de la serie September y comparar con la serie October.
- Integración en pipelines de takeoff (con desarrollo adicional): los componentes sirven como base para construir un sistema de medición de superficies, aunque el autor advierte que esta release no es una instalación portable del pipeline completo.
- Auditoría de integridad de modelos: el `MANIFEST.json` con SHA-256 permite verificar que los checkpoints cargados son los originales antes de usarlos en evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se hace ninguna afirmación de precisión de habitaciones del 95 % medida de forma independiente, y que la validación en la nube (Lambda A10) solo comprueba compatibilidad de checkpoints (carga estricta y salidas finitas), no precisión sobre hojas completas ni el pipeline combinado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos no se distribuyen, por lo que no se puede estimar con precisión; el repositorio ocupa 0,3 GB sin pesos).
- GPU recomendadas: el autor documenta una prueba de humo en Lambda A10 con carga en CUDA (`device='cuda'`) de ambos modelos visuales y los tres clasificadores.
- Cabe en GPU consumer: no disponible (no se especifican requisitos mínimos).
- Opciones de despliegue: carga mediante `load_original.py` con PyTorch y scikit-learn 1.9.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de segmentación de planos de planta con los que establecer una comparativa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Los archivos de pesos no se distribuyen en el repositorio; están en un repositorio privado. Cargar los pesos no reproduce por sí solo el sistema completo.
- Esta release no incluye construcción de polígonos nativos, etapas de completado de suelos, asignación final de propiedad ni la aplicación de takeoff.
- Fallos conocidos del pipeline: habitaciones fusionadas, intrusión de muros y elementos fijos que se convierten en regiones de suelo separadas.
- No se hace ninguna afirmación de precisión de habitaciones del 95 % medida de forma independiente; los checkpoints son activos de investigación/evaluación, no un sistema de takeoff certificado.
- La licencia `september-component-licenses` no implica uso comercial irrestricto: la descarga pública no equivale a permiso de uso comercial.
- El componente E068 deriva de NVIDIA SegFormer y retiene su licencia research/evaluation-only; también hay una licencia BSD de torchvision en `licenses/torchvision-BSD.txt`.
- Los clasificadores pickle solo deben cargarse desde este repositorio de confianza y verificando antes sus hashes SHA-256.
- El preprocesado es estricto (RGB, normalización ImageNet, 32 píxeles por pie, teselas de 1024, stride 768, agregación de solapamiento distinta para muros y roles); una pasada directa sobre la imagen no reproduce una hoja completa.
- No se distribuyen datos privados de entrenamiento, etiquetas ni geometría exportada, lo que impide auditar el entrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/Kentucky-ai/september-floor-model
- Licencia: `LICENSE.md` (referenciado en el repositorio)
- Licencia NVIDIA SegFormer: `licenses/NVIDIA-SegFormer.txt`
- Licencia torchvision BSD: `licenses/torchvision-BSD.txt`
- Manifiesto de checksums: `MANIFEST.json`
- Validación en nube: `CLOUD-VALIDATION.json`
- Script de carga y verificación: `load_original.py`
- Dependencias: `requirements.txt`
