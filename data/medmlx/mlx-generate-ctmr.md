# MedMLX/mlx-generate-ctmr

## Resumen

MLX-Generate-CTMR es una conversión a MLX de los pesos de NV-Generate (MAISI y MAISI-v2) de NVIDIA, orientada a la síntesis de imágenes médicas 3D de forma incondicional (unconditional image generation) sobre Apple Silicon. El repositorio agrupa cuatro configuraciones: CT (generación de tomografías con VAE de imagen, UNet y ControlNet, más máscaras pareadas aprendidas), máscaras CT pareadas (VAE y UNet de máscara), MR general (VAE y UNet) y MR-Brain (VAE y UNet). El autor original de los modelos es el equipo de Can Zhao y Pengfei Guo en NVIDIA; MedMLX se limita a reempaquetar los pesos publicados sin reentrenamiento.

El modelo resuelve el problema de la escasez de datos en imagen médica: genera volúmenes sintéticos realistas de CT y RM (incluidas secuencias cerebrales) que pueden usarse como aumento de datos o para investigación. La conversión nativa a MLX permite ejecutar inferencia en equipos con chip de Apple (M-series) sin depender de CUDA, lo que abre el uso a portátiles y estaciones de trabajo Mac en entornos de investigación.

Es relevante ahora porque NVIDIA liberó los pesos de NV-Generate-CT y NV-Generate-MR-Brain y porque MAISI-v2 introduce rectified flow junto con una pérdida contrastiva por regiones, acelerando la síntesis 3D de alta resolución. La licencia es mixta y restrictiva, orientada a investigación y educación, no a uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión probabilística 3D con VAE + UNet; CT añade ControlNet y máscara pareada. MAISI-v2 incorpora rectified flow |
| Parámetros totales | No disponible (repo de 3,5 GB en safetensors, repartido entre 4 configuraciones) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (metadatos de la model card; el modelo no procesa texto) |
| Licencia | NVIDIA Mixed Model Terms: MR general bajo NVIDIA OneWay Non-Commercial License; CT y máscaras con Open Model License y Community Model License; MR-Brain bajo el mismo régimen mixto |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MAISI (Medical AI for Synthetic Imaging): un modelo generativo de difusión para volúmenes médicos 3D que combina un VAE de imagen, una UNet de denoising y, en la variante CT, un ControlNet y un módulo de máscaras pareadas aprendidas. MAISI-v2 (arXiv:2508.05772) añade rectified flow y una pérdida contrastiva específica por región para acelerar el muestreo y mejorar el detalle anatómico. Las cuatro configuraciones comparten esta familia de componentes: `ct/` (imagen VAE + UNet + ControlNet + base de datos de condiciones de tamaño anatómico), `mask/` (VAE y UNet de máscara), `mr/` (VAE y UNet) y `mr-brain/` (VAE y UNet; comparte el VAE del CT).

Los pesos provienen directamente de las publicaciones de NVIDIA (NV-Generate-CT y NV-Generate-MR-Brain) y se convierten a safetensors para MLX sin reentrenamiento. MedMLX ha elaborado un paper () pero el detalle del dataset de entrenamiento (número de tokens no aplica; número de imágenes, composición de las fuentes de datos, fases de ajuste o refuerzo como RLHF) no está documentado en la información disponible. No se dispone de datos sobre datos de entrenamiento adicionales a los publicados por NVIDIA en los papers de MAISI y MAISI-v2.

## Capacidades

- Generación incondicional de imágenes médicas 3D: tomografías computarizadas (CT) y resonancias magnéticas (MR, incluidas secuencias cerebrales).
- Generación CT guiada por máscara pareada aprendida (paired CT mask generation) mediante ControlNet y base de datos de condiciones de tamaño anatómico.
- Generación de máscaras anatómicas CT (learned paired CT masks) con VAE y UNet propios.
- Generación de secuencias cerebrales mediante la configuración MR-Brain, que admite distintas secuencias (por ejemplo `mri_t1` en el ejemplo de la documentación).
- Inferencia nativa en Apple Silicon mediante el framework MLX.
- Integración con el CLI de MedMLX y servidor MCP para ejecutar la generación con una llamada.
- Soporte de semilla (`seed`) para reproducibilidad en la generación.
- Capacidades multilingües: no aplica (modelo de imagen).
- Capacidades de agente, tool calling o razonamiento multi-paso: no aplica (modelo generativo de imagen).

## Casos de uso

- Aumento de datos para entrenamiento de modelos médicos: generar volúmenes CT y RM sintéticos variados para datasets con escasez de casos o clases poco representadas, aprovechando la condición de tamaño anatómico del CT.
- Desarrollo de pipelines de segmentación: las máscaras pareadas aprendidas permiten generar volúmenes y sus etiquetas anatómicas para entrenar y evaluar modelos de segmentación.
- Investigación en imagen cerebral en Mac: ejecutar MR-Brain en un portátil Apple Silicon con MLX para experimentación rápida sin acceso a GPU CUDA.
- Prototipado de algoritmos de procesamiento de imagen 3D: disponer de volúmenes sintéticos reproducibles (con `seed`) para probar registros, reconstrucciones o normalizaciones antes de tener datos clínicos reales.
- Validación de robustez de pipelines existentes: alimentar sistemas de análisis con datos sintéticos para detectar fallos por variabilidad de contraste o tamaño anatómico.
- Docencia y formación técnica en imagen médica: crear ejemplos visuales de CT y secuencias de RM sin necesidad de datos reales ni preocupaciones de privacidad.
- Investigación sobre modelos generativos en medicina: comparar metodologías (difusión con rectified flow, ControlNet, pérdida contrastiva por región) sobre la misma base de pesos.
- Integración en flujos agenticos locales: el servidor MCP de MedMLX permite invocar la generación desde asistentes que corren localmente en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como FID, SSIM o métricas de validación clínica para esta conversión MLX. Las referencias a MAISI y MAISI-v2 remiten a los papers originales (arXiv:2508.05772 y arXiv:2409.11169), que no se recogen en los datos proporcionados.

