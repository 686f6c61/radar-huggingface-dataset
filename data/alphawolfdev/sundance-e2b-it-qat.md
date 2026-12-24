# alphawolfdev/Sundance-E2B-it-qat

## Resumen
Sundance-E2B-it-qat es un ajuste fino (fine-tune) de la serie Gemma 4, concretamente sobre `Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF`, publicado por el usuario alphawolfdev en Hugging Face el 24 de diciembre de 2026. Su proposito declarado es la escritura creativa y el roleplay de personajes, con una inclinacion explicita hacia ambientaciones fronterizas del siglo XIX (trails de caravanas, pueblos fronterizos, ranchos, campamentos mineros). El modelo se distribuye en safetensors con 4.628.569.379 parametros en el repositorio (9,3 GB de tamano total) y etiqueta `gemma4_text` como tipo de modelo.

El ajuste se ha orientado a conservar la capacidad de razonamiento paso a paso ("chain of thought") del modelo base, de modo que planifique motivaciones de personajes y mantenga consistencia de escena antes de redactar. Soporta ingles y castellano de forma nativa en dialogo y narracion. Es relevante para desarrolladores e investigadores que necesitan un modelo pequeno de calidad narrativa afinada, ejecutable en GPU de consumo, con licencia no declarada y uso restringido a audiencias adultas por su entrenamiento con literatura adulta.

