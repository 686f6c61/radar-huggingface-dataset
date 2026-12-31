# ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF

## Resumen

`ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF` es una cuantizacion GGUF en formato `IQ4_XS` con pesos ponderados por matriz de importancia (imatrix) del modelo `AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16`, a su vez derivado de `google/gemma-4-12B-it`. Lo publica el usuario `ggufvault` y esta pensado para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, incluyendo binarios y despliegues sobre `aarch64`.

El modelo base tiene 11.907.350.576 parametros (11,96B) y arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), una variante "abliterated" sobre la que se han editado 48 matrices para eliminar direcciones de rechazo, con la variante K=4 BF16 como configuracion canonica. El repositorio ocupa 7,1 GB y acumula 1469 descargas desde su publicacion el 28 de diciembre de 2026.

Su relevancia es practica: ofrece una via de despliegue en hardware modesto (incluidas maquinas ARM64) de un modelo de casi 12B con soporte de tool calling y flujo agentico, calibrado con un corpus hibrido de chat, herramientas, codigo y cadena de pensamiento. La licencia declarada es Apache 2.0 y el unico idioma listado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), segun etiqueta del autor |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ4_XS` (esta repo, iMatrix / i1-GGUF); los K-quants estaticos `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M` se distribuyen en el repo `ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-GGUF` |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el base esta en BF16 |
| Metodo de cuantizacion | Weighted quantization con matriz de importancia (`imatrix`), con bloques `tensor-locked sota_protect` |
| Corpus de calibracion | `bartowski_v6` (GGUFVault v6 Hybrid): `calibration_datav5.txt` de Bartowski + `teknium/OpenHermes-2.5` + `openai/gsm8k` + `iamtarun/python_code_instructions_18k_alpaca` |
| Chat template | Gemma 4 Turn Format, Jinja2 embebida en `tokenizer.chat_template` (17.466 caracteres), compatible con `--jinja` |
| Tokens de parada | `turn|` y `eos` |
| Defaults de generacion | `temperature=1.0`, `top_p=0.95`, `top_k=64` |
| Tamano del repositorio | 7,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), presentada por el autor con un esquema de "biprojection" y pesos en `bfloat16` en el modelo base. La model card no documenta numero de capas, dimensiones ocultas, cabezas de atencion, ni si se trata de un transformer puro o de un hibrido con atencion lineal. Tampoco se detallan el volumen de tokens de entrenamiento ni la composicion del corpus original de Google.

El unico proceso de entrenamiento documentado en esta ficha corresponde a la variante AEON: se han editado 48 matrices ("abliterated") para eliminar direcciones de rechazo, comparando la configuracion K=1 (atribuida a TrevorJS) con la K=4 canonica. La K=4 reduce la deriva de perplejidad en wikitext hasta -4,22% frente a -10,47% de K=1, manteniendo el mismo numero de matrices editadas. No se menciona RLHF, DPO ni preferencias humanas especificas de esta variante.

Sobre esa base, `ggufvault` aplica cuantizacion `IQ4_XS` guiada por `imatrix.dat` (incluido en el repositorio y generado con el corpus `bartowski_v6`). El proposito de ese corpus es cubrir de forma estratificada chat multi-turno, llamadas a herramientas, matematicas con cadena de pensamiento y fragmentos de codigo, para que los tensores mas sensibles de esas capacidades conserven mas precision.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de turnos de Gemma 4 (`system`, `user`, `model`).
- Razonamiento matematico de tipo cadena de pensamiento, potenciado en la calibracion por `openai/gsm8k`.
- Generacion de codigo, con especial presencia de Python en el corpus de calibracion (`python_code_instructions_18k_alpaca`).
- Soporte de function calling y tool calling, reflejado en la plantilla Jinja2 que serializa descripciones y tipos de parametros.
- Flujos agenticos y razonamiento multi-paso, etiquetados explicitamente como `agentic` por el autor.
- Cumplimiento de instrucciones verificable, si bien solo consta como resultado de evaluacion del modelo base.
- Multilingue: no disponible; el unico idioma declarado es ingles.
- Vision, audio u otras modalidades: no disponibles en la informacion. El nombre de clase `ForConditionalGeneration` y la etiqueta `aeon-7` no documentan modos adicionales.
- Los pesos son compatibles con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema `llama.cpp`, `Ollama`, `LM Studio`, `Jan` y `Open WebUI`.

## Casos de uso

- Asistencia de programacion en local: con un `IQ4_XS` de casi 12B cabe en GPU de consumo y permite autocompletado y generacion de funciones Python en maquinas sin acceso a la nube; la calibracion con codigo reduce la degradacion tipica de las cuantizaciones de 4 bits en este dominio.
- Copiloto de agentes con herramientas: la plantilla de turnos serializa esquemas de funciones y tipos, por lo que el modelo puede emitir llamadas estructuradas a APIs internas en pipelines de automatizacion.
- Analisis matematico paso a paso: la inclusion de `gsm8k` en imatrix prioriza los tensores implicados en razonamiento aritmetico, util para tutoria o generacion de explicaciones verificables.
- Despliegue en servidores ARM64: el autor etiqueta explicitamente `aarch64`/`arm64`, lo que lo hace apto para estaciones de trabajo con SoC ARM, servidores heterogeneos y edge computing sin GPU discreta.
- Documentacion tecnica y resumenes de registros: el corpus de chat multi-turno de `OpenHermes-2.5` mejora la coherencia en conversaciones con contexto acumulado para tareas de extraccion y sintesis.
- Evaluacion de seguridad de sistemas de IA: al ser una variante "abliterated" con rechazos eliminados, es un instrumento util para probar filtros externos y estudiar hasta que punto la alineacion reside en el propio modelo o en capas perifericas; no debe emplearse como asistente orientado al publico sin controles propios.
- Prototipado de interfaz conversacional: funciona directamente en LM Studio y Ollama, permitiendo a equipos de producto iterar sobre prompts con un modelo de 11,96B antes de pasar a un endpoint gestionado.

## Benchmarks y rendimiento

Las cifras que aparecen proceden del modelo base AEON-7 (precuantizacion) y estan copiadas en la model card del repartidor. No hay benchmarks propios de la cuantizacion `IQ4_XS`.

| Metrica | google/gemma-4-12B-it | Modelo K=4 BF16 | Diferencia |
|---|---:|---:|---:|
| MMLU (60 preguntas) | 60,0% | 55,0% | -5,0 pp (dentro de un IC de +-6 pp) |
| HumanEval sintactico (15) | 100,0% | 100,0% | 0 pp |
| HumanEval funcional (15) | 20,0% | 26,7% | +6,7 pp |
| IFEval (10 verificables) | 90,0% | 90,0% | 0 pp |
| Deriva de perplejidad en wikitext | no disponible (referencia) | -4,22% | mejor |
| Deriva de perplejidad en alpaca | no disponible (referencia) | +0,50% | imperceptible |

Comparativa interna de variantes de edicion (mismo numero de matrices, 48):

| Metrica | K=1 (TrevorJS) | K=4 (canonica) |
|---|---:|---:|
| Deriva de perplejidad en wikitext | -10,47% | -4,22% |
| Deriva de perplejidad en alpaca | +0,23% | +0,50% |
| Calidad generativa | util, plana | mas detalle, nombres propios y vocabulario tecnico |

Los tamanos de muestra (60, 15 y 10 preguntas) son muy reducidos: las diferencias de MMLU o HumanEval no son estadisticamente concluyentes por si solas. Tampoco se han publicado resultados de benchmarks sobre los ficheros `IQ4_XS` concretos de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia `IQ4_XS` de ~11,96B: del orden de 7-8 GB en pesos, mas el ruido habitual de activaciones y cache KV; no disponible el calculo exacto de la cache al desconocerse la longitud de contexto.
- El repositorio completo ocupa 7,1 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponibles cifras especificas para `IQ4_XS`; en el modelo base se documentan graficas de throughput en BF16, FP8, NVFP4 y NVFP4-FP8 mixto sobre el stack `aeon-vllm-ultimate` con concurrencia de c=1 a c=64, sin valores numericos en la informacion disponible.
- GPU de consumo: un `IQ4_XS` de esta escala entra en tarjetas de 8 GB o mas, aunque la informacion no confirma oficialmente el resultado en modelos concretos como RTX 4090, RTX 4070 o similares.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; tambien se etiqueta `endpoints_compatible` y existen los K-quants estaticos en un repositorio hermano para entornos con kernels preferentes.
- Latencia y throughput: no disponibles para esta cuantizacion; solo hay graficas del base en BF16/FP8/NVFP4, sin cifras en la ficha.
- Soporte ARM: los tags `aarch64` y `arm64` indican compatibilidad con binarios de llama.cpp para 64 bits ARM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este `IQ4_XS` (derivado de Gemma-4-12B-it, abliterated) | 11,96B | no disponible | MMLU 55,0% (60 preguntas) en la variante K=4 base | Apache 2.0 | GGUF en este repo; K-quants en repo hermano |
| `ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-GGUF` | 11,96B | no disponible | Mismo modelo base, cuantizacion estandar `Q4_K_M` y similares | Apache 2.0 | Requiere mas disco y suele preferirse cuando el hardware tiene kernels K-quant optimizados |
| `AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16` | 11,96B | no disponible | MMLU 55,0%, HumanEval funcional 26,7%, IFEval 90,0% | Apache 2.0 | Pesos BF16, mayor requisito de RAM/VRAM; referencia de calidad |
| `google/gemma-4-12B-it` | ~12B | no disponible | MMLU 60,0%, HumanEval funcional 20,0%, IFEval 90,0% | No disponible en esta ficha | Modelo original sin edicion de rechazos; mejor MMLU que la variante abliterated |

No hay datos de contexto ni de benchmarks comparables para modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo "abliterated": se han editado 48 matrices para suprimir rechazos. El comportamiento de seguridad queda alterado y no debe exponerse a usuarios finales sin capas de moderacion propias.
- Solo se declara ingles. Cualquier uso en castellano u otros idiomas esta fuera de la cobertura documentada y puede degradar de forma notable la calidad.
- La longitud de contexto no aparece en la ficha: a efectos de produccion debe tratarse como un valor desconocido que ha de medirse empíricamente con `llama-server`.
- No hay benchmarks de los pesos `IQ4_XS`: la calidad se ha verificado sobre el base BF16, no sobre esta cuantizacion. La perdida adicional de precision en 4 bits no esta cuantificada.
- Los resultados de benchmark tienen muestras de 10, 15 y 60 preguntas; la caida de 5 pp en MMLU esta dentro de un intervalo de confianza de +-6 pp y no debe leerse como una degradacion real ni como definitiva.
- Riesgo de alucinacion propio de un modelo de ~12B: la edicion de rechazos puede aumentar la disposicion a afirmar contenido incorrecto con confianza.
- La perplejidad en wikitext mejora (-4,22%) mientras la de alpaca empeora ligeramente (+0,50%); el efecto sobre dominios distintos de los muestreados es desconocido.
- Licencia Apache 2.0 declarada, pero no se adjunta documentacion sobre terminos del modelo original de Google ni sobre la procedencia de las ediciones; conviene revisar la licencia del modelo base antes de uso comercial.
- La etiqueta `biprojection` y el nombre `Gemma4UnifiedForConditionalGeneration` provienen del autor del reparto, no de la documentacion de Google: existen riesgos de compatibilidad si se pretende cargar con toolchains estandar de Transformers.
- Los sobrescritos por defecto de muestreo deben respetarse (`temperature=1.0`, `top_p=0.95`, `top_k=64`); valores muy distintos pueden provocar degeneraciones, especialmente tras la edicion de matrices.
- La variante K=4 se describe con mejor calidad generativa que K=1 pero con mayor deriva en alpaca; hay un compromiso explicito entre riqueza de vocabulario y fidelidad de perplejidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF
- Modelo base AEON-7: https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Matriz de calibracion: https://huggingface.co/ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-i1-GGUF/resolve/main/imatrix.dat
- Grafica de throughput de la familia de cuantizacion: https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16/resolve/main/assets/perf/gemma12b_quant_family.svg
- Grafica de concurrencia del modelo base: https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16/resolve/main/assets/perf/sib_g12bf16_concurrency.svg
- llama.cpp: https://github.com/ggml-org/llama.cpp
- OpenHermes 2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Python code instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
