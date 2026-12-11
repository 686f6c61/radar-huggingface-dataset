# distributedcognition/inkling-abliterated

## Resumen

inkling-abliterated es una variante "abliterated" (sin censura, con las direcciones de rechazo eliminadas del espacio de activaciones) del modelo base thinkingmachines/Inkling, publicada por el usuario distributedcognition en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) multimodal de gran escala, con 552.845.034.562 parametros totales segun los pesos en safetensors, y un repositorio de 1.094,1 GB, lo que lo situa en la categoria de modelos frontier open weight.

El modelo resuelve el problema de los filtros de rechazo en modelos alineados: la tecnica de abliteration identifica y elimina las direcciones de activacion asociadas a la negativa a responder, de modo que el modelo deja de eludir ciertas peticiones. Esto resulta relevante para investigacion sobre alineacion, evaluacion de robustez y estudios de seguridad, aunque conlleva riesgos evidentes de uso indebido.

La ficha se basa unicamente en los metadatos disponibles del repositorio: no se han publicado detalles de arquitectura interna, composicion del dataset de entrenamiento, benchmarks ni idiomas soportados. El acceso esta restringido (gated) y requiere aceptar las condiciones en Hugging Face. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (etiqueta inkling_mm_model); detalles internos no disponibles |
| Parametros totales | 552.845.034.562 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (etiqueta); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) multimodal, segun las etiquetas del repositorio (moe, multimodal, inkling_mm_model). No se dispone de informacion sobre el numero de expertos, el enrutador, la dimension oculta, el numero de capas ni la ventana de contexto. Tampoco se documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion principal de esta variante es la abliteration: una modificacion post-entrenamiento que elimina las direcciones de activacion responsables del rechazo, aplicada sobre los pesos del modelo base thinkingmachines/Inkling. No se especifica la metodologia exacta (calculo de direcciones con pares de prompts, capas intervenidas, magnitud de la proyeccion) ni si se preservaron las capacidades multimodales tras la intervencion.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Inkling.
- Procesamiento multimodal, segun la etiqueta inkling_mm_model (modalidades concretas no disponibles).
- Respuestas sin filtros de rechazo en dominios que el modelo base eludiria, como consecuencia de la abliteration.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar las respuestas del modelo abliterated con las del base para caracterizar que comportamientos dependen de las direcciones de rechazo y como afecta la intervencion a la utilidad general.
- Evaluacion de robustez de filtros: usar el modelo como adversario controlado para probar clasificadores de contenido y sistemas de moderacion en pipelines de produccion.
- Analisis de sesgos y toxicidad: generar respuestas en dominios sensibles para auditar sesgos del modelo base sin la capa de rechazo que enmascara las distribuciones subyacentes.
- Estudio de mecanicistica interpretability: analizar el espacio de activaciones antes y despues de la abliteration para localizar circuitos asociados a la negativa y a la factualidad.
- Red teaming de aplicaciones: simular un usuario malicioso con un modelo sin restricciones para identificar puntos debiles en sistemas de defensa y en el filtrado de salidas.
- Investigacion multimodal comparativa: evaluar si la eliminacion de direcciones de rechazo afecta a la calidad de las respuestas sobre imagenes frente al modelo base, cuando la modalidad visual este disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 8-bit: aproximadamente 553 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere multiples aceleradores.
- En BF16/FP16 los pesos ocuparian del orden de 1,1 TB, en linea con el tamano del repositorio (1.094,1 GB).
- GPU recomendadas: nodos multi-GPU con H100 80 GB, A100 80 GB o equivalentes; el numero exacto de GPUs depende de la estrategia de paralelismo (tensor, pipeline, expert) y de la cuantizacion.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU profesional.
- Opciones de despliegue: vLLM, TGI o SGLang con soporte MoE y paralelismo multi-nodo; llama.cpp y Ollama no son viables a esta escala sin cuantizaciones agresivas no publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| inkling-abliterated | 552,8 B (MoE) | no disponible | Apache 2.0 | Gated | Variante sin censura de Inkling |
| thinkingmachines/Inkling (base) | no disponible | no disponible | Apache 2.0 | no disponible | Modelo original con alineacion estandar |
| Alternativas frontier open weight | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o inseguro sin las salvaguardas del modelo base.
- Riesgo elevado de alucinacion y de afirmaciones no verificadas, especialmente en dominios donde el rechazo actuaba como senal de incertidumbre.
- No se documentan sesgos conocidos ni evaluaciones de seguridad especificas para esta variante.
- Idiomas soportados y calidad por idioma: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el uso responsable recae en el desplegador; conviene verificar las condiciones del modelo base y las politicas de Hugging Face.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- El repositorio tiene 1.094,1 GB, lo que exige infraestructura de almacenamiento y ancho de banda considerables.
- Solo 1 descarga y 2 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No se especifica si las capacidades multimodales se preservan intactas tras la intervencion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/distributedcognition/inkling-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling
- Paper referenciado en las etiquetas (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
