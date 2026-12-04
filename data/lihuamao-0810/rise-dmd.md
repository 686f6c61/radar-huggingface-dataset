# LiHuaMao-0810/RISE-DMD

## Resumen

RISE-DMD es un conjunto de adaptadores LoRA publicados por LiHuaMao-0810 para el modelo de difusion texto-a-imagen Stable Diffusion 3.5 Medium de Stability AI. El modelo implementa la tecnica RISE-DMD (Reward-Improved Self-Evolving Distribution Matching Distillation), un metodo de destilacion que combina distribution matching distillation (DMD) con optimizacion de recompensa de caja negra, descrito en el paper arXiv:2612.01483. El objetivo es reducir el numero de pasos de inferencia (NFE) necesarios para generar imagenes, manteniendo o mejorando la calidad perceptual frente al modelo base.

El repositorio distribuye dos checkpoints: un estado de calentamiento DMD de 4.000 pasos (`sd35-dmd-4000-warmup`) que sirve tanto para inferencia directa como para arrancar el entrenamiento RISE, y un adaptador estudiante RISE-DMD afinado sobre Pick-a-Pic (`sd35-rise-pickapic`) entrenado durante 300 actualizaciones adicionales. Ambos operan a 512 px con 4 NFE por defecto, lo que los hace atractivos para pipelines de generacion de imagenes de baja latencia.

La relevancia actual del modelo radica en su enfoque de destilacion con recompensa de caja negra: no requiere acceso a los gradientes del modelo de recompensa, lo que permite optimizar contra metricas humanas agregadas (PickScore, HPSv2.1, ImageReward) sin reentrenar el modelo base completo. El repo ocupa aproximadamente 0,5 GB y se distribuye bajo licencia Apache 2.0, aunque el modelo base subyacente mantiene la licencia de Stability AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Stable Diffusion 3.5 Medium (transformer de difusion con flow matching) |
| Parametros totales | no disponible (solo se distribuyen los pesos del adaptador LoRA, no el modelo base completo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; la longitud de prompt efectiva la define el text encoder de SD3.5 Medium) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors de precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el pipeline texto-a-imagen hereda el text encoder de SD3.5 Medium) |
| Licencia | Apache 2.0 para los adaptadores; el modelo base `stabilityai/stable-diffusion-3.5-medium` mantiene su propia licencia de Stability AI |
| Formato de pesos | safetensors (`student.safetensors`, `fake_score.safetensors`, `adapter_model.safetensors`) y `training.pt` para el estado de entrenamiento |

## Arquitectura y entrenamiento

El modelo se apoya en Stable Diffusion 3.5 Medium, un transformer de difusion con formulacion de flow matching. Sobre el se aplican adaptadores LoRA que modifican los pesos del estudiante y del `fake_score` (el modelo critico usado en DMD). El repositorio no redistribuye los pesos del backbone, solo los adaptadores y el estado de entrenamiento, lo que explica el tamano reducido del repo (0,5 GB).

El entrenamiento se estructura en dos fases. La primera es un calentamiento DMD de 4.000 pasos con batch global de 128, TTUR=5 y `fake_score.adam_beta1=0.0`, que produce un estudiante capaz de generar en 4 NFE. La segunda fase aplica 300 actualizaciones RISE-DMD partiendo de ese calentamiento, optimizando contra recompensas de caja negra (Pick-a-Pic). La innovacion principal es la auto-evolucion del estudiante con distribution matching distillation guiada por recompensa, sin acceso a los gradientes del modelo de recompensa. El checkpoint final corresponde al paso 4300 y se selecciono mediante cribado cada 100 pasos con seis metricas sobre las primeras 512 prompts de `pickscore/test.txt`.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512 px con solo 4 pasos de inferencia (NFE=4).
- Destilacion de pocos pasos: el estudiante DMD y el RISE-DMD estan optimizados para 4 NFE, no para el muestreo estandar de decenas de pasos.
- Optimizacion contra recompensas perceptuales agregadas (PickScore, CLIPScore, HPSv2.1, Aesthetic, ImageReward, UnifiedReward).
- Inferencia directa desde Hugging Face Hub mediante el script `sample.py` del repositorio RISE-DMD-open.
- Reproducibilidad del entrenamiento RISE a partir del checkpoint de calentamiento con `scripts/train.py` y configuracion `configs/sd35/rise_pickapic.yaml`.
- Verificacion de integridad de artefactos mediante `SHA256SUMS.txt`.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento extendido; es un modelo exclusivamente texto-a-imagen.

## Casos de uso

