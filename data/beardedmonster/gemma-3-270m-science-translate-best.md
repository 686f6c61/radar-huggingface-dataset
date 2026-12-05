# BeardedMonster/gemma-3-270m-science-translate-best

## Resumen

`gemma-3-270m-science-translate-best` es un modelo de traduccion automatica de 268 millones de parametros desarrollado por BeardedMonster (Aletheia AI) que traduce texto cientifico del ingles a 77 lenguas africanas. Parte de `google/gemma-3-270m-it` y se construye en dos etapas: primero un modelo general de traduccion (`gemma-3-270m-translate-best`) y despues un ajuste supervisado breve sobre datos cientificos seguido de una fase de aprendizaje por refuerzo con GRPO. El resultado es un modelo especializado en divulgacion cientifica (resumenes para publico general), no en traduccion tecnica literal.

El modelo resuelve un problema concreto: la escasez de traductores de calidad para lenguas africanas en el dominio cientifico. Frente a alternativas de mayor tamano, ofrece una huella minima (5,4 GB de repositorio, 268M de parametros) que permite despliegue en CPU mediante la version GGUF, manteniendo un rendimiento en chrF competitivo en su conjunto de evaluacion AfriScience-MT (chrF 50,2; chrF++ 47,3).

Es relevante porque demuestra que un modelo pequeno, ajustado con RL sobre datos especificos, puede acercarse a sistemas mucho mayores (NLLB-200 fine-tuned: chrF 51,7-52,3) y superar a GPT-5.4 en modo 10-shot (chrF 48,5) en este dominio concreto. La direccion es solo ingles a lengua africana, con seleccion del idioma destino mediante su nombre en el prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text, `gemma3_text`) |
| Parametros totales | 268.098.176 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (segun ejemplo de vLLM con `max_model_len=8192`); no se especifica en la model card un valor nativo distinto |
| Tipos de cuantizacion | bfloat16 (referencia); version GGUF para CPU disponible en repo aparte |
| Idiomas soportados | Ingles como origen; 77 lenguas africanas como destino (yor, hau, ibo, pcm, efi, twi, ewe, fon, wol, swh, kin, som, orm, amh, tir, lug, lin, zul, xho, afr, sna, nya, sot, tsn, mlg, ibb, urh, bem, tum, run, ven, tso, nso, ssw, nbl, sag, tiv, umb, kmb, mos, kik, luo, kam, bin, dag, oke, shi, dyu, bam, kbp, bbj, kon, kea, kab, nus, swc, lua, kqn, lun, iso, loz, wal, ach, tsc, vmw, kua, seh, nyn, her, yao, sid, ndc, kri, ish, dua, bas, wes) |
| Licencia | "other": uso comercial libre con atribucion obligatoria a "Translation models by Aletheia AI" y citacion del paper; ademas aplican los Gemma Terms of Use y la Prohibited Use Policy de Google |
| Formato de pesos | safetensors (transformers); GGUF en `BeardedMonster/gemma-3-270m-science-translate-best-GGUF` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Gemma 3 (variante `gemma3_text`), con 268 millones de parametros y sin mezcla de expertos. Se inicializa desde `google/gemma-3-270m-it` y pasa por un pipeline de tres fases: (1) ajuste general de traduccion ingles a lenguas africanas (`gemma-3-270m-translate-best`), (2) un ajuste supervisado breve sobre datos cientificos y (3) una fase de aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre el modelo resultante. Los datos cientificos cubren seis lenguas: amharico, hausa, luganda, sepedi, yoruba y zulu.

La innovacion principal no esta en la arquitectura, sino en la receta de ajuste: aplicar RL sobre un modelo de 270M para una tarea de traduccion especializada y demostrar que cierra parte de la brecha con modelos mucho mayores. El modelo emite una etiqueta de tres letras del idioma destino al inicio de la salida (`yor `, `hau `, etc.), que el usuario debe eliminar. La decodificacion recomendada es greedy (`do_sample=False`), con parada en `<end_of_turn>` (id 106) o `<eos>` (id 1). El prompt debe seguir exactamente el formato `Translate the text to {Language}:  {English text}` con dos espacios tras los dos puntos y sin mensaje de sistema.

## Capacidades

- Traduccion de ingles a 77 lenguas africanas, con seleccion del idioma destino por nombre en el prompt (nunca por codigo ISO).
- Especializacion en texto cientifico divulgativo (lay summaries), no en articulos tecnicos literales.
- Emision de etiqueta de idioma de tres letras al inicio de cada traduccion, para verificacion programatica.
- Traduccion por frases y por parrafos; soporta papers completos en una sola pasada (hasta ~900 tokens de origen), aunque con perdida de contenido.
- Generacion de texto general heredada del modelo base `gemma-3-270m-it` (no es el foco del ajuste).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en esta variante.
- Capacidad multilingue limitada a la direccion ingles a lengua africana; no se garantiza calidad en direccion inversa ni entre lenguas africanas.

## Casos de uso

