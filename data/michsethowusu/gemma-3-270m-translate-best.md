# michsethowusu/gemma-3-270m-translate-best

## Resumen

`gemma-3-270m-translate-best` es un modelo de traduccion automatica de 270 millones de parametros desarrollado por michsethowusu (Aletheia AI) que traduce de ingles a 77 lenguas africanas. Se construye sobre `google/gemma-3-270m-it` mediante ajuste supervisado (SFT) seguido de aprendizaje por refuerzo con GRPO, y se distribuye con pipeline `translation` en Hugging Face.

El modelo aborda un problema concreto: la cobertura muy limitada de las lenguas africanas en los sistemas de traduccion automatica neuronales de codigo abierto. En lugar de entrenar un modelo multilingue grande, la propuesta comprime la tarea en un transformer decoder-only de 270M parametros (268.098.176 pesos completos) que selecciona el idioma destino por nombre en el prompt y antepone una etiqueta ISO de tres letras a la traduccion.

Su relevancia radica en la relacion tamano-rendimiento: en FLORES+ devtest (subconjunto core de 48 frases, decodificacion greedy) promedia chrF++ 31,7, y 34,1 en el subconjunto extendido, frente a 25,1 y 28,7 antes del RL. En las 44 lenguas compartidas con NLLB-200 se queda a 3,1 chrF++ de NLLB-200-3.3B y a 0,7 de NLLB-200-distilled-600M, con un modelo casi 11 veces menor que el primero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible explicitamente; los ejemplos de vLLM usan `max_model_len=4096` |
| Tipos de cuantizacion | No disponible (los ejemplos usan `bfloat16`) |
| Idiomas soportados | Ingles como origen y 77 lenguas africanas como destino (85 nombres aceptados en el prompt, 8 de ellos zero-shot no soportados) |
| Licencia | `other`: uso comercial gratuito con atribucion obligatoria a "Translation models by Aletheia AI" y cita del paper; aplican ademas los Gemma Terms of Use y la Prohibited Use Policy |
| Formato de pesos | `safetensors` |
| Tamano del repositorio | 1,1 GB |
| Modelo base | `google/gemma-3-270m-it` |
| Libreria | `transformers` |
| Pipeline | `translation` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 (`gemma3_text`) con 268 millones de parametros. No es un modelo MoE ni hibrido: toda la capacidad se activa en cada token. Hereda la tokenizacion y la plantilla de chat de `google/gemma-3-270m-it`, lo que permite reutilizar el ecosistema de herramientas de Gemma 3 (transformers, vLLM, TGI).

El entrenamiento consta de dos fases: primero un ajuste supervisado sobre el modelo instruct base, y despues aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization). El efecto del RL es medible: en FLORES+ devtest el chrF++ pasa de 25,1 a 31,7 en el subconjunto core y de 28,7 a 34,1 en el extendido. El modelo esta especializado en una unica direccion, ingles a lengua africana, y la seleccion del idioma destino se hace por nombre en el prompt, no por codigo ISO. Como salida, el modelo emite una etiqueta de tres letras seguida de un espacio y la traduccion, que el usuario debe recortar.

El protocolo de inferencia es parte del diseno: un unico turno de usuario con el formato exacto `Translate the text to {Language}:  {English text}` (dos espacios tras los dos puntos), sin mensaje de sistema, decodificacion greedy (`do_sample=False`), `max_new_tokens` de 256 para una frase o alrededor de 1.024 para un parrafo, y parada en `<end_of_turn>` (id 106) o `<eos>` (id 1). El beam search con 4 haces mejora +0,66 chrF++ respecto a greedy, mientras que una penalizacion de repeticion de 1,1 empeora 1,48 chrF++ y el muestreo rinde peor que greedy.

## Capacidades

