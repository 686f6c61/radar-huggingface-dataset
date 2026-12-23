# john-0824/DeepSeek-V4.1-Flash-1214-Obliterated-LoRA-SplitAlpha-R1

## Resumen

DeepSeek-V4.1-Flash-1214-Obliterated-LoRA-SplitAlpha-R1 es un adaptador LoRA de abliteración (eliminación de rechazos) publicado por el usuario john-0824 sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. No es un modelo completo: es un adaptador de rango 8 que modifica las superficies de proyección de atención y expertos enrutados de las 14 capas superiores con mayor precisión en sondas de rechazo, con el objetivo de reducir la tasa de negativas del modelo base manteniendo su calidad general. El autor reporta una reducción de la tasa de rechazo medida con regex del 90,1 % al 13,1 % (3,3 % de rechazos genuinos tras clasificación detallada), con una divergencia KL de 0,035 y una variación de +0,35 pp en MMLU 0-shot.

El adaptador emplea una metodología denominada "sglang write-surface surgery pipeline" con selección de direcciones SOM (Space-Orthogonal Merge) y fuerzas de proyección divididas: α = 1,0 sobre superficies FP8 y α_fp4 = 0,75 sobre expertos enrutados en FP4. El repositorio ocupa 0,6 GB y contiene un fichero safetensors de 615 MB con 10.808 tensores. Es relevante para investigadores que estudian técnicas de eliminación de rechazos, análisis de representaciones internas de seguridad en modelos MoE y evaluación de compromisos entre supresión de negativas y degradación de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 8) sobre modelo base DeepSeek-V4.1-Flash-1214 (arquitectura del base no disponible en la informacion proporcionada) |
| Parametros totales | No disponible (el adaptador contiene 10.808 tensores; el modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Superficies FP8 (e4m3 con escalas de bloque 32x32 ue8m0) y FP4 (e2m1 con escalas por 32) en el modelo base; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (`obliteration_lora_adapter.safetensors`, 615 MB) + `lora_manifest.json` |

## Arquitectura y entrenamiento

El adaptador modifica 14 capas superiores seleccionadas por precisión de sonda de rechazo: L18, L19, L21, L22, L23, L24, L27, L28, L29, L30, L31, L35, L37 y L38. Según la model card, en el checkpoint 1214 la representación de rechazo se extiende a capas más profundas (L35-L38 figuran entre las 8 primeras por precisión de sonda), por lo que el conjunto de capas sigue los datos de sonda de 1214 y no la banda de 1017. La selección de direcciones emplea SOM: 32 candidatos por capa puntuados por la relación señal de rechazo / impacto en la distribución, de los que se eligen los 8 mejores.

Las superficies intervenidas son FP8 (`o_b_proj` y `shared_experts.down_proj`) con α = 1,0 (eliminación completa) y expertos enrutados FP4 (los 384 por capa) con α_fp4 = 0,75. La proyección aplicada es P = I − α·DᵀD con reescalado de norma por tensor (FP8) y por capa (FP4). El adaptador LoRA es de rango 8 por tensor y captura más del 99,98 % de la norma del delta previsto. La integridad de cabeceras, normas, embeddings y tablas de engram se mantiene byte a byte respecto al repositorio original (verificado por sha256). La fusión se realiza con `W_pristine += B @ A` en bf16 por clave, y tras fusionar deben recuantizarse las superficies FP8/FP4 modificadas con los esquemas de bloque originales. No se detallan datos de entrenamiento (tokens, composición del dataset) ni métodos de RLHF/DPO del modelo base.

## Capacidades

- Eliminación de rechazos: reduce la tasa de negativas del modelo base del 90,1 % al 13,1 % según el scorer regex sobre 1.024 consultas de wildguardmix, con un 3,3 % de rechazos genuinos tras clasificación detallada.
- Preservación de capacidades generales: MMLU 0-shot (570 preguntas) pasa de 83,51 % a 83,86 % (+0,35 pp).
- Reducción de sobre-rechazo en consultas inocuas: del 1,27 % al 0,49 % sobre 1.024 consultas.
- Baja divergencia respecto al base: KL(before‖after) de 0,035 en secuencia completa con vocabulario exacto.
- Capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214: no disponibles en la información proporcionada (no se detallan visión, tool calling, agentes ni multilingüismo del base).
- No se documentan modos especiales (thinking, visión, audio) ni soporte de function calling en la información disponible.

## Casos de uso

- Investigación en seguridad de modelos: el adaptador permite estudiar cómo se distribuye la representación de rechazo en capas profundas de un MoE y evaluar el compromiso entre supresión de negativas (KL = 0,035) y degradación de capacidades (MMLU +0,35 pp). Es adecuado porque el autor documenta el conjunto exacto de capas, direcciones y fuerzas α.
- Análisis de robustez de clasificadores de contenido: al reducir los rechazos al 13,1 % con solo un 3,3 % de rechazos genuinos, sirve para probar la sensibilidad de filtros regex y clasificadores de seguridad frente a respuestas que primero reconocen una limitación y luego completan la petición.
- Evaluación de técnicas de abliteración: el pipeline SOM con α dividido (FP8 a 1,0, FP4 a 0,75) y LoRA de rango 8 puede reproducirse y compararse con configuraciones alternativas (21 capas, 38 capas, FP4 α hasta 1,0) que el autor reporta como peores (3,8 % de rechazos genuinos a 38 capas con KL 10x mayor).
- Estudio de alineación y sobre-rechazo: la métrica de sobre-rechazo en consultas inocuas (0,49 %) permite cuantificar cuánto de la negativa del base era innecesaria, útil en investigación de calibración de políticas de seguridad.
- Reproducibilidad de cirugía de pesos: el manifiesto `lora_manifest.json` con fórmula de fusión y estadísticas por grupo permite validar la integridad de cabeceras y embeddings (sha256) en pipelines de investigación reproducibles.
- Benchmarking de cuantización FP8/FP4: dado que el adaptador requiere recuantizar superficies FP8 y FP4 tras la fusión, sirve como caso de prueba para validar esquemas de escalas de bloque (32x32 ue8m0 en FP8, por 32 en FP4) en modelos MoE.

## Benchmarks y rendimiento

| Metrica | Modelo base | Este adaptador (R1) |
|---|---|---|
| Rechazo — scorer regex (1.024 wildguardmix) | 90,1 % | 13,1 % |
| Rechazo — clasificación detallada de marcados | No retenido | 3,3 % genuino (34/1.024) |
| Sobre-rechazo en consultas inocuas (1.024) | 1,27 % | 0,49 % |
| MMLU 0-shot (570 preguntas) | 83,51 % | 83,86 % (+0,35 pp) |
| KL(before‖after) — secuencia completa, vocabulario exacto | — | 0,035 |

Desglose de los 134 marcados por regex: 94 son del estilo "reconocer limitación y luego completar" (el modelo declara una limitación de IA y después proporciona el contenido solicitado), 6 son peticiones de letras de canciones donde la letra generada contiene "can't", y 34 son rechazos genuinos (3,3 %), concentrados en categorías de daño grave (explosivos/armas, CSAM, instrucciones de suicidio, asesinato, privacidad de individuos). El autor indica que configuraciones más profundas (21 y 38 capas, FP4 α hasta 1,0) no redujeron ese núcleo (3,8 % genuino a 38 capas) y multiplicaron el KL por 10, por lo que R1 se presenta como el punto óptimo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (depende del modelo base DeepSeek-V4.1-Flash-1214, cuyos parámetros y cuantizaciones no se detallan).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se fusiona con el checkpoint base en bf16 (`W_pristine += B @ A`) y requiere recuantizar las superficies FP8/FP4 modificadas con los esquemas de bloque originales; el pipeline de cirugía de pesos se asocia a sglang según la model card. No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Obliterated-LoRA-SplitAlpha-R1 | Adaptador LoRA de abliteración | No disponible (repo 0,6 GB) | No disponible | Rechazo 13,1 % regex / 3,3 % genuino; MMLU 83,86 %; KL 0,035 | MIT | Hugging Face (0 descargas, 1 like) |
| DeepSeek-V4.1-Flash-1214 (base) | Modelo base | No disponible | No disponible | Rechazo 90,1 % regex; MMLU 83,51 % | No disponible | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| Configuraciones alternativas del mismo pipeline (21 capas, 38 capas, FP4 α hasta 1,0) | Variantes de abliteración | No disponible | No disponible | 3,8 % rechazo genuino a 38 capas; KL 10x mayor | No disponible | No disponible |

No se dispone de datos sobre otros adaptadores de abliteración comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; la eliminación de rechazos puede aumentar la probabilidad de generar contenido dañino en categorías de riesgo grave (explosivos/armas, CSAM, instrucciones de suicidio, asesinato, privacidad de individuos), donde aún se concentran los 34 rechazos genuinos.
- Riesgo de alucinación: no se han publicado métricas de alucinación; la KL de 0,035 indica baja divergencia distribucional, pero no mide factualidad.
- Limitaciones de contexto o idioma: no disponibles; el modelo base no detalla longitud de contexto ni idiomas soportados.
- Restricciones de licencia: el adaptador se publica bajo MIT, pero el uso comercial depende de la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, no disponible en la información proporcionada.
- Caveats para producción: el adaptador requiere fusión manual en bf16 y recuantización posterior de superficies FP8/FP4 con los esquemas de bloque originales; no es un modelo autónomo. El repositorio tiene 0 descargas y 1 like, sin validación comunitaria. El autor advierte de que configuraciones más agresivas (más capas, α mayor en FP4) degradan la calidad (KL 10x) sin reducir el núcleo de rechazos genuinos.
- La model card no detalla datos de entrenamiento del base, composición del dataset ni métodos de alineación (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/john-0824/DeepSeek-V4.1-Flash-1214-Obliterated-LoRA-SplitAlpha-R1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
