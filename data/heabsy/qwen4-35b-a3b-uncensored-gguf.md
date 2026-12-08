# heabsy/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

heabsy/Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF de un modelo derivado de la familia Qwen4, publicada por el usuario heabsy. Se trata de una variante "uncensored" (abliterated) del modelo base heabsy/Qwen4-35B-A3B-Uncensored, es decir, un ajuste que elimina las capas de rechazo y moderación del modelo original. El repositorio incluye pesos cuantizados para su uso con llama.cpp y herramientas compatibles, junto con ficheros imatrix para cuantizaciones optimizadas.

El modelo se presenta como una arquitectura Mixture-of-Experts (MoE) con capacidades multimodales (pipeline image-text-to-text), razonamiento, tool calling y contexto largo. El nombre sugiere 35 mil millones de parámetros, aunque los datos reales de safetensors del repositorio indican 56.376.690.560 parámetros totales, una discrepancia que conviene tener en cuenta. El acceso está restringido (gated) y requiere aceptar las condiciones de la licencia heabsy-model-license.

La relevancia de esta ficha es limitada por la escasez de documentación técnica verificable: no se dispone de model card detallada, resultados de benchmarks ni especificaciones oficiales de entrenamiento. Los datos que se ofrecen a continuación proceden de los metadatos del repositorio y deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) segun tags; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre indica 35B-A3B |
| Parametros activos | 3B segun el sufijo "A3B" del nombre; no confirmado en documentacion |
| Longitud de contexto | no disponible (el tag "long-context" sugiere ventana extendida, sin cifra) |
| Tipos de cuantizacion | GGUF (multiples niveles, con ficheros imatrix); niveles concretos no disponibles |
| Idiomas soportados | en, multilingual |
| Licencia | heabsy-model-license (acceso restringido, gated) |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

Los metadatos indican una arquitectura MoE, coherente con el sufijo "A3B" (aproximadamente 3B de parámetros activos por token sobre un total nominal de 35B). No obstante, el recuento real de safetensors eleva el total a 56.376.690.560 parámetros, lo que contradice el nombre del modelo y sugiere que o bien el nombre es orientativo, o bien el recuento incluye componentes adicionales (por ejemplo, torre visual en un modelo multimodal). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

El calificativo "uncensored"/"abliterated" indica que se ha aplicado una técnica de eliminación de direcciones de rechazo en el espacio de activaciones, un procedimiento que modifica los pesos para suprimir comportamientos de negativa. No hay documentación pública sobre el método exacto, el grado de abliteración ni las evaluaciones de degradación asociadas. Tampoco se detalla la innovación técnica concreta más allá de las capacidades declaradas en los tags (reasoning, tool-calling, long-context, multimodal).

## Capacidades

- Generación de texto conversacional y multiturno.
- Razonamiento (tag "reasoning"); el modelo base podría emplear etiquetas think, aunque no se confirma en la información disponible.
- Tool calling / function calling (tag "tool-calling").
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidades de visión.
- Contexto largo (tag "long-context"), sin cifra concreta publicada.
- Multilingüe, con inglés como idioma principal declarado.
- Variante sin censura (abliterated): menor tendencia a rechazar peticiones.

## Casos de uso

- Investigación sobre alineación y seguridad: el carácter abliterated permite estudiar el comportamiento del modelo ante peticiones que un modelo alineado rechazaría, en entornos controlados de laboratorio.
- Evaluación de robustez de filtros: sirve como modelo adversario para probar sistemas de moderación y guardrails en pipelines de producción.
- Generación de código asistida: el soporte de tool calling permite integrarlo en asistentes de IDE o pipelines de CI/CD que invocan herramientas externas, siempre que se valide la salida.
- Procesamiento de documentos con imagen y texto: al ser multimodal, puede extraer información de capturas, diagramas o PDFs renderizados combinados con instrucciones textuales.
- Conversaciones de contexto largo: el tag long-context lo hace apto para resumir o razonar sobre documentos extensos, sujeto a verificar la ventana real.
- Despliegue local con llama.cpp: los GGUF con imatrix permiten ejecución en hardware de consumo o servidores sin GPU de datacenter, útil para prototipado y pruebas offline.
- Experimentación multilingüe: para tareas en inglés y otros idiomas, con cautela sobre la calidad fuera del inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Con ~56B parámetros totales, una cuantización Q4 requeriría del orden de 30-35 GB, y Q8 en torno a 60 GB; al ser MoE con ~3B activos, la velocidad de inferencia sería comparativamente alta para su tamaño.
- GPU recomendadas: no confirmadas; por tamaño, cabría esperar A100 40/80 GB, H100 o configuraciones multi-GPU para cuantizaciones altas.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizaciones bajas y offload parcial a RAM/CPU; no confirmado.
- Despliegue: llama.cpp (formato nativo), y potencialmente Ollama u otros frontends compatibles con GGUF; vLLM y TGI no se confirman para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de datos verificables de modelos comparables de la misma familia o categoría en la información proporcionada, ni de resultados que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La variante "uncensored"/"abliterated" elimina barreras de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado; no es apta para aplicaciones de cara al público sin guardrails externos.
- Riesgo elevado de alucinación: no hay evaluaciones publicadas que cuantifiquen su fiabilidad.
- Discrepancia entre el nombre (35B) y el recuento real de parámetros (56,4B); conviene verificar el tamaño efectivo antes de planificar despliegues.
- Documentación técnica muy escasa: sin model card detallada, sin datos de entrenamiento ni benchmarks; difícil de justificar en producción.
- Acceso restringido (gated): requiere aceptar la licencia heabsy-model-license, cuyos términos de uso comercial no están claramente detallados en la información disponible.
- Idiomas: el inglés es el principal; el rendimiento multilingüe no está verificado.
- Repositorio de gran tamaño (712,8 GB) con múltiples cuantizaciones; descarga y almacenamiento costosos.
- Fecha de creación futura en los metadatos (2026-12-05), lo que sugiere posible inconsistencia en los datos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored
