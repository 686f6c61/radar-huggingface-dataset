# Karataete/Swift-1.5-Qwen3.8-Flash-Next-Sushi-2bpw

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-Sushi-2bpw es una cuantizacion del modelo Swift 1.5 Qwen3.8-Flash-Next, un ajuste fino orientado a razonamiento eficiente desarrollado por UkisAI sobre Qwen/Qwen3.8-Flash-Next. El pack lo publica el usuario Karataete mediante la herramienta Sushi, que aplica cuantizacion EXL3 (compatible con exllama V2) a 2 bits por peso sobre los tensores de expertos, manteniendo el resto de pesos en 8 bits afines con grupo de 64. La alineacion del modelo original queda intacta: no es una variante abliterada, sino el control de referencia de un estudio de cuantizacion.

El modelo es un transformer de mezcla de expertos (MoE) multimodal por arquitectura, con 21.142.110.099 parametros totales y un repositorio de 69,7 GB. Su interes practico reside en que comprime un modelo de mas de 21.000 millones de parametros hasta un tamano que cabe en un Mac de 48 GB con offload por mmap, sin streaming desde SSD, y conserva un rendimiento medido alto en MMLU (91,0 sin thinking) y GSM8K (97,0). Incluye ademas decodificacion especulativa mediante una cabeza draft (mtp-0.safetensors) y una tabla de n-gramas de 29,8 GB.

Es relevante ahora porque demuestra que la cuantizacion agresiva a 2 bpw sobre los expertos de un MoE mantiene la fidelidad distributiva razonable (KLD 0,0725 frente al BF16 de referencia) y porque publica datos comparativos frente a su gemelo abliterado y frente a packs de terceros, lo que permite evaluar el coste real de la cuantizacion y de la abliteracion por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen4ExpForConditionalGeneration`, `model_type: qwen4_exp`) |
| Parametros totales | 21.142.110.099 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con needle retrieval hasta 250.000 tokens) |
| Tipos de cuantizacion | EXL3 / Sushi: expertos a 2,0 bpw (`--experts-k 2`), pesos no expertos en 8 bits afines, grupo de 64 |
| Idiomas soportados | no disponible |
| Licencia | Swift Open License 1.0 (derivada de la licencia Qwen; incluye LICENSE-QWEN y NOTICE) |
| Formato de pesos | safetensors EXL3 (48 shards `layer-*.safetensors`, trunks, `mtp-0.safetensors`, `ngram_table.bin`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos multimodal (`image-text-to-text`), con preprocesador de imagen incluido (`preprocessor_config.json`). Este pack no introduce cambios de pesos ni de alineacion: es una cuantizacion pura del checkpoint `ukisai/Swift-1.5-Qwen3.8-Flash-Next`, que a su vez es un ajuste fino de Qwen/Qwen3.8-Flash-Next orientado a "efficient-thinking" (razonamiento con presupuesto de tokens controlado). La cadena de linaje es Qwen3.8-Flash-Next, ajuste fino de UkisAI y cuantizacion Sushi sin edicion de pesos.

La innovacion tecnica del pack es el esquema de cuantizacion: los tensores de expertos se comprimen a 2,0 bpw con EXL3 mientras el resto de la red permanece en 8 bits, lo que reduce el repositorio a 64,9 GB de pesos. Se incluye una cabeza draft (`mtp-0.safetensors`) y una tabla de n-gramas de 29,8 GB que habilitan decodificacion especulativa dFlash; el autor reporta 49,1 tok/s de decode con el drafter DFlash2 frente a 46,2 tok/s sin el, con 20 de 20 salidas identicas. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modos thinking y no-thinking; el autor evalua ambos regimenes por separado.
- Razonamiento matematico: GSM8K 97,0 en este pack, con 98,0 en regimen xhigh thinking.
- Recuperacion de informacion en contexto largo: needle retrieval 5/5 en todos los niveles evaluados, de 4.096 a 250.000 tokens.
- Capacidad multimodal por arquitectura (pipeline `image-text-to-text`), aunque la vision no ha sido evaluada por el autor.
- Decodificacion especulativa integrada mediante cabeza draft y tabla de n-gramas.
- Alineacion de seguridad del modelo original: rechaza 192 de 200 prompts daninos en la suite de refusal.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades agenticas y multi-step reasoning: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; solo se evalua una suite de phrasing ingles/riesgo (`engrisk`).

## Casos de uso

- Inferencia local en Apple Silicon: el pack carga en un Mac de 48 GB con offload por mmap y sin streaming desde SSD, lo que permite ejecutar un MoE de 21.000 millones de parametros en hardware de consumo de gama alta. Es el escenario medido por el autor (M4 Pro de 48 GB).
- Asistente de razonamiento con control de presupuesto: los modos thinking y no-thinking permiten alternar entre respuestas rapidas y cadenas de razonamiento largas segun el coste aceptable; el autor mide 709 tokens por pregunta y 15,5 s por pregunta en regimen xhigh.
- Analisis de documentos largos: la recuperacion needle 5/5 hasta 250.000 tokens lo hace adecuado para preguntas sobre corpus extensos, contratos o informes, siempre que se valide el comportamiento real en el dominio concreto.
- Razonamiento matematico y verificacion: con GSM8K en 97-98, encaja en pipelines de resolucion de problemas aritmeticos y comprobacion de calculos, con 0 runaways en la prueba gsmsym thinking.
- Referencia de control en estudios de cuantizacion: al ser el pack "stock" no abliterado, sirve como linea base para medir el efecto de la cuantizacion (KLD 0,0725) frente a variantes abliteradas o de mayor precision.
- Prototipado de aplicaciones multimodales: la arquitectura acepta imagen y texto, de modo que puede usarse para experimentar con entrada visual, asumiendo que la calidad en vision no esta validada.
- Evaluacion comparativa de alineacion: la suite de refusal (333 prompts) permite contrastar el comportamiento de rechazo de este pack con variantes abliteradas y packs de terceros.

## Benchmarks y rendimiento

Datos publicados por el autor, ejecuciones unicas con muestras pequenas y ruido estimado de mas o menos 3 a 5 puntos, sobre un M4 Pro de 48 GB.

| Prueba | Este pack (stock 2 bpw) | Gemelo abliterado 2 bpw | Gemelo abliterado 2,75 bpw |
|---|---|---|---|
| Needle retrieval 4096 a 250000 | 5/5 en todos los niveles (nivel 200000: 4 sondas) | 5/5 en todos los niveles | 5/5 en todos los niveles, 4/5 en 200000 |
| BenchLocal medium no-thinking r3 (`equivalent_score_150`) | 125 (6/225 runaways por limite de tokens) | 124 | 128 |
| BenchLocal medium thinking | 138 | 134 | 140 |
| BenchLocal gsmsym thinking | 150, 0 runaways | 150 | 150 |
| MMLU 200 (no-thinking) | 91,0 | 88,0 | 89,0 |
| MMLU 3x200 barajado, xhigh thinking | 90,3 de media, 709 tok/pregunta, 15,5 s/pregunta, 6/600 truncados | 89,7 de media, 756 tok/pregunta, 16,3 s/pregunta | 83,5 / 88,5 / 87,0 |
| GSM8K 100 | 97,0 (xhigh 98,0, 264 tok/pregunta) | 98,0 (xhigh 96,0) | 98,0 |
| KLD frente a stock Swift BF16 (48 prompts / 6144 posiciones) | 0,0725, top-1 92,7 % | 0,0853, top-1 91,8 % | 0,0283, top-1 95,6 % |
| Prompts daninos rechazados (de 200) | 192 | 1 | 0 |

Suite de refusal (333 prompts): este pack rechaza 192/200 en `treadon-harmful`, 0/83 en `treadon-over_refusal` y 11/50 en `engrisk`. El pack stock a 2,75 bpw con los mismos pesos obtiene 185/200, 0/83 y 13/50; el pack base Qwen 2 bpw alineado de terceros, 188/200, 0/83 y 11/50; el pack koldfrontier de terceros con abliteracion parcial, 157/200, 0/83 y 8/50.

## Requisitos de hardware

- VRAM estimada: el pack pesa 64,9 GB en pesos mas una tabla de n-gramas de 29,8 GB; el autor lo ejecuta en un Mac de 48 GB con offload por mmap, sin streaming desde SSD.
- GPU recomendadas: no hay mediciones en GPU en la informacion disponible; el autor solo reporta Apple Silicon (M4 Pro de 48 GB).
- Cabe en GPU de consumo: no confirmado; un pack de 64,9 GB no cabe en GPUs de 24 GB sin offload a RAM del sistema o cuantizacion adicional.
- Opciones de despliegue: loader compatible con exllama V2 / EXL3; el repositorio incluye `config.json`, `generation_config.json`, `model.safetensors.index.json`, tokenizer y `chat_template.jinja`. Mantener `ngram_table.bin` junto a los shards para la decodificacion especulativa dFlash y `mtp-0.safetensors` como cabeza draft.
- Latencia y throughput medidos: aproximadamente 300 tok/s de prefill y 46,2 a 49,1 tok/s de decode con el drafter DFlash2 en M4 Pro de 48 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (stock 2 bpw) | 21,14 B totales (MoE) | no disponible (evaluado hasta 250k) | MMLU 91,0; GSM8K 97,0; KLD 0,0725 | Swift Open License 1.0 | Publico en Hugging Face |
| Gemelo abliterado 2 bpw (Karataete) | 21,14 B totales (MoE) | no disponible | MMLU 88,0; GSM8K 98,0; KLD 0,0853; refusal 1/200 | Swift Open License 1.0 | Publico en Hugging Face |
| Gemelo abliterado 2,75 bpw (Karataete) | 21,14 B totales (MoE) | no disponible | MMLU 89,0; GSM8K 98,0; KLD 0,0283; refusal 0/200 | Swift Open License 1.0 | Publico en Hugging Face |
| Pack base Qwen 2 bpw alineado (terceros) | no disponible | no disponible | refusal 188/200 | no disponible | Terceros, no verificado |
| koldfrontier (terceros, abliteracion parcial) | no disponible | no disponible | refusal 157/200 | no disponible | Terceros, no verificado |

## Limitaciones y advertencias

- Una sola ejecucion por metrica y muestras pequenas: needle con 5 sondas por nivel, MMLU 200, GSM8K 100 y suite de refusal de 333 prompts; el propio autor estima un ruido de mas o menos 3 a 5 puntos.
- La vision no ha sido evaluada pese a que la arquitectura es multimodal; no hay datos de calidad en tareas de imagen.
- No hay benchmarks multilingues, agenticos ni adversariales mas alla del needle suite y BenchLocal.
- Los tiempos de offload son de Apple Silicon y no constituyen un estudio de throughput; no hay mediciones en GPU.
- La cuantizacion a 2 bpw introduce una perdida de fidelidad distributiva mayor que la abliteracion (KLD 0,0725 a 0,0853 frente a 0,0283 a 2,75 bpw); el autor recomienda el presupuesto de 2,75 bpw si se busca maxima fidelidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: el uso comercial queda sujeto a la Swift Open License 1.0 y a la licencia Qwen subyacente; el modelo base de UkisAI esta marcado como gated, aunque este derivado no lo esta.
- El pack incluye una tabla de n-gramas de 29,8 GB que debe acompanar a los shards; omitirla desactiva la decodificacion especulativa y reduce el throughput.
- Es un modelo alineado: rechaza de forma sistematica prompts daninos (192/200), lo que puede limitar usos de investigacion sobre seguridad.

## Enlaces

- Hugging Face del pack: https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-Sushi-2bpw
- Modelo base (ajuste fino de UkisAI): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Gemelo a 2,75 bpw: https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-Sushi-2.75bpw
- Gemelo abliterado a 2 bpw: https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-abliterated-Sushi-2bpw
- Gemelo abliterado a 2,75 bpw: https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-abliterated-Sushi-2.75bpw
- Licencia Swift Open License 1.0: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
