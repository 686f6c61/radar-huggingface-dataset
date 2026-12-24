# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP

## Resumen

Qwen3.8-27B-Abliterated-MTP es un derivado comunitario no oficial de Qwen/Qwen3.8-27B, publicado por GCSA-AiLab. El modelo base es un language model denso de 27.000 millones de parametros con arquitectura hibrida que combina capas Gated DeltaNet con capas de atencion con compuerta, y que incorpora comprension nativa de imagen y video. La variante "Abliterated" aplica una modificacion experimental del comportamiento de rechazo (abliteration), y el sufijo "MTP" indica soporte de multi-token prediction, orientado a decodificacion especulativa.

El repositorio es un archivo publico que agrupa cinco versiones cuantizadas del mismo modelo (BF16, INT8, INT4, FP8 y FP4) en un unico espacio de 139,1 GB, con subcarpetas independientes para evitar descargar la coleccion completa. La relevancia actual radica en que ofrece una ventana de contexto nativa de 262.144 tokens, ampliable a 1.000.000 con YaRN, junto con capacidades multimodales y de tool calling, todo bajo licencia Apache 2.0.

Es importante senalar que se trata de un derivado de terceros sin validacion oficial de Qwen, con cero descargas y cero likes en el momento de la consulta, lo que implica un nivel de madurez y soporte muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 64 capas, grupos de 3 capas Gated DeltaNet y 1 capa de atencion con compuerta; soporte de multi-token prediction (MTP) |
| Parametros totales | 27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | BF16, INT8, INT4, FP8, FP4 (via compressed-tensors) |
| Idiomas soportados | Multilingue (sin listado explicito de idiomas en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura densa de Qwen3.5 y la extiende con comprension nativa de imagen y video. El bloque de 64 capas se organiza en grupos de cuatro: tres capas Gated DeltaNet seguidas de una capa de atencion con compuerta. Este diseno hibrido busca reducir el coste computacional del mecanismo de atencion clasico en contextos muy largos manteniendo capacidad de modelado. Ademas, incorpora multi-token prediction (MTP), una tecnica que permite predecir varios tokens por paso y que se emplea para decodificacion especulativa, acelerando la generacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se documenta el procedimiento exacto de abliteration aplicado por GCSA-AiLab ni el metodo de cuantizacion empleado en cada variante. La model card indica que las modificaciones experimentales del comportamiento de rechazo pueden alterar las salvaguardas del modelo.

## Capacidades

- Generacion de texto, razonamiento y codigo, con profundidad de razonamiento ajustable por peticion.
- Comprension nativa de imagen y video (pipeline image-text-to-text): lectura de diagramas tecnicos, documentos y respuesta a preguntas sobre videos.
- Soporte de tool calling y function calling, con peticiones de llamada a herramientas como salida.
- Razonamiento multi-paso y planificacion de tareas, con revision de los siguientes pasos a partir de los resultados de herramientas.
- Capacidades multilingues (el listado concreto de idiomas no esta disponible).
- Decodificacion especulativa mediante multi-token prediction (MTP).
- Cuantizacion en cinco precisiones (BF16, INT8, INT4, FP8, FP4) para ajustarse a distintos presupuestos de memoria.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens nativos, ampliables a un millon con YaRN, lo que permite mantener el historial completo de una incidencia sin truncar.
- Analisis de documentacion tecnica y diagramas: su capacidad de vision permite extraer informacion de planos, esquemas y documentos escaneados, y responder preguntas sobre ellos en un unico flujo.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, escribir tests o invocar herramientas de compilacion y despliegue.
- Agentes autonomos multi-paso: el modelo planifica y revisa sus siguientes pasos segun los resultados de herramientas, adecuado para tareas de investigacion o automatizacion con varios saltos.
- Analisis de video para soporte o formacion: puede responder preguntas sobre el contenido de videos, util para revision de grabaciones de producto o material formativo.
- Despliegue en entornos con memoria limitada: las variantes INT4 y FP4 permiten ejecutar el modelo en GPU de consumo, manteniendo capacidades multimodales para prototipado local.
- Inferencia acelerada en servidor: la combinacion de MTP y las variantes FP8/INT8 reduce la latencia en despliegues con vLLM, util para servicios de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): BF16 en torno a 54 GB, INT8/FP8 en torno a 27 GB, INT4/FP4 en torno a 14-16 GB. Son estimaciones basadas en el tamano de 27B, no datos publicados.
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB, L40S o H100 para FP8/INT8; RTX 4090 (24 GB) o similar para INT4/FP4.
- Cabe en GPU de consumo en las variantes INT4 y FP4, con margen ajustado en tarjetas de 24 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM (etiqueta explicita en el repo), y previsiblemente llama.cpp/Ollama para las variantes GGUF si se generan, aunque no se documenta su disponibilidad.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa via MTP deberia mejorar el throughput respecto a la decodificacion estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP (este) | 27B denso | 262.144 (1M con YaRN) | Si (imagen y video) | Apache 2.0 | Derivado comunitario, 0 descargas |
| Qwen/Qwen3.8-27B (base oficial) | 27B denso | 262.144 (1M con YaRN) | Si (imagen y video) | Apache 2.0 | Oficial, mantenido por Qwen |
| Qwen3.5-27B (generacion anterior) | 27B denso | No disponible | No disponible | Apache 2.0 | Oficial |

La comparativa se limita al propio linaje Qwen porque no hay datos de rendimiento publicados para este derivado ni modelos de terceros equivalentes documentados en la informacion disponible. Frente al modelo base oficial, la diferencia principal es la abliteration y el empaquetado en cinco precisiones, a costa de perder el respaldo oficial y las garantias de seguridad del original.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo hereda los sesgos del base Qwen3.8-27B, que no se documentan.
- Riesgo de alucinacion: presente como en cualquier LLM; no hay evaluaciones publicadas que lo cuantifiquen.
- La abliteration modifica el comportamiento de rechazo y puede alterar las salvaguardas de seguridad; la propia model card advierte de validar las salidas y las medidas de seguridad antes de usarlo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso de la model card remite a los terminos upstream y a la legislacion aplicable; al ser un derivado no oficial, la responsabilidad de cumplimiento recae en el usuario.
- Limitaciones de contexto e idioma: el contexto efectivo depende de los archivos, el runtime y la memoria disponibles; el listado concreto de idiomas no esta documentado.
- Madurez del proyecto: cero descargas y cero likes, sin validacion oficial de Qwen, lo que desaconseja su uso en produccion sin una evaluacion propia exhaustiva.
- El repositorio es un archivo de 139,1 GB con cinco variantes; es necesario seleccionar una subcarpeta concreta para evitar descargas innecesarias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP
- Variante INT4: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT4
- Variante INT8: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-INT8
- Variante FP4: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP4
- Variante FP8: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-FP8
- Variante BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-BF16
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Documentacion tecnica (ingles): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md
- Documentacion tecnica (chino simplificado): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-zh-CN.md
- Guia de uso (ingles): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/en.md