La informacion publicada es escasa en datos duros (no hay benchmarks, ni licencia, ni ficha de cuantizaciones completa): esta ficha refleja unicamente lo disponible en los metadatos del Hub y en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (tipo declarado en el Hub: `gemma4_text`) |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q4_0` y `Q4_0-Q8_0` en GGUF (segundo con capas de atencion y FFN en `Q8_0`); BF16 completo en safetensors |
| Idiomas soportados | Ingles (en) y castellano (es) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (repo principal) y GGUF (repo gemelo `Sundance-E2B-it-qat-GGUF`) |

## Arquitectura y entrenamiento
La arquitectura concreta no se detalla en la informacion disponible. El modelo se etiqueta como `gemma4_text` y pesa 4.628.569.379 parametros; procede de un modelo base ya "abliterated" (eliminacion de rechazos por via de edicion de pesos) y cuantizado con QAT, lo que explica que la variante principal se ofrezca en safetensors pero existan GGUF listos para ejecutar. No se publican datos sobre tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

El ajuste fino combino tres colecciones de 4.000 muestras cada una: **Timberline**, literatura fronteriza del siglo XIX en ingles y castellano; **Penny**, articulos del *Irish Penny Journal* del siglo XIX, con prosa Victoriana, folclore y humor; y **Nifty**, literatura adulta en ambos idiomas. El resultado son 12.000 muestras orientadas a mantener un registro de epoca consistente y a evitar rechazos rigidos. Se indica que el modelo conserva su capacidad de chain of thought y recomienda desactivar DRY sampling (`0`) cuando se usa, porque penalizaria frases reutilizadas entre el razonamiento interno y la respuesta final.

## Capacidades
- Generacion de narrativa creativa en ingles y castellano, con prosa de epoca y ritmo pausado.
- Roleplay de personajes orientado a ambientaciones del siglo XIX (frontera, salones, corrales, campamentos mineros).
- Adaptacion a otros generos narrativos: misterio, drama gotico, aventura, romance y ficcion contemporanea o especulativa.
- Cadena de pensamiento ("chain of thought") conservada para planificar motivaciones, mantener coherencia de escena y evitar contradicciones.
- Dialogo bilingue natural y alternable entre ingles y castellano dentro de una misma escena.
- Produccion de documentos narrativos de epoca: cartas, entradas de diario, descripciones.
- Temas adultos y conflicto áspero sin filtros (etiqueta `nsfw`, restringido a mayores de 18 anos).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni generacion de codigo especifica de este ajuste.

## Casos de uso
- **Escritura asistida de novela historica:** redactar capitulos y dialogos con registro de epoca para novelas ambientadas en la frontera del siglo XIX, aprovechando la coleccion *Timberline* y su vocabulario concreto de caravanas, ranchos y campamentos mineros.
- **Roleplay de personajes en aplicaciones de ficcion interactiva:** mantener voces de personaje consistentes a lo largo de conversaciones multi-turno con planificacion previa gracias al chain of thought conservado.
- **Generacion de cartas y diarios in-universe:** producir correspondencia, entradas de diario o articulos de prensa de epoca para juegos de rol de mesa, productos transmedia o archivos de worldbuilding.
- **Prototipado de narrativa generativa en local:** integrar el GGUF `Q4_0` en un servidor de inferencia local (llama.cpp, Ollama) para juegos narrativos o prototipos de ficcion interactiva en maquinas con 8 GB de VRAM, sin dependencia de APIs externas.
- **Contenido bilingue ingles-castellano:** generar escenas y dialogos alternando idioma para productos de ficcion con audiencia hispanohablante y angloparlante, manteniendo registro y personajes.
- **Generacion de ficcion para adultos (18+):** escribir romance y drama maduro sin rechazos por decencia, para editoriales o plataformas con verificacion de edad.
- **Aumentacion de datos literarios:** producir corpus sintetico etiquetado como prosa victoriana o fronteriza para entrenar clasificadores de estilo o modelos posteriores, siempre evaluando calidad y sesgos antes de usarlo.
- **Demos de creatividad en laboratorio:** exponer el modelo en cuadernos o demos para evaluar el efecto del QAT+abliteration en la calidad narrativa frente al modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 8 GB o mas para las variantes GGUF `Q4_0` y `Q4_0-Q8_0`; 12–16 GB o mas para el modelo completo en BF16 (safetensors de 9,3 GB).
- GPU recomendadas: no se indican modelos concretos. Por tamano de pesos, el BF16 completo encaja en GPU de 12–16 GB (RTX 4070 Ti, RTX 4080, RTX 4090, A10, L4, A100/H100 sin problema). Las variantes GGUF `Q4_0` caben en GPU de consumo de 8 GB.
- Cabe en GPU de consumo: si, con las cuantizaciones GGUF (8 GB+).
- Opciones de despliegue: llama.cpp y Ollama para los GGUF del repo gemelo `Sundance-E2B-it-qat-GGUF`; transformers o vLLM/TGI para la version safetensors. La model card no confirma compatibilidad probada con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. La model card recomienda los parametros `--temp 1.0 --top-k 64 --top-p 0.95 --min-p 0.05 --repeat-penalty 1.05 --repeat-last-n 64` con DRY desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-E2B-it-qat | 4.628.569.379 | no disponible | Narrativa y roleplay siglo XIX, en/es | no disponible | HF (safetensors y GGUF) |
| Huihui-gemma-4-E2B-it-qat (base) | no disponible | no disponible | Base abliterated sobre Gemma 4 E2B; sin ajuste literario | no disponible | HF (GGUF y safetensors) |
| Gemma 4 E2B (familia original) | no disponible | no disponible | Modelo generalista de Google, sin ajuste narrativo | licencia Gemma (terminos disponibles en Google) | HF y Vertex AI |
| Otros fine-tunes narrativos de Gemma 2B/E2B | no disponible | no disponible | Roleplay y escritura creativa | variable (muchos sin licencia declarada) | HF |

No se dispone de datos de rendimiento numerico para establecer comparativas cuantitativas con estos modelos.

## Limitaciones y advertencias
- Sesgos: el modelo se entrena con literatura victoriana y de frontera decimononica, epocas con racismo, colonialismo y estereotipos de genero documentados; puede reproducirlos en la narrativa.
- Riesgo de alucinacion: al ser un modelo pequeno (4,6 B parametros) y afinado sobre solo 12.000 muestras, la fidelidad factual fuera de estilos literarios es limitada; no debe usarse como fuente de datos historicos sin verificacion.
- Contenido adulto: etiquetado `nsfw` y `not-for-all-audiences`; restringido a mayores de 18 anos.
- Licencia: no disponible. No se puede confirmar uso comercial ni las obligaciones heredadas del modelo base; antes de produccion hay que verificar la licencia del modelo ascendente `Huihui-gemma-4-E2B-it-qat` y, en ultima instancia, la de Gemma.
- Idioma: solo ingles y castellano; no se garantiza calidad en otros idiomas.
- Contexto: no se indica la longitud de contexto soportada; el comportamiento en conversaciones largas no esta documentado.
- Cadena de pensamiento: al conservarla, la salida puede incluir etiquetas think; el autor recomienda DRY a `0` para no penalizar la respuesta final. Las aplicaciones de produccion deben filtrar esas etiquetas si no se quieren exponer.
- Version con Q4_0: la cuantizacion puede degradar prosa detallada en comparacion con BF16 o `Q4_0-Q8_0`; la model card sugiere esta ultima para mayor detalle.
- Calidad de la ficha: el repo tiene 0 descargas y 0 likes en el momento de consulta, sin comunidad ni validacion independiente.

## Enlaces
- Repositorio principal en Hugging Face: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat
- Variante GGUF: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF
- Papers, blogs, demos u otros enlaces adicionales: no disponibles en la informacion proporcionada.
