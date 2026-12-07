# amekhrishvili/FRIDA-Decisions-V2-1.8B-GGUF

## Resumen

FRIDA-Decisions-V2-1.8B-GGUF es la conversión a formato GGUF del modelo ai-forever/FRIDA-Decisions-V2-1.8B, un modelo de decisión (decision model) especializado en puntuar y clasificar secuencias candidatas en lugar de generar texto libre. Lo publica el usuario amekhrishvili como parche nativo para llama.cpp que añade el endpoint `POST /v1/systemone`, permitiendo evaluar tareas de elección múltiple, preguntas de sí/no, puntuaciones ordinales y ranking sin emitir tokens.

El modelo base lo desarrolla ai-forever y se distribuye bajo licencia Apache 2.0. Cuenta con 1.424.072.577 parámetros en configuración densa y reutiliza los grafos de la familia Qwen, incorporando una cabeza escalar aprendida (learned scalar head) que se mantiene en FP32 durante la inferencia para devolver puntuaciones de candidatos. Soporta idiomas ruso e inglés y admite entrada de imágenes mediante un proyector multimodal separado en formato GGUF.

Su relevancia actual radica en que ofrece una vía práctica de ejecutar un modelo de decisión especializado sobre llama.cpp con soporte de cuantización Q4_K_M y Q8_0, lo que reduce los requisitos de memoria a 1-1,5 GB y facilita el despliegue en entornos con GPU de consumo. El parche también cubre la variante 28B-A2.5B en arquitectura MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en grafos Qwen con cabeza escalar de decisión en FP32 |
| Parametros totales | 1.424.072.577 |
| Parametros activos | no aplica (variante densa; existe una variante MoE 28B-A2.5B de 2.500 millones de parámetros activos) |
| Longitud de contexto | 4.096 tokens por secuencia candidata en la configuración de ejemplo |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q4_K_M; proyector de imagen en F16 |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1,8 mil millones de parámetros que reutiliza la arquitectura de los modelos Qwen, adaptada para tareas de decisión. En lugar de generar texto token a token, evalúa secuencias candidatas con el formato de prompt de FRIDA y devuelve puntuaciones mediante una cabeza escalar aprendida que se conserva en FP32 para no degradar la precisión de las puntuaciones. El servidor parcheado puede compartir el prefijo común entre candidatos mediante el planificador de decisiones de llama.cpp, lo que reduce el coste computacional cuando varias opciones comparten contexto.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base ai-forever/FRIDA-Decisions-V2-1.8B es la referencia para esos detalles. La conversión a GGUF se realizó con el script `convert_hf_to_gguf.py` sobre la revisión `30dc5a7fe217d9b11a61866059c0d059ecb7cd38` del checkpoint, y el parche fija el commit `0c8a9726cb38c1136401241f965f21be0368a6fb` de llama.cpp.

## Capacidades

- Evaluación de elección múltiple (choice): puntúa cada opción candidata y devuelve la mejor según el criterio indicado.
- Preguntas de sí/no (tipo `noul`): clasificación binaria sobre un estado o consulta.
- Puntuaciones ordinales: asigna un valor de orden a cada candidato.
- Ranking: ordena un conjunto de candidatos por relevancia o adecuación.
- Entrada de imágenes: mediante el proyector `mmproj` en F16, con soporte de hasta ocho imágenes por petición en la API de decisión.
- Soporte multilingüe en ruso e inglés.
- Integración con llama.cpp mediante el endpoint `POST /v1/systemone`.
- Compatibilidad con el cliente System One existente.
- Sin generación de tokens: devuelve puntuaciones de candidatos directamente.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto de la incidencia y un conjunto de rutas posibles (por ejemplo, login o facturación) y devuelve la ruta más probable, como muestra el ejemplo en ruso de la model card con un problema de inicio de sesión.
- Clasificación de consultas entrantes: usar el tipo `choice` para asignar cada mensaje a una categoría predefinida sin necesidad de un modelo generativo, con menor latencia y coste.
- Moderación binaria de contenido: emplear el tipo `noul` para decidir si un texto o imagen cumple una política concreta, devolviendo una puntuación de sí/no.
- Ranking de resultados de búsqueda o recomendación: ordenar candidatos (documentos, productos, respuestas) según su adecuación a un estado dado.
- Evaluación de respuestas en pipelines de QA: puntuar varias respuestas candidatas generadas por otro modelo y seleccionar la mejor sin coste de generación adicional.
- Triage multimodal: con el proyector de imagen, clasificar capturas de pantalla o fotos adjuntas a una incidencia (por ejemplo, errores en pantalla) y dirigirlas al equipo adecuado.
- Puntuación ordinal en encuestas o formularios: asignar un grado de severidad o prioridad a un texto de entrada dentro de una escala definida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint completo de 1,8B superó las pruebas de elección y de sí/no, pero no aporta métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB con Q4_K_M, 1,53 GB con Q8_0 y 2,86 GB con BF16 (tamaños de fichero indicados en la model card).
- Proyector de imagen opcional: 0,67 GB adicionales en F16.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para la variante de texto; el ejemplo de la model card para la variante 28B-A2.5B se ejecuta en una GPU de 32 GB con Q4_K_M.
- Cabe en GPU de consumo: sí, la variante de 1,8B en Q4_K_M o Q8_0 es apta para GPUs de consumo con 4 GB o más.
- Opciones de despliegue: llama.cpp parcheado (`llama-server`), con compilación para CUDA, Metal o CPU. El parche fija el commit `0c8a9726cb38c1136401241f965f21be0368a6fb`. No se menciona soporte para vLLM en esta conversión, aunque la model card indica que el release del modelo base incluye un plugin propio de vLLM.
- Latencia y throughput: no disponibles. La configuración de ejemplo usa `-c 4096 -np 1` para la variante de 1,8B y `-c 8192 -np 2` para la de 28B, con 4.096 tokens por slot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRIDA-Decisions-V2-1.8B (este) | 1,42B | 4.096 por secuencia | Modelo de decisión denso | Apache 2.0 | GGUF en HF, parche llama.cpp |
| FRIDA-Decisions-V2-28B-A2.5B | 28B totales / 2,5B activos | 4.096 por secuencia | Modelo de decisión MoE | Apache 2.0 | GGUF en HF, parche llama.cpp |
| Modelos generativos de ~1-2B (por ejemplo, Qwen de tamaño similar) | ~1-2B | variable | Generación de texto | variable | amplia |

La comparación con modelos generativos no es directa porque FRIDA-Decisions no genera texto: su salida son puntuaciones de candidatos. No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está diseñado para puntuar candidatos, no para generar texto libre; no debe usarse como modelo conversacional.
- Idiomas limitados a ruso e inglés; el rendimiento en castellano no está documentado.
- La ventana de contexto es de 4.096 tokens por secuencia candidata en la configuración de ejemplo, lo que limita estados o candidatos muy largos.
- Requiere un llama.cpp parcheado con el commit específico; no funciona con builds estándar sin el parche.
- El límite de contexto del servidor se aplica por secuencia candidata, no de forma agregada.
- Riesgo de sesgos y alucinación no documentado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ai-forever/FRIDA-Decisions-V2-1.8B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/amekhrishvili/FRIDA-Decisions-V2-1.8B-GGUF
- Modelo base: https://huggingface.co/ai-forever/FRIDA-Decisions-V2-1.8B
- Variante MoE: https://huggingface.co/ai-forever/FRIDA-Decisions-V2-28B-A2.5B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