- Traduccion de ingles a 77 lenguas africanas seleccionables por nombre en el prompt, con etiqueta ISO de tres letras en la salida.
- Cobertura de lenguas como yoruba, hausa, igbo, pidgin nigeriano, efik, twi, ewe, fon, wolof, swahili, kikuyu, somali, oromo, amharico, tigrina, luganda, lingala, zulu, xhosa, afrikaans, shona, chichewa, sotho, setsuana, malgache, ibibio, urhobo, bemba, tumbuka, rundi, venda, tsonga, ndebele del sur, swati, ndebele del norte, sango, tiv, umbundu, kimbundu, mossi, kikongo, luo, kamba, bini, dagbani, oke, shi, dyula, bambara, kabiye, baule, kono, criollo caboverdiano, cabila, nuer, swahili del Congo, luba-kasai, kaonde, lunda, isoko, lozi, wala, acholi, tsonga de Mozambique, makhuwa, kua, sena, nyankore, herero, yao, sidamo, ndau, krio, ishan, duala, basa, bamileke, wes.
- Lenguas zero-shot no soportadas: `nde`, `fat`, `knc`, `gaa`, `men`, `luy`, `tzm`, `ful` (para `nde` y `knc` el modelo ni siquiera emite la etiqueta).
- Escritura latina para todas las lenguas salvo amharico y tigrina, que usan escritura etiopica.
- Traduccion de frases sueltas y parrafos cortos; no esta disenado para documentos completos.
- No dispone de tool calling, function calling, modo de razonamiento, vision ni audio: es un modelo puramente de texto y tarea unica.

## Casos de uso

- Traduccion de contenido editorial y noticias a lenguas africanas: el modelo acepta parrafos cortos con `max_new_tokens` de 1.024 y permite segmentar articulos por frases, con un chrF++ medio de 31,7 en FLORES+ core que lo hace util para borradores revisados por hablantes nativos.
- Localizacion de interfaces y mensajes de producto: al ser un modelo de 270M parametros con salida determinista en greedy, se puede ejecutar en lote sobre cadenas cortas de forma economica y consistente, integrandolo en un pipeline de localizacion continua.
- Atencion al ciudadano en servicios publicos (salud, educacion, tramites): el ejemplo de la model card traduce frases como "The clinic opens at eight o'clock every morning" a yoruba, hausa, swahili, zulu e igbo en una sola pasada, lo que encaja en sistemas de mensajeria con respuestas breves.
- Traduccion en el borde (edge) y dispositivos con recursos limitados: con 268M parametros y pesos en `bfloat16` el modelo cabe en GPU de consumo, lo que permite desplegarlo en entornos con conectividad intermitente o requisitos de privacidad de datos.
- Generacion de datos de entrenamiento multilingues: al traducir de forma masiva y barata del ingles a 77 lenguas, sirve para aumentar corpus paralelos y alimentar modelos mayores o sistemas de evaluacion.
- Investigacion en NLP de bajos recursos: el modelo y su receta SFT + GRPO sobre un Gemma 3 pequeno son una linea base reproducible para medir mejoras en lenguas africanas frente a NLLB-200.
- Sistemas de subtitulado o transcripcion con traduccion posterior: al trabajar por frases y admitir parrafos cortos, puede encadenarse detras de un ASR en ingles para producir subtitulos en la lengua destino.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre FLORES+ devtest con decodificacion greedy:

| Metrica | Antes de RL | Despues de RL |
|---|---|---|
| FLORES+ devtest core (48 frases), chrF++ medio | 25,1 | 31,7 |
| FLORES+ devtest extendido, chrF++ medio | 28,7 | 34,1 |

Comparacion con NLLB-200 en las 44 lenguas compartidas (subconjunto core):

| Modelo | Diferencia en chrF++ frente a este modelo |
|---|---|
| NLLB-200-3.3B | +3,1 |
| NLLB-200-distilled-600M | +0,7 |

Otros datos de rendimiento reportados:

| Configuracion | Efecto |
|---|---|
| Beam search con 4 haces (20 lenguas x 200 frases) | +0,66 chrF++ respecto a greedy |
| Penalizacion de repeticion 1,1 | -1,48 chrF++ |
| Muestreo (sampling) | Peor que greedy |

