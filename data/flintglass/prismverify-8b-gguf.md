# flintglass/PrismVerify-8B-GGUF

## Resumen

PrismVerify-8B es un modelo de verificacion de groundedness y deteccion de alucinaciones disenado especificamente para pipelines de generacion aumentada por recuperacion (RAG). Lo desarrolla flintglass y se distribuye bajo licencia Apache 2.0. El modelo recibe un par contexto/afirmacion y emite un veredicto estructurado en JSON que clasifica la afirmacion como fiel al contexto, no respaldada o contradictoria. Su proposito es actuar como capa de control de calidad entre la recuperacion de documentos y la respuesta final al usuario.

La version aqui descrita es la cuantizacion GGUF del modelo base `flintglass/PrismVerify-8B`, con 8.190.735.360 parametros y una ventana de contexto de 8K tokens, orientada a ejecucion en GPU de consumo. El autor reporta cifras destacadas en su model card: F1 de 0,6761 en un conjunto de cinco benchmarks de alucinacion (+7,97 puntos), F1 de 0,7323 en RAGTruth (+21,20 puntos) con Macro F1 de 0,7847, 0,9039 en LongRAG-8K y un 99,84% de salidas JSON validas.

Su relevancia actual radica en que ataca uno de los problemas mas persistentes de los sistemas RAG en produccion: la afirmacion de datos que no aparecen en las fuentes recuperadas. Al estar disponible en GGUF con cuantizaciones desde Q4_K_M (~5,0 GB), puede desplegarse en GPUs de 6-8 GB o en Apple Silicon de 8 GB, lo que facilita integrarlo como verificador local en arquitecturas de agentes y asistentes documentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags de la model card); detalles completos no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K tokens (segun model card) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La model card identifica el modelo como derivado de la familia Qwen3 mediante el tag `qwen3`, y el modelo base es `flintglass/PrismVerify-8B`, un transformer denso de 8.190.735.360 parametros. No se especifican en la informacion disponible el numero de capas, la dimension oculta, el numero de cabezas de atencion ni la configuracion exacta del tokenizador. El modelo emplea el formato de chat tipo ChatML (`<|im_start|>` / `<|im_end|>`) y dispone de un modo de razonamiento previo a la respuesta, con etiquetas think que el propio ejemplo de la model card deja vacias para forzar una salida directa.

No se han publicado en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El enfasis del autor esta en el ajuste para una tarea concreta: la verificacion de fidelidad entre una afirmacion y un contexto documental, con salida JSON estricta y razonamiento limitado a 30 palabras. La model card menciona evaluaciones sobre cinco benchmarks de alucinacion, RAGTruth y LongRAG-8K, lo que sugiere un entrenamiento orientado a datos de verificacion y pares contexto/afirmacion de dominios diversos.

## Capacidades

- Verificacion de groundedness: clasifica una afirmacion como FAITHFUL, UNSUPPORTED o CONTRADICTION respecto a un contexto dado.
- Deteccion de alucinaciones: emite el campo booleano `hallucinated` junto al veredicto y una justificacion breve.
- Salida JSON estructurada: 99,84% de validez JSON reportada por el autor, apta para parseo automatico en pipelines.
- Razonamiento acotado: dispone de etiquetas think para razonamiento interno, si bien el uso recomendado las deja vacias para priorizar latencia y formato.
- Contexto largo: ventana de 8K tokens, evaluada especificamente en LongRAG-8K con 0,9039.
- Integracion con llama.cpp y Ollama: compatible con endpoints y despliegue local.
- Multilingue: limitado a ingles segun la model card; no se declara soporte de otros idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible; el modelo es exclusivamente de texto.

## Casos de uso

