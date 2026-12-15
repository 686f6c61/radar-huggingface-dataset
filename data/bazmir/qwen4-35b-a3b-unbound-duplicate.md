# bazmir/Qwen4-35B-A3B-Unbound-Duplicate

## Resumen

Qwen4-35B-A3B-Unbound-Duplicate es una cuantización en formato GGUF para llama.cpp de Qwen4-35B-A3B-Unbound v1.4, un modelo MoE (Mixture of Experts) de 35B parámetros totales y 3B activos desarrollado por nokeep-labs a partir de Qwen4-35B-A3B. La variante Unbound elimina las restricciones de contenido del modelo original (abliterated/uncensored) y corrige problemas de la versión base: respuestas en idioma incorrecto, llamadas a herramientas inestables y falta de espacio para responder tras el razonamiento. El repositorio, publicado por el usuario bazmir, empaqueta los pesos en 13 cuantizaciones GGUF estándar (de IQ2_M a Q8_0) y variantes con tipos de gate/up emparejados para kernels fusionados.

El modelo está orientado a roleplay, escritura creativa, generación de código, tool calling y conversaciones multilingües, con soporte de entrada image-text-to-text según los metadatos del Hub. Su relevancia radica en ofrecer una alternativa sin censura de un MoE de 35B con solo 3B parámetros activos, lo que permite inferencia en hardware de consumo con cuantizaciones bajas (25-37 GB). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub); etiquetado como 35B-A3B |
| Parámetros activos | 3B (según nombre del modelo) |
| Longitud de contexto | 8K en el ejemplo de servidor; no se especifica máximo oficial |
| Tipos de cuantización | IQ2_M, RCO-IQ3_XXS, IQ3_XXS, RCO-IQ3_S, Q3_K_S, Q3_K_M, IQ3_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; variantes -Paired para gate/up |
| Idiomas soportados | Multilingüe (etiqueta), lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros por cuantización (principal + tabla de embeddings) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen4 con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La variante Unbound aplica una modificación de tipo abliterated para eliminar el rechazo de contenido, y la versión 1.4 corrige derivas de idioma, mejora la estabilidad de las llamadas a herramientas y reserva presupuesto de tokens para la respuesta tras el bloque de razonamiento. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

Las cuantizaciones GGUF se generan con imatrix y separan la tabla de embeddings en un segundo fichero (entre 11,52 y 21,76 GB según precisión), que puede mantenerse en RAM del sistema mediante la opción `per_layer_token_embd=CPU` de llama.cpp. Existen variantes -Paired que igualan la precisión de los tensores gate y up en capas expertas para runners con kernels fusionados que lo exigen.

## Capacidades

- Generación de texto, razonamiento con modo de pensamiento (etiquetas think) y escritura creativa.
- Generación de código y tareas de programación.
- Tool calling / function calling, con estabilidad mejorada en la versión 1.4.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües (etiqueta multilingual; idiomas concretos no disponibles).
- Entrada image-text-to-text según el pipeline declarado en el Hub.
- Roleplay y conversación sin restricciones de contenido (uncensored).
- Compatible con endpoints (etiqueta endpoints_compatible) y plantillas Jinja (`--jinja`).

## Casos de uso

- Roleplay y ficción interactiva: el modelo está afinado para conversación creativa sin censura y admite presets como el de SillyTavern incluido en el repositorio; su ventana de 8K permite mantener contexto de escena y personajes.
- Asistente de escritura creativa: generación de relatos, diálogos y borradores con control de longitud solicitada explícitamente, aprovechando el modo de pensamiento para planificar tramas.
- Generación de código en local: con 3B parámetros activos y cuantización Q4_K_M (37,31 GB) puede ejecutarse en estaciones de trabajo con GPU de 24-48 GB, integrándose en flujos de autocompletado o revisión de código.
- Agentes con tool calling: la versión 1.4 estabiliza las llamadas a herramientas, lo que permite construir agentes multi-paso que invocan APIs y funciones externas mediante plantillas Jinja en llama-server.
- Atención al cliente o chat multilingüe: el soporte multilingüe y la ventana de 8K permiten conversaciones multi-turno; la ausencia de censura requiere filtrado propio en producción.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite describir o extraer información de capturas y diagramas en flujos locales.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazo y comparar con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 25,52 GB (IQ2_M) y 59,99 GB (Q8_0) para los dos ficheros; Q4_K_M ocupa 37,31 GB (23,23 GB principal + 14,08 GB tabla de embeddings). La tabla puede residir en RAM del sistema con `per_layer_token_embd=CPU`, reduciendo la VRAM al tamaño del fichero principal (14,00-38,23 GB según cuantización).
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) solo con cuantizaciones bajas y tabla en CPU; RTX A6000 (48 GB) para Q4_K_M completo.
- Cabe en GPU de consumo: sí, con IQ2_M o IQ3_XXS (25-28 GB totales) usando tabla en RAM; en RTX 4090 de 24 GB es ajustado y requiere offload parcial.
- Opciones de despliegue: llama.cpp / llama-server (build compatible con Qwen4), con soporte de `--jinja` y plantillas de chat; GGUF también es utilizable en otros runners compatibles con llama.cpp.
- Latencia y throughput estimados: no disponibles; al ser MoE con 3B activos se espera throughput superior a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (nokeepai) |
| Qwen4-35B-A3B-Unbound-Duplicate (este) | 56,38B en metadatos / 3B activos | 8K en ejemplo | Apache 2.0 | Hugging Face (bazmir) |
| Qwen4-35B-A3B (stock) | 35B / 3B activos | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre este repositorio y el base de nokeepai es el empaquetado GGUF con 13 cuantizaciones y variantes -Paired; los pesos subyacentes son los mismos de la versión 1.4.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: puede generar contenido sensible o inapropiado; requiere moderación propia en aplicaciones de producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay evaluaciones publicadas que cuantifiquen su fiabilidad.
- La ventana de contexto del ejemplo es de 8K tokens; no se especifica un máximo oficial, por lo que contextos mayores no están garantizados.
- Idiomas soportados no detallados; la versión 1.4 corrige respuestas en idioma incorrecto, pero la cobertura multilingüe real no está documentada.
- El repositorio ocupa 618,6 GB y contiene 13 cuantizaciones más variantes -Paired; es necesario descargar solo la carpeta deseada.
- Las cuantizaciones IQ2/IQ3 pueden degradar la calidad; se recomienda Q4_K_M como mínimo para uso general.
- Algunos runners rechazan capas con gate/up de precisión mixta; en ese caso deben usarse las variantes -Paired.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las modificaciones de terceros deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bazmir/Qwen4-35B-A3B-Unbound-Duplicate
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Cuantizaciones GGUF de referencia: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF/tree/v1.4
- Documentación de cuantización: docs/QUANTIZATION.md (en el repositorio base)
- Guía de actualización: docs/UPGRADE.md (en el repositorio base)
- Preset SillyTavern: sillytavern_qwen4_unbound_v1_4.json (en el repositorio base)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
