# divinetribe/Vision-Narrator-0.8B-4bit-mlx

## Resumen

Vision Narrator 0.8B (4-bit MLX) es un modelo vision-lenguaje de pequeno tamano desarrollado por divinetribe (Nice Dreamz) y afinado a partir de Qwen/Qwen3.5-0.8B. Su proposito es asistir a personas ciegas y con baja vision respondiendo preguntas sobre imagenes capturadas con la camara de un telefono, con ejecucion completamente offline en el dispositivo. Es el modelo que impulsa la aplicacion RealTime AI Cam, disponible en App Store y Google Play.

La version v09 del modelo se ha reentrenado sobre preguntas reales del dataset VizWiz, priorizando que la respuesta aparezca primero (si/no, un numero, un color o el texto impreso) en lugar de una descripcion generica de la escena. Segun la model card, esta version alcanza un 66.4% de precision global en VizWiz (frente al 46.1% de la v08) y un 92.0% de acierto al declarar "no puedo saberlo" en fotos no respondibles.

El modelo combina una torre de vision a precision completa con la mitad lingueistica cuantizada a 4 bits (afin, tamano de grupo 64), lo que da un artefacto de aproximadamente 620 MB que cabe en un iPhone 14 Pro Max. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (torre de vision + LLM), formato MLX |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en la mitad lingueistica (afin, group size 64); torre de vision a precision completa |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4-bit |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un modelo vision-lenguaje de la familia Qwen3.5, y se distribuye como finetune (relacion `finetune` respecto al modelo base) en formato MLX. La innovacion principal descrita es el tratamiento asimetrico de la cuantizacion: la mitad lingueistica se comprime a 4 bits, mientras que la torre de vision permanece a precision completa porque, segun el autor, comprimirla degradaba la lectura de importes monetarios (96.2% de precision con vision a 8 bits y 91.5% con vision a 4 bits, frente al rendimiento sin comprimir).

El entrenamiento de la v09 se realizo sobre preguntas que personas ciegas formularon sobre fotos propias, extraidas del dataset VizWiz (referencias arXiv:1802.08218 y arXiv:2002.08565). El ajuste se orienta a tres comportamientos: responder primero y describir despues, admitir explicitamente cuando la imagen no permite responder, y mantener la utilidad en tareas de lectura de correo y descripcion de entornos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto a partir de imagen (image-to-text) y respuesta a preguntas visuales (VQA).
- Respuesta con prioridad al dato: si/no, numeros, colores, nombres o texto impreso antes de cualquier descripcion.
- Descripcion de escenas con referencias espaciales ("a tu izquierda", "justo delante").
- Lectura de documentos: identifica tipo de documento, remitente, importe y consecuencias (por ejemplo, fecha de corte de suministro).
- Declaracion explicita de incapacidad de respuesta cuando la foto es oscura, borrosa o esta recortada, con sugerencia de accion correctiva.
- Conversacion multi-turno segun los tags del modelo (`conversational`).
- Ejecucion offline en dispositivo (on-device) sobre Apple Silicon, con despliegue en iOS y Android.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo de pregunta y modo de descripcion mediante system prompts diferenciados.

## Casos de uso

