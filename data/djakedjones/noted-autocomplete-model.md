# DjakeDjones/noted-autocomplete-model

## Resumen

noted-autocomplete-model es un modelo de autocompletado en linea (inline autocomplete) para un editor de Markdown llamado Noted, desarrollado por DjakeDjones (Benjamin Friedl). Se trata de un fine-tuning completo de LiquidAI/LFM2.5-230M-Base, un modelo base de 229,7 millones de parametros, orientado a continuar la linea en la posicion del cursor como texto gris, de forma completamente offline y ejecutandose en CPU.

El modelo se distribuye en formato GGUF con cuantizacion IQ4_XS generada mediante importance matrix, con un tamano de archivo de 144 MB, lo que permite su despliegue en entornos de escritorio sin GPU. Soporta ingles y aleman, y su entrenamiento se realizo sin plantilla de chat, utilizando continuacion de prefijo puro con un maximo de 24 tokens por peticion.

Su relevancia radica en su caracter especializado: no es un asistente conversacional generalista, sino una pieza de infraestructura para editores de texto que prioriza baja latencia, ejecucion local y privacidad de las notas del usuario. La licencia LFM Open License v1.0 restringe el uso comercial a entidades con ingresos anuales superiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM2.5-230M-Base; detalles completos no disponibles) |
| Parametros totales | 229.693.184 (aproximadamente 230 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_XS con importance matrix (imatrix); el repo incluye el GGUF cuantizado |
| Idiomas soportados | en, de |
| Licencia | LFM Open License v1.0 (lfm1.0), con restriccion comercial para entidades con ingresos anuales superiores a 10 M USD |
| Formato de pesos | GGUF (archivo `noted-autocomplete-iq4_xs.gguf`, 144 MB) |

## Arquitectura y entrenamiento

El modelo parte de LFM2.5-230M-Base de Liquid AI y se ha sometido a un full fine-tune (ajuste completo de pesos) por Benjamin Friedl. La tarea de entrenamiento es continuacion de prefijo puro: se introduce la nota hasta el cursor como texto plano, sin plantilla de chat y con el token BOS como unico token especial, y se detiene la generacion al final de la linea. El modelo no emplea etiquetas think ni formato conversacional.

Los datos de entrenamiento incluyen Markdown de The Stack (deduplicado), primeros turnos de usuario de WildChat, FineWeb-2 en aleman, Wikipedia en aleman, FineWeb-Edu y Cosmopedia v2 del corpus SmolLM, notas publicas del propio autor y notas sinteticas generadas por LLMs. Los valores con apariencia de secretos fueron redactados. No se indica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; en la informacion disponible no aparece esa informacion.

## Capacidades

- Autocompletado de linea en editores de Markdown: continuacion del texto en la posicion del cursor, limitada a un maximo de 24 tokens por peticion en el cliente Noted.
- Generacion de texto en ingles y aleman.
- Ejecucion offline en CPU mediante llama.cpp, sin necesidad de conexion a red ni de GPU.
- Inferencia de baja latencia orientada a edicion interactiva (la model card no proporciona cifras concretas de latencia).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en editores de Markdown de escritorio: el modelo recibe el contenido de la nota hasta el cursor y devuelve una continuacion de hasta 24 tokens que la aplicacion muestra como texto fantasma; su tamano de 144 MB en GGUF permite integrarlo en aplicaciones ligeras sin dependencias de red.
- Edicion de notas privadas con requisito de privacidad: al ejecutarse en CPU y de forma offline, las notas del usuario no salen del dispositivo, lo que resulta adecuado para entornos con datos sensibles o sin conectividad.
- Documentacion tecnica bilingue (ingles/aleman): el entrenamiento con datos de The Stack, Wikipedia en aleman y FineWeb-2 en aleman permite continuar lineas en ambos idiomas dentro de un mismo documento.
- Prototipado de funciones de autocompletado en editores propios: al estar en formato GGUF y basarse en llama.cpp, se puede evaluar rapidamente en un pipeline de desarrollo antes de decidir una integracion definitiva.
- Generacion asistida de listas y notas estructuradas: el modelo puede continuar lineas de Markdown, lo que ayuda a completar listas, encabezados y parrafos en documentos largos.
- Aplicaciones educativas o de toma de apuntes en entornos con hardware modesto: su huella de 229 M de parametros cuantizados a IQ4_XS lo hace viable en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un documento PLAN.md del repositorio de Noted para consultar como se entreno y como puntua, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo GGUF IQ4_XS ocupa 144 MB, por lo que la huella en memoria es del orden de unos cientos de MB incluyendo overhead de llama.cpp.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecutarse en CPU.
- Compatibilidad con GPU de consumo: no se documenta, pero por tamano (229 M de parametros, 144 MB en IQ4_XS) cabe en cualquier GPU de consumo moderna si se desea acelerar.
- Opciones de despliegue: llama.cpp (mencionado explicitamente en la model card); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo servidor de inferencia, aunque no se detallan otros runtimes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El cliente Noted solicita como maximo 24 tokens por peticion, lo que acota el coste por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| noted-autocomplete-model | 229,7 M | no disponible | en, de | LFM Open License v1.0 (restriccion >10 M USD) | GGUF (IQ4_XS) | Fine-tune de LFM2.5-230M-Base para autocompletado de Markdown |
| LiquidAI/LFM2.5-230M-Base | 229,7 M | no disponible | no disponible | LFM Open License v1.0 | safetensors (modelo base) | Modelo base sin ajuste para autocompletado |
| Otros modelos de autocompletado ligeros | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria (autocompletado inline en editores); los unicos datos verificables son los del modelo base del que deriva.

## Limitaciones y advertencias

- El modelo esta especializado en continuacion de linea para Markdown; no es un asistente conversacional ni soporta instrucciones complejas.
- La continuacion se limita a un maximo de 24 tokens por peticion en el cliente Noted, lo que restringe la longitud de las sugerencias.
- Solo soporta ingles y aleman; no hay soporte documentado para castellano ni otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion en la continuacion de texto: al ser un modelo pequeno (229 M) entrenado para continuar prefijos, puede generar contenido plausible pero incorrecto en notas tecnicas o factuales.
- La licencia LFM Open License v1.0 no autoriza uso comercial a entidades juridicas con ingresos anuales superiores a 10 millones de dolares; es un caveat relevante para produccion.
- El modelo es un Derivative Work de LFM2.5-230M-Base y esta sujeto a los terminos de dicha licencia.
- No se han publicado benchmarks que permitan evaluar su calidad frente a alternativas.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar su uso en notas muy largas.
- El modelo se entreno con datos que incluian notas sinteticas generadas por LLMs y notas publicas del autor, lo que puede introducir sesgos de estilo o dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DjakeDjones/noted-autocomplete-model
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Repositorio de Noted: https://github.com/DjakeDjone/noted
- Documento de entrenamiento y evaluacion (PLAN.md): https://github.com/DjakeDjone/noted/blob/main/autocomplete/PLAN.md
- Licencia LFM Open License v1.0: archivo LICENSE en el repositorio del modelo
