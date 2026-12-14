# ahmadahmad123a123a/eu-guardrail-slm-onnx

## Resumen

EU-Guardrail-SLM es un paquete de clasificadores multilingues de deteccion de prompt injection exportados a ONNX, desarrollado por Ahmad Alhalwany (usuario de Hugging Face `ahmadahmad123a123a`). El repositorio contiene los artefactos binarios en precision FP32 y cuantizacion dinamica INT8 de dos modelos basados en encoders: `xlm-roberta-base` y `mdeberta-v3-base`, ambos afinados sobre un conjunto de datos denominado `v2.1`.

El modelo resuelve un problema concreto de seguridad en aplicaciones de IA generativa: filtrar entradas del usuario que intentan manipular el comportamiento de un LLM (prompt injection) en cinco idiomas (ingles, aleman, frances, espanol y arabe). Su relevancia actual radica en que ofrece un guardrail ligero y desplegable en entornos con recursos limitados (se menciona una latencia p50 de 25,14 ms en 2 vCPU para la variante INT8 de XLM-R), lo que lo hace adecuado como capa de preprocesado en pipelines de produccion.

El repositorio ocupa 5,0 GB e incluye tanto los pesos FP32 como los INT8. No es un modelo generativo, sino un clasificador binario o de puntuacion de riesgo; la model card no detalla la arquitectura interna mas alla de los checkpoints base empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (checkpoints base `xlm-roberta-base` y `mdeberta-v3-base`) |
| Parametros totales | No disponible de forma explicita; los checkpoints base rondan 278M (XLM-R base) y 278M (mDeBERTa-v3 base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 y cuantizacion dinamica INT8 (ONNX) |
| Idiomas soportados | en, de, fr, es, ar |
| Licencia | MIT |
| Formato de pesos | ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El paquete contiene dos clasificadores independientes construidos mediante fine-tuning supervisado de encoders multilingues preentrenados: `xlm-roberta-base` (variante `v2_xlmr_base`) y `mdeberta-v3-base` (variante `v2_mdeberta_v3_base`). Ambos se afinaron sobre un dataset interno referenciado como `v2.1`, cuyo contenido, tamano y composicion no se detallan en la informacion disponible.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO (poco habituales en clasificadores de este tipo). La innovacion tecnica destacable es la exportacion a ONNX con cuantizacion dinamica INT8 para reducir el tamano de los artefactos (de 1061,0 MB a 816,5 MB en XLM-R; de 1064,6 MB a 874,3 MB en mDeBERTa) y mejorar la latencia de inferencia en CPU. La model card advierte explicitamente de que la cuantizacion INT8 provoca deriva en la calibracion de las puntuaciones respecto a FP32, por lo que los umbrales operativos (`tau_fpr5`) deben recalibrarse sobre datos de validacion retenidos antes de desplegar en produccion.

## Capacidades

- Clasificacion de prompt injection en entradas de texto multilingues (en, de, fr, es, ar).
- Deteccion de intentos de manipulacion de instrucciones dirigidos a LLMs.
- Inferencia en CPU mediante ONNX Runtime, con variantes FP32 e INT8.
- Puntuacion de riesgo calibrable mediante umbrales (`tau_fpr5`) orientados a controlar la tasa de falsos positivos.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es un clasificador, no un modelo generativo.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de entrada en chatbots de atencion al cliente: el clasificador se situa antes del LLM para descartar o marcar mensajes que contengan intentos de prompt injection, con soporte para usuarios en espanol, ingles, aleman, frances y arabe.
- Guardrail en pipelines RAG: antes de recuperar documentos o construir el prompt aumentado, se evalua la consulta del usuario para bloquear instrucciones maliciosas que intenten exfiltrar contexto o alterar el comportamiento del sistema.
- Moderacion en plataformas multilingues: integrado como microservicio ONNX en 2 vCPU con latencias p50 de decenas de milisegundos (25,14 ms reportados para XLM-R INT8 en entradas cortas), permite evaluar cada mensaje en tiempo real sin GPU.
- Proteccion de agentes autonomos: como capa previa a la ejecucion de herramientas, se clasifica la instruccion del usuario para reducir el riesgo de que un atacante induzca llamadas no deseadas a funciones.
- Evaluacion de seguridad en CI/CD: los artefactos ONNX pueden incorporarse a suites de pruebas que verifiquen que las entradas de un conjunto adversarial se detectan antes de desplegar cambios en el prompt del sistema.
- Analisis forense de conversaciones: procesar historicos de chat para identificar intentos de inyeccion y generar metricas de incidentes por idioma.
- Despliegue en entornos con restricciones de hardware: al no requerir GPU y ofrecer variantes INT8 por debajo de 900 MB, es viable en contenedores pequenos o dispositivos edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos de tamano de artefacto y una latencia p50 de 25,14 ms para la variante `v2_xlmr_base` INT8 en entradas cortas sobre 2 vCPU. No se proporcionan metricas de precision, recall, F1 ni AUC para ninguna de las variantes.

## Requisitos de hardware

- VRAM: no aplica en despliegue CPU; en GPU, los modelos caben holgadamente en cualquier GPU con al menos 2 GB de memoria en FP32 y menos de 1 GB en INT8.
- GPU recomendadas: no se especifican; cualquier GPU consumer (RTX 3060 o superior) es suficiente, aunque el caso de uso principal es CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), servidores de inferencia compatibles con ONNX; no se documenta soporte para vLLM, llama.cpp ni Ollama porque no es un modelo generativo.
- Latencia y throughput: 25,14 ms p50 para XLM-R INT8 en entradas cortas sobre 2 vCPU; el resto de configuraciones no tiene datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EU-Guardrail-SLM (XLM-R / mDeBERTa) | ~278M por variante | No disponible | MIT | ONNX FP32/INT8 | Clasificador de prompt injection multilingue |
| Llama Guard (Meta) | 7B-8B | 4K-8K | Llama Community License | Safetensors, GGUF | Guardrail generativo, requiere mas recursos |
| Prompt Guard (Meta) | ~86M (mDeBERTa) | 512 | Llama Community License | Safetensors | Clasificador de inyeccion y jailbreak, principalmente ingles |
| ProtectAI deberta-v3-base-prompt-injection | ~184M | 512 | MIT/Apache segun version | Safetensors | Clasificador binario en ingles |

La comparativa detallada con metricas no esta disponible en la informacion proporcionada; los modelos citados se incluyen como referencia de categoria y sus datos deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Deriva de calibracion tras cuantizacion INT8: los umbrales `tau_fpr5` deben recalibrarse sobre datos de validacion retenidos antes de usar en produccion.
- No se publican metricas de rendimiento (precision, recall, F1, AUC) ni detalles del dataset `v2.1`, lo que impide evaluar su eficacia real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validacion por parte de la comunidad.
- Al ser un clasificador, no puede explicar sus decisiones ni generar respuestas; su utilidad depende del umbral configurado y de la calidad de la calibracion.
- Cobertura linguistica limitada a cinco idiomas; entradas en otros idiomas pueden producir puntuaciones poco fiables.
- Riesgo de falsos positivos y falsos negativos inherente a cualquier clasificador de seguridad; no debe usarse como unica capa de defensa.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documenta la longitud maxima de entrada soportada, lo que puede afectar a mensajes largos.

## Enlaces

- Hugging Face: https://huggingface.co/ahmadahmad123a123a/eu-guardrail-slm-onnx
- Repositorio de codigo y evaluacion: https://github.com/ahmad-alhalwany/eu-guardrail-slm
