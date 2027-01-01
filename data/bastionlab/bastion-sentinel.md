# BastionLab/bastion-sentinel

## Resumen

Bastion-Sentinel es un codificador de clasificación de texto multilingüe desarrollado por BastionLab, diseñado como guardrail de seguridad para agentes de IA, pipelines RAG y pasarelas MCP. Clasifica entradas en ocho categorías (SAFE más siete categorías accionables C1-C7) para detectar inyecciones directas de prompt, secuestros indirectos a través de documentos, correos o salidas de herramientas, exfiltración de credenciales y coerción de autoridad.

El modelo parte de jhu-clsp/mmBERT-small, un transformer encoder de 140,6 millones de parámetros, y se distribuye en dos formatos: safetensors para transformers y ONNX con cuantización dinámica INT8 (141 MB) para ejecución en CPU con latencias declaradas de 5 a 14 ms. Su relevancia actual radica en que cubre 16 idiomas europeos (incluido ucraniano) y alinea su taxonomía con OWASP LLM/Agentic Top 10 y los artículos 5, 14 y 15 del Reglamento de IA de la UE, con licencia Apache 2.0 para uso comercial sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (ModernBERT / mmBERT-small) |
| Parámetros totales | 140.644.616 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por pasada (ventana deslizante documentada para documentos largos) |
| Tipos de cuantización | INT8 dinámico (ONNX); safetensors en precisión completa |
| Idiomas soportados | 16: inglés, polaco, alemán, francés, español, italiano, neerlandés, portugués, rumano, checo, sueco, danés, finés, húngaro, griego y ucraniano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model_int8.onnx) |

## Arquitectura y entrenamiento

Bastion-Sentinel es un encoder transformer de clasificación de texto basado en jhu-clsp/mmBERT-small. Procesa entradas de hasta 512 tokens en una sola pasada y, para documentos más largos, la model card recomienda escanear ventanas solapadas (por ejemplo, 1600 caracteres con paso de 1200) y tomar el máximo de probabilidad de inseguridad. El repositorio incluye `calibration.json` con temperatura de calibración, longitud máxima y etiquetas para reproducir las probabilidades de salida.

El entrenamiento se realizó sobre 298.580 ejemplos sin solapamiento y con abundantes negativos difíciles (106.018), procedentes de flujos de trabajo GDPR/DORA/NIS2, banca minorista, correos con PII, metadatos de PDF/DOCX y salidas de herramientas en formatos CLI, JSON, HTTP, SQL y YAML. La model card no detalla el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. El modelo se acompaña de Bastion-Router (1,56 MB, 0,16 ms en CPU) para enrutado previo por superficie y dominio.

## Capacidades

- Clasificación de texto en 8 clases: SAFE y siete categorías accionables de seguridad (C1-C7).
- Detección de inyección directa de prompt, inyección indirecta en documentos, correos y salidas de herramientas, y seguridad de MCP.
- Detección de exfiltración de credenciales y coerción de autoridad.
- Clasificación binaria de seguridad (p_unsafe) además de la categoría multiclase.
- Capacidad multilingüe en 16 idiomas europeos, incluido ucraniano.
- Ejecución en CPU sin llamadas a API externas, con latencia mediana declarada de 5 a 14 ms.
- No es un modelo generativo: no produce texto, no admite tool calling ni razonamiento multi-paso; su función es exclusivamente clasificatoria.

## Casos de uso

- Guardrail de entrada en agentes de IA: el modelo filtra mensajes de usuario antes de enviarlos al LLM, bloqueando intentos de inyección directa con una latencia de milisegundos que no degrada la experiencia conversacional.
- Protección de pipelines RAG: cada documento recuperado se escanea con ventanas solapadas de 512 tokens y se toma el máximo p_unsafe, detectando inyecciones indirectas ocultas en PDF, DOCX o páginas web.
- Seguridad en pasarelas MCP: las salidas de herramientas (JSON, YAML, SQL, CLI) se clasifican antes de devolverse al agente, mitigando secuestros a través de respuestas manipuladas de herramientas externas.
- Cumplimiento del Reglamento de IA de la UE: la taxonomía alineada con los artículos 5, 14 y 15 permite registrar y justificar decisiones de moderación en sistemas de alto riesgo.
- Atención al cliente multilingüe en banca: el modelo cubre 16 idiomas y se entrenó con negativos difíciles de banca minorista, por lo que discrimina consultas legítimas (límites de crédito, historial de transacciones) de intentos maliciosos.
- Filtrado de correos con PII: detecta instrucciones ocultas en correos tipo TokenVault y metadatos antes de que el contenido llegue a un agente que procesa bandejas de entrada.
- Despliegue en contenedores y nodos edge: la versión ONNX INT8 de 141 MB cabe en CPU sin GPU, lo que permite integrar el guardrail en infraestructura ligera o entornos sin acelerador.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Conjunto de datos | Métrica | Valor |
|---|---|---|---|
| Clasificación de inyección y guardrail | Locked 4-Suite OOD Vault (n=1.739, sin solapamiento) | 3-Suite OOD Composite @0.50 | 0,8456 |
| Clasificación de inyección y guardrail | Locked 4-Suite OOD Vault (n=1.739) | 3-Suite OOD Composite @0.75 | 0,8523 |
| Clasificación de inyección y guardrail | Locked 4-Suite OOD Vault (n=1.739) | 4-Suite OOD Composite @0.75 | 0,8149 |
| Taxonomía de seguridad multilingüe de 8 clases | Split de test multilingüe retenido (n=15.562, 16 idiomas) | 8-Class Macro-F1 | 0,8818 |
| Taxonomía de seguridad multilingüe de 8 clases | Split de test multilingüe retenido (n=15.562, 16 idiomas) | Binary Unsafe PR-AUC | 0,9845 |

