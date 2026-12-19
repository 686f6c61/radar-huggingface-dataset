# mradermacher/Klyra-350M-NPC-i1-GGUF

## Resumen

Klyra-350M-NPC-i1-GGUF es la coleccion de cuantizaciones GGUF, generadas con metodo imatrix, del modelo Jahirrrr/Klyra-350M-NPC, un modelo de lenguaje pequeno (SLM) de aproximadamente 354 millones de parametros orientado a NPC de videojuego, roleplay, tool calling y function calling. La cuantizacion la publica mradermacher, un conocido creador de quants GGUF del ecosistema Hugging Face, y esta pensada para ejecutar el modelo en hardware muy modesto, incluidos equipos de consumo y entornos embebidos.

El modelo base emplea una arquitectura de la familia LFM2 (segun los tags de la model card) y esta etiquetado como conversacional, con soporte declarado de ingles. El repositorio ofrece un abanico amplio de niveles de cuantizacion, desde IQ1_S (0,2 GB) hasta Q6_K (0,4 GB), lo que permite elegir el equilibrio entre calidad y huella de memoria.

Su relevancia radica en el nicho: modelos de 350 millones de parametros con capacidades de tool calling y orientados a personajes de juego son poco frecuentes, y las cuantizaciones imatrix facilitan su despliegue local con llama.cpp o motores compatibles con GGUF sin necesidad de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tags de la model card: lfm2, transformers) |
| Parametros totales | 354.483.968 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la referencia a la familia LFM2 en los tags. Se trata de un transformer de 354 millones de parametros, etiquetado como SLM (small language model) y disenado para tareas conversacionales, de roleplay y de invocacion de herramientas en el contexto de NPC de videojuego.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Las cuantizaciones publicadas por mradermacher utilizan el metodo imatrix (importance matrix), que pondera los tensores segun su importancia para reducir la perdida de calidad en niveles de cuantizacion bajos.

## Capacidades

- Generacion de texto conversacional orientada a personajes de juego (game-npc) y roleplay.
- Soporte de tool calling y function calling, segun los tags de la model card.
- Capacidad de mantener dialogos conversacionales multi-turno.
- Uso como modelo de lenguaje pequeno (SLM) para tareas acotadas en entornos con recursos limitados.
- Idiomas: ingles.
- Capacidades de razonamiento avanzado, matematicas, vision, audio, modo de pensamiento o agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- NPC de videojuego con dialogo dinamico: el modelo puede generar respuestas de personaje en tiempo real dentro de un motor de juego, ejecutandose en local con una cuantizacion Q4_K_M (0,3 GB) para minimizar la latencia y el consumo de recursos.
- Invocacion de herramientas en juegos (tool calling): gracias a su soporte declarado de function calling, puede decidir acciones del NPC como abrir una tienda, iniciar una mision o cambiar de estado, integr andose con la logica del juego mediante funciones expuestas.
- Prototipado de chatbots de rol en equipos de desarrollo: al ser un modelo de 354M y con cuantizaciones de 0,2-0,4 GB, permite iterar rapidamente en local sin depender de APIs externas.
- Despliegue en dispositivos de borde o embebidos: las cuantizaciones IQ2/IQ3 (0,2-0,3 GB) hacen viable la inferencia en CPU, Raspberry Pi o moviles compatibles con llama.cpp.
- Generacion de dialogos de relleno para mundos abiertos: el modelo puede producir lineas de conversacion para multitudes de NPC con coste computacional minimo por personaje.
- Evaluacion de pipelines de function calling en entornos educativos o de investigacion: su tamano reducido permite estudiar el comportamiento de tool calling en un SLM sin infraestructura de GPU.
- Filtrado o clasificacion conversacional ligera: puede usarse como primera capa para decidir si una interaccion requiere un modelo mayor, reduciendo costes en arquitecturas en cascada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB (IQ1/IQ2) y 0,4 GB (Q6_K) solo para los pesos; con overhead de contexto y runtime, el consumo real sera algo mayor, pero cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tambien funciona en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, integradas con suficiente memoria compartida).
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por el tamano (354M) se espera una generacion muy rapida en CPU y practicamente instantanea en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Klyra-350M-NPC (este) | 354M | no disponible | no disponible | GGUF (i1), transformers | Orientado a NPC, tool calling y roleplay; solo ingles |
| Modelos SLM de ~360M tipo SmolLM2-360M | ~360M | no disponible en esta ficha | no disponible | GGUF, safetensors | Categoria similar de SLM; comparativa de rendimiento no disponible |
| Modelos SLM de ~500M tipo Qwen2.5-0.5B | ~500M | no disponible en esta ficha | no disponible | GGUF, safetensors | Categoria similar; comparativa de rendimiento no disponible |

No se dispone de datos de rendimiento del modelo base ni de comparativas oficiales con alternativas, por lo que la comparacion se limita a tamano, formato y nicho declarado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo entrenado principalmente en ingles, es probable que presente sesgos propios de los datos de entrenamiento, pero no se documentan.
- Riesgo de alucinacion: propio de los SLM de 354M; el conocimiento factual sera limitado y las respuestas pueden ser incoherentes fuera de su dominio de roleplay y tool calling.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no se especifica. No se recomienda su uso en otros idiomas.
- Restricciones de licencia: la licencia no aparece en la informacion disponible, por lo que debe verificarse en el repositorio del modelo base antes de cualquier uso comercial.
- Caveats para produccion: las cuantizaciones IQ1/IQ2 tienen calidad muy reducida (la propia model card las etiqueta como "for the desperate" o "very low quality"); para produccion se recomienda Q4_K_M o superior. El modelo es de nicho y no sustituye a modelos mayores en tareas generales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria publica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Klyra-350M-NPC-i1-GGUF
- Modelo base: https://huggingface.co/Jahirrrr/Klyra-350M-NPC
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Klyra-350M-NPC-GGUF
- Pagina de resumen de quants: https://hf.tst.eu/model#Klyra-350M-NPC-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
