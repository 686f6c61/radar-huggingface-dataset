# exa-quants/Stylus-4B-oQ5e

## Resumen

Stylus 4B oQ5e es una cuantizacion de 5 bits del modelo Stylus 4B, desarrollado originalmente por exalandru y redistribuido por exa-quants en formato MLX para Apple Silicon. Stylus es un modelo especializado en reescritura de prompts: recibe una idea escrita en lenguaje natural, en cualquier idioma, junto con el nombre del modelo generativo de destino, y devuelve unicamente el prompt formateado que ese modelo espera (parrafo descriptivo, lista de etiquetas, caption estructurado o JSON).

El modelo esta construido sobre una arquitectura de la familia Gemma 4 (segun los tags del repositorio) y cuenta con 7.463.013.418 parametros almacenados en safetensors, aunque se comercializa bajo la denominacion "4B". Su proposito es eliminar la friccion entre la intencion creativa del usuario y el formato tecnico que exigen modelos de imagen, video, audio y musica, cubriendo 34 destinos distintos.

La relevancia actual de esta ficha radica en que es una cuantizacion optimizada para ejecucion local en equipos Apple Silicon mediante MLX, con un tamano de repositorio de 5,4 GB, lo que permite integrarla en flujos de trabajo creativos sin depender de servicios en la nube. La licencia Apache 2.0 facilita su uso comercial e integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tags del repositorio) |
| Parametros totales | 7.463.013.418 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ5e (5 bits, ~5 bits por peso); existe variante oQ4e de 4 bits |
| Idiomas soportados | no disponible (la model card afirma entrada en cualquier idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags del repositorio, que la sitúan en la familia Gemma 4. Se trata de un transformer de 7.463.013.418 parametros en safetensors, cuantizado a 5 bits mediante el esquema oQ/e (oQ5e) de exa-quants, orientado a ejecucion en Apple Silicon con la libreria MLX.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card si especifica un detalle operativo relevante: el modo de razonamiento (thinking) esta desactivado en la plantilla de chat, por lo que activarlo desde un cliente no tiene efecto. Tambien se documentan parametros de muestreo recomendados (temperature 0.2, top_p 0.95, top_k 64) y presupuestos de tokens por tipo de destino (700 para prosa de imagen y etiquetas, 1.800 para JSON, 1.100 para video, 1.400 para musica y canciones).

## Capacidades

- Reescritura de prompts para 34 modelos de destino distintos, abarcando generacion de imagen, video, cancion y musica, cada uno con sus propias reglas de formato.
- Acepta la idea de entrada en cualquier idioma y produce el prompt en el formato que espera el modelo de destino.
- Salida limpia: solo el prompt, sin preambulo, explicacion ni advertencias.
- Generacion de formatos variados: parrafo descriptivo, lista de etiquetas, caption estructurado o JSON.
- Conversacion sobre si mismo y sobre el ecosistema Quantum Suite cuando no se proporciona linea `Target:`.
- Integracion como reescritor de prompts en las aplicaciones Quantum Image Studio y Quantum Music Composer.
- Soporte de plantilla de chat con etiquetas think, aunque el razonamiento esta desactivado por defecto en la plantilla.
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Generacion de imagenes con modelos como krea-2: el usuario escribe una idea escueta y Stylus devuelve un parrafo descriptivo detallado con composicion, iluminacion, paleta y encuadre, listo para pegar en el modelo de imagen. Es adecuado porque conoce las convenciones descriptivas que estos modelos interpretan mejor.
- Creacion de video con destinos como ltx: a partir de una idea y una duracion indicada en la linea de destino, Stylus produce el prompt de video con el formato esperado, respetando el presupuesto de 1.100 tokens recomendado.
- Composicion musical con Quantum Music Composer: Stylus actua como reescritor integrado, transformando descripciones vagas en prompts musicales estructurados para modelos de generacion de audio y canciones.
- Produccion de JSON estructurado para pipelines automatizados: cuando el destino exige JSON, Stylus genera la estructura con un presupuesto de hasta 1.800 tokens, lo que permite encadenar la salida a sistemas downstream sin postprocesado manual.
- Localizacion creativa multilingue: un equipo puede escribir ideas en su idioma nativo y obtener prompts en el formato tecnico del modelo de destino, unificando el flujo de trabajo entre miembros que no dominan el ingles tecnico de los prompts.
- Ejecucion local en portatiles Apple Silicon: con 5,4 GB de repositorio y cuantizacion de 5 bits, el modelo cabe en un Mac con memoria unificada suficiente, permitiendo reescritura de prompts sin conexion ni coste por API.
- Integracion en herramientas propias mediante API compatible con OpenAI: la model card incluye ejemplo con el cliente de OpenAI apuntando a un servidor local, lo que facilita incorporar Stylus a editores o interfaces creativas existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 5,4 GB; la inferencia en MLX requiere memoria unificada suficiente para cargar los pesos cuantizados a 5 bits mas el contexto, por lo que se recomienda un minimo de 8 GB de memoria unificada y 16 GB para trabajar con comodidad.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y posteriores) con memoria unificada; el formato MLX esta disenado especificamente para estos chips.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se documenta soporte para GPU NVIDIA en esta cuantizacion concreta.
- Opciones de despliegue: mlx-lm directamente en Python, oMLX u otro servidor con API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Variante alternativa: existe exa-quants/Stylus-4B-oQ4e (4 bits, 4,48 GB) para equipos con menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stylus-4B-oQ5e (este) | 7.463.013.418 | no disponible | 5 bits (oQ5e) | apache-2.0 | Hugging Face, MLX |
| Stylus-4B-oQ4e | no disponible | no disponible | 4 bits (oQ4e) | apache-2.0 | Hugging Face, MLX |
| Stylus-4B (base) | no disponible | no disponible | sin cuantizar | apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos de reescritura de prompts comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en reescritura de prompts; fuera de ese dominio su utilidad es limitada y responde sobre si mismo y el ecosistema Quantum Suite cuando no se indica destino.
- Riesgo de invencion de detalles: la model card advierte explicitamente que con temperature 1 (valor por defecto habitual en clientes de chat) Stylus empieza a inventar detalles; se recomienda temperature 0.2 o 0.
- El modo de razonamiento esta desactivado en la plantilla de chat; activarlo desde el cliente no tiene efecto.
- Stylus no escribe parametros de generacion (relacion de aspecto, duracion, semilla) en el prompt; deben pasarse al modelo de destino por separado.
- Para el destino `anima` se requiere una penalizacion de repeticion de 1.1 sobre los ultimos 64 tokens, lo que introduce una configuracion especifica por destino.
- No se documentan sesgos conocidos ni limitaciones de idioma en la informacion disponible, aunque la ausencia de datos sobre el dataset de entrenamiento impide evaluar sesgos sistematicos.
- La cuantizacion a 5 bits puede introducir perdida de calidad frente al modelo base sin cuantizar; no se han publicado metricas comparativas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base exalandru/Stylus-4B y de los modelos de destino a los que se dirigen los prompts.
- La cuantizacion esta orientada a Apple Silicon (MLX); su uso en otras plataformas no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Stylus-4B-oQ5e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Variante oQ4e: https://huggingface.co/exa-quants/Stylus-4B-oQ4e
- Pagina de producto: https://exalandru.com/stylus-4b
- Logo del modelo: https://huggingface.co/exalandru/Stylus-4B/resolve/main/assets/stylus-4b-logo.png
