# heabsy/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Qwen4-35B-A3B-Uncensored, publicada por el usuario heabsy. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros nominales (A3B indica aproximadamente 3.000 millones de parametros activos por token), derivado de la familia Qwen4 y sometido a un proceso de "abliteration" para eliminar la mayoria de los rechazos integrados del modelo original.

El modelo esta orientado a tareas de razonamiento, generacion de codigo, tool calling y conversaciones de contexto largo, con soporte multimodal de entrada (pipeline image-text-to-text). Su publicacion en GGUF con ficheros imatrix lo hace desplegable en llama.cpp y entornos de consumo, y su licencia propia (Heabsy Model License) permite uso personal y comercial con restricciones especificas.

La relevancia actual radica en que combina un MoE eficiente en inferencia con capacidades multimodales y de razonamiento, ofreciendo una alternativa abliterated para desarrolladores que necesitan un modelo sin filtros de rechazo en aplicaciones internas o de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, multimodal (image-text-to-text) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); denominacion comercial 35B |
| Parametros activos | ~3B (segun el sufijo A3B) |
| Longitud de contexto | no disponible (etiqueta long-context sin cifra concreta) |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | en, multilingual |
| Licencia | heabsy-model-license (other, con gating) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 56.376.690.560 parametros totales segun los metadatos del Hub, aunque se comercializa como 35B-A3B, lo que indica aproximadamente 3.000 millones de parametros activos por token. Esta configuracion reduce el coste computacional de inferencia respecto a un modelo denso de tamano equivalente. La pipeline declarada es image-text-to-text, lo que confirma capacidad multimodal de entrada con imagenes.

El modelo base es heabsy/Qwen4-35B-A3B-Uncensored, del que esta publicacion es una cuantizacion GGUF con imatrix. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El proceso de abliteration (eliminacion de direcciones de rechazo en los pesos) es la modificacion principal respecto al Qwen4 original, segun las etiquetas y la descripcion de la licencia. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multi-paso (etiqueta reasoning).
- Generacion y asistencia de codigo.
- Tool calling / function calling (etiqueta tool-calling).
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues (en y multilingual).
- Entrada multimodal image-text-to-text.
- Contexto largo (etiqueta long-context, sin cifra concreta).
- Modo de razonamiento con etiquetas think (segun la etiqueta reasoning).
- Rechazos integrados mayoritariamente eliminados (abliterated/uncensored).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana extendida y a su capacidad de tool calling para consultar sistemas internos (pedidos, tickets, CRM) sin rechazos innecesarios.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores, con la ventaja de un MoE de ~3B activos que reduce el coste por token.
- Agentes autonomos de investigacion: su modo de razonamiento y su capacidad multi-paso permiten encadenar busquedas, lectura de documentos y sintesis de resultados en flujos agenticos.
- Analisis de imagenes y documentos: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados y combinarla con texto para generar informes.
- Asistente de desarrollo interno sin filtros: en entornos corporativos controlados, la eliminacion de rechazos permite tratar temas sensibles de seguridad, analisis de malware o contenido legal sin bloqueos del modelo.
- Procesamiento de documentacion tecnica multilingue: con soporte multilingual y contexto largo, es adecuado para resumir y traducir manuales, contratos o documentacion extensa.
- Despliegue en entornos con recursos limitados: la cuantizacion GGUF con imatrix permite ejecutar el modelo en GPUs de consumo o incluso CPU, facilitando prototipado local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 56.376.690.560 parametros totales, las cuantizaciones GGUF de 4 bits rondarian los 28-32 GB, y las de 8 bits los 56-60 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano, GPUs de 48-80 GB (A100 80GB, H100) para cuantizaciones altas, y GPUs de 24-32 GB (RTX 4090, A6000) para cuantizaciones bajas.
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) con cuantizaciones de 4 bits o inferiores, aunque no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y por extension Ollama y otros runners compatibles con GGUF; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| heabsy/Qwen4-35B-A3B-Uncensored-GGUF | 56,4B totales / ~3B activos | no disponible | heabsy-model-license | GGUF en Hugging Face |
| Qwen4-35B-A3B (base original) | 35B nominales / ~3B activos | no disponible | no disponible | no disponible en la informacion |
| heabsy/Qwen4-35B-A3B-Uncensored (base) | 56,4B totales | no disponible | heabsy-model-license | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la mayoria de los rechazos, lo que aumenta el riesgo de generar contenido inapropiado o danino; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que lo midan.
- La licencia Heabsy Model License prohibe contenido sexual con menores, contenido intimo de personas reales sin consentimiento, actividades ilegales y ataques a sistemas sin autorizacion.
- La licencia no permite ofrecer el modelo como API alojada de pago ni listarlo en un router sin licencia separada de Heabsy.
- Requiere aceptar la licencia mediante gating en Hugging Face para acceder al modelo.
- El contexto largo esta etiquetado pero no se especifica la cifra exacta, lo que impide planificar despliegues con garantias.
- No hay informacion sobre sesgos conocidos ni sobre el rendimiento en idiomas distintos del ingles.
- El tamano del repositorio (718,6 GB) indica multiples cuantizaciones; hay que seleccionar el fichero adecuado segun el hardware.

## Enlaces

- Hugging Face: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored
- Licencia: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/LICENSE.md