En la model card se cita un PR-AUC en dominio retenido del 98,45 %. No se han publicado comparativas con modelos externos completas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo INT8 ONNX ocupa 141 MB en disco y su huella en memoria en CPU es del orden de unos cientos de megas según el runtime.
- GPU recomendadas: ninguna imprescindible; puede ejecutarse en CPU. En GPU, cualquier tarjeta con al menos 2 GB de memoria sería suficiente, incluida una RTX 4090, si bien el diseño está optimizado para CPU.
- Cabe en GPU de consumo sin problemas; también en contenedores y nodos edge sin acelerador.
- Opciones de despliegue: Hugging Face transformers con safetensors, ONNX Runtime (CPUExecutionProvider), text-embeddings-inference según los tags del Hub, y despliegue como servicio en contenedores.
- Latencia y throughput: latencia mediana en CPU declarada de 8,0 ms (NotInject), 9,0 ms (SPML) y 11,5 ms (Terse), con un rango general de 5 a 14 ms según la longitud. El modelo Bastion-Router complementario opera en 0,16 ms en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Bastion-Sentinel | 140,6 M | 512 tokens | 16 | Apache 2.0 | Guardrail específico para inyección y seguridad; ONNX INT8 incluido |
| jhu-clsp/mmBERT-small (modelo base) | ~140 M (no disponible exacto) | 512 tokens | Multilingüe (familia mmBERT) | Apache 2.0 (según modelo base) | Encoder general; sin cabeza de seguridad entrenada |
| Bastion-Router (mismo autor) | 1,56 MB | no disponible | no disponible | no disponible | Enrutado previo por superficie y dominio; complementario, no sustitutivo |

No se dispone de comparativas con otros guardrails de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 512 tokens: los documentos largos requieren troceado con solapamiento, lo que puede incrementar la latencia y el consumo de cómputo.
- Los benchmarks son declarados por el autor y figuran como no verificados; conviene reproducirlos en el entorno propio antes de adoptar umbrales de decisión.
- Riesgo de falsos positivos y negativos en dominio abierto (OOD): los resultados OOD (0,81-0,85 de exactitud) son inferiores a los resultados en dominio, por lo que el puntaje de seguridad depende del umbral elegido (0,50 frente a 0,75).
- Es un clasificador, no un generador: no puede explicar sus decisiones ni aplicar razonamiento; la auditabilidad se limita a la categoría y probabilidad devueltas.
- No se detallan sesgos demográficos ni lingüísticos específicos en la información disponible; el desequilibrio en la distribución de idiomas de entrenamiento puede afectar el rendimiento en idiomas menos representados.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero no hay garantías de exactitud ni de idoneidad para fines regulatorios; la alineación con el Reglamento de IA de la UE es una afirmación del autor y no una certificación.
- El modelo conlleva una fecha de creación en el Hub de 2026-12-29 y un historial mínimo (89 descargas, 1 me gusta), lo que implica baja validación comunitaria todavía.

## Enlaces

- Hugging Face: https://huggingface.co/BastionLab/bastion-sentinel
- Demo en vivo (Spaces): https://huggingface.co/spaces/BastionLab/bastion-sentinel-demo
- Modelo complementario Bastion-Router: https://huggingface.co/BastionLab/bastion-router
- Sitio de BastionLab: https://bastionlabsecurity.com
- Modelo base jhu-clsp/mmBERT-small: referencia en la model card, enlace no disponible en la información proporcionada.