Tasa de finalizacion en documentos completos con decodificacion greedy, segun tokens de origen: 98 % a ~64 tokens, 97 % a ~256, 92 % a ~512, 65 % a ~1.024, 42 % a ~2.048 y 31 % a ~4.096.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de razonamiento o codigo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 268M parametros en `bfloat16` (aproximadamente 0,54 GB de pesos) el modelo ocupa menos de 1 GB de VRAM, mas la cache KV; en la practica cabe comodamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; en entornos de servidor, A100, H100 o L4 permiten servir muchas peticiones concurrentes con vLLM.
- Cabe en GPU de consumo y tambien en CPU y en dispositivos Apple Silicon mediante cuantizacion, aunque la model card no publica recetas de cuantizacion concretas.
- Opciones de despliegue: `transformers` (ejemplo oficial con `AutoModelForCausalLM` y `apply_chat_template`), `vLLM` (ejemplo oficial con `max_model_len=4096` y `stop_token_ids=[106]`), y por compatibilidad con el formato de Gemma 3, TGI, llama.cpp y Ollama son opciones razonables aunque no esten documentadas en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo esta pensado para lotes de frases cortas con `max_new_tokens` de 256 y parada temprana en `<end_of_turn>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en lenguas africanas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma-3-270m-translate-best` | 268M | No disponible (ejemplos con 4096) | chrF++ 31,7 core / 34,1 extendido en FLORES+ devtest | Uso comercial con atribucion + Gemma Terms | Hugging Face, `transformers`, vLLM |
| NLLB-200-distilled-600M | 600M | No disponible | +0,7 chrF++ sobre este modelo en 44 lenguas compartidas | CC-BY-NC 4.0 (no comercial) | Hugging Face, `transformers` |
| NLLB-200-3.3B | 3,3B | No disponible | +3,1 chrF++ sobre este modelo en 44 lenguas compartidas | CC-BY-NC 4.0 (no comercial) | Hugging Face, `transformers` |
| `google/gemma-3-270m-it` (base) | 268M | No disponible | No especializado en traduccion a lenguas africanas | Gemma Terms of Use | Hugging Face |

La ventaja diferencial frente a NLLB-200 es la licencia: NLLB-200 se distribuye bajo CC-BY-NC 4.0, que prohibe el uso comercial, mientras que este modelo permite uso comercial con atribucion. Frente a su modelo base, la especializacion en la direccion ingles a lengua africana y el ajuste con GRPO aportan la mayor parte de la calidad en la tarea.

## Limitaciones y advertencias

- Direccion unica: solo traduce de ingles a lengua africana; no soporta lengua africana a ingles ni traduccion entre dos lenguas africanas.
- Protocolo de prompt rigido: exige un unico turno de usuario con `Translate the text to {Language}:  {English text}` (dos espacios tras los dos puntos), sin mensaje de sistema, y el nombre del idioma en lugar del codigo ISO. Desviarse del formato degrada la calidad.
- Salida con etiqueta: el modelo antepone una etiqueta ISO de tres letras que hay que recortar manualmente (`text[len(tag)+1:]`).
- Documentos largos: la tasa de finalizacion cae al 42 % a ~2.048 tokens y al 31 % a ~4.096; es obligatorio segmentar por frases.
- Decodificacion: el muestreo y la penalizacion de repeticion empeoran la calidad; se recomienda greedy o beam search con 4 haces.
- Ocho lenguas listadas en el prompt son zero-shot no soportadas (`nde`, `fat`, `knc`, `gaa`, `men`, `luy`, `tzm`, `ful`) y no se recomienda su uso; en `nde` y `knc` el modelo no emite etiqueta.
- Riesgo de alucinacion y errores de fidelidad en frases largas o con terminologia especializada, propio de un modelo de 270M parametros; se recomienda revision por hablantes nativos en contenidos sensibles.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; la calidad varia de forma notable entre lenguas segun su representacion en los datos de entrenamiento.
- Licencia: el uso comercial exige atribucion a "Translation models by Aletheia AI" y citar el paper; ademas aplican los Gemma Terms of Use y la Prohibited Use Policy de Google.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y el ejemplo de codigo de la model card apunta a `BeardedMonster/gemma-3-270m-translate-best` en lugar del ID `michsethowusu/gemma-3-270m-translate-best`: conviene verificar el identificador correcto antes de desplegar.
- No hay informacion sobre cuantizaciones publicadas ni sobre latencia y throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/michsethowusu/gemma-3-270m-translate-best
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Repositorio alternativo citado en el codigo de la model card: https://huggingface.co/BeardedMonster/gemma-3-270m-translate-best
- Paper y demos: no disponibles en la informacion proporcionada.