- Verificacion en pipelines RAG: tras recuperar fragmentos y generar una respuesta, se pasa cada afirmacion junto al contexto recuperado al modelo para descartar o marcar las no respaldadas antes de mostrarla al usuario. Su ventana de 8K encaja con contextos de recuperacion tipicos.
- Moderacion de respuestas en atencion al cliente: el modelo comprueba que las respuestas generadas sobre politicas, precios o plazos se ajustan a la documentacion oficial, reduciendo el riesgo de comprometer informacion incorrecta.
- Auditoria de resumenes documentales: dado un documento largo y un resumen generado, se verifica oracion por oracion la fidelidad al texto fuente, aprovechando el modo de salida JSON para agregar resultados automaticamente.
- Control de calidad en generacion de informes financieros o legales: se contrastan cifras y afirmaciones contra los extractos recuperados, con veredictos CONTRADICTION que disparan revision humana.
- Agente de investigacion multi-paso: como herramienta intermedia, el agente invoca PrismVerify para validar hipotesis o afirmaciones antes de incorporarlas a la respuesta final, reduciendo la propagacion de errores entre pasos.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_M (~5,0 GB) permite ejecutar el verificador en una GPU de 6-8 GB o en un portatil Apple Silicon de 8 GB, sin depender de APIs externas ni exponer datos sensibles.
- Filtrado de datos sinteticos: durante la generacion de datasets de instrucciones, el modelo puede etiquetar pares contexto/respuesta como fieles o no, ayudando a limpiar corpus antes de un ajuste fino.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, que remite al modelo base para las evaluaciones completas. No se dispone de resultados comparativos con otros modelos en la informacion proporcionada.

| Benchmark | Metrica | Resultado reportado |
|---|---|---|
| Conjunto de 5 benchmarks de alucinacion | F1 | 0,6761 (+7,97 pts) |
| RAGTruth | F1 | 0,7323 (+21,20 pts) |
| RAGTruth | Macro F1 | 0,7847 |
| LongRAG-8K | Puntuacion | 0,9039 |
| Validez de salida JSON | Porcentaje | 99,84% |

No se especifican en la informacion disponible los nombres de los cinco benchmarks individuales, el modelo de referencia frente al que se calculan las mejoras (+7,97 y +21,20 puntos) ni las condiciones exactas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q4_K_M: ~5,0 GB de pesos; en torno a 6-7 GB con overhead de contexto.
  - Q5_K_M: ~5,8 GB de pesos; en torno a 7-8 GB con overhead.
  - Q6_K: ~6,7 GB de pesos; en torno a 8-9 GB con overhead.
  - Q8_0: ~8,7 GB de pesos; en torno a 10-11 GB con overhead.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100. Para Q4_K_M basta una GPU de 6-8 GB.
- Cabe en GPU de consumo: si, en todas las cuantizaciones desde Q4_K_M hasta Q8_0 segun el modelo de GPU; el autor indica Q4_K_M para GPU de 6-8 GB y Apple Silicon de 8 GB, y Q5_K_M para GPU de 8 GB o portatil de 16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, y cualquier runtime compatible con GGUF. El autor declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso recomendado con `--temp 0` y `--single-turn` sugiere inferencia determinista y de un solo turno, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de verificacion de groundedness o deteccion de alucinaciones (por ejemplo, variantes de guardrails o verificadores especializados). Por tanto, la comparativa se limita a los datos del propio modelo.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-8B (GGUF) | 8,19B | 8K | Verificacion RAG / groundedness | Apache 2.0 | GGUF en Hugging Face |
| Alternativas especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso con textos en castellano u otros idiomas no esta validado y probablemente degrade la calidad de los veredictos.
- Alcance restringido: esta disenado exclusivamente para verificar afirmaciones contra un contexto; no es un modelo generativo general ni un asistente conversacional.
- Ventana de contexto de 8K: contextos mas largos requieren truncado o troceado, lo que puede fragmentar la evidencia y producir falsos UNSUPPORTED.
- Riesgo de alucinacion del propio verificador: como todo modelo de lenguaje, puede emitir veredictos incorrectos, especialmente con afirmaciones ambiguas, negaciones o informacion numerica sutil; conviene calibrar umbrales y mantener revision humana en decisiones criticas.
- Sesgos: no se documentan en la informacion disponible analisis de sesgos; al entrenarse sobre datos en ingles, puede heredar sesgos culturales y de dominio de ese corpus.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de entrenamiento, no detalladas en la model card.
- Formato JSON: aunque se reporta un 99,84% de validez, existe una fraccion de salidas malformadas; el pipeline debe incluir validacion y reintentos.
- Cifras de benchmarks autodeclaradas: los resultados provienen del autor y no se ha verificado su reproducibilidad de forma independiente en la informacion disponible.
- Fecha de creacion inusual (2026-12-03): conviene confirmar la procedencia y vigencia del repositorio antes de adoptarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismVerify-8B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismVerify-8B
- llama.cpp: no disponible en la informacion proporcionada
- Ollama: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