- Asistencia a personas ciegas en lectura de correspondencia: el usuario fotografia una carta o factura y pregunta que es; el modelo responde con el tipo de documento, el remitente, el importe y la fecha limite, evitando descripciones irrelevantes.
- Identificacion de estado de objetos cotidianos: preguntas del tipo "esta encendida la luz?" o "esta llena la taza?" se responden con un si/no directo seguido de una breve justificacion, lo que reduce la carga cognitiva en uso por voz.
- Descripcion de entornos para orientacion: el modo describe informa de obstaculos cercanos y su posicion relativa ("un colchon delante que bloquea la mayor parte de la habitacion"), util para desplazamientos en interiores.
- Verificacion de paneles y electrodomesticos: lectura de indicadores luminosos y botones (por ejemplo, comprobar si el piloto de "Add Water" de una cafetera esta encendido), con la limitacion conocida sobre indicadores de direccion de ascensores.
- Aplicaciones moviles de accesibilidad offline: integracion en apps iOS y Android que requieren privacidad total, ya que el modelo corre en el dispositivo sin enviar imagenes a la nube.
- Prototipado de asistentes visuales de bajo coste: al ocupar aproximadamente 620 MB y ejecutarse en un iPhone 14 Pro Max, sirve como base para demos y productos en hardware movil sin GPU dedicada.
- Filtrado de calidad de captura: el modelo detecta fotos oscuras o recortadas y devuelve instrucciones de recaptura, lo que puede usarse como paso previo en pipelines de digitalizacion de documentos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 295 preguntas de VizWiz con imagenes excluidas del entrenamiento, con la metrica estandar de VizWiz (acuerdo con 10 respuestas humanas):

| Metrica | v08 | v09 |
|---|---|---|
| Precision global | 46.1% | 66.4% |
| Preguntas de si/no | 10.9% | 62.5% |
| Preguntas numericas | 47.3% | 61.3% |
| Otras preguntas | 50.2% | 60.7% |
| Acierto al decir "no puedo saberlo" en fotos no respondibles | 78.0% | 92.0% |
| Respuesta colocada en primer lugar | 34.6% | 65.8% |

Prueba interna de descripcion: 192/200 hechos correctos en v09 frente a 194/200 en v08. Prueba de lectura de correo: sin variacion significativa segun la model card.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto ocupa aproximadamente 620 MB (repo de 1.3 GB); se ejecuta en memoria unificada de Apple Silicon.
- GPU recomendadas: no disponible; el modelo esta orientado a Apple Silicon (MLX) y a moviles.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se documenta soporte para GPU NVIDIA ni CUDA.
- Despliegue: libreria `mlx` y `mlx_vlm` (funciones `load`, `generate` y `apply_chat_template`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se ha validado su funcionamiento completamente offline en un iPhone 14 Pro Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vision Narrator 0.8B 4-bit MLX | no disponible (base Qwen3.5-0.8B) | no disponible | VQA de accesibilidad, on-device | Apache 2.0 | Hugging Face, app iOS/Android |
| Qwen/Qwen3.5-0.8B (modelo base) | 0.8B (segun denominacion) | no disponible | Vision-lenguaje generalista | no disponible en la informacion | Hugging Face |
| Otros modelos de accesibilidad visual | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades en castellano ni en otros idiomas.
- Debilidad documentada en la interpretacion de indicadores de direccion de ascensores: suele responder que no puede determinarlo; funciona mejor si se pregunta por la flecha iluminada.
- Riesgo de alucinacion mitigado parcialmente por el entrenamiento para declarar incapacidad, pero no eliminado; en documentos financieros conviene verificar manualmente.
- La cuantizacion a 4 bits afecta solo al componente linguistico; modificar la cuantizacion de la torre de vision degrada la lectura de importes (91.5% con vision a 4 bits).
- El rendimiento en moviles se ha validado en un iPhone 14 Pro Max; no se documentan requisitos minimos para Android.
- No se especifican limitaciones de longitud de contexto por falta de datos.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3.5-0.8B, cuyo texto no se detalla en la informacion disponible.
- No se han publicado datos sobre sesgos demograficos o culturales del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Vision-Narrator-0.8B-4bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Codigo fuente en GitHub: https://github.com/nicedreamzapp/RealTimeAICam
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- App Store (iPhone): https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Google Play (Android): https://play.google.com/store/apps/details?id=com.mattmacosko.realtimeaicam
- Dataset VizWiz: https://vizwiz.org/tasks-and-datasets/vqa/
- Paper VizWiz (arXiv:1802.08218): https://arxiv.org/abs/1802.08218
- Paper VizWiz (arXiv:2002.08565): https://arxiv.org/abs/2002.08565
