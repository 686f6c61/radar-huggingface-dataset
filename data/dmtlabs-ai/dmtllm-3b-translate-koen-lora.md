# DMTLabs-AI/DMTLLM-3B-Translate-KoEn-LoRA

## Resumen

DMTLLM-3B-Translate-KoEn-LoRA es un adaptador LoRA de traduccion bidireccional coreano-ingles desarrollado por DMT Labs sobre el modelo base DMTLLM 3.21B. El adaptador anade 24,3 millones de parametros entrenables, equivalentes al 0,76 % del total del modelo base, que permanece congelado durante el entrenamiento. El repositorio contiene unicamente los pesos del adaptador en formato PEFT/safetensors (0,1 GB), por lo que es necesario cargar el modelo base por separado.

El modelo resuelve la traduccion directa de frases y pasajes entre coreano e ingles mediante prompts especificos por direccion (la instruccion se escribe en el idioma de origen y no se usa plantilla de chat). Su relevancia radica en que demuestra que un adaptador de menos del 1 % de los parametros del modelo base puede acercarse al rendimiento de modelos mucho mayores como Gemma 3 4B IT en traduccion KO-EN, con una licencia Apache 2.0 permisiva y un coste de almacenamiento minimo.

La evaluacion publicada en la model card compara el adaptador con Gemma 3 4B IT sobre FLORES+ devtest: en KO-EN el BLEU es practicamente identico (24,81 frente a 24,79), aunque Gemma 3 obtiene mejores puntuaciones en COMET y AutoMQM en ambas direcciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal DMTLLM 3.21B |
| Parametros totales | 24,3 M en el adaptador (0,76 % del modelo base de 3,21 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la evaluacion usa BF16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base DMTLLM 3.21B de DMT Labs, que utiliza codigo personalizado de Transformers (requiere `trust_remote_code=True` y una revision fijada del repositorio base). El entrenamiento congela el modelo base y solo actualiza 24,3 millones de parametros del adaptador LoRA, lo que reduce drasticamente los requisitos de computo y almacenamiento frente a un ajuste completo.

La model card indica que el adaptador se entreno para traduccion directa de frases y pasajes, con prompts especificos por direccion en el idioma de origen. La seccion de detalles de entrenamiento de la model card aparece truncada en la informacion disponible, por lo que no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realizo con decodificacion greedy, BF16 y un limite de 512 tokens nuevos, con el adaptador sin fusionar.

## Capacidades

- Traduccion bidireccional coreano-ingles (EN-KO y KO-EN) de frases y pasajes.
- Generacion de texto causal mediante el modelo base DMTLLM 3.21B.
- Ejecucion con prompts de texto plano por direccion, sin plantilla de chat.
- Inferencia en BF16 con autocast en GPU CUDA.
- Compatibilidad con el ecosistema Transformers/PEFT (PyTorch 2.10.0, Transformers 4.57.6, PEFT 0.18.1 verificados).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica EN-KO: el adaptador traduce pasajes completos con prompts de direccion fija, adecuado para localizar manuales y guias manteniendo terminologia consistente en un unico paso de generacion.
- Localizacion de contenido web y marketing: traduccion de textos de producto y paginas web del ingles al coreano (o viceversa) en pipelines por lotes, con un coste de almacenamiento de solo 0,1 GB adicionales sobre el modelo base.
- Atencion al cliente multilingue: traduccion de mensajes de usuarios coreanos a ingles para su procesamiento por sistemas internos, y de respuestas en ingles a coreano, aprovechando la licencia Apache 2.0 para uso comercial.
- Traduccion de correos y comunicaciones internas: integracion en herramientas de correo o mensajeria para traducir hilos EN-KO con prompts simples y decodificacion greedy reproducible.
- Generacion de subtitulos y transcripciones: traduccion de segmentos cortos de video o audio transcrito entre coreano e ingles, con el limite de 512 tokens nuevos por generacion.
- Investigacion en adaptadores eficientes: el adaptador sirve como referencia reproducible para estudiar el rendimiento de LoRA (0,76 % de parametros) en tareas de traduccion frente a modelos mayores, con scripts de evaluacion documentados (BLEU, chrF++, COMET, AutoMQM).
- Procesamiento de datos de entrenamiento: traduccion masiva de corpus EN-KO para aumentar datasets multilingues, con la advertencia de revisar las salidas repetitivas documentadas en EN-KO.

## Benchmarks y rendimiento

Evaluacion sobre FLORES+ devtest (zero-shot, BF16, decodificacion greedy, maximo 512 tokens nuevos). La comparativa "matched" excluye dos segmentos EN-KO con salidas repetitivas de DMTLLM en ambos modelos.

| Direccion | Modelo | Segmentos | BLEU ↑ | chrF++ ↑ | COMET ↑ | AutoMQM ↓ |
|---|---|---:|---:|---:|---:|---:|
| EN → KO | DMTLLM 3.21B + LoRA | 1.010 | 24,52 | 29,68 | 0,8691 | 8,61 |
| EN → KO | Gemma 3 4B IT | 1.010 | 26,13 | 31,58 | 0,8839 | 5,07 |
| KO → EN | DMTLLM 3.21B + LoRA | 1.012 | 24,81 | 51,96 | 0,8562 | 6,68 |
| KO → EN | Gemma 3 4B IT | 1.012 | 24,79 | 53,13 | 0,8722 | 3,87 |

Resultados completos de EN → KO incluyendo las dos salidas repetitivas:

| Direccion | Modelo | Segmentos | BLEU ↑ | chrF++ ↑ | COMET ↑ | AutoMQM ↓ |
|---|---|---:|---:|---:|---:|---:|
| EN → KO | DMTLLM 3.21B + LoRA | 1.012 | 24,44 | 29,47 | 0,8680 | 8,71 |
| EN → KO | Gemma 3 4B IT | 1.012 | 26,12 | 31,57 | 0,8839 | 5,07 |

Detalles de evaluacion: BLEU y chrF++ con SacreBLEU 2.6.0 (BLEU de corpus sensible a mayusculas, `ko-mecab` para coreano y `13a` para ingles; chrF++ con bigramas de palabras); COMET con `Unbabel/wmt22-comet-da`; AutoMQM como estimacion automatica propia revisada por Qwen3.5-27B (1 punto por error menor, 5 por mayor, 25 por critico; menor es mejor), con Gemma 4 12B como segundo juez que dio el mismo ranking.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 3,21 B de parametros, por lo que en BF16 requiere aproximadamente 6,4 GB solo para pesos, mas cache KV y activaciones; el adaptador anade 24,3 M de parametros (unos 49 MB en BF16).
- GPU recomendadas: cualquier GPU con soporte BF16 y al menos 8-10 GB de VRAM para el modelo base en BF16; la model card verifica el ejemplo en GPU CUDA con BF16.
- Cabe en GPU consumer: si, en tarjetas como RTX 3090, RTX 4090 o superiores con 24 GB; en tarjetas de 8-12 GB puede requerir cuantizacion del modelo base (no documentada para el adaptador).
- Opciones de despliegue: Transformers + PEFT (verificado con PyTorch 2.10.0, Transformers 4.57.6, PEFT 0.18.1); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el modelo base usa codigo personalizado de Transformers y requiere `trust_remote_code=True` con una revision fijada (`d192e9c9496d11891daca64c082791522a2aed50`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU KO→EN | COMET KO→EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DMTLLM 3.21B + LoRA | 3,21 B + 24,3 M adaptador | No disponible | 24,81 | 0,8562 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Gemma 3 4B IT | 4 B | No disponible en la informacion | 24,79 | 0,8722 | No disponible en la informacion | Hugging Face (`google/gemma-3-4b-it`) |

En EN→KO, Gemma 3 4B IT supera al adaptador en BLEU (26,13 frente a 24,52), chrF++ (31,58 frente a 29,68), COMET (0,8839 frente a 0,8691) y AutoMQM (5,07 frente a 8,61). En KO→EN el BLEU es practicamente identico, pero Gemma 3 sigue liderando en COMET y AutoMQM. El adaptador destaca por su huella minima (0,1 GB) y licencia Apache 2.0.

## Limitaciones y advertencias

- En dos segmentos EN→KO el modelo repitio frases hasta alcanzar el limite de generacion (512 tokens nuevos); estos fallos se incluyen en las puntuaciones completas del split.
- El modelo solo cubre coreano e ingles; no se documenta soporte para otros idiomas.
- La evaluacion es zero-shot con decodificacion greedy; el comportamiento con muestreo o prompts distintos no esta documentado.
- El adaptador debe usarse sin fusionar y con BF16 autocast para reproducir la configuracion de evaluacion.
- No se usa plantilla de chat: los prompts deben ser texto plano con la instruccion en el idioma de origen.
- El modelo base requiere `trust_remote_code=True` y codigo personalizado de Transformers; se recomienda fijar la revision indicada por seguridad.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base debe revisarse por separado.
- La seccion de detalles de entrenamiento de la model card esta truncada; no hay datos sobre dataset, tokens de entrenamiento ni tecnicas de alineacion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/DMTLabs-AI/DMTLLM-3B-Translate-KoEn-LoRA
- Modelo base: https://huggingface.co/DMTLabs-AI/DMTLLM
- Revision fijada del modelo base: https://huggingface.co/DMTLabs-AI/DMTLLM/tree/d192e9c9496d11891daca64c082791522a2aed50
- Dataset de evaluacion FLORES+ devtest: https://huggingface.co/datasets/openlanguagedata/flores_plus/tree/678db6d442be1fba659c835c24dffb50e079ce38/devtest
- Modelo de comparacion Gemma 3 4B IT: https://huggingface.co/google/gemma-3-4b-it/tree/093f9f388b31de276ce2de164bdc2081324b9767
- Metrica COMET: https://huggingface.co/Unbabel/wmt22-comet-da
- Juez AutoMQM: https://huggingface.co/Qwen/Qwen3.5-27B
