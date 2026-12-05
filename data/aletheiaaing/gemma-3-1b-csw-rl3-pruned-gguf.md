# AletheiaAING/gemma-3-1b-csw-rl3-pruned-gguf

## Resumen

gemma-3-1b-csw-rl3-pruned-gguf es una cuantizacion GGUF de 8 bits del modelo de 1B parametros de Google Gemma 3, ajustado por AletheiaAING para dos tareas concretas de generacion de texto en 37 lenguas africanas: code-switching (mezcla natural de dos idiomas en una misma frase) y reescritura rica en modismos. El modelo parte de google/gemma-3-1b-it y ha sido podado en vocabulario para reducir el tamano del archivo a unos 877 MB, con 822.510.208 parametros reales segun los safetensors del repositorio base.

La propuesta es deliberadamente acotada: no traduce ni es un asistente general, sino que transforma texto segun tareas etiquetadas (`hm` para code-switching, `ood` para reescritura idiomatica) usando codigos ISO de tres letras para indicar lengua base y lengua de mezcla. Esta pensado para ejecutarse en CPU de portatil con llama.cpp, sin GPU, lo que lo situa en la franja de modelos ligeros orientados a generacion de datos sinteticos y aumento de datasets para lenguas de bajos recursos.

Su relevancia actual radica en el nicho: cubre yoruba, hausa, igbo, suajili, zulu, xhosa, amharico, somali, ruandes, lingala, luganda, chichewa, shona, sesoto, setsuana, malgache, wolof, ewe, twi, oromo y tigrina, entre otras, con un formato de salida que incluye un bloque `<dev>` con los terminos mezclados o los modismos empleados, util para etiquetado y evaluacion de detectores de code-switching.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajustado y podado en vocabulario |
| Parametros totales | 822.510.208 (0,82B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: `csw-gemma3-1b-rl3-pruned-Q8_0.gguf`) |
| Idiomas soportados | 37 lenguas africanas: yo, ha, ig, sw, zu, xh, af, am, so, rw, ln, lg, sn, ny, st, tn, mg, wo, ee, tw, om, ti, entre otras |
| Licencia | other (uso comercial y no comercial con atribucion a AletheiaAING y sujeta a los Terminos de Uso de Gemma) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de google/gemma-3-1b-it, la variante instruct de 1B parametros de la familia Gemma 3. Sobre esa base, AletheiaAING aplico un ajuste por refuerzo identificado en el nombre como `rl3` (tercera iteracion de RL segun la convencion del autor) y una poda de vocabulario que reduce el archivo a 877 MB en Q8_0. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas como DPO, RLHF clasico o decodificacion especulativa.

La innovacion principal no esta en la arquitectura sino en el diseno de tareas y en el formato de salida: el modelo acepta una unica instruccion de usuario con la forma `<tarea> [+<switch>]:  TEXTO` (dos espacios tras los dos puntos) y devuelve `[<switch>]<dev>termino uno | termino dos</dev> texto`. El bloque `<dev>` actua como anotacion explicita de los segmentos mezclados o de los modismos empleados, lo que convierte la salida en dato etiquetado directamente utilizable. El autor indica que se debe usar el tokenizer incluido en el repositorio y escribir las etiquetas como texto plano.

## Capacidades

