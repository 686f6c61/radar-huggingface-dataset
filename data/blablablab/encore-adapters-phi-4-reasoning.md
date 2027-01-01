# Blablablab/EnCoRe-adapters-phi-4-reasoning

## Resumen

EnCoRe-adapters-phi-4-reasoning es un conjunto de adaptadores LoRA (formato PEFT) publicados por el usuario Blablablab y entrenados sobre el modelo base microsoft/Phi-4-reasoning. Su objetivo es adaptar un modelo de razonamiento ya existente a un escenario de code-switching, es decir, de alternancia de idiomas dentro de una misma conversacion o turno, en un conjunto de ocho idiomas: amharico (am), hindi (hi), indonesio (id), igbo (ig), malayo (ms), suajili (sw), yoruba (yo) e ingles (en). El repositorio se asocia al dataset Blablablab/EnCoRe y a la referencia arXiv:2604.15490.

La relevancia de este adaptador radica en que el code-switching es frecuente en usuarios reales de Asia y Africa, pero esta infrarepresentado en la mayoria de corpus de razonamiento. Un adaptador LoRA sobre Phi-4-reasoning permite incorporar esa capacidad sin reentrenar el modelo completo, con un peso de repositorio de 4,5 GB que corresponde a los tensores de los adaptadores y sus ficheros auxiliares.

El repo tiene problemas de reproducibilidad: registra 0 descargas y 0 likes, ha sido actualizado el 31 de diciembre de 2026 y el acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer denso; arquitectura base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (parametros del adaptador no publicados; modelo base microsoft/Phi-4-reasoning) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | am, hi, id, ig, ms, sw, yo, en |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA/PEFT) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo, sino un conjunto de adaptadores LoRA que se cargan sobre microsoft/Phi-4-reasoning mediante la libreria PEFT. Al no publicarse la composicion del adaptador (rank, modulos objetivo, alpha), no se puede determinar el incremento real de parametros ni de memoria. El modelo base Phi-4-reasoning es un modelo denso centrado en tareas de razonamiento, sin datos tecnicos detallados en la informacion proporcionada sobre su capa de atencion o su ventana de contexto.

Segun los metadatos, el entrenamiento se realizo sobre el dataset Blablablab/EnCoRe, orientado a code-switching multilingue, y se documenta en el paper arXiv:2604.15490. La informacion disponible no detalla el numero de tokens de entrenamiento, la mezcla de idiomas por ejemplo, ni si se aplico RLHF, DPO o tecnicas de destilacion de razonamiento. La observacion de "reasoning" en los tags sugiere que el adaptador conserva el modo de razonamiento del modelo base, pero no se confirma ni el formato de las etiquetas think ni su comportamiento tras la adaptacion.

## Capacidades

- Generacion de texto con razonamiento: el modelo base es de razonamiento y el adaptador se agrega sobre el sin modificar la interfaz de generacion.
- Code-switching multilingue en el conjunto am, hi, id, ig, ms, sw, yo y en, segun los tags y el dataset de entrenamiento.
- Procesamiento de conversaciones con alternancia de idioma dentro de un mismo turno o hilo.
- Integracion con el ecosistema PEFT: los adaptadores se pueden cargar, fusionar o servir con frameworks compatibles.
- Tool calling / function calling: no disponible; no se documenta en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no documentado de forma especifica para el adaptador; depende del modelo base.
- Vision y audio: no soportados segun los tags (solo text-generation).
- Etiquetas think: el modelo base es de razonamiento, pero la informacion disponible no describe el formato ni el comportamiento de dichas etiquetas tras el ajuste.

## Casos de uso

