# exa-quants/Stylus-4B-oQ4e

## Resumen

Stylus 4B oQ4e es una cuantizacion de 4 bits del modelo Stylus 4B, un reescritor de prompts especializado desarrollado por exalandru y distribuido en formato cuantizado por el usuario exa-quants. El modelo base transforma una idea escrita en lenguaje natural, en cualquier idioma, en el prompt final que espera un modelo generativo concreto (imagen, video, audio o musica), respetando el formato especifico de cada destino: parrafo descriptivo, lista de etiquetas, caption estructurado o JSON. Esta version concreta emplea la libreria MLX y el esquema de cuantizacion oQ (oQ4e, 4.801 bits por peso) para ejecutarse en Apple Silicon.

La relevancia del modelo reside en su especializacion: no es un asistente general, sino una herramienta de un solo turno que devuelve unicamente el prompt, sin preambulos ni explicaciones. Soporta 34 modelos destino distintos y esta integrado en las aplicaciones Quantum Image Studio y Quantum Music Composer. Con un tamano de repositorio de 4.5 GB y 7.463.013.418 parametros declarados en safetensors, esta pensado para ejecutarse en local en un portatil.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card del autor; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia gemma4, segun tags), cuantizada con oQ |
| Parametros totales | 7.463.013.418 (segun safetensors); el nombre comercial indica 4B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e, 4.801 bits por peso |
| Idiomas soportados | no disponible (la model card afirma entrada en cualquier idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base se etiqueta como perteneciente a la familia gemma4, lo que sugiere una arquitectura transformer decoder-only, aunque la model card no detalla la configuracion interna (numero de capas, dimensiones, atencion). Esta version ha sido cuantizada con el esquema oQ4e, que emplea 4.801 bits por peso, un formato orientado a la inferencia en Apple Silicon mediante MLX. El repositorio ocupa 4.48 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modo de razonamiento (thinking) esta desactivado en la plantilla de chat, de modo que activarlo en un cliente no tiene efecto. Tampoco se documentan innovaciones tecnicas de decodificacion mas alla del uso de MLX.

## Capacidades

- Reescritura de prompts para 34 modelos destino de imagen, video, cancion y musica, cada uno con sus reglas de formato.
- Acepta entrada en cualquier idioma y produce el prompt en el formato que espera el modelo destino.
- Devuelve unicamente el prompt final, sin preambulo, explicacion ni advertencias.
- Generacion de parrafos descriptivos, listas de etiquetas, captions estructurados y JSON.
- Conversacion de un solo turno mediante plantilla de chat con system prompt fijo.
- Responde preguntas sobre si mismo y sobre la Quantum Suite cuando la peticion no incluye linea `Target:`.
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documentan capacidades de agentes, vision, audio ni razonamiento multi-paso.
- El modo thinking esta deshabilitado en la plantilla de chat.

## Casos de uso

- Generacion de imagenes con modelos como krea-2: el usuario escribe una idea breve y Stylus devuelve un parrafo descriptivo detallado (composicion, iluminacion, paleta, profundidad de campo) listo para pegar en el modelo de imagen.
- Generacion de video con modelos como ltx: a partir de una descripcion en cualquier idioma y una duracion indicada en la linea `Target:`, Stylus produce el prompt con el formato y la extension que espera el modelo de video (presupuesto de 1.100 tokens).
- Composicion musical y de canciones: Stylus reescribe la idea en el formato que esperan los modelos de musica y canto, con un presupuesto de 1.400 tokens, integrable en Quantum Music Composer.
- Prompts con salida JSON: para destinos que requieren estructura, Stylus genera JSON valido con un presupuesto de hasta 1.800 tokens, util en pipelines automatizados que consumen la salida por programa.
- Etiquetado y captions: para destinos que esperan listas de etiquetas o captions estructurados, Stylus produce ese formato directamente, lo que simplifica la integracion con herramientas de generacion por lotes.
- Uso local en portatil: al ejecutarse con MLX en Apple Silicon y ocupar 4.48 GB, permite reescribir prompts sin conexion ni coste de API, adecuado para flujos de trabajo creativos en local.
- Integracion en aplicaciones de escritorio: las apps Quantum Image Studio y Quantum Music Composer lo descargan e instalan como reescritor de prompts integrado, sin configuracion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 4.48 GB en cuantizacion oQ4e, por lo que se necesita al menos ese espacio mas overhead de inferencia; en Apple Silicon se emplea memoria unificada.
- Plataforma objetivo: Apple Silicon con MLX (la libreria declarada es mlx).
- GPU recomendadas: no disponibles; el formato esta orientado a chips de Apple, no a CUDA.
- Cabe en hardware de consumo: si, en equipos Apple Silicon con memoria suficiente (la model card afirma que se ejecuta en un portatil).
- Opciones de despliegue: mlx-lm, oMLX u otro servidor con API compatible con OpenAI, y las apps Quantum Image Studio y Quantum Music Composer.
- Latencia y throughput: no disponibles.
- Presupuesto de tokens recomendado: 700 para prosa de imagen y etiquetas, 1.800 para JSON, 1.100 para video, 1.400 para musica y canciones.
- Muestreo recomendado: temperature 0.2, top_p 0.95, top_k 64; temperature 0 para salida determinista; penalizacion de repeticion de 1.1 sobre los ultimos 64 tokens solo para el destino `anima`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stylus 4B oQ4e (este) | 7.463.013.418 declarados; 4B nominal | no disponible | MLX safetensors, oQ4e | apache-2.0 | Hugging Face, 68 descargas |
| Stylus 4B (base) | no disponible | no disponible | safetensors | apache-2.0 | Hugging Face (exalandru/Stylus-4B) |
| Otras cuantizaciones de Stylus 4B | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (exa-quants) |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria con informacion verificable en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un modelo especializado en reescritura de prompts; no es un asistente general ni esta pensado para razonamiento complejo, codigo o matematicas.
- El modo thinking esta desactivado en la plantilla de chat y activarlo en un cliente no tiene efecto.
- Stylus no escribe parametros de generacion (aspect ratio, duracion, seed) en el prompt; deben pasarse al modelo destino por separado.
- Con temperature alta (el valor por defecto de chat de 1) el modelo empieza a inventar detalles; se recomienda 0.2 o 0.
- Riesgo de alucinacion de detalles no solicitados si no se respeta el muestreo recomendado.
- La model card no documenta sesgos conocidos ni limitaciones de idioma; la lista de idiomas soportados no esta disponible.
- Licencia apache-2.0, que permite uso comercial, aunque debe verificarse la licencia del modelo base y de los pesos originales.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs CUDA sin conversion.
- El numero de parametros declarado en safetensors (7.463.013.418) difiere del nombre comercial 4B; conviene verificar la configuracion real antes de planificar recursos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/exa-quants/Stylus-4B-oQ4e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Pagina de producto: https://exalandru.com/stylus-4b
- Logo del modelo: https://huggingface.co/exalandru/Stylus-4B/resolve/main/assets/stylus-4b-logo.png
