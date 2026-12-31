# Alibaba-DAMO-Academy/LesionGround-8B

## Resumen
LesionGround-8B es un modelo de visión y lenguaje de 8.767 millones de parámetros (8B) desarrollado por Alibaba-DAMO-Academy, obtenido mediante ajuste fino supervisado (finetune) del modelo base Qwen/Qwen3-VL-8B-Instruct. Su propósito específico es la localización 3D de lesiones (3D lesion grounding) en volúmenes médicos, principalmente TC (CT) en formato NIfTI o matrices NumPy, devolviendo cajas delimitadoras tridimensionales en coordenadas normalizadas y por vóxel.

El modelo aborda un problema concreto: traducir consultas clínicas en lenguaje natural (una lesión, varias lesiones, la lesión más grande, una ubicación anatómica o un informe radiológico completo) a coordenadas 3D sobre el volumen, además de verificar hallazgos. Para ello convierte el volumen 3D en un vídeo de 128 fotogramas axiales (256 x 256 x 128, 8 fps) que se procesa como entrada vision-lenguaje.

Es relevante ahora porque combina una arquitectura VLM de última generación de Alibaba (Qwen3-VL) con un pipeline de datos y entrenamiento específico para grounding 3D de lesiones, publicado en el paper LeGend (arXiv:2612.44471), con licencia Apache-2.0. El repositorio ocupa 17,5 GB y está integrado en el ecosistema transformers (4.57.3) y en endpoints compatibles con Hugging Face.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_vl (vision-language transformer conversacional, adaptada a entrada de vídeo de CT) |
| Parámetros totales | 8.767.123.696 (8B) |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo usa safetensors en BF16; el model card indica GPU con soporte BF16) |
| Idiomas soportados | inglés (según metadatos; en el model card aparece `en`; el campo language del Hub indica "no disponibles") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo 17,5 GB) |

## Arquitectura y entrenamiento
LesionGround-8B se construye como finetune del modelo Qwen/Qwen3-VL-8B-Instruct, por lo que hereda la arquitectura vision-lenguaje conversacional de la familia Qwen3-VL (transformador multimodal que procesa entrada image-text-to-text). Sobre esta base, el modelo se adapta para procesar pilas de cortes axiales de una TC presentadas como vídeo MP4 de 128 fotogramas a 8 fps, con los canales RGB replicando la escala de grises.

El pipeline de datos descrito incluye fuentes de datos, preparación de lesiones, construcción de tareas y validación, aunque el model card no detalla el número de tokens ni la composición del dataset. La salida de grounding se expresa como cajas `[x1, y1, z1, x2, y2, z2]` en dos sistemas de coordenadas: escala 0-1000 y rejilla de vóxel de la entrada procesada, además de una proyección opcional a la rejilla RAS+ sin recortar mediante el archivo `case.geometry.json`. El modelo también soporta tareas de verificación de hallazgos (supported/refuted) y consultas basadas en informes radiológicos. En el model card no se mencionan RLHF, DPO ni una innovación arquitectónica propia; la contribución técnica principal es el esquema de conversión 3D a vídeo y el entrenamiento de grounding 3D en MLLMs, tal como describe el paper LeGend.

## Capacidades
- Localización 3D de lesiones individuales, múltiples lesiones, la lesión más grande y lesiones en una ubicación anatómica concreta.
- Generación de cajas 3D en coordenadas normalizadas (0-1000), de vóxel de la rejilla procesada y, opcionalmente, en la rejilla RAS+ original.
- Procesamiento de consultas en lenguaje natural sobre volúmenes de TC en NIfTI (Hounsfield) o matrices NumPy RAS+.
- Tareas de verificación de hallazgos: confirmar o refutar una afirmación clínica devolviendo las cajas correspondientes (o ninguna si se refuta).
- Consultas guiadas por informes: localizar cada lesión descrita en un informe (Findings/Impression).
- Entrada en vídeo: convierte CT a MP4 (128 fotogramas, 8 fps, 256 x 256, RGB replicado en grayscale) mediante `ct_to_mp4.py`.
- Gestión de ventanas CT por órgano (`--organ`) y modos de intensidad alternativos (display, unit, signed).
- Interfaz de línea de comandos con carga única del modelo y varias consultas por sesión.
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Funcionalidades de visión genéricas fuera del dominio médico: hereda las capacidades del base Qwen3-VL, pero no se detallan en la información.

