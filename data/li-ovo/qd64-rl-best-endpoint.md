# li-ovo/qd64-rl-best-endpoint

## Resumen

QD-NR-Role es un modelo de clasificación jerárquica de texto en chino, especializado en el análisis de comentarios de la comunidad de videojuegos. Lo desarrolla el usuario li-ovo y se construye sobre el modelo base Qwen/Qwen3.5-4B-Base (4.843 millones de parámetros totales), al que se le añade una cabeza de lectura discriminativa denominada QDNRRoleReadout. No es un modelo generativo: en lugar de producir texto libre, emite puntuaciones y probabilidades calibradas sobre un conjunto fijo de etiquetas de negocio.

El modelo resuelve un problema de enrutamiento condicional en tres niveles: primero filtra la calidad del contenido (Q0 contenido normal, Q1 spam, Q2 publicidad), después asigna una de ocho dimensiones principales (jugabilidad, rendimiento, monetización, comunidad, eventos, contenido IP, trampas/seguridad y reputación) y finalmente selecciona un subtema entre 194 posibles. En total maneja 205 etiquetas de negocio más un nodo centinela raíz.

Su relevancia actual reside en el enfoque de entrenamiento: parte de un SFT completo desde el modelo base y continúa con un refuerzo por aprendizaje (E4R) sobre el espacio de puntuaciones de los candidatos, en lugar de RL generativo. Esto permite optimizar directamente métricas de clasificación y evita el ruido de muestreo típico de los modelos de lenguaje generativos. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-4B) con cabeza discriminativa QDNRRoleReadout; model_type venus_qd64_nr_role |
| Parametros totales | 4.843.741.477 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; los textos que superan 4.096 tokens se aíslan del entrenamiento |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base admite cuantización estándar, pero no se documenta para esta cabeza) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo combina un tronco lingüístico Qwen3.5-4B en BF16 con una cabeza de lectura QDNRRoleReadout en FP32. La cabeza no genera tokens: aplica enmascaramiento del span de material (material_mask) para aislar el texto del post de las instrucciones de plantilla, y sobre esas representaciones calcula puntuaciones de clasificación. Para la elección de calidad usa una rama independiente de tres clases (RMSNorm, proyección de anchura 48, Tanh, pooling enmascarado y LayerNorm). Para dimensión y subtema usa atención de consulta sobre los candidatos (anchura 256) más una rama de residuo de rol local (NR-Role) que resta la media del conjunto de candidatos y acota el residuo a ±1.0, de modo que distingue la etiqueta principal de las secundarias sin alterar la escala base.

El entrenamiento se organiza en cinco fases. Primero se auditan 200.179 muestras de entrenamiento y 27.892 de validación, construyendo pares de preferencia principal-secundario. Después se hace un SFT completo desde el modelo base (3.128 actualizaciones, batch global 64, cuatro GPUs con FSDP2) con pérdida de entropía cruzada más un peso auxiliar de 0.25 y una pérdida de ranking de rol de 0.1. A continuación se aplica el refuerzo E4R sobre el espacio de puntuaciones: muestreo gaussiano de suma cero (M=4, sigma=0.2), ventaja de grupo por leave-one-out y recorte de ratio PPO (epsilon=0.2), con KL fija respecto al SFT (0.05) y KL de referencia del residuo de rol (0.10). El proceso se detuvo en 4.859 actualizaciones aceptadas y se validó de forma independiente sobre las 27.892 muestras.

## Capacidades

- Clasificación jerárquica de texto en tres niveles condicionales (calidad, dimensión principal y subtema).
- Filtrado de calidad de contenido: detección de spam (Q1) y de publicidad/redirección comercial (Q2) con cortocircuito que devuelve dimensión y tema nulos.
- Asignación de una de ocho dimensiones de negocio y de 194 subtemas.
- Distinción entre etiqueta principal y etiquetas secundarias dentro de un mismo post mediante el residuo de rol.
- Salida de puntuaciones y probabilidades calibradas por candidato, apta para umbrales de negocio.
- No es generativo: no produce texto libre ni cadenas de razonamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- Capacidad multilingüe limitada al chino.
- Capacidad especial: aislamiento de material frente a inyección de instrucciones (el título y el cuerpo se insertan como cadena JSON en una plantilla congelada).

## Casos de uso

- Moderación de foros de videojuegos: el modelo clasifica cada post en spam, publicidad o contenido normal, y enruta los dos primeros a revisión o descarte, reduciendo la carga manual sobre los moderadores.
- Enrutamiento automático de quejas: al asignar una de ocho dimensiones (por ejemplo, rendimiento o monetización), el sistema dirige el ticket al equipo responsable sin intervención humana.
- Analítica de comunidad: agregar las probabilidades por subtema permite medir qué temas generan más conversación y detectar tendencias por parche o evento.
- Etiquetado de datasets a escala: procesar grandes volúmenes de comentarios para construir corpus etiquetados de forma consistente, aprovechando las 205 etiquetas fijas.
- Detección de publicidad encubierta: la regla de negocio Q2 distingue la promoción comercial pura del comentario legítimo con coletilla promocional, algo que un clasificador binario simple no captura.
- Priorización de incidencias críticas: los posts etiquetados en la dimensión de trampas/seguridad o rendimiento pueden escalarse automáticamente a soporte técnico.
- Investigación sobre aprendizaje por refuerzo aplicado a clasificación: el pipeline E4R sobre espacio de puntuaciones sirve como referencia reproducible para experimentos de RL no generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una validación completa sobre 27.892 muestras, pero no reporta métricas numéricas (exactitud, F1, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4.843 millones de parámetros, en BF16 requiere aproximadamente 9,7 GB solo para pesos; en FP16 similar; en cuantización de 8 bits unos 5 GB y en 4 bits unos 2,5-3 GB (estimación orientativa, no documentada por el autor).
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; también es viable en una RTX 4090 (24 GB) sin cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16, y en 8 GB con cuantización de 8 bits.
- Opciones de despliegue: transformers con custom_code (requiere cargar el código del modelo), y endpoint de Hugging Face mediante handler.py:EndpointHandler. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QD-NR-Role (este) | 4.843 M | No disponible (textos >4.096 tokens aislados) | Clasificación jerárquica en chino | Apache-2.0 | Hugging Face, 48 descargas |
| Qwen3.5-4B-Base | ~4.000 M | No disponible | Modelo base generativo | Apache-2.0 | Hugging Face |
| Clasificadores BERT chinos (p. ej. bert-base-chinese) | ~110 M | 512 tokens | Clasificación de texto genérica | Apache-2.0 | Hugging Face |

La comparación con clasificadores BERT es solo orientativa: este modelo parte de un tronco de 4B y añade una jerarquía de 205 etiquetas, por lo que su coste de inferencia es sustancialmente mayor. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo solo está entrenado y validado en chino; su uso en otros idiomas no está soportado.
- No es generativo: no puede producir explicaciones ni texto, solo puntuaciones de clasificación.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en textos ambiguos o fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre comentarios de una comunidad concreta, puede heredar sesgos de esa muestra.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base debe respetar su propia licencia.
- El modelo depende de código personalizado (custom_code) y de un handler específico; integrarlo en producción requiere revisar ese código.
- Los textos que superan 4.096 tokens quedaron excluidos del entrenamiento; no hay garantía de comportamiento correcto en entradas muy largas.
- El repositorio tiene 19,5 GB y solo 48 descargas, con lo que la validación externa por la comunidad es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/li-ovo/qd64-rl-best-endpoint
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
