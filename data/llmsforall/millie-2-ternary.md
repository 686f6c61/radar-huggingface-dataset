# llmsforall/Millie-2-Ternary

## Resumen

Millie 2 Ternary es un ajuste fino del modelo Qwen3.8-Flash-Next, desarrollado por llmsforall, orientado a la generacion de texto en dispositivos locales. Se distribuye como un unico archivo GGUF de 36,89 GB en el que tanto los expertos enrutados como los embeddings n-gram estan cuantizados a pesos ternarios, lo que reduce drasticamente el espacio en disco y el ancho de banda de memoria respecto al checkpoint original en precision completa.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 177 mil millones de parametros totales y unos 6,7 mil millones de parametros activos por token. Mantiene la ventana de contexto nativa de 262.144 tokens heredada del modelo base, extensible hasta un millon de tokens mediante YaRN, lo que lo situa en la gama de contextos largos junto a modelos mucho mas grandes en despliegue.

Su relevancia actual radica en la combinacion de un modelo MoE de gran escala con cuantizacion ternaria y un runtime especifico (Millie Runtime) que implementa streaming de expertos y de cache de atencion. Esto permite ejecutar un modelo que no cabria en la memoria de un equipo de consumo convencional, acercando capacidades de nivel servidor a macOS, Linux, iPhone y Android. La licencia es la Qwen Community License 1.0, no una licencia open source estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Qwen3.8-Flash-Next |
| Parametros totales | ~177 mil millones |
| Parametros activos | ~6,7 mil millones por token |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Pesos ternarios en expertos enrutados y embeddings n-gram (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0, license: other) |
| Formato de pesos | GGUF (36,89 GB), incluye cabeza MTP (multi-token prediction) |
| Tamano del repositorio | 37,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next, un transformer con mezcla de expertos. La innovacion principal de este checkpoint es la cuantizacion ternaria aplicada tanto a los expertos enrutados como a los embeddings n-gram, lo que da lugar a un GGUF de 36,89 GB para un modelo de 177 mil millones de parametros totales. Al activar solo unos 6,7 mil millones de parametros por token, el coste computacional por token se mantiene contenido pese al tamano total del modelo.

El autor no detalla en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO durante el ajuste fino. Si se menciona la inclusion de una cabeza de prediccion multi-token (MTP), que puede aprovecharse para decodificacion especulativa y acelerar la generacion. El runtime asociado, Millie Runtime, implementa streaming de expertos y de atencion para ejecutar el modelo cuando los pesos y la cache de atencion exceden la memoria disponible, lo que constituye la pieza tecnica clave para su despliegue en dispositivos.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen3.8-Flash-Next.
- Razonamiento multi-paso y conversaciones multi-turno gracias a la ventana de contexto de 262.144 tokens, extensible a un millon con YaRN.
- Capacidad de prediccion multi-token mediante la cabeza MTP incluida en el directorio del modelo.
- Ejecucion en dispositivo (on-device) en macOS, Linux, iPhone y Android a traves de Millie Runtime.
- Streaming de expertos y de cache de atencion para operar con memoria limitada.
- Soporte de tool calling, function calling, vision o audio: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales en portatiles: con 36,89 GB de pesos ternarios y streaming de expertos, el modelo puede ejecutarse en un Mac o PC Linux con memoria unificada o RAM suficiente, ofreciendo un asistente conversacional sin conexion.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Aplicaciones moviles de IA generativa: Millie Runtime soporta iPhone y Android, lo que habilita funciones de generacion de texto en apps sin depender de la nube.
- Analisis de repositorios completos: con contexto extendido a un millon de tokens mediante YaRN, es viable cargar grandes fragmentos de codigo o documentacion tecnica para tareas de comprension y generacion.
- Despliegue en entornos con conectividad limitada o requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que encaja en escenarios sanitarios, legales o industriales con restricciones de confidencialidad.
- Prototipado e investigacion en cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de pesos ternarios en un MoE de gran escala y para experimentar con las tecnicas de streaming descritas en el paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el GGUF ocupa 36,89 GB en disco; la ejecucion completa requiere memoria suficiente para pesos y cache de atencion, aunque el streaming de expertos y de atencion de Millie Runtime permite operar cuando ambos exceden la memoria disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo esta orientado a ejecucion local en macOS, Linux, iPhone y Android mediante Millie Runtime.
- GPU de consumo: no se especifica compatibilidad con RTX 4090 u otras GPU de consumo; el enfoque del autor es el streaming en memoria del sistema mas que la carga completa en VRAM.
- Opciones de despliegue: Millie Runtime (multiplataforma); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Millie 2 Ternary | ~177 B / ~6,7 B | 262.144 (1 M con YaRN) | Ternaria (GGUF) | Qwen Community License 1.0 | Hugging Face, 2.836 descargas |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion ternaria de expertos y embeddings puede degradar la calidad respecto al checkpoint base en precision completa; no se han publicado evaluaciones que cuantifiquen esa perdida.
- No hay informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del ajuste fino.
- La cobertura de idiomas no esta documentada; no se puede asumir un rendimiento multilingue equivalente al del modelo base.
- La licencia Qwen Community License 1.0 no es una licencia open source estandar y puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- El despliegue depende de Millie Runtime, un runtime propietario del autor; no se confirma compatibilidad con ecosistemas de inferencia ampliamente adoptados.
- Es necesario descargar el directorio completo del modelo, incluida la cabeza MTP, para un funcionamiento correcto.
- El contexto extendido a un millon de tokens mediante YaRN no esta validado con datos publicos de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmsforall/Millie-2-Ternary
- Paper Millie 2: https://arxiv.org/abs/2611.41874
- Runtime Millie: https://github.com/llmsforall/millie-runtime
- Pagina del proyecto Millie 2: https://www.llmsforall.com/blog/millie-2/
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
