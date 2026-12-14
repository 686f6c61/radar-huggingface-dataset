# mradermacher/LFM3-1.7B-RP-i1-GGUF

## Resumen

LFM3-1.7B-RP-i1-GGUF es una coleccion de cuantizaciones GGUF, generadas con calibracion imatrix, del modelo Anon170/LFM3-1.7B-RP, un ajuste fino tipo LoRA orientado a roleplay y conversacion con personajes sobre la base LiquidAI LFM3 de 1.700 millones de parametros. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, y esta pensado para ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. La relevancia practica esta en que permite desplegar un modelo de rol en equipos modestos con un abanico muy amplio de niveles de compresion, desde variantes de 0,6 GB hasta 1,5 GB.

El modelo base pertenece a la familia LFM3 de Liquid AI, una arquitectura disenada para inferencia eficiente en el borde, aunque la model card disponible no detalla la arquitectura interna ni la longitud de contexto. El ajuste RP anade un LoRA especifico de personaje y chat, y el resultado se distribuye bajo licencia LFM 1.0, que no es una licencia open source plena y condiciona el uso comercial.

Esta ficha se centra en el paquete de cuantizaciones publicado por mradermacher, ya que la informacion disponible sobre el modelo base es limitada. Se debe tratar como un modelo de rol de gama baja, adecuado para prototipos y despliegues locales, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.700 millones (denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (todas con imatrix) |
| Idiomas soportados | ingles (segun la model card del modelo base) |
| Licencia | LFM 1.0 (lfm1.0), no es una licencia open source plena |
| Formato de pesos | GGUF (con fichero imatrix adicional para generar cuantizaciones propias) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de LFM3-1.7B de Liquid AI con un adaptador LoRA orientado a roleplay y conversacion con personajes, segun los metadatos del repositorio (tags lora, roleplay, character, chat). La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se especifica la arquitectura interna de LFM3, mas alla de que requiere codigo personalizado (custom_code) en transformers.

El trabajo de este repositorio es exclusivamente de cuantizacion: mradermacher ha generado 24 variantes GGUF con calibracion imatrix (version i1), que emplea una matriz de importancia para preservar mejor la calidad en niveles de compresion bajos. El paquete incluye tambien el fichero imatrix original (0,1 GB) para quien quiera producir sus propias cuantizaciones, y existe una version con cuantizaciones estaticas en el repositorio hermano LFM3-1.7B-RP-GGUF. No se documenta ninguna innovacion arquitectonica adicional en esta publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en roleplay y personajes (el ajuste se ha entrenado especificamente para ello).
- Mantenimiento de personajes y estilo narrativo en conversaciones multi-turno, segun la orientacion declarada del ajuste.
- Chat general en ingles, heredado de la base LFM3.
- No consta soporte de tool calling ni function calling en la informacion disponible.
- No consta soporte de agentes ni de razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles segun la model card; no se declaran otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de chatbots de rol en local: el modelo, con cuantizaciones de 1,2 GB en Q4_K_M, se puede cargar en un portatil con GPU integrada o CPU para validar guiones de personaje antes de invertir en modelos mayores.
- Personajes no jugadores (NPC) en videojuegos indie: la variante i1-IQ3_S (1,0 GB) permite empaquetar el modelo junto al juego y generar dialogos dinamicos sin depender de una API externa.
- Juguetes conectados y dispositivos embebidos: las variantes IQ2 (0,7-0,8 GB) caben en dispositivos con poca memoria y ofrecen respuestas de personaje con latencia baja, aunque con perdida de calidad.
- Generacion de dialogos para escritura creativa: el ajuste RP mantiene voces de personaje consistentes, util para borradores de guiones o ficcion interactiva en ingles.
- Demos educativas de cuantizacion: el repositorio incluye 24 niveles de compresion y el fichero imatrix, lo que lo convierte en un caso practico para ensenar el impacto de la cuantizacion en la calidad.
- Evaluacion comparativa de tecnicas de cuantizacion: al existir version estatica (LFM3-1.7B-RP-GGUF) y version imatrix (este repositorio), se pueden comparar ambas en la misma tarea de rol.
- Asistente de rol en entornos sin conexion: al ser GGUF y ejecutarse con llama.cpp, funciona en equipos aislados sin acceso a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,0 GB con cuantizaciones IQ2/IQ3, 1,2-1,3 GB con Q4, y 1,4-1,5 GB con Q5_K_M/Q6_K, segun los tamanos de fichero publicados (el consumo real anade overhead del runtime y de la cache KV).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, asi como GPUs integradas recientes, son suficientes. En el extremo profesional, A100 y H100 no aportan ventaja para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; el formato no es directamente compatible con vLLM ni TGI sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-RP-i1-GGUF (este) | 1.700 M (sin verificar) | no disponible | LFM 1.0 | GGUF imatrix | Cuantizaciones de un ajuste LoRA de rol sobre LFM3 |
| LFM3-1.7B-RP-GGUF (mradermacher) | 1.700 M (sin verificar) | no disponible | LFM 1.0 | GGUF estatico | Mismo modelo base, cuantizaciones sin imatrix |
| Anon170/LFM3-1.7B-RP | 1.700 M (sin verificar) | no disponible | LFM 1.0 | safetensors/transformers | Modelo base del ajuste, sin cuantizar |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia LFM 1.0 no es una licencia open source plena; conviene revisar sus terminos antes de cualquier uso comercial o redistribucion.
- El modelo esta entrenado y declarado unicamente para ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser un ajuste de rol sobre un modelo de 1.700 millones de parametros, es propenso a alucinaciones, perdida de coherencia en conversaciones largas y errores factuales.
- No se documentan sesgos especificos, pero un ajuste de roleplay puede reproducir estereotipos presentes en los datos de entrenamiento.
- La longitud de contexto no esta publicada, lo que impide planificar conversaciones largas con garantias.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "lower quality".
- El modelo requiere codigo personalizado (custom_code) en transformers; el uso con otras librerias puede requerir conversion.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face; no se debe inferir el tamano exacto a partir de los pesos.
- No consta soporte de tool calling ni de agentes, por lo que no es adecuado para automatizaciones que dependan de llamadas a funciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-1.7B-RP-i1-GGUF
- Modelo base: https://huggingface.co/Anon170/LFM3-1.7B-RP
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/LFM3-1.7B-RP-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#LFM3-1.7B-RP-i1-GGUF
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