## Casos de uso
- Detección y localización de metástasis hepáticas: con una TC y el órgano `liver`, el modelo puede responder a "Locate all hepatic lesions in the liver on this CT volume" y devolver cajas 3D, lo que permite a un sistema de oncología radiológica priorizar cortes y generar anotaciones preliminares.
- Control de calidad y pre-marcado en radiología: usar el modelo como asistente que pre-marca lesiones (p. ej. masas renales) para que el radiólogo revise y corrija, reduciendo el tiempo manual de delineado en estudios de TC abdominal.
- Verificación de informes radiológicos: dada una afirmación (por ejemplo, "There are two lesions in the liver") y el volumen, el modelo devuelve cajas si la sostiene o ninguna si la refuta, útil para comprobar la coherencia entre informe y imagen.
- Trazabilidad de hallazgos en volumen 3D: al devolver `boxes_ras_voxel_xyz` sobre la rejilla RAS+ sin recortar, puede integrarse en pipelines PACS/DICOM para mapear lesiones a coordenadas clínicas y facilitar seguimiento entre estudios.
- Localización guiada por descripción específica: consultas con criterios como "A 12 mm lesion is present in the right hepatic lobe" permiten segmentar el hallazgo descrito y construir datasets de anotación supervisada.
- Investigación en grounding 3D de MLLMs: sirve como referencia reproducible (código y pipeline publicados, paper LeGend) para comparar métodos de grounding de lesiones y para construir benchmarks 3D en multimodal LLMs.
- Soporte a análisis de estudios de TC mediante batching: la CLI admite varias consultas con una sola carga del modelo, adecuado para procesar lotes de casos en scripts de evaluación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la información. El repositorio ocupa 17,5 GB (pesos BF16 de 8,767B de parámetros) y el model card indica una GPU con soporte BF16; estimación típica de inferencia en BF16 superior a 17 GB de VRAM, aunque no se ha confirmado.
- GPU recomendadas: el model card no especifica modelos; exige explícitamente GPU con capacidad BF16. No hay lista de A100, H100 o RTX 4090 en la información.
- ¿Cabe en GPU consumer?: no disponible. No se especifica cuantización GGUF ni requisitos mínimos; el model card solo menciona BF16.
- Opciones de despliegue: transformers==4.57.3, accelerate, safetensors, qwen-vl-utils[decord]==0.0.14, numpy, scipy, nibabel, imageio-ffmpeg, con Python 3.10+ en Linux. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LesionGround-8B | 8.767B | no disponible | Grounding 3D de lesiones en CT (image-text-to-text) | Apache-2.0 | Hugging Face (Alibaba-DAMO-Academy/LesionGround-8B) |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B (según nombre del modelo) | no disponible | VLM generalista conversacional | no disponible en la información | Hugging Face |
| Alternativas específicas de grounding médico 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Dominio restringido: entrenado para grounding 3D de lesiones en TC; el model card no documenta rendimiento en otras modalidades (RM, ecografía, rayos X) ni en texto médico fuera de consultas de localización/verificación.
- Formato de entrada estricto: requiere volúmenes 3D convertidos a vídeo de 128 fotogramas con 256 x 256 x 128 y 8 fps; volúmenes fuera de esa preparación pueden degradar la precisión.
- Sesgos: no se reportan sesgos en la información; al tratarse de un finetune de Qwen3-VL, heredaría los del base, no documentados aquí.
- Riesgo de alucinación: el model card no reporta tasas de error ni de falsos positivos; en tareas de localización, las coordenadas pueden estar desplazadas o incompletas y deben validarse contra `case.geometry.json`.
- Coordenadas: las cajas son índices de vóxel, no milímetros, y el mapeo a la rejilla original solo funciona si está presente `case.geometry.json`; las cotas inferiores se redondean hacia abajo y las superiores hacia arriba.
- Idioma: los metadatos indican `en`; las consultas en otros idiomas no están soportadas explícitamente.
- Licencia: Apache-2.0 permite uso comercial, pero el model card no incluye cláusulas adicionales ni avisos de uso médico; no se declara homologación clínica ni conformidad regulatoria.
- Uso en producción sanitaria: los resultados son orientativos y no sustituyen la supervisión de un profesional; no hay información sobre validación clínica externa más allá del pipeline de validación mencionado.
- Contexto y cuantización: no disponibles; no se han publicado recetas oficiales para cuantizar (GGUF, AWQ, GPTQ).

## Enlaces
- Hugging Face: https://huggingface.co/Alibaba-DAMO-Academy/LesionGround-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper (LeGend): https://arxiv.org/abs/2612.44471
- Ficha de arXiv (metadatos en tags): arxiv:2612.44471
