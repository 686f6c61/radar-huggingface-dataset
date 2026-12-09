# AfriSpeech/afrigloss-opus-mt-en-sw

## Resumen

AfriSpeech/afrigloss-opus-mt-en-sw es un modelo de traduccion automatica ingles-swahili (kiswahili) desarrollado por AfriSpeech dentro del marco Afri-Gloss-MT. Se trata de un fine-tuning de MarianMT, la arquitectura encoder-decoder de tipo transformer de la familia OPUS-MT, con 74.380.359 parametros, concebido especificamente para resolver un problema recurrente en traduccion especializada: el control de terminologia. El modelo acepta terminos objetivo inyectados en la frase origen entre corchetes angulares y los preserva de forma fiable en la salida.

La propuesta central es la "traduccion restringida por glosario en modo zero-shot": el usuario o un sistema de recuperacion de diccionario inserta el termino destino deseado en el texto fuente, y el modelo lo mantiene en la traduccion generada. Esto resulta relevante para dominios donde la consistencia terminologica es critica (legal, medico, administrativo, documentacion tecnica) y donde los modelos genericos tienden a variar la eleccion lexica entre segmentos.

El modelo es ligero (repo de 0,6 GB, pesos en safetensors), esta pensado para despliegue rapido tanto en CPU como en GPU y se distribuye bajo licencia CC-BY-NC 4.0, es decir, solo para uso no comercial. Su ambito linguistico se limita al par ingles-swahili.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT, familia OPUS-MT) |
| Parametros totales | 74.380.359 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | ingles (en) y swahili (swh) |
| Licencia | CC-BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MarianMT, un transformer encoder-decoder disenado originalmente para traduccion automatica neuronal y optimizado para inferencia rapida en CPU y GPU. Con aproximadamente 74 millones de parametros, se situa en el rango de los modelos de traduccion ligeros, lo que explica su tamano de repositorio de 0,6 GB.

El fine-tuning se realizo bajo el marco Afri-Gloss-MT sobre el subconjunto `sw` del dataset `AfriSpeech/gloss-mt-train-en`. Segun la model card, el entrenamiento se llevo a cabo "hasta convergencia" sobre corpus paralelos completos multi-version procedentes de `AfriSpeech/africa-corpus` y `AfriSpeech/african-corpus-jw`, con sustituciones in-place de fragmentos nominales verificadas al 100 %. La innovacion tecnica principal es precisamente ese mecanismo de sustitucion in-place: los terminos destino se insertan entre corchetes angulares en la frase origen y el modelo aprende a reproducirlos en la traduccion de forma fluida. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica ingles a swahili (kiswahili) de texto plano.
- Traduccion restringida por glosario en modo zero-shot: preserva terminos objetivo insertados como `<termino>` en la frase origen.
- Control terminologico in-place sobre fragmentos nominales, entrenado con sustituciones verificadas al 100 %.
- Generacion con busqueda por haces (la model card usa `num_beams=4` y `max_length=128` en el ejemplo).
- Despliegue ligero en CPU y GPU gracias al tamano reducido del modelo.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion legal y administrativa: el equipo inserta los terminos juridicos normalizados entre corchetes angulares y el modelo los mantiene, garantizando consistencia entre clausulas y documentos.
- Localizacion de manuales tecnicos: se precargan los terminos de producto y componentes desde un glosario corporativo, evitando variaciones lexicas entre capitulos.
- Traduccion de material medico y sanitario: la inyeccion de terminologia clinica estandarizada reduce el riesgo de traducciones ambiguas en prospectos e informes.
- Post-edicion asistida en agencias de traduccion: el traductor define el glosario del cliente y el modelo produce borradores ya alineados con la terminologia acordada, reduciendo el esfuerzo de revision.
- Traduccion de contenido institucional y de ONG en Africa Oriental: el modelo ligero se ejecuta en infraestructura modesta y permite desplegar servicios de traduccion en entornos con recursos limitados.
- Integracion en pipelines de gestion terminologica: un sistema de recuperacion de diccionario inserta automaticamente los terminos y el modelo devuelve la traduccion restringida, encajando en flujos de traduccion automatica asistida por computadora.
- Prototipado rapido de servicios de traduccion en CPU: al ser un MarianMT de 74 millones de parametros, se puede servir en contenedores sin GPU para validar productos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con pesos en safetensors de aproximadamente 0,3 GB en fp32, la inferencia cabe holgadamente en cualquier GPU consumer moderna e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; no requiere A100 ni H100. Una RTX 4090 o una GPU integrada reciente son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de los ultimos anos, y tambien en CPU.
- Opciones de despliegue: `transformers` con `MarianMTModel` y `MarianTokenizer` (metodo documentado en la model card); el formato Marian es compatible con herramientas de traduccion como Marian NMT y con servidores de inferencia que soporten modelos Marian.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriSpeech/afrigloss-opus-mt-en-sw | 74,4 M | no disponible | en, swh | CC-BY-NC 4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-sw | no disponible en la informacion | no disponible | en, swh | no disponible | Hugging Face |
| Modelos NLLB de Meta (variantes en-sw) | no disponible en la informacion | no disponible | multilingue | no disponible | Hugging Face |

La comparativa se limita a categorias generales porque la informacion proporcionada no incluye datos de rendimiento de alternativas. La diferencia funcional clave del modelo de AfriSpeech frente a un OPUS-MT estandar es el control de glosario in-place, que los modelos genericos no ofrecen de forma nativa.

## Limitaciones y advertencias

- Licencia CC-BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del titular.
- Ambito linguistico restringido al par ingles-swahili; no cubre otras lenguas africanas ni traduccion inversa swahili-ingles de forma documentada.
- Riesgo de alucinacion y de traduccion incorrecta en segmentos fuera del dominio de entrenamiento, especialmente con terminologia muy especializada no presente en el glosario.
- El mecanismo de glosario depende de que el termino se inserte correctamente entre corchetes angulares en la frase origen; una sustitucion mal formada puede degradar la salida.
- No se documentan sesgos especificos, pero al entrenarse sobre corpus paralelos concretos puede heredar sesgos de esas fuentes.
- Longitud de contexto no documentada; el ejemplo de la model card usa `max_length=128`, lo que sugiere un uso orientado a segmentos cortos o medianos.
- No se aportan datos de benchmarks, por lo que la calidad real frente a alternativas debe validarse con evaluaciones propias antes de produccion.
- El modelo tiene un numero muy bajo de descargas (21) y cero likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AfriSpeech/afrigloss-opus-mt-en-sw
- Coleccion Afri-Gloss-MT Models: https://huggingface.co/collections/AfriSpeech/afri-gloss-mt-models-6adce3a3c13c6a86f07b6e6d
- Dataset de entrenamiento: https://huggingface.co/datasets/AfriSpeech/gloss-mt-train-en
- Licencia CC-BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Paper citado (Owusu, 2026, arXiv preprint): referencia en la model card, sin URL disponible