- Code-switching controlado: dado un texto en ingles (`eng_hm`) o en la lengua base (`m_hm`), genera la misma idea mezclando phrases de la lengua de cambio indicada.
- Reescritura idiomatica: convierte texto plano en una version coloquial con refranes y comparaciones (`eng_ood`, `m_ood`).
- Reescritura idiomatica sobre texto ya mezclado (`hm_ood`), preservando el code-switching.
- Anotacion de segmentos: el bloque `<dev>` lista los terminos mezclados o los modismos usados, habilitando su uso como generador de datos etiquetados.
- Generacion de texto conversacional de un solo turno (el autor recomienda enviar un unico mensaje de usuario, sin system prompt).
- Cobertura multilingue en 37 lenguas africanas con pares de mezcla predefinidos.
- No realiza traduccion literal; el autor lo desaconseja explicitamente para esa tarea.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Aumento de datos de instrucciones para chat: tomar datasets de instrucciones en ingles o en una sola lengua y convertirlos con `eng_hm` o `m_hm` en variantes code-switched, de modo que los asistentes aprendan a manejar mensajes donde el usuario mezcla idiomas, algo habitual en contextos urbanos africanos.
- Generacion de guiones para ASR y TTS: producir frases mezcladas para que hablantes nativos las lean en grabaciones, y listas de palabras con los segmentos cambiados; el bloque `<dev>` facilita la alineacion y la revision posterior.
- Pruebas de robustez de sistemas de PLN: fabricar entradas mezcladas para comprobar como responden chatbots, traductores, detectores de idioma y modelos de NER o analisis de sentimiento ante code-switching no visto en entrenamiento.
- Entrenamiento y evaluacion de detectores de code-switching: los spans marcados en `<dev>` sirven como etiquetas debiles para modelos de deteccion de cambios de lengua.
- Copy y dialogos con tono natural: reescribir textos planos con `ood` para ficcion, dialogos de videojuegos, publicaciones en redes o anuncios, con revision posterior por un hablante nativo.
- Didactica de lenguas: mostrar a estudiantes como los hablantes reales alternan lenguas y que refranes emplean, usando las salidas como material de ejemplo.
- Generacion masiva de variantes para entrenar modelos propios: muestrear varias salidas por prompt (o aplicar MBR para seleccionar la mejor) y filtrar antes de incorporarlas a un corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo Q8_0 ocupa 877 MB y cabe en RAM de cualquier portatil moderno (recomendables 2-4 GB de RAM libre para el proceso completo).
- GPU recomendadas: no aplica; el autor indica explicitamente que funciona en CPU con llama.cpp. Cualquier GPU consumer (RTX 3060 en adelante) puede ejecutarlo por completo en VRAM, pero no es necesario.
- Cabe en GPU consumer: si, en cualquier GPU con 2 GB o mas de VRAM, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: llama.cpp (libreria declarada), y por compatibilidad de formato GGUF, tambien Ollama y otros runners basados en llama.cpp; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-1b-csw-rl3-pruned-gguf | 0,82B | no disponible | Code-switching e idiomas en 37 lenguas africanas | other (atribucion + terminos Gemma) | GGUF Q8_0 en HF |
| google/gemma-3-1b-it | 1B | no disponible en la informacion | Asistente general instruct | Gemma Terms of Use | Pesos originales en HF |
| Modelos de traduccion dedicados (p. ej. NLLB-200) | variable | variable | Traduccion multilingue | variable | variable |

La comparacion directa con alternativas especializadas en code-switching para lenguas africanas no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia es de especializacion y tamano (vocabulario podado, cuantizacion Q8_0), no de capacidad general.

## Limitaciones y advertencias

- El autor advierte que todo lo que genera el modelo es sintetico y debe filtrarse y revisarse por un hablante nativo antes de usarse en produccion.
- No es un modelo de traduccion; usarlo como tal produce resultados no fiables.
- Requiere respetar estrictamente el formato de prompt (etiquetas en texto plano, codigos de tres letras, dos espacios tras los dos puntos) y el tokenizer del repositorio; desviarse invalida la salida.
- Si el bloque `<dev>` no aparece, la salida debe considerarse invalida y volver a muestrearse, lo que implica logica de validacion en el pipeline.
- Los pares de lenguas para `hm` estan limitados a los listados en la tabla del autor; no se puede mezclar cualquier combinacion.
- No se documentan sesgos especificos, pero al derivar de Gemma 3 hereda los sesgos del modelo base y de los datos de ajuste, no descritos.
- Riesgo de alucinacion en modismos y expresiones: el modelo puede producir refranes o comparaciones plausibles pero inexistentes, por lo que la revision nativa es imprescindible.
- La licencia exige atribucion a AletheiaAING en productos, servicios, articulos o datasets derivados, y se suman los Terminos de Uso de Gemma de Google; conviene revisar ambas antes de un uso comercial.
- El contexto maximo no esta documentado, lo que dificulta planificar entradas largas.
- El modelo tiene 184 descargas y 0 likes en el momento de la ficha, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AletheiaAING/gemma-3-1b-csw-rl3-pruned-gguf
- Perfil del autor: https://huggingface.co/AletheiaAING
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Terminos de Uso de Gemma: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