- Divulgacion cientifica multilingue: traducir resumenes para publico general (lay summaries) del ingles a yoruba, hausa, zulu, amharico, luganda o sepedi, que son las seis lenguas con datos cientificos de entrenamiento. Es el escenario para el que el modelo fue disenado y donde rinde mejor (chrF 50,2).
- Traduccion por frases en pipelines editoriales: integrar el modelo en un CMS o pipeline de publicacion que traduzca frase a frase articulos de divulgacion, con control de calidad humano posterior. La decodificacion greedy y la etiqueta de idioma facilitan la automatizacion.
- Procesamiento por ventanas de papers completos: dividir articulos de ~900 tokens en frases o ventanas cortas y traducir cada una, ya que la pasada completa pierde contenido (ratio hipotesis/referencia de 0,84 y chrF ~4 puntos inferior).
- Despliegue en CPU o entornos con recursos limitados: usar la version GGUF en servidores sin GPU para traduccion por lotes de resumenes cientificos, aprovechando el tamano reducido (268M) y el bajo coste de inferencia.
- Generacion de material educativo multilingue: traducir explicaciones cientificas breves a lenguas africanas para plataformas de educacion, con revision por hablantes nativos dado el riesgo de omision de contenido.
- Investigacion en traduccion automatica de bajos recursos: servir como baseline reproducible para experimentos de RL (GRPO) sobre modelos pequenos y para comparativas con NLLB-200 y GPT-5.4 en el dominio AfriScience-MT.
- Traduccion de notas de prensa y comunicados cientificos: frases cortas y registros divulgativos encajan con el entrenamiento; se recomienda validacion humana en terminos tecnicos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| AfriScience-MT test (nivel frase, 6 lenguas) | chrF | 50,2 |
| AfriScience-MT test (nivel frase, 6 lenguas) | chrF++ | 47,3 |
| AfriScience-MT test (paper completo, 1 pasada) | chrF | 46,1 |
| AfriScience-MT test (paper completo, 1 pasada) | % papers completados | 98 % |
| AfriScience-MT test (paper completo) | ratio longitud hipotesis/referencia (mediana) | 0,84 |
| FLORES+ devtest (45 lenguas, subconjunto core) | chrF++ | 31,8 (general: 31,7) |
| Comparativa: NLLB-200 fine-tuned sobre los mismos datos | chrF | 51,7-52,3 |
| Comparativa: GPT-5.4 10-shot (paper) | chrF | 48,5 |
| Comparativa: GPT-5.4 10-shot sin yoruba | chrF | 52,2 (modelo: 53,5) |

El modelo queda por debajo de NLLB-200 fine-tuned en el conjunto AfriScience-MT y por encima del resultado de GPT-5.4 10-shot reportado en el paper, salvo cuando se excluye el yoruba, donde GPT-5.4 supera al modelo (52,2 frente a 53,5). En texto general (FLORES+ devtest) el rendimiento es practicamente identico al modelo general de partida.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 0,54 GB para pesos (268M parametros), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o profesional (A100, H100) sin problema; el modelo no requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM; tambien en CPU mediante la version GGUF.
- Opciones de despliegue: transformers (con `device_map="auto"` y `torch_dtype=torch.bfloat16`), vLLM (con `max_model_len=8192` y `stop_token_ids=[106]`), llama.cpp u Ollama mediante el repo GGUF, y text-generation-inference (el modelo declara `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; el tamano reducido sugiere latencias bajas y alto throughput por lotes en GPU y viabilidad en CPU, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AfriScience-MT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-270m-science-translate-best | 268M | 8.192 tokens | chrF 50,2 / chrF++ 47,3 | other (comercial con atribucion + Gemma Terms) | Hugging Face (safetensors y GGUF) |
| NLLB-200 fine-tuned (mismos datos) | no disponible en la informacion | no disponible | chrF 51,7-52,3 | no disponible en la informacion | no disponible en la informacion |
| GPT-5.4 10-shot | no disponible (propietario) | no disponible | chrF 48,5 (52,2 sin yoruba) | propietaria | API comercial |
| gemma-3-270m-translate-best (modelo general previo) | 268M | no disponible | chrF++ 31,7 en FLORES+ core (general) | other (Gemma Terms) | Hugging Face |

## Limitaciones y advertencias

- Direccion unica: solo traduce de ingles a lengua africana; no soporta traduccion inversa ni entre lenguas africanas.
- Cobertura cientifica limitada a seis lenguas (amharico, hausa, luganda, sepedi, yoruba, zulu); el resto de las 77 lenguas no tienen ajuste cientifico especifico.
- Perdida de contenido en papers completos: el ratio mediano hipotesis/referencia es 0,84 y el chrF cae unos 4 puntos respecto al nivel de frase; se recomienda dividir en frases o ventanas.
- Riesgo de alucinacion y de omision en terminos tecnicos; el modelo esta entrenado sobre divulgacion cientifica, no sobre literatura tecnica precisa.
- Formato de prompt estricto: dos espacios tras los dos puntos, sin mensaje de sistema, nombre del idioma en lugar de codigo ISO; desviarse degrada la calidad.
- La etiqueta de tres letras al inicio de la salida debe eliminarse explicitamente en produccion.
- Licencia con atribucion obligatoria ("Translation models by Aletheia AI") y citacion del paper; ademas se aplican los Gemma Terms of Use y la Prohibited Use Policy de Google, que restringen ciertos usos.
- Sesgos no documentados en la informacion disponible; al ser un ajuste sobre Gemma 3, puede heredar sesgos del modelo base.
- Sin datos publicados de latencia, throughput ni comportamiento en dominios distintos del cientifico divulgativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeardedMonster/gemma-3-270m-science-translate-best
- Version GGUF para CPU: https://huggingface.co/BeardedMonster/gemma-3-270m-science-translate-best-GGUF
- Modelo general previo: https://huggingface.co/BeardedMonster/gemma-3-270m-translate-best
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Paper acompanante: citado en la model card, sin URL explicita en la informacion disponible
- Gemma Terms of Use: no disponible en la informacion proporcionada
- Repositorio de codigo, demo o blog: no disponible en la informacion proporcionada
