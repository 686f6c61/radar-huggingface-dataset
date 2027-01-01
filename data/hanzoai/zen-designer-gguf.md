# hanzoai/zen-designer-gguf

## Resumen

Zen Designer 235B-A22B (GGUF) es la version cuantizada en formato GGUF del especialista vision-lenguaje de 235.000 millones de parametros (235B-A22B, con 22B activos) de la familia Zen LM, co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Esta distribuido en el repositorio `hanzoai/zen-designer-gguf`, que es un finetune derivado del checkpoint canonico `zenlm/zen-designer-gguf`, orientado a Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El modelo resuelve tareas de comprension visual, OCR, entendimiento de documentos y flujos de trabajo de diseno e interfaces, e incluye una variante "abliterated". Su publicacion como GGUF permite ejecucion local en entornos que no necesitan el checkpoint completo, aunque el tamano de pesos (mas de 235.000 millones de parametros) implica requisitos de memoria muy elevados.

Es relevante ahora porque combina licencia Apache-2.0, soporte multimodal (texto y vision) y ocho idiomas declarados (ingles, chino, japones, coreano, frances, aleman, espanol y portugues), lo que facilita su evaluacion e integracion en pipelines de agentes y aplicaciones de documentos y diseno sin restricciones de licencia propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal vision-lenguaje; detalles de bloques no disponibles |
| Parametros totales | 235.093.634.560 (~235B) |
| Parametros activos | ~22B (segun la denominacion 235B-A22B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; niveles concretos (Q4_K_M, Q8_0, etc.) no disponibles |
| Idiomas soportados | Ingles, chino, japones, coreano, frances, aleman, espanol, portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Zen Designer 235B-A22B emplea una arquitectura Mixture of Experts (MoE) con capacidades multimodales de vision y texto, etiquetada en la model card como `vision`, `multimodal`, `ocr` y `document-understanding`. El modelo tiene 235.093.634.560 parametros totales y la denominacion A22B indica unos 22.000 millones de parametros activos por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamano. La model card incluye la etiqueta `abliterated`, lo que indica que se ha aplicado una modificacion para eliminar mecanismos de rechazo de las capas de salida.

El checkpoint publicado es un finetune (relacion `base_model_relation: finetune`) del modelo base `zenlm/zen-designer-gguf` y forma parte de la edicion "Hanzo AI". No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni detalles sobre tecnicas de decodificacion especulativa o atencion. Existen variantes maxistrales mencionadas: Zen Designer 235B-A22B Instruct (generacion de diseno) y Zen Designer 235B-A22B Thinking (razonamiento de diseno con plantilla de razonamiento dedicada), pero sus caracteristicas tecnicas no se detallan en esta ficha.

## Capacidades

- Generacion de texto conversacional (`conversational`, pipeline `text-generation`).
- Comprension de imagenes y vision artificial (etiquetas `vision` y `multimodal`).
- OCR y extraccion de texto de imagenes y documentos (etiquetas `ocr` y `document-understanding`).
- Entendimiento de documentos y flujos de diseno de interfaces visuales, segun la descripcion de la model card.
- Multilingue en ocho idiomas: ingles, chino, japones, coreano, frances, aleman, espanol y portugues.
- Distribucion compatible con endpoints (`endpoints_compatible`), orientada a agentes y entorno empresarial de Hanzo Cloud.
- Comportamiento "abliterated", que modifica el rechazo de solicitudes (caveat importante en produccion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento ("thinking"): mencionado para la variante Thinking, no disponible para este GGUF.
- Capacidades de audio: no disponibles.

## Casos de uso

- Procesamiento de documentos y OCR en back office: extraccion de texto y estructura de facturas, contratos o formularios escaneados usando las capacidades de OCR y `document-understanding` del modelo.
- Revisiones de interfaz y diseno: analisis de capturas de pantalla y mockups para detectar problemas de diseño o consistencia en flujos de UI/UX.
- Asistentes de accesibilidad visual: descripcion de imagenes y generacion de texto alternativo en aplicaciones, gracias al soporte multimodal.
- Pipelines multimodales de atencion al cliente: respuestas a consultas que incluyen capturas o documentos de usuario en los ocho idiomas soportados.
- Extraccion de informacion de imagenes tecnicas: lectura de diagramas, etiquetas o capturas para alimentar bases de conocimiento o sistemas de agentes.
- Prototipado de descripciones de diseno: generacion de especificaciones textuales a partir de referencias visuales para equipos de producto.
- Procesos de traduccion entre los ocho idiomas cubiertos en contextos visuales o documentales.
- Evaluacion local de modelos multimodales: despliegue en entornos controlados con formato GGUF para pruebas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 235.093.634.560 parametros, el checkpoint completo en precision BF16/FP16 requeriria mas de 470 GB de memoria. El repositorio GGUF ocupa 143.3 GB, lo que sugiere cuantizaciones de baja precision; incluso una cuantizacion de ~4 bits requiere del orden de 120-140 GB de memoria (estimacion a partir del tamano del repo, no confirmada en la model card).
- GPU recomendadas: no disponibles de forma explicita; por tamano, se necesitarian configuraciones multi-GPU de clase center (H100, A100 de 80 GB en varios nodos o equivalentes).
- Cabe en GPU de consumo (RTX 4090, etc.): no, el tamano de pesos excede la memoria de cualquier GPU de consumo individual.
- Opciones de despliegue: el autor documenta el servidor `hanzo` (`hanzo model serve -m hanzoai/zen-designer-gguf --port 36900`) y la compatibilidad con endpoints. El formato GGUF es compatible con runtimes de inferencia GGUF como llama.cpp, si bien no se documentan configuraciones concretas ni niveles de cuantizacion disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Modelo "abliterated": la modificacion para reducir el rechazo de peticiones puede aumentar la probabilidad de respuestas inapropiadas o de incumplimiento de politicas; requiere filtrado adicional en produccion.
- Riesgo de alucinacion: la model card no documenta evaluaciones de fiabilidad ni de tasas de alucinacion; en extraccion de documentos y OCR conviene validar la salida.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos o conversaciones extensas sin verificar el limite real.
- Idiomas: aunque se declaran ocho idiomas, no se especifica la calidad relativa por idioma; los idiomas minoritarios dentro del conjunto pueden rendir peor.
- Licencia Apache-2.0: permite uso comercial con las obligaciones estandar de atribucion y NOTICE. No se documentan restricciones adicionales.
- Requisitos de hardware extremos: el tamano de 235B no es viable en equipos de consumo; cualquier despliegue serio requiere infraestructura multi-GPU de centro de datos.
- Distribucion condicionada: la model card la presenta como edicion para Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`; la compatibilidad con otros runtimes no se detalla.
- Descargas y likes nulos en el momento de la consulta: escasa evidencia de comunidad y de validacion independiente.
- Metadatos incompletos: no hay informacion sobre cuantizaciones concretas, datos de entrenamiento ni evaluaciones; conviene tratarlo con precaucion en decisiones de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanzoai/zen-designer-gguf
- Modelo base: https://huggingface.co/zenlm/zen-designer-gguf
- Variante Instruct: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Variante Thinking: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Coleccion Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Sitio de Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Script de instalacion de Hanzo: https://hanzo.sh
