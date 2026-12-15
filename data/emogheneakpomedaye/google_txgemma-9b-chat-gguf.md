# EmogheneAkpomedaye/google_txgemma-9b-chat-GGUF

## Resumen

TxGemma-9b-chat es un modelo de lenguaje de 9.241 millones de parametros desarrollado por Google, especializado en dominios terapeuticos y de desarrollo de farmacos. Esta ficha corresponde a la version cuantizada en formato GGUF publicada por el usuario EmogheneAkpomedaye, que a su vez se basa en la cuantizacion original de bartowski sobre el modelo base google/txgemma-9b-chat. El modelo emplea una arquitectura transformer derivada de la familia Gemma y esta orientado a tareas de generacion de texto conversacional en ingles dentro del ambito biomedico y farmaceutico.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion (desde bf16 completo hasta Q3_K_S), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp y LM Studio, algo especialmente util para investigadores que necesitan desplegar un modelo especializado en farmacologia sin infraestructura de GPU de datacenter. El modelo no soporta system prompt y utiliza el formato de prompt de Gemma con etiquetas start_of_turn y end_of_turn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, Q3_K_XL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, Q3_K_S |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de la familia Gemma de Google, con 9.241 millones de parametros. La cuantizacion se realizo con llama.cpp release b4944 empleando la opcion imatrix con un dataset especifico de calibracion. El modelo base google/txgemma-9b-chat esta orientado a tareas de terapeutica y desarrollo de farmacos, segun las etiquetas de la model card.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card indica que el modelo no soporta system prompt y que el formato de prompt debe seguir la estructura de turnos de Gemma.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dominios de terapeutica y desarrollo de farmacos.
- Razonamiento y respuesta a preguntas dentro del ambito biomedico y farmaceutico.
- Soporte de conversaciones multi-turno mediante el formato de prompt de Gemma (start_of_turn y end_of_turn).
- Ejecucion local mediante llama.cpp, LM Studio y cualquier proyecto basado en llama.cpp.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se especifica soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Analisis de informacion farmacologica: el modelo puede procesar consultas sobre mecanismos de accion, interacciones y propiedades de compuestos, aprovechando su especializacion en desarrollo de farmacos para asistir a investigadores en la revision de literatura tecnica.
- Asistente de documentacion regulatoria: puede ayudar a redactar y revisar secciones de expedientes tecnicos en ingles, dado su entrenamiento orientado a terapeutica y su capacidad de generacion de texto estructurado.
- Exploracion de hipotesis terapeuticas: en entornos de investigacion, el modelo puede generar resumenes y comparativas de enfoques terapeuticos para apoyar la fase de ideacion, siempre con validacion humana.
- Despliegue en estaciones de trabajo de investigacion: gracias a las cuantizaciones Q4_K_M (5.76 GB) y Q5_K_M (6.65 GB), puede ejecutarse en GPU de consumo como una RTX 4090 o en Apple Silicon, permitiendo consultas locales sin enviar datos sensibles a la nube.
- Prototipado de pipelines de generacion de texto en llama.cpp: los desarrolladores pueden integrar el modelo en aplicaciones basadas en llama.cpp o LM Studio para pruebas de concepto en el dominio farmaceutico.
- Educacion y formacion en ciencias farmaceuticas: el modelo puede servir como herramienta de apoyo para generar explicaciones y resumenes en ingles sobre conceptos de desarrollo de farmacos, con supervision de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: bf16 completo requiere aproximadamente 18.49 GB; Q8_0 unos 9.83 GB; Q6_K_L unos 7.81 GB; Q5_K_M unos 6.65 GB; Q4_K_M unos 5.76 GB; Q3_K_S unos 4.34 GB.
- GPU recomendadas: para bf16 se requiere una GPU con al menos 24 GB de VRAM (A100, H100, RTX 3090/4090); para cuantizaciones Q4 y Q5 es suficiente una GPU de consumo con 8-12 GB de VRAM.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M (5.76 GB) o inferiores cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (release b4944 o superior), LM Studio, y cualquier proyecto basado en llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TxGemma-9b-chat (esta ficha) | 9.241 M | no disponible | no disponible | health-ai-developer-foundations | GGUF en Hugging Face |
| Modelos comparables de dominio biomedico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en ingles, su cobertura en otros idiomas es limitada.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion incorrecta o inventada, especialmente critico en el ambito farmaceutico y terapeutico, donde cualquier salida debe ser validada por profesionales.
- Limitaciones de contexto o idioma: solo soporta ingles y no se especifica la longitud de contexto; no soporta system prompt, lo que limita el control fino del comportamiento.
- Restricciones de licencia: la licencia health-ai-developer-foundations requiere aceptar los terminos de uso de Health AI Developer Foundations de Google y acceso restringido (gated) en Hugging Face; es necesario revisar las condiciones para uso comercial.
- Caveats para produccion: la cuantizacion introduce perdida de calidad respecto al modelo bf16 original; las cuantizaciones Q3 y Q4 pueden degradar el rendimiento en tareas especializadas; el repositorio tiene un tamano de 146.3 GB por incluir todas las variantes, por lo que conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/EmogheneAkpomedaye/google_txgemma-9b-chat-GGUF
- Modelo base: https://huggingface.co/google/txgemma-9b-chat
- Cuantizacion original de bartowski: https://huggingface.co/bartowski/google_txgemma-9b-chat-GGUF
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Release de llama.cpp b4944: https://github.com/ggerganov/llama.cpp/releases/tag/b4944
- LM Studio: https://lmstudio.ai/
- Dataset de calibracion imatrix: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
