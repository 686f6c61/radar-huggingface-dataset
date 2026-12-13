# Abdullah-Nazhat/Interactor

## Resumen

Interactor es un modelo publicado en Hugging Face por el autor independiente Abdullah-Nazhat. La model card lo presenta como una propuesta de investigación que replantea la arquitectura Transformer, sustituyendo el mecanismo de atención por una alternativa basada en activaciones sin parámetros que operan a lo ancho de todo el contexto ("context wide parameter free activation based alternative to attention"). Se trata, por tanto, de un experimento arquitectónico y no de un modelo de producción con documentación cerrada.

La información pública disponible es mínima: la model card se limita al título, una frase descriptiva y la mención de que el paper está "coming soon". No se detallan el número de parámetros, la longitud de contexto, los datos de entrenamiento, los idiomas soportados ni los resultados de evaluación. El repositorio registra cero descargas y un único "like" en el momento de la consulta, lo que sugiere una difusión muy limitada.

Por todo ello, esta ficha debe leerse como una descripción de la propuesta conceptual y del estado del artefacto, no como una evaluación de capacidades empíricas. Cualquier dato numérico de rendimiento, tamaño o contexto debe considerarse no disponible hasta que el autor publique el paper o artefactos adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer modificado con una alternativa a la atención basada en activaciones sin parámetros de ámbito de contexto (según la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

Según la model card, Interactor propone "repensar la arquitectura Transformer" mediante una alternativa al mecanismo de atención que describe como "context wide parameter free activation based". La formulación sugiere que el modelo sustituye total o parcialmente la atención por operaciones de activación que no introducen parámetros aprendidos y que operan sobre toda la ventana de contexto. No se especifica si se trata de un transformer híbrido, de una variante de atención lineal, de un esquema tipo SSM o de otra familia; la model card no aporta detalles de implementación.

No hay información pública sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones adicionales como decodificación especulativa. El autor indica que el paper está "coming soon", por lo que la descripción técnica completa aún no está disponible.

## Capacidades

- La model card no documenta capacidades funcionales concretas (generación de texto, razonamiento, código, matemáticas, visión, audio).
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se especifican capacidades multilingües ni idiomas cubiertos.
- No se menciona un modo de razonamiento explícito (etiquetas think) ni otras capacidades especiales.
- La única capacidad implícita es la de servir como artefacto de investigación para evaluar la alternativa a la atención propuesta por el autor.

## Casos de uso

- Investigación arquitectónica: el modelo puede emplearse como referencia para estudiar empíricamente el comportamiento de una alternativa a la atención basada en activaciones sin parámetros, comparándola con transformers estándar bajo el mismo presupuesto de cómputo.
- Reproducción de experimentos: dado que la licencia BSD-3-Clause permite uso y modificación, un grupo de investigación puede replicar los experimentos del autor cuando se publique el paper y contrastar resultados.
- Docencia y formación: sirve como ejemplo didáctico de propuestas alternativas al mecanismo de atención en cursos de arquitecturas de deep learning.
- Análisis de eficiencia: si la propuesta elimina parámetros en el bloque de atención, puede utilizarse para medir el impacto en memoria y latencia frente a atención estándar, siempre que se disponga de los pesos y del código.
- Base para extensiones: al ser un artefacto abierto, desarrolladores pueden partir de él para probar variantes de la idea en dominios concretos (por ejemplo, modelado de secuencias largas).
- Evaluación crítica de literatura: útil para investigadores que revisan propuestas recientes de alternativas a la atención y necesitan un caso de estudio con licencia permisiva.

En todos los casos, la viabilidad práctica depende de que el autor publique pesos, código y paper, que en el momento de la consulta no están disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el número de parámetros ni los formatos de pesos.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se documentan pesos en formatos compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos de referencia ni se han publicado comparaciones con arquitecturas alternativas a la atención (por ejemplo, variantes de atención lineal o modelos de estado recurrente). Sin datos de parámetros, contexto ni evaluación, no es posible establecer una comparación rigurosa.

## Limitaciones y advertencias

- Ausencia de documentación técnica: no hay paper, informe técnico ni detalles de entrenamiento publicados; el autor indica que el paper está "coming soon".
- Sin datos de evaluación: no se han publicado benchmarks, por lo que no puede afirmarse nada sobre la calidad de las salidas.
- Sin información sobre sesgos: al desconocerse los datos de entrenamiento, no es posible evaluar sesgos conocidos.
- Riesgo de alucinación: no evaluable sin pesos ni pruebas empíricas.
- Idiomas y contexto: no documentados; no debe asumirse cobertura multilingüe ni una ventana de contexto concreta.
- Licencia: BSD-3-Clause es permisiva y permite uso comercial, pero el usuario debe verificar que los artefactos publicados (pesos, código) estén efectivamente cubiertos por ella y que no existan dependencias de terceros con licencias incompatibles.
- Madurez: con cero descargas y un único "like", el modelo no cuenta con validación por parte de la comunidad; no es recomendable para producción.
- Estado del repositorio: la fecha de actualización es posterior a la de creación, pero no se documentan cambios; conviene revisar el repositorio antes de cualquier uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdullah-Nazhat/Interactor
- Paper: no disponible (anunciado como "coming soon" en la model card)
- Repositorio de código: no disponible
- Blog o demo: no disponible
