# huiwon/vwam_robodojo_c1_hist2_view_joint_idemb_indnoise_c3init_fmax04_full_b64_60k

## Resumen

VWAM (Video World-Action Model) es un modelo de difusión de vídeo orientado a robótica que combina un backbone de vídeo de tipo Qwen3-VL con un bloque de acciones denominado ActionDiT. Lo desarrolla el usuario huiwon y se publica bajo el pipeline `robotics` de Hugging Face. El modelo resuelve el problema de aprender una política de acción a partir de observaciones visuales y contexto histórico, generando tanto predicciones de vídeo como acciones motoras en un mismo espacio latente.

La variante publicada corresponde al esquema de entrenamiento de noviembre de 2026 sobre el dataset RoboDojo, con un diseño DeepStack en el que las capas 6, 11 y 16 del backbone inyectan contexto en las primeras tres capas del ActionDiT, mientras que la capa 21 actúa como encoder y sus salidas se convierten en filas de contexto limpias. El checkpoint liberado es el final de 60 000 iteraciones, entrenado con batch global de 64 sobre 4 GPU H200.

El repositorio ocupa 95,2 GB e incluye pesos en formato DistributedCheckpoint de PyTorch, sin estado del optimizador. No se han publicado resultados de benchmarks ni una model card con métricas de rendimiento, por lo que la evaluación disponible se limita a la descripción arquitectónica y al procedimiento de inferencia indicado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Video World-Action Model (VWAM): backbone de video tipo Qwen3-VL (encoder hasta capa 21) + ActionDiT de 30 bloques con inyeccion DeepStack |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se mencionan 160 tokens de filas de contexto para los latentes ruidosos del horizonte de accion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | DistributedCheckpoint de PyTorch (directorios `model/`, `scheduler/`, `trainer/`) |
| Tamano del repositorio | 95,2 GB |
| Merger | Un patch merger Qwen3-VL por nivel (LayerNorm, Linear, GELU, Linear; sin token merge), 83,9M parametros |
| Entrenamiento | 4 x H200, batch global 64 (16 clips por rank), 60 000 iteraciones |

## Arquitectura y entrenamiento

El modelo sigue un esquema híbrido vídeo-acción. El backbone de vídeo, basado en Qwen3-VL, se trunca en la capa 21 y funciona como encoder siguiendo el patrón DeepStack: la salida de la capa 21 se convierte en filas de contexto limpias dentro del ActionDiT (filas limpias en t = 0 sobre los position ids del backbone). Las salidas de las capas 6, 11 y 16 se suman a esas filas tras los bloques 0, 1 y 2 del ActionDiT. Las filas recorren los 30 bloques atendiendo solo entre ellas, y las filas de acción del bloque j leen las claves y valores que ese bloque genera a partir de las filas de contexto, manteniendo las K/V de texto del backbone en la capa j. Los niveles están desconectados, de modo que la pérdida de acción no se propaga al backbone.

Sobre la receta de referencia se añaden tres cambios: dos latentes de historial limpios delante del clip (History 2); autodestilación de FRED en su forma de dos pasadas solo sobre la capa 21 (el nivel desde el que arrancan las filas de contexto); y filas de contexto únicamente de los dos latentes ruidosos del horizonte de la acción (160 tokens, con `deepstack_skip_latents: 3`, sin filas de latentes de historial ni de condicionamiento). El entrenamiento se realizó con 4 GPU H200, batch global 64 y 60 000 iteraciones. No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset RoboDojo más allá de su nombre.

## Capacidades

