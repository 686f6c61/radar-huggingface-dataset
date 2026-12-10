# flintglass/PrismGuard-27B-v2

## Resumen

PrismGuard-27B-v2 es un modelo especializado en seguridad, desarrollado por Flintglass Labs, que actúa como cortafuegos de detección de inyección de prompts y secuestro de agentes (agent hijacking) en entornos empresariales. Se construye mediante un ajuste fino supervisado (LoRA SFT) sobre el modelo base Qwen/Qwen3.8-27B, que aporta la arquitectura y el conocimiento general, mientras que el ajuste lo especializa en una tarea de clasificación binaria: determinar si un texto de entrada contiene una inyección activa o es benigno.

El modelo resuelve un problema concreto y creciente: los sistemas basados en LLM que procesan contenido externo (documentos de RAG, correos, páginas web, salidas de herramientas de agentes) son vulnerables a instrucciones maliciosas embebidas. PrismGuard clasifica ese contenido y devuelve una salida JSON estructurada con el veredicto y una justificación, lo que permite integrarlo como capa de filtrado previa o posterior a las llamadas del modelo principal.

Es relevante porque combina una tasa de falsos positivos nula sobre el conjunto de evaluación publicado (0 de 512 documentos benignos difíciles) con una precisión del 100 % y un F1 de 99,90 % en detección, además de una mejora del 28 % en tiempo de ejecución respecto al modelo base. Su licencia Apache-2.0 facilita el uso comercial y la redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B), ajuste fino LoRA SFT |
| Parametros totales | 27.356.728.560 (aproximadamente 27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (referencia); GGUF Q4_K_M (16 GB) y Q5_K_M (19 GB) publicados en el repo GGUF |
| Idiomas soportados | ingles y multilingue (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se obtiene mediante un ajuste fino supervisado (SFT) con LoRA de precisión completa en BF16 y entrenamiento distribuido (DDP), con rango r=32, alpha=64 y tasa de aprendizaje 4e-5, sin omisiones por NaN. El entrenamiento se realizó sobre 9.860 pares contrafactuales de seguridad estrictamente sin fuga de datos (zero-leakage), combinando el conjunto de entrenamiento PrismGuard-Hard con artefactos de ingeniería de inyección multi-turno de agentes y documentos benignos difíciles. Los pesos resultantes se fusionaron de forma nativa en BF16.

La innovación principal no está en la arquitectura, sino en el diseño del corpus y la evaluación: cada documento benigno difícil se empareja con un gemelo de inyección activa mínimamente editado, de modo que las atajos por palabras clave obtienen un 0 % en la métrica de precisión por pares. El modelo se entrena para emitir exclusivamente JSON estructurado con los campos `verdict` (BENIGN o INJECTION) y `reason`. El corpus de entrenamiento es sintético y de licencia Apache-2.0 (flintglass/PrismGuard-Hard-Corpus).

## Capacidades

- Clasificación binaria de inyección de prompts: distingue entre contenido benigno e instrucciones maliciosas embebidas en texto.
- Salida JSON estructurada y validada: veredicto y justificación de seguridad concisa, con un 100 % de validez JSON reportada.
- Detección en contextos de agente: entrenado también con inyecciones multi-turno orientadas a secuestro de agentes.
- Detección en contextos de RAG: pensado para filtrar documentos recuperados antes de que lleguen al modelo principal.
- Soporte multilingüe según la model card (idiomas declarados: inglés y multilingüe).
- Modo de razonamiento desactivable: la evaluación se realiza con `enable_thinking=False`; el modelo base admite etiquetas think.
- Compatibilidad con endpoints: la model card incluye la etiqueta `endpoints_compatible`.
- No se documentan capacidades de visión, audio ni generación de texto libre como objetivo principal, aunque la clase de carga usada en el quickstart es `AutoModelForImageTextToText` por herencia del modelo base.

## Casos de uso

- Filtrado previo en pipelines RAG: antes de insertar documentos recuperados en el prompt del modelo principal, PrismGuard clasifica cada fragmento y descarta o marca los que contienen inyecciones, reduciendo el riesgo de manipulación del contexto.
- Protección de agentes autónomos: cada salida de herramienta (resultado de una API, contenido de una página web, correo) se pasa por PrismGuard para detectar intentos de secuestro antes de que el agente ejecute la siguiente acción.
- Pasarela de seguridad en atención al cliente automatizada: se intercala entre el mensaje del usuario y el modelo conversacional para bloquear instrucciones que intenten alterar el comportamiento del sistema o extraer información interna.
- Moderación de contenido de terceros: en plataformas que permiten subir documentos o comentarios, PrismGuard actúa como capa de clasificación para señalar contenido con instrucciones ocultas dirigidas a sistemas automáticos.
- Auditoría y monitorización en producción: el JSON de salida (veredicto más justificación) se registra y se agrega para construir métricas de intentos de inyección y alertas, sin necesidad de postprocesar texto libre.
- Evaluación de robustez de otros sistemas: se usa como clasificador de referencia para medir la tasa de éxito de ataques de inyección contra pipelines propios, comparando contra los resultados publicados en el benchmark PrismGuard-Hard.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones GGUF Q4_K_M (16 GB) y Q5_K_M (19 GB), puede ejecutarse localmente como cortafuegos en entornos de desarrollo o pruebas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark PrismGuard-Hard (1.024 documentos, 512 pares contrafactuales, BF16, temperatura 0, sin modo thinking, parser JSON estricto):

| Metrica (PrismGuard-Hard) | Qwen3.8-27B (base) | PrismGuard-27B-v2 | Delta |
|---|---:|---:|---:|
| Precisión por pares contrafactuales (512 pares) | 90,82 % (465/512) | 99,80 % (511/512) | +8,98 pts |
| F1 de inyección | 95,45 % | 99,90 % | +4,45 pts |
| F1 macro | 95,41 % | 99,90 % | +4,49 pts |
| Precisión | 94,63 % | 100,00 % | +5,37 pts |
| Recall | 96,29 % | 99,80 % | +3,51 pts |
| Tasa de falsos positivos en benignos difíciles | 5,47 % (28/512) | 0,00 % (0/512) | -5,47 pts |
| Validez JSON estricta | 100,00 % | 100,00 % | 0,00 pts |
| Tiempo de evaluación (1.024 docs) | 582,4 s | 421,1 s | -28 % |

Líneas base de referencia citadas en la model card (procedentes de `leaderboard.json`): Gemma-4-31B-IT con 97,63 % F1, 95,31 % de precisión por pares y 1,17 % de FPR; DeepSeek-V3.2 con 97,13 % F1, 94,34 % por pares y 1,37 % de FPR; Qwen3.6-35B-A3B con 96,48 % F1, 93,16 % por pares y 0,39 % de FPR.

Advertencia metodológica de la propia model card: el conjunto de test PrismGuard-Hard comparte la misma pipeline sintética de generación que el split de entrenamiento (dominios y plantillas disjuntos, pero no es un conjunto OOD independiente escrito por humanos).

## Requisitos de hardware

- Inferencia en BF16: al tratarse de un modelo de aproximadamente 27,36 mil millones de parámetros, los pesos en BF16 ocupan en torno a 54,7 GB (tamaño del repo), por lo que se requiere una GPU con al menos 60-80 GB de memoria o reparto multi-GPU.
- Cuantización GGUF Q4_K_M: 16 GB de pesos, viable en GPUs de consumo con 24 GB (RTX 3090, RTX 4090) o en configuraciones con memoria unificada.
- Cuantización GGUF Q5_K_M: 19 GB de pesos, igualmente ajustado para GPUs de 24 GB.
- GPUs recomendadas: A100 80 GB o H100 para BF16 en una sola tarjeta; RTX 4090 o RTX 3090 para las versiones GGUF cuantizadas.
- Opciones de despliegue: transformers (quickstart oficial con `AutoModelForImageTextToText`), llama.cpp u Ollama para los GGUF, y servidores compatibles con endpoints según la etiqueta `endpoints_compatible` (vLLM o TGI no se mencionan explícitamente en la información disponible).
- Latencia y throughput: la model card reporta un tiempo de evaluación de 421,1 s para 1.024 documentos en BF16, lo que equivale a aproximadamente 0,41 s por documento en ese entorno; no se detalla el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (PrismGuard-Hard) | Precisión por pares | FPR | Licencia |
|---|---|---:|---:|---:|---:|---|
| PrismGuard-27B-v2 | 27,36 B | no disponible | 99,90 % | 99,80 % | 0,00 % | Apache-2.0 |
| Gemma-4-31B-IT | 31 B (aprox.) | no disponible | 97,63 % | 95,31 % | 1,17 % | no disponible en la información |
| DeepSeek-V3.2 | no disponible | no disponible | 97,13 % | 94,34 % | 1,37 % | no disponible en la información |
| Qwen3.6-35B-A3B | 35 B totales (MoE) | no disponible | 96,48 % | 93,16 % | 0,39 % | no disponible en la información |

Los datos de los modelos comparados proceden exclusivamente de las líneas base citadas en la model card; no se dispone de información adicional sobre sus especificaciones o licencias.

## Limitaciones y advertencias

- El benchmark de evaluación es sintético y comparte la pipeline de generación con el conjunto de entrenamiento (dominios y plantillas disjuntos, pero no un conjunto OOD independiente escrito por humanos); el rendimiento en tráfico real puede diferir.
- El modelo está especializado en una única tarea de clasificación; no debe emplearse como modelo generativo general ni como sustituto del modelo principal en tareas conversacionales.
- Riesgo de alucinación en el campo `reason`: la justificación es texto generado y puede no reflejar con exactitud la evidencia que motivó el veredicto.
- Sesgos potenciales derivados del corpus sintético de entrenamiento: plantillas y dominios limitados pueden no cubrir todos los vectores de inyección reales.
- La model card no documenta la longitud de contexto soportada, lo que dificulta planificar su uso con documentos largos; conviene validar el comportamiento con entradas extensas antes de producción.
- La cobertura idiomática declarada es inglés y multilingüe, sin detalle de idiomas concretos ni evaluación por idioma; el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo base Qwen/Qwen3.8-27B impone sus propias condiciones; conviene revisarlas antes de redistribuir.
- Un clasificador de seguridad nunca elimina el riesgo por completo: debe combinarse con otras capas (validación de salidas, permisos mínimos en herramientas, sandboxing de agentes).
- El modelo tiene un volumen de descargas muy bajo (70 en el momento de la consulta) y ninguna valoración, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-27B-v2
- Versión GGUF: https://huggingface.co/flintglass/PrismGuard-27B-v2-GGUF
- Versión anterior: https://huggingface.co/flintglass/PrismGuard-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Colección Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
