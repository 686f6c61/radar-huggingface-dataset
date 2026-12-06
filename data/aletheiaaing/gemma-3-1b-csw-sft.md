# AletheiaAING/gemma-3-1b-csw-sft

## Resumen

gemma-3-1b-csw-sft es un ajuste fino supervisado (SFT) del modelo google/gemma-3-1b-it, desarrollado por AletheiaAING, orientado a dos tareas concretas de generacion de texto en 37 lenguas africanas: la alternancia de codigos (code-switching, etiqueta `hm`) y la reescritura con abundancia de modismos (etiqueta `ood`). El modelo recibe una instruccion con un formato estricto de etiquetas en angulo y devuelve texto donde mezcla la lengua base con frases de una segunda lengua, o bien reescribe el contenido con expresiones idiomaticas propias de un hablante nativo.

Se trata de la variante "supervised-only" de la familia de modelos csw de AletheiaAING; el autor indica que su chrF++ es practicamente identico al del mejor modelo de la familia, pero que rompe el formato de salida con mas frecuencia (92% de salidas validas frente al 97% o mas del modelo `gemma-3-1b-csw-best`). Por ello recomienda esta variante solo cuando se priorice simplicidad de entrenamiento sobre robustez de formato.

El modelo tiene 999.885.952 parametros (aproximadamente 1B), se distribuye en safetensors con un repositorio de 8,1 GB y esta pensado como generador de datos sinteticos y herramienta de estres para sistemas de PLN en lenguas africanas, no como modelo conversacional de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), ajuste fino SFT de google/gemma-3-1b-it |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; el autor no documenta GGUF ni otras) |
| Idiomas soportados | yo, ha, ig, sw, zu, xh, af, am, so, rw, ln, lg, sn, ny, st, tn, mg, wo, ee, tw, om, ti (37 lenguas africanas segun la model card) |
| Licencia | other (uso comercial y no comercial libre con atribucion a AletheiaAING; se aplican ademas los Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3 con aproximadamente 1B parametros. Sobre esa base se aplica un ajuste fino supervisado (SFT) especifico para las tareas de code-switching e idiomatizacion, sin que la model card detalle el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor describe esta variante como "supervised-only", lo que sugiere que el pipeline se limita a SFT y no incluye etapas posteriores de alineamiento preferencial.

La innovacion principal no reside en la arquitectura, sino en el formato de control: el modelo se activa mediante etiquetas en angulo (`<hm>`, `<ood>`) seguidas de codigos de lengua de tres letras (`<yor>`, `<eng>`, etc.) y un bloque de salida `<dev>` que enumera las frases alternadas o los modismos empleados. Ese bloque `<dev>` convierte la salida en datos etiquetados a nivel de span, util para entrenar o evaluar detectores de code-switching. El modelo no realiza traduccion plana; su funcion es transformar el registro y la mezcla linguistica de un texto dado.

## Capacidades

- Code-switching controlado (`hm`): inserta frases de una lengua secundaria en un texto en la lengua base, con pares de lenguas predefinidos en la tabla de la model card.
- Reescritura idiomatica (`ood`): reformula un texto en lenguaje coloquial y vivo, con refranes, comparaciones y expresiones propias de hablantes nativos.
- Combinacion `hm_ood`: reescribe un texto ya alternado manteniendo la alternancia y anadiendo modismos.
- Etiquetado de spans mediante el bloque `<dev>`, que lista las frases alternadas o los modismos utilizados.
- Generacion de texto e instrucciones conversacionales a partir de entradas en ingles o en lengua base.
- Soporte de 37 lenguas africanas, incluidas yoruba, hausa, igbo, swahili, zulu, xhosa, afrikaans, amharico, somali, ruandes, lingala, luganda, shona, chichewa, sesoto, setsuana, malgache, wolof, ewe, twi, oromo y tigrinya.
- No soporta tool calling ni function calling segun la informacion disponible.
- No dispone de modo de razonamiento extendido ni de vision o audio; es un modelo exclusivamente de texto.

## Casos de uso

- Generacion de datos de chat e instrucciones: tomar datasets de instrucciones en ingles o en una sola lengua y convertirlos a versiones con alternancia (`eng_hm`, `m_hm`) para entrenar asistentes que respondan a como la gente escribe realmente en contextos multilingues africanos.
- Datos para ASR y TTS: producir frases alternadas para guiones de locucion, texto de entrenamiento de modelos de voz y listas de palabras con las frases mezcladas, revisando siempre el texto con un hablante nativo antes de grabar.
- Pruebas de estres de sistemas de PLN: generar entradas mezcladas para comprobar la robustez de chatbots, traductores, detectores de idioma y modelos de sentimiento o NER frente a entradas que alternan lenguas.
- Entrenamiento y evaluacion de detectores de code-switching: el bloque `<dev>` proporciona spans etiquetados directamente utilizables como supervision para detectores de alternancia de codigos.
- Copy y dialogo con registro natural: reescribir textos planos en estilo idiomatico (`ood`) para relatos, dialogos de videojuegos, publicaciones en redes o textos publicitarios, con revision posterior por un nativo.
- Ensenanza de lenguas: mostrar a estudiantes como los hablantes mezclan lenguas y que refranes y expresiones emplean en cada contexto.
- Aumento de datos para modelos propios: muestrear varias salidas por prompt (o aplicar MBR para seleccionar la mejor) y filtrar las validas para ampliar corpus de entrenamiento.

## Benchmarks y rendimiento

La model card unicamente reporta la tasa de validez de formato y una comparacion cualitativa de chrF++ frente al modelo `gemma-3-1b-csw-best`. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar de PLN.

| Metrica | gemma-3-1b-csw-sft | gemma-3-1b-csw-best |
|---|---|---|
| Salidas de code-switching con formato valido | 92% | 97% o mas |
| chrF++ | practicamente identico al mejor modelo (sin cifra publicada) | referencia de la familia |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 2 GB para los pesos (1B parametros) mas overhead de activaciones y cache KV; con contexto corto cabe holgadamente en 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1-1,5 GB de pesos; en 4 bits, en torno a 0,6-0,8 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna con 6-8 GB de VRAM.
- Opciones de despliegue: transformers con el tokenizer del repositorio (requisito explicito del autor), y en teoria vLLM, TGI o llama.cpp si se generan conversiones, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-1b-csw-sft | 999.885.952 | no disponible | Code-switching e idiomatizacion en 37 lenguas africanas | other (atribucion + Gemma Terms) | Hugging Face, 84 descargas |
| gemma-3-1b-csw-best | no disponible (misma familia, ~1B) | no disponible | Igual, con mayor robustez de formato (97%+) | other (atribucion + Gemma Terms) | Hugging Face, mismo autor |
| google/gemma-3-1b-it | ~1B | no disponible | Modelo base conversacional multilingue | Gemma Terms of Use | Hugging Face, ampliamente disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de validez de formato del 92% en salidas de code-switching: aproximadamente una de cada doce salidas puede no respetar la estructura `<switch><dev>...</dev> texto`, por lo que hay que validar y remuestrear.
- El autor recomienda explicitamente usar `gemma-3-1b-csw-best` para la mayoria de usos; esta variante queda para escenarios donde se prefiera el pipeline supervised-only.
- El modelo no traduce: no debe emplearse como traductor entre lenguas.
- Requiere un formato de prompt estricto (etiquetas en angulo, codigos de tres letras, dos espacios tras los dos puntos) y el tokenizer del repositorio; desviarse de ese formato degrada la salida.
- Los pares de lenguas para `hm` estan limitados a los documentados en la tabla de la model card; no se acepta cualquier combinacion.
- Todo el contenido generado es sintetico: debe filtrarse y revisarse por hablantes nativos antes de usarlo en produccion, especialmente en datos de voz o material didactico.
- Riesgo de alucinacion en la generacion de modismos y expresiones: puede producir refranes inexistentes o mal atribuidos.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Restricciones de licencia: el uso comercial es libre con atribucion a AletheiaAING y conservacion del aviso, pero se anaden los Gemma Terms of Use de Google, que imponen condiciones adicionales.
- No hay informacion sobre la longitud de contexto soportada ni sobre el rendimiento en contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AletheiaAING/gemma-3-1b-csw-sft
- Perfil del autor: https://huggingface.co/AletheiaAING
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Gemma Terms of Use: no disponible en la informacion proporcionada (referenciado en la model card)
- Paper, blog o demo: no disponible en la informacion proporcionada
