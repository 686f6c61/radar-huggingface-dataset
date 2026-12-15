# mudasir13cs/sam2-sgp-wbc-smoke

## Resumen

`mudasir13cs/sam2-sgp-wbc-smoke` es un checkpoint de demostración publicado en Hugging Face que implementa el método **SAM2-SGP** (support-set guided prompting) sobre el modelo base **Meta SAM 2 Hiera-S**. El autor, `mudasir13cs`, lo publica como artefacto de verificación de pipeline: el código oficial de SAM2-SGP existe, pero los pesos ajustados oficiales no se publicaron, y este repositorio cubre ese hueco con un entrenamiento LoRA de 2 épocas sobre un conjunto sintético con formato de glóbulos blancos (WBC).

El modelo resuelve segmentación binaria de imágenes médicas 2D mediante un *support set* de ejemplos etiquetados, en lugar de requerir prompts interactivos de clic o caja en tiempo de inferencia. La arquitectura es la de SAM 2 con un adaptador LoRA de rango 16 en el codificador de imagen, con entrada y salida de 1024×1024 píxeles. El repositorio ocupa 1,1 GB y contiene el estado del LoRA junto con metadatos de entrenamiento.

Es relevante como referencia reproducible para investigadores que quieran partir de una implementación funcional de SAM2-SGP, pero **no** es un modelo listo para producción ni para uso clínico: las métricas reportadas (Dice ≈ 1,0) provienen de datos sintéticos de juguete, no de benchmarks reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2 (Hiera-S) con adaptador LoRA de rango 16 en el codificador de imagen |
| Parametros totales | no disponible (el repo publica solo pesos LoRA, no el modelo completo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 1024×1024) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de segmentación de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pth` (state dict de PyTorch con LoRA + metadatos de optimizador y época) |

## Arquitectura y entrenamiento

El modelo sigue la receta de SAM2-SGP descrita en el paper arXiv:2506.19658: se congela la mayor parte de SAM 2, se añade un adaptador LoRA (rango 16) al codificador de imagen y se entrena con *support-set guided prompting*. El flujo es: imagen y máscara del support set → codificador SAM2 adaptado con LoRA → generación de pseudo-máscara → decodificación de prompt/máscara para la imagen query. El paper contempla además una ruta opcional de memoria 3D que no se usa en este checkpoint.

El entrenamiento se realizó sobre un conjunto sintético con formato WBC (80 imágenes de entrenamiento y 16 de test), con entrada y salida de 1024×1024, 2 épocas, learning rate 1e-3 y batch size 1, en una única RTX 4090. Los pesos base son `sam2_hiera_small.pt` de Meta. Las métricas de validación y test reportadas (Dice ≈ 1,0) corresponden exclusivamente a esos datos sintéticos y no son comparables con resultados del paper sobre datasets reales como BUSI, CAMUS, AMOS22, ACDC, REFUGE o WBC.

## Capacidades

- Segmentación binaria de imágenes médicas 2D en formato RGB con máscara, usando contexto de support set.
- Segmentación guiada por ejemplos etiquetados (support-set prompting) en lugar de prompts interactivos de clic o caja.
- Adaptación mediante LoRA sobre el codificador de imagen de SAM 2 Hiera-S.
- Entrada y salida a resolución 1024×1024.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo de razonamiento (*thinking*), visión general, audio ni otras modalidades fuera de la segmentación de imagen.

## Casos de uso

- Verificación de pipeline de entrenamiento: el checkpoint permite comprobar de extremo a extremo el flujo train → save → reload con el árbol de código `SAM_Support`, validando la disposición de datos, el adaptador LoRA y el entrenador 2D a 1024².
- Punto de partida reproducible: investigadores pueden descargar `best_dice_checkpoint.pth`, cargarlo con el código abierto de SAM2-SGP y continuar el entrenamiento o comparar configuraciones antes de lanzar runs completos sobre datos reales.
- Demostración educativa del método SAM2-SGP: sirve para ilustrar cómo funciona el prompting guiado por support set en segmentación médica sin necesidad de pesos oficiales.
- Base para experimentos con datasets médicos reales: el autor indica que un run completo sobre BUSI, WBC o BioMedParse debería publicarse en un repositorio nuevo (por ejemplo `mudasir13cs/sam2-sgp-busi`), manteniendo este como referencia de pipeline.
- Prototipado de segmentación de células sanguíneas en entorno de investigación: con datos WBC reales y reentrenamiento, el esquema LoRA + support set es aplicable a segmentación de glóbulos blancos.
- Evaluación comparativa de adaptadores LoRA: el checkpoint permite medir el efecto del rango 16 sobre Hiera-S en tareas de segmentación binaria frente a otras configuraciones de adaptación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Val Dice | ≈ 1,0 | Datos sintéticos WBC (smoke) |
| Test Dice | ≈ 1,0 | Datos sintéticos WBC (smoke) |

No se han publicado resultados de benchmarks sobre datasets reales (BUSI, CAMUS, AMOS22, ACDC, REFUGE, WBC) en la información disponible. Las métricas anteriores son de juguete y no deben interpretarse como rendimiento del método.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el entrenamiento se realizó en 1× RTX 4090 con batch size 1 y resolución 1024×1024.
- GPU recomendadas: RTX 4090 (usada en el entrenamiento); no se especifican otras.
- Cabe en GPU de consumo: sí, al menos en RTX 4090 según el entrenamiento reportado; no se confirma para GPUs de menor VRAM.
- Opciones de despliegue: carga mediante PyTorch con el árbol de código `SAM_Support` (`train_2d.py`, `get_network`, `LoRA_Sam`); requiere además el checkpoint base `sam2_hiera_small.pt` de Meta para construir la red antes de cargar los pesos LoRA. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Adaptación | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mudasir13cs/sam2-sgp-wbc-smoke` | SAM 2 Hiera-S | LoRA rango 16, 2 épocas, datos sintéticos | Imagen 1024×1024 | apache-2.0 | Público en Hugging Face |
| SAM2-SGP oficial (paper arXiv:2506.19658) | SAM 2 | Receta completa del paper | Imagen médica 2D/3D | no disponible | Código en `astlian9/SAM_Support`; pesos ajustados no publicados |
| Meta SAM 2 Hiera-S | — | Sin ajuste | Imagen + prompts interactivos | no disponible en la información | Pesos base `sam2_hiera_small.pt` |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No apto para diagnóstico clínico ni atención al paciente; el propio autor lo restringe a uso de investigación y educativo.
- Las métricas Dice ≈ 1,0 provienen de datos sintéticos de juguete y no reflejan el rendimiento en datos médicos reales.
- No alcanza paridad con los resultados del paper en BUSI, WBC ni BioMedParse: es un run smoke de 2 épocas.
- No es un demo interactivo de SAM 2 con clics; sigue el ajuste de support set de SAM2-SGP.
- Requiere el checkpoint base de Meta SAM 2 para cargar los pesos LoRA; el repositorio no incluye el modelo completo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica directamente (modelo de segmentación), pero las máscaras predichas sobre datos fuera de distribución no están validadas.
- Restricciones de licencia: apache-2.0 para este repositorio; deben verificarse las condiciones del checkpoint base de Meta SAM 2 y del código `SAM_Support`.
- Caveat de producción: el autor recomienda publicar un repositorio nuevo para runs completos sobre datos reales y mantener este como referencia de pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/mudasir13cs/sam2-sgp-wbc-smoke
- Paper SAM2-SGP: https://arxiv.org/abs/2506.19658
- Código oficial: https://github.com/astlian9/SAM_Support
- Dataset agregado: https://huggingface.co/datasets/microsoft/BiomedParseData
- Modelo relacionado (FloorplanVLM SFT): https://huggingface.co/mudasir13cs/qwen25-vl-3b-floorplan-sft
- Modelo relacionado (FloorplanVLM GRPO): https://huggingface.co/mudasir13cs/qwen25-vl-3b-floorplan-grpo
- Modelo relacionado (codeagent-7b-v1): https://huggingface.co/mudasir13cs/codeagent-7b-v1
