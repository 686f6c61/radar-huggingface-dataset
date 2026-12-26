# asoba/nehanda-v4-research

## Resumen

Nehanda v4 Research (`asoba/nehanda-v4-research`) es un adaptador LoRA para PEFT publicado por el usuario `asoba` sobre el modelo base `asoba/nehanda-v4.2-27b`. Su propósito declarado, según las etiquetas del repositorio, es especializar el modelo base en tareas de investigación profunda (*deep-research*), uso de herramientas (*tool-use*) y flujos agénticos con contexto largo.

El adaptador se distribuye en formato safetensors con un tamaño de repositorio de 0,7 GB, lo que es coherente con un LoRA de rango moderado sobre un modelo de 27 000 millones de parámetros. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo, e incluye la etiqueta `vllm`, lo que indica compatibilidad prevista con el servidor de inferencia vLLM.

Por el momento el repositorio no registra descargas ni valoraciones, no declara licencia ni idiomas soportados, y no publica datos de entrenamiento ni resultados de evaluación. La ficha se limita, por tanto, a lo verificable en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base asoba/nehanda-v4.2-27b; arquitectura del modelo base no disponible |
| Parametros totales | No disponible para el adaptador; el modelo base es de 27B según su identificador |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (etiqueta "long-context" sin cifra asociada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato LoRA/PEFT) |
| Tamano del repositorio | 0,7 GB |
| Modelo base | asoba/nehanda-v4.2-27b |
| Libreria | peft |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA gestionado con la librería PEFT, pensado para aplicarse sobre `asoba/nehanda-v4.2-27b`. La arquitectura interna del modelo base no se detalla en la información disponible, más allá de su escala (27B) y de las etiquetas que apuntan a un modelo de generación de texto conversacional orientado a agentes.

No se han publicado detalles sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del corpus, la aplicación de RLHF o DPO, ni la configuración del LoRA (rango, alpha, módulos objetivo). Las etiquetas `agentic`, `deep-research`, `tool-use` y `long-context` sugieren que el ajuste busca mejorar la planificación multi-paso, la invocación de herramientas y el manejo de ventanas extensas, pero no hay documentación que cuantifique estas capacidades.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Uso de herramientas y llamadas a funciones (*tool-use*), según las etiquetas del repositorio.
- Flujos agénticos y razonamiento multi-paso (*agentic*).
- Investigación profunda (*deep-research*), presumiblemente mediante búsqueda iterativa y síntesis.
- Contexto largo (*long-context*), sin cifra publicada.
- Compatibilidad declarada con vLLM.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Investigación automatizada: el adaptador está etiquetado como `deep-research`, por lo que podría usarse para descomponer una pregunta en subconsultas, invocar herramientas de búsqueda y sintetizar una respuesta con citas.
- Agentes con uso de herramientas: la etiqueta `tool-use` sugiere integración en bucles agénticos que llaman a APIs externas (calendario, bases de datos, buscadores) y encadenan resultados.
- Asistentes de análisis multi-paso: tareas que requieren planificación y verificación intermedia, aprovechando el soporte agéntico declarado.
- Procesamiento de documentos extensos: la etiqueta `long-context` apunta a resúmenes y preguntas sobre contratos, informes o artículos largos, siempre que se confirme la ventana real del modelo base.
- Despliegue en servidores de inferencia: la etiqueta `vllm` indica que el adaptador puede cargarse en vLLM para servir peticiones concurrentes en producción.
- Experimentación en PEFT: al ser un LoRA de 0,7 GB sobre un base de 27B, es útil para evaluar técnicas de ajuste eficiente en entornos con VRAM limitada, aplicando y descargando el adaptador sobre el modelo base cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,7 GB en disco, pero la inferencia requiere cargar el modelo base de 27B.
- VRAM estimada para el modelo base en FP16/BF16: del orden de 54 GB solo para pesos, más memoria para KV cache; en cuantización de 8 bits, aproximadamente 27 GB, y en 4 bits, alrededor de 14-16 GB (estimaciones genéricas para 27B, no verificadas para este modelo).
- GPU recomendadas: A100 80 GB, H100 80 GB o dos GPU de 24 GB en paralelo para FP16; RTX 4090 (24 GB) viable con cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM (etiqueta explícita), PEFT con Transformers; llama.cpp u Ollama solo si el modelo base dispone de conversiones GGUF, dato no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han identificado en la información proporcionada modelos comparables con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatización de descargas en CI/CD.
- Sin datos de entrenamiento ni evaluación: no hay evidencia pública de la calidad del ajuste ni de posibles regresiones frente al modelo base.
- Riesgo de alucinación no cuantificado, habitual en tareas de investigación profunda con uso de herramientas.
- Idiomas soportados no disponibles; el rendimiento en castellano es desconocido.
- La longitud de contexto real no está confirmada; la etiqueta `long-context` no especifica tokens.
- Repositorio con 0 descargas y 0 valoraciones: modelo sin validación comunitaria.
- El adaptador requiere el modelo base exacto `asoba/nehanda-v4.2-27b`; usar otro base puede degradar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/asoba/nehanda-v4-research
- Modelo base: https://huggingface.co/asoba/nehanda-v4.2-27b
