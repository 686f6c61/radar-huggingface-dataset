# compactintelligence-ai/Terminus-1-GGUF

## Resumen

Terminus 1 GGUF es la distribucion cuantizada del modelo Terminus 1, desarrollado por Compact Intelligence, un modelo de lenguaje compacto de 1.707.657.216 parametros (aproximadamente 1,7 mil millones) orientado a generacion de texto conversacional y multilingue. El modelo base cubre ingles y siete idiomas indios (hindi, bengali, tamil, telugu, marati, gujarati y canares), lo que lo situa en un nicho poco cubierto por los modelos compactos habituales, centrados casi exclusivamente en ingles y chino.

Esta version GGUF esta pensada para inferencia local en CPU y en dispositivos con memoria limitada. El repositorio ofrece tres cuantizaciones (Q4_0, Q4_K_M y Q8_0) con tamanos de entre 1,22 GB y 1,94 GB, y la variante Q4_K_M se presenta como la opcion por defecto para una aplicacion Android del propio autor. El modelo se distribuye bajo la Compact Open Model License v1.0, que permite uso comercial gratuito por debajo de un millon de dolares de facturacion anual consolidada.

La relevancia de esta ficha radica en que se trata de un modelo de muy reciente publicacion (diciembre de 2026), sin descargas ni valoraciones en el momento de la consulta, y con documentacion tecnica escasa: la model card del GGUF remite a la del modelo base para la evaluacion completa y no publica benchmarks de las variantes cuantizadas. Conviene tratarlo, por tanto, como un candidato a evaluar y no como un modelo con rendimiento verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no especifica transformer, MoE ni hibrida) |
| Parametros totales | 1.707.657.216 (aproximadamente 1,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 (GGUF) |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn |
| Licencia | Compact Open Model License v1.0 (etiqueta `other` en Hugging Face) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Datos adicionales: el repositorio ocupa 4,5 GB y la model card indica que la runtime compatible es Spark2_5 llama.cpp, build b10829, con la configuracion de modelo suministrada por el autor.

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo: no se especifica si es un transformer denso, un modelo con mezcla de expertos, una arquitectura hibrida o un diseno con atencion lineal. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card del GGUF unicamente describe el proceso de cuantizacion y remite a la model card del modelo base para los detalles de entrenamiento y evaluacion.

Lo unico verificable en cuanto a entrenamiento y validacion es que las tres variantes cuantizadas superaron comprobaciones nativas en CPU (smoke checks) que cubren respuestas multilingues, cierre de razonamiento y aritmetica. El autor indica explicitamente que no se han ejecutado benchmarks completos de capacidad sobre las versiones cuantizadas. Cualquier afirmacion sobre innovaciones tecnicas (decodificacion especulativa, atencion lineal, modo de razonamiento) queda fuera de la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y siete idiomas indios.
- Respuestas multilingues verificadas en las pruebas de humo del autor.
- Razonamiento con cierre de respuesta (reasoning closure) segun las comprobaciones declaradas.
- Aritmetica basica, validada en las pruebas de humo.
- Soporte de tool calling o function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento explicito: no disponible en la informacion.

## Casos de uso

- Asistente conversacional en dispositivos Android: la variante Q4_K_M (1,30 GB) es la opcion por defecto de la aplicacion del autor, lo que la hace adecuada para integracion en moviles con memoria limitada y sin conexion.
- Atencion al cliente en mercados del sur de Asia: el soporte nativo de hindi, bengali, tamil, telugu, marati, gujarati y canares permite desplegar un unico modelo para conversaciones multi-turno en varias lenguas regionales, en lugar de mantener un modelo por idioma.
- Procesamiento de texto en el borde (edge computing): con cuantizaciones de 1,22-1,94 GB, el modelo puede ejecutarse en CPU en portatiles y mini-PC sin GPU dedicada mediante llama.cpp.
- Traduccion y resumen entre ingles e idiomas indios: el modelo puede emplearse para tareas de transformacion de texto en entornos con recursos computacionales escasos, siempre que se valide la calidad con evaluacion propia.
- Prototipado rapido de aplicaciones de IA generativa: al ser un modelo pequeno y con licencia permisiva por debajo del umbral de facturacion, sirve para validar productos antes de escalar a modelos mayores.
- Filtrado y clasificacion de contenido en varios idiomas: la ventana de contexto no esta documentada, por lo que su uso en documentos largos requiere verificacion previa.
- Educacion y asistencia linguistica offline: la ejecucion local sin dependencia de API facilita su uso en entornos con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del GGUF indica que solo se ejecutaron pruebas de humo en CPU y remite a la model card del modelo base para la evaluacion en BF16, sin que se hayan facilitado esos numeros en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano de fichero, Q4_0 requiere aproximadamente 1,22 GB de memoria, Q4_K_M aproximadamente 1,30 GB y Q8_0 aproximadamente 1,94 GB, mas el overhead de la runtime y del contexto.
- GPU recomendadas: no disponibles en la informacion. El autor valida explicitamente la ejecucion en CPU nativa.
- Compatibilidad con GPU de consumo: previsiblemente si en tarjetas con 4 GB o mas de VRAM para las variantes Q4, aunque no esta confirmado por el autor.
- Opciones de despliegue: llama.cpp, concretamente la runtime Spark2_5 build b10829 indicada por el autor. Compatibilidad con vLLM, TGI u Ollama no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de tamano similar o de la misma categoria multilingue.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: el rendimiento real del modelo no esta verificado de forma independiente; las unicas pruebas son smoke checks del autor.
- Documentacion tecnica incompleta: se desconocen arquitectura, contexto maximo, datos de entrenamiento y proceso de alineacion.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano, agravado por la falta de evaluacion publicada.
- Cobertura idiomatica limitada a ingles y siete idiomas indios; no se declara soporte de castellano.
- Restriccion de licencia: el uso comercial es gratuito solo por debajo de 1 millon de dolares de facturacion anual consolidada; por encima se requiere contacto con el autor.
- Dependencia de una runtime concreta (llama.cpp Spark2_5 build b10829) y de la configuracion de modelo suministrada; otras versiones de llama.cpp podrian no ser compatibles.
- Modelo sin traccion en la comunidad en el momento de la consulta (0 descargas, 0 valoraciones), lo que reduce la probabilidad de soporte y correccion de errores por terceros.
- Longitud de contexto desconocida: no se recomienda su uso en tareas que requieran ventanas largas sin verificacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Modelo base: https://huggingface.co/compactintelligence-ai/Terminus-1
- Model card del modelo base (evaluacion): https://huggingface.co/compactintelligence-ai/Terminus-1#evaluation
- Blog de investigacion: https://compactintelligence.in/blog/terminus-1
- Contacto comercial: build@compactintelligence.in