- Generacion de imagenes de baja latencia en produccion: con 4 NFE y 512 px, el estudiante RISE-DMD reduce drasticamente el coste computacional por imagen frente al muestreo completo de SD3.5 Medium, adecuado para APIs de generacion con requisitos de throughput alto.
- Prototipado rapido de conceptos visuales: equipos de diseno pueden generar variaciones de una idea en segundos usando el checkpoint `sd35-rise-pickapic` con prompts descriptivos y semilla fija para reproducibilidad.
- Investigacion en destilacion de modelos de difusion: el checkpoint de calentamiento `sd35-dmd-4000-warmup` sirve como punto de partida reproducible para experimentar con RISE y comparar variantes de optimizacion de recompensa.
- Ajuste fino con recompensas humanas de caja negra: el pipeline RISE permite optimizar el estudiante contra metricas agregadas sin acceso a los gradientes del reward model, util en entornos donde el reward es un servicio externo o propietario.
- Generacion de assets para videojuegos o contenido editorial: la combinacion de 4 NFE y 512 px encaja en pipelines por lotes donde se prioriza velocidad y coherencia perceptual sobre resolucion final alta.
- Benchmarking de metricas perceptuales: el modelo publica resultados completos sobre las 2.048 prompts de Pick-a-Pic `test.txt`, lo que permite usarlo como referencia en estudios comparativos de calidad texto-imagen.
- Educacion y divulgacion: el repositorio incluye scripts de muestreo y entrenamiento reproducibles, util para cursos sobre difusion, destilacion y optimizacion con recompensas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Pick-a-Pic `test.txt` (2.048 prompts, 4 NFE, seed=42):

| Modelo | NFE | PickScore ↑ | CLIPScore ↑ | HPSv2.1 ↑ | Aesthetic ↑ | ImageReward ↑ | UnifiedReward ↑ |
|---|---|---|---|---|---|---|---|
| `sd35-dmd-4000-warmup` (paso 4000) | 4 | 21,7467 | 0,28500 | 0,3148 | 5,9902 | 1,2393 | 0,6878 |
| `sd35-rise-pickapic` (paso 4300) | 4 | 22,9828 | 0,29081 | 0,3454 | 6,6196 | 1,4859 | 0,7306 |

Referencia diagnostica a 1 NFE (2.048 prompts, 5 metricas locales): `sd35-dmd-4000-warmup` obtiene PickScore 20,7939 / CLIPScore 0,28176 / HPSv2.1 0,2566 / Aesthetic 5,6605 / ImageReward 0,8774. El checkpoint `sd35-rise-pickapic` esta entrenado exclusivamente para generacion a 4 NFE (`default_nfe: 4`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del backbone SD3.5 Medium (no redistribuido) y del adaptador LoRA. Como referencia orientativa, SD3.5 Medium en precision FP16 suele requerir del orden de 10-12 GB de VRAM, pero este dato no lo confirma la model card.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la model card; depende del backbone SD3.5 Medium y del framework de inferencia usado.
- Opciones de despliegue: el repositorio oficial proporciona `scripts/sample.py` y `scripts/train.py` dentro de RISE-DMD-open. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).
- Latencia y throughput estimados: no disponible; la model card solo especifica 4 NFE por defecto, sin cifras de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | NFE | Calidad (PickScore) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RISE-DMD (`sd35-rise-pickapic`) | Adaptador LoRA sobre SD3.5 Medium | 512 px | 4 | 22,9828 | Apache 2.0 (adaptador); licencia Stability AI para el base | Hugging Face (adaptador) |
| SD3.5 Medium (base, muestreo estandar) | no disponible en la informacion | no disponible | decenas de pasos | no disponible en la informacion | Stability AI | Hugging Face |
| `sd35-dmd-4000-warmup` (mismo repo) | Adaptador LoRA sobre SD3.5 Medium | 512 px | 4 | 21,7467 | Apache 2.0 (adaptador) | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables (por ejemplo, variantes destiladas de SDXL o Flux) en la informacion proporcionada, por lo que la comparativa se limita a los checkpoints del propio repositorio y al backbone base.

## Limitaciones y advertencias

- El repositorio solo distribuye adaptadores LoRA y el estado de entrenamiento; el modelo base `stabilityai/stable-diffusion-3.5-medium` no se redistribuye y queda sujeto a la licencia de Stability AI, que puede imponer restricciones adicionales al uso comercial.
- El estudiante `sd35-rise-pickapic` esta entrenado exclusivamente para 4 NFE; usarlo con otros valores de NFE puede degradar la calidad de forma no documentada.
- Resolucion fija de 512 px en los checkpoints publicados; no se documenta soporte para resoluciones superiores.
- Riesgo de sesgos heredados del backbone SD3.5 Medium y de los datos de Pick-a-Pic usados para la optimizacion de recompensa; la model card no detalla analisis de sesgo.
- Riesgo de alucinacion visual y de artefactos propios de la destilacion agresiva a 4 pasos, especialmente en prompts complejos o con multiples sujetos.
- Idiomas soportados no documentados; el comportamiento multilingue depende del text encoder de SD3.5 Medium.
- No se publican cifras de latencia, throughput ni requisitos de VRAM, lo que dificulta la planificacion de despliegues en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un lanzamiento muy reciente sin validacion independiente conocida.
- La licencia Apache 2.0 del adaptador no exime del cumplimiento de la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/LiHuaMao-0810/RISE-DMD
- Paper (arXiv): https://arxiv.org/abs/2612.01483
- Repositorio GitHub: https://github.com/LiHuaMao-0810/RISE-DMD-open
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