- Atencion al cliente en mercados multilingues con usuarios que mezclan hindi con ingles, malayo con ingles o suajili con ingles: el adaptador permite atender mensajes que alternan idiomas sin forzar una traduccion previa a un unico idioma.
- Moderacion de contenido en redes sociales de Asia y Africa: los comentarios reales mezclan idiomas y scripts; un modelo adaptado a code-switching puede clasificar y resumir mejor que uno entrenado solo en monolingue.
- Sistemas de soporte tecnico para usuarios bilingues: explicar pasos de resolucion en el idioma dominante del usuario y aceptar preguntas con terminos tecnicos en ingles insertados en la frase local.
- Generacion de respuestas de chat de bajo coste: al ser adaptadores LoRA servidos con vLLM o TGI, se puede compartir una unica instancia del modelo base y conmutar adaptadores para distintos mercados.
- Investigacion en NLP multilingue: reproducir el benchmark del paper sobre code-switching, comparar el efecto de LoRA frente a ajuste completo y medir el impacto en los idiomas de bajos recursos.
- Extraccion de informacion de conversaciones de comercio electronico en Indonesia, Malasia o India: normalizar mensajes mezclados en un resumen estructurado con campos como producto, cantidad e idioma.
- Evaluacion de razonamiento en contextos bilingues: probar si un modelo de razonamiento fuerte mantiene la coherencia de la cadena de razonamiento cuando el usuario cambia de idioma a mitad de la solicitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de evaluacion y la referencia al paper arXiv:2604.15490 no viene acompanada de cifras en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa, ya que no se publican ni el rank del LoRA ni el tamano exacto del adaptador. El repo ocupa 4,5 GB en disco, lo que incluye tensores y ficheros auxiliares.
- Memoria total: la inferencia requiere cargar el modelo base microsoft/Phi-4-reasoning mas los adaptadores. El modelo base no se detalla en la informacion proporcionada, por lo que no se puede estimar la VRAM resultante.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; depende del modelo base y de la cuantizacion aplicada, que no se documenta.
- Opciones de despliegue: PEFT y Transformers son el mecanismo natural de carga; no se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Acceso: el repositorio esta gated, por lo que hay que autenticarse con un token de Hugging Face antes de descargar los adaptadores.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Blablablab/EnCoRe-adapters-phi-4-reasoning | Adaptador LoRA sobre Phi-4-reasoning | No disponible | No disponible | am, hi, id, ig, ms, sw, yo, en | MIT | Gated, 0 descargas |
| microsoft/Phi-4-reasoning | Modelo base completo | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | Publico en HF |
| Adaptadores LoRA de ajuste multilingue genericos sobre modelos de razonamiento | Adaptador LoRA | No disponible | Depende del base | Variable | Variable | Publicos |

No se dispone de datos comparativos de rendimiento entre este adaptador y alternativas de code-switching, porque no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero un adaptador entrenado sobre un dataset de code-switching hereda la distribucion de pares de idioma del dataset Blablablab/EnCoRe y los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el comportamiento del modelo base en idiomas de bajos recursos no esta verificado.
- Limitaciones de contexto e idioma: el adaptador cubre ocho idiomas concretos; no hay evidencia de generalizacion a otros idiomas no incluidos en el dataset. La longitud de contexto efectiva no se documenta.
- Restricciones de licencia: el adaptador se publica con MIT, pero hay que comprobar la licencia del modelo base microsoft/Phi-4-reasoning antes de uso comercial, ya que puede imponer condiciones adicionales.
- Acceso restringido: el repositorio es gated; en produccion hay que gestionar credenciales de Hugging Face y la aceptacion de condiciones.
- Reproducibilidad: 0 descargas y 0 likes, actualizacion reciente y ausencia de resultados de evaluacion; no hay evidencia publica de calidad.
- Formato de razonamiento: si el modelo base utiliza etiquetas think, el adaptador puede alterar su formato o su estabilidad; conviene validar el comportamiento en el pipeline de generacion.
- Compatibilidad de despliegue: no se documenta soporte en motores de inferencia de alto rendimiento; usar PEFT directamente puede ser mas lento que un servidor optimizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Blablablab/EnCoRe-adapters-phi-4-reasoning
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Dataset: https://huggingface.co/datasets/Blablablab/EnCoRe
- Paper de referencia: https://arxiv.org/abs/2604.15490