## Requisitos de hardware

- Inferencia prevista en Apple Silicon por el uso de MLX; el tamaño del repo es de 3,5 GB en safetensors, pero no se documenta el reparto exacto por configuración ni la memoria necesaria.
- GPU recomendadas: no disponible. El caso de uso declarado es Apple Silicon (chips M-series); no hay indicación de requisitos para GPU NVIDIA u otras.
- Encaje en GPU consumer: no disponible; el modelo está empaquetado para MLX y no se menciona compatibilidad con CUDA ni con cuantización para GPU de consumo.
- Opciones de despliegue: librería MLX; paquete `mlx-generate-ctmr>=0.10.0`; CLI y servidor MCP de MedMLX (`medmlx[generate,mcp]`, Python 3.13); descarga de pesos con `huggingface-hub` fijando la revisión.
- Latencia y throughput: no disponibles. La model card indica `inference: false` en la metadata de la pipeline y no ofrece cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / resolución | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MLX-Generate-CTMR (MedMLX) | Difusión 3D CT/MR sobre MLX | Volúmenes 3D; resolución no disponible | NVIDIA Mixed Model Terms | Hugging Face + GitHub MedMLX | Conversión sin reentrenamiento; Apple Silicon |
| NV-Generate-CT (NVIDIA) | Difusión 3D CT original | No disponible en la información | Open/Community Model License | Hugging Face | Pesos fuente del componente CT |
| NV-Generate-MR-Brain (NVIDIA) | Difusión 3D RM cerebral original | No disponible en la información | NVIDIA OneWay Non-Commercial (según model card) | Hugging Face | Pesos fuente del componente MR-Brain |
| MAISI / MAISI-v2 (NVIDIA) | Familia de modelos de síntesis médica | No disponible en la información | Según repo NVIDIA-Medtech | GitHub NVIDIA-Medtech | Implementación y papers de referencia |

Los modelos comparados comparten los mismos pesos base; la diferencia principal de MLX-Generate-CTMR es el formato MLX/safetensors y el ecosistema de ejecución en Apple Silicon. No se dispone de comparativas de rendimiento frente a otras suites generativas médicas (por ejemplo, modelos de difusión 3D alternativos) en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la propia model card indica que es para investigación y educación y que la salida sintética no es ground truth.
- Sesgos conocidos: no disponibles en la información proporcionada, pero existen riesgos propios de datos médicos de entrenamiento (no documentados aquí).
- Riesgo de alucinación: en un modelo generativo de imagen se traduce en anatomía o contraste sintético no realista; no debe interpretarse como hallazgo clínico.
- Limitaciones de contexto o idioma: no aplica texto; el único idioma declarado es inglés en metadatos y las anotaciones de configuración.
- Restricciones de licencia: licencia mixta y restrictiva. MR general es solo para investigación no comercial (NVIDIA OneWay Non-Commercial License). Para CT, máscaras pareadas y MR-Brain hay que cumplir simultáneamente la Open Model License y la Community Model License, ya que la metadata de NVIDIA es ambigua; la Community License restringe ciertos usos de las salidas para desarrollar otros modelos de IA y condiciona el uso en producción.
- Producción: no recomendado como servicio clínico. Para uso en producción hay que revisar NOTICE, UPSTREAM_NOTICES.md y los NOTICE de `ct/` y `mask/`.
- Dependencia de paquetes: el código de MedMLX (`mlx-generate-ctmr>=0.10.0`) y el repositorio `nv-generate-ctmr` son necesarios para ejecutar correctamente las configuraciones; las de MR requieren `conversion.json` junto a `model.safetensors`.
- Trazabilidad de pesos: fijar la revisión del repo (`207721fcf1f9ff39d47faf7f0c4764bfdd3e63c8` en los ejemplos) para reproducir resultados, dado que los pesos se descargan a primera ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/mlx-generate-ctmr
- Página del modelo en MedMLX: https://medmlx.org/models/mlx-generate-ctmr/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de MLX-Generate-CTMR: https://github.com/MedMLX/mlx-generate-ctmr
- Repositorio GitHub de la CLI/paquete MedMLX: https://github.com/MedMLX/medmlx
- Archivos del repositorio: https://huggingface.co/MedMLX/mlx-generate-ctmr/tree/main
- Repositorio original NV-Generate-CTMR (NVIDIA): https://github.com/NVIDIA-Medtech/NV-Generate-CTMR
- Pesos fuente NV-Generate-CT: https://huggingface.co/nvidia/NV-Generate-CT
- Pesos fuente NV-Generate-MR-Brain: https://huggingface.co/nvidia/NV-Generate-MR-Brain
- Paper MAISI-v2 (arXiv:2508.05772): https://arxiv.org/abs/2508.05772
- Paper MAISI (arXiv:2409.11169): https://arxiv.org/abs/2409.11169
- Paper MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
