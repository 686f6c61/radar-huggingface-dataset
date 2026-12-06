# alibayram/magibu-melez-254m

## Resumen

Magibu Melez 254M es un modelo de generacion de texto de pequeno tamano (253,65 millones de parametros) desarrollado por el usuario alibayram y publicado en Hugging Face bajo acceso restringido. El modelo emplea una arquitectura hibrida basada en Mamba (concretamente etiquetada como mamba-3 en los metadatos), lo que lo situa en la familia de modelos de espacio de estados (SSM) en lugar de los transformers clasicos. Esta orientado a generacion de texto conversacional y declara soporte para turco (tr) e ingles (en).

El modelo se distribuye con licencia Gemma, lo que sugiere que puede derivar o reutilizar componentes del ecosistema Gemma de Google, aunque esta circunstancia no se detalla en la informacion disponible. Su tamano compacto lo hace candidato a despliegues en hardware modesto, pero la ausencia de benchmarks publicados y el escaso historial del repositorio (cero descargas y cero likes en el momento de la consulta) limitan seriamente cualquier evaluacion de su calidad real.

La relevancia de este modelo es principalmente experimental: representa un ejemplo de aplicacion de arquitecturas hibridas Mamba a modelos conversacionales de baja escala y a idiomas distintos del ingles, en este caso el turco. No obstante, la falta de documentacion tecnica en la informacion proporcionada impide confirmar detalles sobre el entrenamiento, los datos utilizados o el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida basada en Mamba (etiquetada como mamba-3 en los metadatos) |
| Parametros totales | 253.654.836 (~254M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como una arquitectura hibrida basada en Mamba, segun las etiquetas del repositorio (mamba, mamba-3, hybrid). Las arquitecturas Mamba son modelos de espacio de estados selectivos que sustituyen la atencion cuadratica de los transformers por recurrencias lineales, lo que en teoria reduce el coste computacional en secuencias largas. La etiqueta "hybrid" sugiere la combinacion de capas Mamba con algun componente de atencion, aunque la informacion proporcionada no detalla la composicion exacta de bloques ni la proporcion entre ambos tipos de capa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF, DPO o ajuste supervisado, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa. El repositorio incluye codigo personalizado (custom_code), lo que implica que la carga del modelo requiere confiar en la implementacion incluida en el propio repositorio y no en una arquitectura estandar de transformers.

## Capacidades

- Generacion de texto conversacional en turco e ingles, segun los idiomas declarados.
- Etiqueta de pipeline text-generation, orientada a completar y continuar texto.
- Soporte de conversacion multi-turno (tag conversational), aunque sin documentacion sobre el formato de chat esperado.
- Capacidad potencial de manejar secuencias largas de forma eficiente gracias a la arquitectura Mamba, si bien no se especifica la longitud de contexto real.
- No se ha confirmado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se ha confirmado capacidad de generacion de codigo ni de matematicas mas alla de lo que permita un modelo de 254M de parametros.

## Casos de uso

- Prototipado de asistentes conversacionales en turco: el modelo puede emplearse para validar flujos de dialogo en un idioma con menos recursos, aprovechando su tamano reducido para iterar rapidamente en local antes de escalar a modelos mayores.
- Experimentacion con arquitecturas Mamba: investigadores interesados en comparar el comportamiento de SSM hibridos frente a transformers pueden usar este modelo como banco de pruebas a pequena escala.
- Generacion de texto de bajo coste en entornos con recursos limitados: con 254M de parametros, es viable ejecutarlo en CPU o en GPUs de gama baja para tareas de completado simple.
- Educacion y demostraciones: util para explicar el funcionamiento de modelos de lenguaje pequenos y de arquitecturas no transformer en cursos o talleres.
- Generacion de texto auxiliar en ingles para tareas de relleno, resumenes cortos o sugerencias de redaccion, siempre con supervision humana.
- Investigacion sobre multilingueismo en modelos pequenos: permite estudiar como un modelo de baja escala distribuye capacidad entre turco e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB para los pesos (253M x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,5 GB para los pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,25 GB; en 4 bits, alrededor de 0,13 GB, aunque no se confirma que existan pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en GPUs integradas y en CPU.
- Despliegue: al requerir custom_code, la via natural es transformers con trust_remote_code habilitado; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, y la naturaleza Mamba puede limitar el soporte en algunos runners.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magibu Melez 254M | 253,65M | no disponible | Mamba hibrida | Gemma | Acceso restringido (gated) |
| Mamba-130M (referencia) | 130M | 2048 (tipico) | Mamba pura | Apache 2.0 | Publico |
| Mamba-370M (referencia) | 370M | 2048 (tipico) | Mamba pura | Apache 2.0 | Publico |
| SmolLM-135M | 135M | 2048 | Transformer | Apache 2.0 | Publico |

La comparacion se ofrece a titulo orientativo: los modelos Mamba de referencia y SmolLM son propuestas publicas y documentadas, mientras que Magibu Melez carece de benchmarks que permitan una comparacion de rendimiento rigurosa. No se dispone de datos para comparar calidad, y la licencia Gemma impone condiciones adicionales frente a las licencias permisivas de las alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para su uso y distribucion.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion que deben revisarse antes de cualquier despliegue en produccion.
- Riesgo elevado de alucinacion y de respuestas incoherentes por el reducido tamano (254M de parametros) y la falta de documentacion sobre el ajuste.
- Cobertura limitada a turco e ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Dependencia de custom_code: la carga exige ejecutar codigo del repositorio con trust_remote_code, lo que implica un riesgo de seguridad y de mantenimiento.
- Repositorio sin traccion (cero descargas, cero likes): no hay evidencia de uso comunitario ni de validacion externa.
- No se han documentado sesgos especificos, pero un modelo entrenado con datos no descritos puede reproducir sesgos de sus fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/alibayram/magibu-melez-254m
