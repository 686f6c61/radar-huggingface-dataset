# eroq-ai/eroq-music-one

## Resumen

Music One es un motor de generacion de canciones desarrollado por eroq-ai que convierte una sola frase, o un conjunto de letras y estilo proporcionados por el usuario, en una cancion completa con voces e instrumentos. El sistema produce estructura musical (versos, estribillos, puente), con una duracion configurable de entre 30 segundos y 4 minutos, y entrega la salida como MP3 estereo a 320 kbps. Esta pensado para creadores que necesitan prototipar canciones rapidamente sin disponer de un estudio de produccion.

El modelo no publica pesos: el repositorio de Hugging Face actua unicamente como model card y el modelo se ejecuta en la infraestructura de eroq, accesible a traves del estudio web o de una API asincrona. Esta decision de diseno implica que no es posible descargarlo ni ejecutarlo localmente, y que cualquier uso pasa por los terminos de servicio del proveedor.

Su relevancia actual radica en la combinacion de generacion de letras, seleccion de estilo y sintesis vocal e instrumental en un unico pipeline, con soporte para modo Simple (una frase), modo Custom (letras y estilo propios) y modo instrumental. La ficha tecnica se limita a lo declarado en la model card, ya que no se han publicado detalles de arquitectura, parametros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible (el estilo admite especificar idioma) |
| Licencia | eroq-terms (licencia propia, enlazada a eroq.ai/legal/terms) |
| Formato de pesos | no disponible (solo API; salida en MP3 320 kbps estereo) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (transformer, difusion, modelo hibrido audio-texto u otra), el numero de parametros, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. La model card no incluye ningun detalle tecnico sobre el pipeline interno de generacion.

Lo unico documentado a nivel funcional es el flujo de inferencia: el sistema recibe una descripcion o un par de campos separados (estilo y letras con etiquetas de seccion como [Verse], [Chorus], [Bridge] y [Outro]), genera dos tomas por peticion y las procesa de forma asincrona hasta devolver un MP3. La separacion explicita entre el campo de estilo (idioma, genero, caracter vocal, tempo, instrumentos) y el campo de letras sugiere un condicionamiento multi-entrada, pero no se detalla como se implementa.

## Capacidades

- Generacion de canciones completas con estructura musical (versos, estribillos, puente, outro) a partir de una frase descriptiva.
- Generacion automatica de letras, estilo y titulo en modo Simple.
- Modo Custom con letras propias, estilo definido por el usuario y etiquetas de seccion.
- Generacion instrumental sin voces.
- Sintesis vocal cantada con caracter vocal configurable (por ejemplo, voces masculinas o femeninas).
- Control de genero musical, estado de animo, tempo e instrumentacion mediante el campo de estilo.
- Duracion configurable entre 30 segundos y 4 minutos.
- Generacion de dos tomas alternativas por peticion para comparacion.
- Salida en MP3 estereo a 320 kbps.
- Acceso mediante API REST asincrona con sondeo de trabajos y endpoint MCP.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento explicito.

## Casos de uso

- Prototipado rapido de canciones: un compositor describe en una frase el tema y el tono, y obtiene en minutos dos tomas completas con voz para evaluar direcciones creativas antes de invertir en produccion.
- Generacion de maquetas para sincronizacion audiovisual: agencias que necesitan musica original para videos cortos o anuncios pueden producir piezas instrumentales o con voz ajustando genero, tempo e instrumentacion al montaje.
- Contenido para creadores y podcasters: generacion de sintonia o cortinillas instrumentales (modo instrumental) con duracion adaptada a la pieza, sin depender de bancos de musica con licencias restrictivas.
- Educacion musical y talleres: uso del modo Custom con etiquetas de seccion para ilustrar como se estructura una cancion (verso, estribillo, puente) y comparar variaciones de estilo sobre las mismas letras.
- Automatizacion via API en productos creativos: integracion del endpoint asincrono en plataformas de edicion de video o herramientas de creacion de contenido para generar bandas sonoras bajo demanda a partir de la descripcion del usuario.
- Exploracion de letras y estilo: artistas que ya tienen letra escrita pueden probar multiples estilos (genero, caracter vocal, tempo) sobre el mismo texto para decidir el arreglo definitivo.
- Personalizacion de regalos o eventos: generacion de canciones con letras propias para ocasiones concretas, usando el modo Custom para introducir el texto y el estilo deseado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia local: el modelo no distribuye pesos y solo se ejecuta en la infraestructura de eroq.
- No es posible desplegarlo con vLLM, llama.cpp, Ollama, TGI ni ninguna otra herramienta de inferencia local.
- El acceso se realiza mediante el estudio web de eroq o la API REST (`https://eroq.ai/v1/music/generations`) y el endpoint MCP (`https://eroq.ai/mcp`).
- VRAM, GPU recomendadas, latencia y throughput no disponibles.
- El consumo se gestiona por peticiones a traves de la API con clave de cuenta; la generacion es asincrona y cada toma se sondea hasta estar lista.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de arquitectura, parametros ni rendimiento que permitan una comparacion rigurosa con otros sistemas de generacion musical texto-a-audio.

## Limitaciones y advertencias

- No se publican pesos ni detalles de arquitectura, entrenamiento o evaluacion, lo que impide auditar el modelo o reproducir resultados.
- Dependencia total del proveedor: el uso esta sujeto a los terminos de eroq (eroq-terms) y a su politica de uso aceptable; no hay opcion de despliegue propio.
- La licencia es propia y no equivale a una licencia open source; es necesario revisar eroq.ai/legal/terms para uso comercial.
- Politica de contenido restrictiva: solo ficcion, nada que implique a menores, personas reales identificables sin consentimiento ni contenido ilegal; las solicitudes que incumplen se rechazan antes de facturar. Uso reservado a mayores de 18 anos.
- Riesgo de alucinacion no evaluado: no hay datos sobre calidad de las letras generadas, coherencia musical ni fidelidad al estilo solicitado.
- Idiomas soportados no documentados formalmente; el idioma se controla a traves del campo de estilo, pero no se especifica la cobertura real.
- Duracion maxima de 4 minutos, lo que limita piezas mas largas.
- Sin informacion sobre sesgos en letras o voces generadas.
- El servicio declara que no entrena con los prompts ni con los renders del usuario y ofrece modo privado sin almacenamiento, pero esto depende de la implementacion del proveedor y no es verificable desde la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eroq-ai/eroq-music-one
- Estudio web: https://eroq.ai/studio/music
- Pagina del modelo: https://eroq.ai/models/eroq-music-one
- Documentacion de la API: https://eroq.ai/docs
- Referencia de la API de musica: https://eroq.ai/docs/music
- Endpoint MCP: https://eroq.ai/mcp
- Ejemplos de codigo: https://github.com/eroqai/eroq-api-examples
- Terminos de licencia: https://eroq.ai/legal/terms
- Politica de uso aceptable: https://eroq.ai/legal/aup
- Panel de desarrolladores (claves API): https://eroq.ai/dashboard/developers