- Generación de acciones motoras a partir de observaciones visuales y contexto histórico de dos latentes.
- Predicción de vídeo futuro en el mismo espacio latente que las acciones (modelo de mundo y de acción unificado).
- Razonamiento multi-paso implícito mediante el horizonte de acción modelado con latentes ruidosos.
- Condicionamiento por texto a través de las K/V de texto del backbone Qwen3-VL.
- Soporte de contexto histórico (History 2) para tareas que requieren memoria a corto plazo de la escena.
- No se documentan capacidades de tool calling, function calling ni agentes de propósito general.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Manipulación robótica de precisión: el modelo puede generar secuencias de acciones a partir de observaciones visuales y dos latentes de historial, lo que resulta adecuado para tareas de ensamblaje donde el estado reciente de la escena condiciona la siguiente acción.
- Modelado de mundo para planificación: al predecir vídeo futuro junto con acciones, permite simular el resultado de una política antes de ejecutarla en el robot real, reduciendo el coste de prueba y error.
- Aprendizaje por imitación desde demostraciones: el condicionamiento por texto y el historial visual permiten entrenar políticas a partir de episodios grabados en RoboDojo y generalizar a variaciones de la tarea.
- Evaluación de políticas en simulación: el checkpoint puede servir como referencia para comparar variantes de arquitectura (DeepStack frente a release) en entornos simulados antes de desplegar en hardware.
- Investigación en difusión de vídeo aplicada a robótica: la separación entre backbone de vídeo y ActionDiT con niveles desconectados facilita experimentos sobre qué capas del backbone aportan más información a la política.
- Prototipado de control visual en laboratorio: con 160 tokens de contexto para el horizonte de acción, el modelo es adecuado para tareas de horizonte corto donde la latencia de inferencia es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de 95,2 GB sugiere pesos en precisión completa o mixta que no caben en GPU de consumo.
- GPU recomendadas: el autor entrenó con 4 x H200; para inferencia se requiere al menos una GPU de datacenter con memoria suficiente para el checkpoint completo (A100 80 GB, H100 80 GB o H200).
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; el tamaño del repo y el formato DistributedCheckpoint lo hacen improbable sin conversión previa.
- Opciones de despliegue: el autor indica servir con el código de la rama `huiwon/20261120` y la configuración `release_2026_11_fred_robodojo.yaml` (`C3_VIDEO_THEN_ACTION=2:10`), apuntando el output root del launcher a un directorio que contenga el árbol `checkpoints/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VWAM (este modelo) | no disponible | no disponible (160 tokens de contexto de acción) | World-action model para robótica | other | Hugging Face, checkpoint final |
| Modelos de política robótica tipo diffusion policy | no disponible | no disponible | Generación de acciones | variable | no disponible |
| Backbones VLA genéricos (p. ej. Qwen3-VL) | no disponible | no disponible | Visión-lenguaje | variable | no disponible |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia `other`: no se especifican los términos exactos de uso comercial; es necesario contactar con el autor o revisar el repositorio antes de un despliegue en producción.
- Solo se libera el checkpoint final (`iter_000060000`); no se incluye el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde ese punto.
- El modelo está entrenado específicamente sobre RoboDojo; su generalización a otros dominios robóticos o datasets no está documentada.
- No se han publicado métricas de rendimiento, sesgos ni evaluaciones de alucinación; no hay evidencia empírica de robustez en producción.
- El formato DistributedCheckpoint de 4 ranks requiere conversión o el código de la rama específica para su uso; no hay pesos GGUF ni safetensors estándar.
- El condicionamiento de contexto se limita a 160 tokens de los latentes ruidosos del horizonte de acción, sin filas de latentes de historial ni de condicionamiento, lo que puede limitar tareas de horizonte largo.
- Idiomas soportados no documentados; el uso de texto como condicionamiento depende del backbone Qwen3-VL, pero no se detalla su cobertura lingüística en este contexto.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_view_joint_idemb_indnoise_c3init_fmax04_full_b64_60k
- Configuración de entrenamiento citada: `vwam/configs/deepstack_fred_robodojo.yaml` (rama `huiwon/20261120`)
- Configuración de servicio citada: `release_2026_11_fred_robodojo.yaml` (`C3_VIDEO_THEN_ACTION=2:10`)
- No se proporcionan enlaces adicionales a papers, blogs, repositorios o demos en la información disponible.
