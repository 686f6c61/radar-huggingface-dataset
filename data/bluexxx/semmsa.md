# Bluexxx/SemMSA

## Resumen

SemMSA es un conjunto de checkpoints para análisis de sentimiento multimodal robusto ante datos incompletos (missing-modality), desarrollado por Wenhao Li, Zhibin Wu, Chong Xiao y Qiangchang Wang y publicado en el repositorio Bluexxx/SemMSA. El modelo construye semántica latente relevante para el sentimiento mediante un LLM congelado (Qwen3-1.7B) y la alinea con representaciones lingüísticas, visuales y acústicas.

La propuesta técnica se apoya en dos módulos: Cross-modal Semantic Refinement (CSR), que refina las semánticas latentes a partir del LLM congelado, y Cross-modal Spectral Alignment (CSA), que alinea esas semánticas con las modalidades de texto, vídeo y audio. El objetivo es mantener el rendimiento cuando una o varias modalidades están ausentes o degradadas, un escenario habitual en aplicaciones reales de análisis de sentimiento en vídeo.

En el estado actual del repositorio solo se han publicado los checkpoints correspondientes al conjunto CH-SIMS (semillas 1111, 1112 y 1113); los de MOSI y MOSEI se anuncian para más adelante. Los ficheros publicados contienen únicamente los pesos entrenables, ya que el backbone Qwen3-1.7B (y BERT cuando está congelado) se carga desde el directorio `pretrained/` del repositorio de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone LLM congelado Qwen3-1.7B con modulos Cross-modal Semantic Refinement (CSR) y Cross-modal Spectral Alignment (CSA) |
| Parametros totales | no disponible (el repo ocupa 1.8 GB; los checkpoints solo contienen pesos entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

SemMSA parte de Qwen3-1.7B como LLM congelado para generar semántica latente relevante para el sentimiento. Sobre esa base, el módulo CSR (Cross-modal Semantic Refinement) refina dicha semántica y el módulo CSA (Cross-modal Spectral Alignment) la alinea con las representaciones de lenguaje, visión y audio mediante una alineación espectral entre modalidades. El diseño busca que el modelo siga siendo útil cuando faltan modalidades, evaluándose con tasas de ausencia entre 0.0 y 0.9 según el script `scripts/evaluate.sh`.

Los checkpoints publicados corresponden al dataset CH-SIMS y se organizan como `<dataset>/<config>/best_<metric>_<seed>.pth`, con configuraciones `sims/main`, `sims/f1`, `sims/reg` y `sims/acc5`. Siguiendo el protocolo de evaluación de LNLN y P-RMF, se conserva un checkpoint por métrica. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO. Los pesos entrenables se publican por separado del backbone congelado, que debe descargarse con `scripts/download_pretrained.sh`.

## Capacidades

- Análisis de sentimiento multimodal sobre texto, vídeo y audio.
- Robustez ante ausencia de modalidades (missing-modality) con tasas de evaluación de 0.0 a 0.9.
- Generación de semántica latente guiada por un LLM congelado (Qwen3-1.7B).
- Soporte multilingüe limitado a inglés (en) y chino (zh).
- Evaluación con métricas de clasificación y regresión: Acc-2, Acc-3, Acc-5, F1, MAE y Corr.
- No se documentan capacidades de tool calling, agentes, visión generalista ni modo de razonamiento explícito.

## Casos de uso

- Moderación y análisis de opiniones en vídeos cortos: aplicar los checkpoints de CH-SIMS para clasificar el sentimiento de clips en inglés o chino, incluso cuando el audio o el vídeo falten por errores de captura.
- Investigación en análisis de sentimiento multimodal: reutilizar los checkpoints como línea base reproducible con el protocolo de LNLN y P-RMF y las semillas 1111, 1112 y 1113.
- Evaluación de robustez ante pérdida de modalidades: emplear `scripts/evaluate.sh` para medir el impacto de tasas de ausencia entre 0.0 y 0.9 y comparar con métodos previos.
- Sistemas de atención al cliente con vídeo: analizar mensajes de vídeo de usuarios donde la transcripción o el audio pueden fallar, apoyándose en la alineación espectral entre modalidades.
- Análisis de reseñas en plataformas de vídeo: estimar polaridad y correlación continua (MAE, Corr) para ordenar contenido por sentimiento.
- Investigación académica sobre integración de LLM congelados en tareas multimodales: el código y los checkpoints permiten estudiar el efecto de CSR y CSA de forma aislada.
- Detección de opiniones en mercados chinos: el soporte de chino permite aplicarlo a datasets como CH-SIMS, con posibilidad futura de MOSI y MOSEI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el protocolo de evaluación (Acc-2, Acc-3, Acc-5, F1, MAE y Corr sobre CH-SIMS, con seeds 1111, 1112 y 1113) pero no incluye cifras concretas ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. El backbone es Qwen3-1.7B congelado, por lo que una inferencia en precisión estándar requiere aproximadamente 4-6 GB de VRAM, sin contar los módulos CSR/CSA y los encoders visuales y acústicos (BERT y modelos adicionales se cargan desde `pretrained/`).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8-16 GB (RTX 3060 Ti, RTX 4070, RTX 4090) dado el tamaño del backbone, aunque no está confirmado en la documentación.
- Opciones de despliegue: el flujo oficial es Python con PyTorch (`pip install -e .` y `scripts/evaluate.sh`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SemMSA | Backbone Qwen3-1.7B + modulos CSR/CSA | no disponible | Análisis de sentimiento multimodal robusto | MIT | Checkpoints CH-SIMS en HF |
| Qwen3-1.7B | 1.7B | no disponible | LLM generalista | no disponible en la información | Hugging Face (Qwen) |
| LNLN | no disponible | no disponible | Análisis de sentimiento multimodal | no disponible | Referencia metodológica citada |
| P-RMF | no disponible | no disponible | Análisis de sentimiento multimodal | no disponible | Referencia metodológica citada |

La información disponible no permite comparar rendimiento numérico con alternativas; LNLN y P-RMF se citan únicamente como protocolos de evaluación de referencia.

## Limitaciones y advertencias

- Solo están publicados los checkpoints de CH-SIMS; MOSI y MOSEI no están disponibles todavía.
- Los ficheros `.pth` contienen únicamente los pesos entrenables: es obligatorio descargar el backbone congelado Qwen3-1.7B (y BERT cuando corresponda) desde `pretrained/` antes de evaluar.
- El modelo está orientado a investigación: no se documentan pipelines de servicio, API ni formatos de despliegue estándar.
- Idiomas limitados a inglés y chino; no hay evidencia de soporte para castellano.
- Riesgo de alucinación y sesgos no cuantificados en la información disponible; al tratarse de un modelo derivado de un LLM congelado, hereda los sesgos del backbone.
- Licencia MIT, por lo que el uso comercial está permitido, pero sin garantías explícitas de idoneidad para producción.
- La evaluación se realiza bajo el protocolo de LNLN y P-RMF, lo que puede limitar la comparabilidad con otras metodologías.
- No hay datos públicos de latencia, throughput ni requisitos mínimos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bluexxx/SemMSA
- Dataset: https://huggingface.co/datasets/Bluexxx/SemMSA-data
- Paper: https://arxiv.org/abs/2609.30238
- Código: https://github.com/peacelwh/SemMSA
- Backbone: https://huggingface.co/Qwen/Qwen3-1.7B
