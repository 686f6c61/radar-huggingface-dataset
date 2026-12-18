# CMSManhattan/JiRackTernaryPrecision-36B

## Resumen

JiRackTernaryPrecision-36B es un modelo de generacion de texto de 35.783.775.232 parametros (aproximadamente 35,8B) publicado por el usuario CMSManhattan en Hugging Face. Se presenta como una variante cuantizada en precision ternaria (1,58 bits) del modelo base CMSManhattan/JiRackUltra_32b, con pesos distribuidos en formato GGUF y safetensors y etiquetado para su uso con llama.cpp. La model card lo orienta a generacion de texto, conversacion, codigo, function calling, uso de herramientas, agentes y robotica.

El modelo resulta relevante por su enfoque de cuantizacion extrema (ternaria, 1,58 bits), una linea de trabajo inspirada en BitNet que busca reducir de forma drastica el coste de memoria y computo en inferencia manteniendo un numero elevado de parametros. El repositorio ocupa 158,4 GB y el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es "jirack-proprietary" (etiqueta `license:other`), lo que condiciona su uso comercial.

La informacion publica disponible es escasa: no se detallan idiomas soportados, datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha marca explicitamente como "no disponible" todo aquello que no consta en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen2`, lo que sugiere una arquitectura de tipo transformer basada en Qwen2; no confirmado en la informacion) |
| Parametros totales | 35.783.775.232 (aproximadamente 35,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (1,58 bits) segun las etiquetas; pesos en GGUF y safetensors |
| Idiomas soportados | no disponible (la etiqueta `en` aparece en los tags del Hub) |
| Licencia | jirack-proprietary (`license:other`) |
| Formato de pesos | GGUF y safetensors |
| Modelo base | CMSManhattan/JiRackUltra_32b |
| Tamano del repositorio | 158,4 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Los metadatos del Hub incluyen la etiqueta `qwen2`, lo que apunta a una arquitectura transformer de la familia Qwen2 como base estructural, aunque la model card no proporciona una descripcion tecnica detallada. El modelo se deriva de CMSManhattan/JiRackUltra_32b mediante un proceso de cuantizacion a precision ternaria (1,58 bits), una tecnica asociada a la familia BitNet que representa los pesos con valores ternarios y reduce el ancho de bit efectivo por parametro.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones concretas de inferencia (decodificacion especulativa, atencion lineal, kernels especificos). Tampoco se documenta si la cuantizacion ternaria se aplico mediante entrenamiento cuantizacion-consciente (QAT) o como post-entrenamiento. Todos estos puntos deben considerarse "no disponibles" a partir de la informacion publicada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Generacion y asistencia en codigo (tag `coding`).
- Function calling y tool use (tags `function-calling`, `tool-use`).
- Soporte para flujos de agentes (tag `agents`).
- Aplicaciones orientadas a robotica (tag `robotics`).
- Compatibilidad declarada con llama.cpp (tag `llama.cpp`) y con endpoints compatibles (`endpoints_compatible`).
- Capacidades multilingues: no disponible; la unica referencia a idioma es la etiqueta `en`.
- Modo de razonamiento extendido (etiquetas think), vision o audio: no disponible.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede gestionar dialogos multi-turno en despliegues locales con llama.cpp, aprovechando la cuantizacion ternaria para reducir el consumo de memoria frente a un modelo de 35,8B en precision completa.
- Agente con uso de herramientas: gracias a las etiquetas de function calling y tool use, puede integrarse en pipelines donde el modelo decide que funcion invocar y con que argumentos, por ejemplo en automatizacion de tareas internas.
- Asistencia en programacion: puede emplearse como copiloto de codigo en entornos de desarrollo, generando fragmentos y explicaciones, siempre que la licencia propietaria lo permita en el contexto de uso previsto.
- Automatizacion de flujos multi-paso: el tag `agents` sugiere su uso en cadenas de razonamiento con varias llamadas a herramientas, adecuado para orquestacion de tareas administrativas o de extraccion de datos.
- Robotica y control de alto nivel: el tag `robotics` indica un posible uso en generacion de instrucciones o planes para sistemas roboticos, aunque no se documentan interfaces ni resultados concretos.
- Evaluacion de tecnicas de cuantizacion ternaria: investigadores interesados en BitNet y precision 1,58 bits pueden usar el modelo como caso de estudio para medir el impacto de la cuantizacion extrema en tareas de codigo y tool calling.
- Despliegue en entornos con memoria limitada: la combinacion de GGUF y cuantizacion ternaria facilita probar un modelo de ~35,8B en hardware donde un modelo equivalente en FP16 no cabria, sujeto a las restricciones de acceso y licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia teorica, un modelo de 35,8B en precision ternaria (1,58 bits) requeriria del orden de 7-8 GB solo para pesos, mas overhead de KV cache y runtime; esta cifra es una estimacion orientativa y no un dato publicado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; la etiqueta `llama.cpp` sugiere que podria ejecutarse en equipos de consumo con suficiente memoria, pero no hay datos verificados.
- Opciones de despliegue: llama.cpp (tag explicito), GGUF como formato de pesos y `endpoints_compatible` para endpoints compatibles. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRackTernaryPrecision-36B | ~35,8B | no disponible | Ternaria (1,58 bits), GGUF y safetensors | jirack-proprietary (gated) | Hugging Face, acceso restringido |
| CMSManhattan/JiRackUltra_32b (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| BitNet b1.58 (familia de referencia) | variable | no disponible | Ternaria (1,58 bits) | no disponible en esta ficha | Publicaciones y repositorios asociados |

No se dispone de datos suficientes para comparar rendimiento, contexto o calidad frente a alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de la descarga.
- Licencia propietaria ("jirack-proprietary", `license:other`): el uso comercial y la redistribucion estan sujetos a los terminos del autor, que no se detallan en la informacion disponible.
- Repositorio de gran tamano (158,4 GB): el almacenamiento y la descarga requieren recursos considerables.
- Ausencia de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni en tareas de tool calling, por lo que el rendimiento real es desconocido.
- Riesgo de alucinacion: no evaluado ni documentado.
- Idiomas: solo se referencia `en` en las etiquetas; el soporte multilingue no esta confirmado.
- Longitud de contexto desconocida: limita la planificacion de casos de uso con contexto largo.
- La cuantizacion ternaria puede degradar tareas sensibles a la precision numerica (matematicas, codigo complejo); no hay datos que lo confirmen ni lo descarten.
- No se especifican sesgos conocidos ni limitaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-36B
- Modelo base: https://huggingface.co/CMSManhattan/JiRackUltra_32b
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
