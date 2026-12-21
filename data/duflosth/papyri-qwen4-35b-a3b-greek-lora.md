# Duflosth/papyri-qwen4-35b-a3b-greek-lora

## Resumen

`papyri-qwen4-35b-a3b-greek-lora` es un adaptador LoRA de rango 16 (QLoRA en 4 bits NF4) entrenado por el usuario Duflosth sobre el modelo multimodal `Qwen/Qwen4-35B-A3B`. Su proposito es la transcripcion diplomatica de papiros literarios griegos antiguos danados: el modelo transcribe unicamente la tinta fisicamente conservada y marca los huecos con etiquetas del tipo `[?k]`, en lugar de reconstruir texto perdido a partir de clasicos memorizados.

El adaptador ocupa 136 MB (142.380.136 bytes) y contiene 35.566.080 parametros entrenables distribuidos en 366 modulos LoRA que afectan a las proyecciones de atencion (vision y lenguaje), manteniendo congelados los MLP. Se entreno durante 3 epocas (351 pasos de optimizador, 29,7 minutos en 4x NVIDIA L40S) sobre 643 papiros literarios de acceso abierto procedentes de Berlin (`berlpap`, CC BY-SA 4.0) y Oxford Bodleian (CC BY-NC 4.0), con objetivos EpiDoc estrictos en los que las etiquetas `<supplied>` se sustituyen por marcadores de laguna.

Su relevancia radica en dos propiedades poco habituales en modelos de vision-lenguaje aplicados a humanidades digitales: la calibracion de incertidumbre (emite `p_char` en `float64` y se abstiene ante obras no publicadas) y la transferencia sin reentrenamiento a museos no vistos (Duke, Princeton, Fragmentarium), con tasas de alucinacion declaradas de 0 sobre conjuntos de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base multimodal de tipo vision-lenguaje; el adaptador modifica proyecciones de atencion de vision y lenguaje |
| Parametros totales | 35.566.080 parametros entrenables en el adaptador (366 modulos LoRA); parametros totales del modelo base: no disponible |
| Parametros activos | No disponible (el modelo base se denomina `Qwen4-35B-A3B`, lo que sugiere arquitectura MoE, pero el dato no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA en 4 bits NF4 para el entrenamiento; el adaptador se distribuye en safetensors (float32, 732 tensores) y se carga sobre el modelo base cuantizado con `load_in_4bit=True` |
| Idiomas soportados | Griego antiguo (`grc`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en su formato original |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen4-35B-A3B`, un modelo multimodal de tipo imagen-texto a texto. La configuracion LoRA usa rango 16, `lora_alpha = 16` y `lora_dropout = 0`, aplicada a las proyecciones de atencion tanto del codificador visual como del decodificador de lenguaje, con los MLP congelados. El entrenamiento se realizo con cuantizacion NF4 de 4 bits mediante `unsloth` y `peft 0.22.0`.

El conjunto de entrenamiento consta de 643 papiros literarios de acceso abierto (Berlin `berlpap`, CC BY-SA 4.0, y Oxford Bodleian, CC BY-NC 4.0) con transcripciones EpiDoc en las que se eliminan las reconstrucciones editoriales (`<supplied>`) y se sustituyen por marcadores `[?k]` que indican el numero aproximado de letras perdidas. No hay solapamiento con los conjuntos de validacion (55), benchmark no transcrito (201) ni adespota (182). El entrenamiento duro 3 epocas (351 pasos de optimizador, 29,7 minutos en 4x NVIDIA L40S) y termino con una perdida final de 1,8908. La verificacion de pesos en `adapter_meta.json` reporta 732 tensores `float32`, `disk_matches_memory = true`, `max_abs_diff = 0.0` y SHA-1 de estado `a993ab82e6e35ca96793f5f065f915cfb0305036`.

La innovacion tecnica principal es la decodificacion diplomatica con calibracion de incertidumbre: el modelo emite una probabilidad por caracter (`p_char`, calculada en `float64`) y el prompt de sistema prohibe explicitamente restaurar letras ausentes. Ademas, el adaptador incorpora un comportamiento de abstencion limpia ante obras no publicadas, verificado en los conjuntos de control de Duke y Princeton.

## Capacidades

- Transcripcion diplomatica de papiros griegos literarios a partir de imagenes (pipeline `image-text-to-text`), limitada estrictamente a la tinta fisicamente conservada.
- Emision de marcadores de laguna `[?k]` para huecos fisicos, con estimacion del numero aproximado de letras perdidas.
- Identificacion de la obra literaria subyacente a partir del texto transcrito (recuperacion top-1, top-10 y MRR).
- Calibracion de incertidumbre mediante `p_char` en `float64`, con abstencion limpia cuando la evidencia es insuficiente.
- Transferencia sin reentrenamiento a colecciones de museos no vistas (Duke, Princeton, Fragmentarium).
- Manejo de escritura cursiva griega dificil, uncial danada y minuscula bizantina medieval.
- Capacidad de preservar variantes autenticas del papiro frente a lecturas medievales normalizadas (ejemplo declarado: `πλησθείς` frente a `πληρωθείς` en P. Oxy. I 5).
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingues adicionales: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de colecciones papiraceas: el adaptador transcribe imagenes de papiros literarios de Berlin y Oxford con un CER mediano de 0,606 en el conjunto de validacion, lo que permite generar borradores diplomaticos revisables por filologos en lugar de partir de cero.
- Edicion critica asistida: al marcar los huecos con `[?k]` y no reconstruir texto perdido, el modelo produce transcripciones compatibles con el formato EpiDoc que el editor puede convertir directamente a `<supplied>` cuando decida restaurar, evitando que el sistema introduzca lecturas no documentadas.
- Identificacion de fragmentos no catalogados: con un R@1 del 57,9% y un R@10 del 63,2% en el conjunto de Princeton (sin reentrenamiento), el modelo sirve para priorizar que fragmentos de una coleccion desconocida merecen estudio filologico inmediato.
- Deteccion de citas inventadas en pipelines de humanidades digitales: la tasa de falsos positivos declarada de 0/43 y 0/189 en obras perdidas y busquedas no publicadas lo hace adecuado como filtro de alucinacion en sistemas que citan autores clasicos.
- Analisis de encuadernaciones bizantinas: el adaptador alcanza un 100% de precision en controles de minuscula bizantina medieval (Fragmentarium) con 22/26 abstenciones limpias, util para cribar recortes de pergamino reutilizados en encuadernaciones.
- Procesamiento de papiros de museos no vistos: la transferencia sin reentrenamiento a Duke (150 dpi) y Princeton permite desplegar el adaptador sobre fondos nuevos sin necesidad de anotar datos especificos del museo.
- Revision de variantes textuales: el modelo preserva variantes autenticas del papiro frente a lecturas medievales normalizadas, lo que resulta util para estudios de transmision textual que necesitan distinguir la lectio del manuscrito de la conjetura editorial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Tarea | Conjunto | Metrica | Valor |
|---|---|---|---|
| Transcripcion diplomatica e identificacion literaria | DCLP Untranscribed Literary Papyri (Berlin + Oxford Bodleian) | CER diplomatico mediano (held-out) | 0,606 |
| Transcripcion diplomatica e identificacion literaria | DCLP Untranscribed Literary Papyri (N=155) | Recall@1 significativo | 0,142 |
| Transcripcion diplomatica e identificacion literaria | DCLP Untranscribed Literary Papyri (N=43 obras perdidas) | Tasa de falsos positivos (citas inventadas) | 0 |
| Transferencia a museo no visto | Princeton University Digital Papyri Controls (N=19) | Top-1 Recall (R@1) | 0,579 |
| Transferencia a museo no visto | Princeton University Digital Papyri Controls (N=19) | Top-10 Recall (R@10) | 0,632 |
| Transferencia a museo no visto | Princeton University Digital Papyri Controls (N=19) | Mean Reciprocal Rank (MRR) | 0,588 |
| Transferencia a museo no visto | Unpublished Hunt (N=189) | Tasa de alucinacion | 0 |

La model card reporta ademas, fuera del `model-index`, comparaciones con baselines y con modelos frontera:

| Comparacion | Resultado del adaptador | Baseline / alternativa |
|---|---|---|
| DCLP Untranscribed Literary Papyri (N=155) | 14,2% sig R@1 (21,9% R@1, 30,3% R@10) | 3,9% sig R@1 con `Qwen3-VL-8B` LoRA (3,7x) |
| CER diplomatico y tasa de bucles (N=55 held-out) | 0,606 CER mediano / 6,2% bucles | 0,729 CER mediano / 26,7% bucles (reduccion de 4,3x); AUROC de `p_char` 0,506 -> 0,609 |
| Transferencia a Duke University (N=20 controles + 1 comedia perdida) | 40,0% R@1 / 50,0% R@10 | Sin reentrenamiento; 0/1 en *Archippus* (3,0 bits) |
| Minuscula bizantina medieval (N=41 recortes, Fragmentarium) | 100,0% precision en controles | 0 falsos positivos, 22/26 abstenciones limpias |
| Duelo ciego con VLM frontera: `P.Duk.inv. 772` (cursiva dificil, Aquiles Tacio) | 340,4 bits (~$0,02/pagina) | Codex `gpt-6.3-astra`: 9,54 bits (35x de ventaja); Gemini `4-neon-xhigh`: 346,61 bits (~10x coste y latencia) |
| Duelo ciego con VLM frontera: `P. Oxy. I 5` (*Pastor de Hermas*) | 51,5 bits, preservando la variante `πλησθείς` | Codex: 12,93 bits (4x); Gemini: 49,59 bits |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador en si ocupa 136 MB, pero requiere cargar el modelo base `Qwen4-35B-A3B` en 4 bits NF4 (el ejemplo de uso emplea `load_in_4bit=True` y `device_map="auto"`), por lo que el requisito dominante es el del modelo base cuantizado.
- GPU recomendadas: el entrenamiento se realizo en 4x NVIDIA L40S; para inferencia se recomienda una GPU con suficiente VRAM para el modelo base en 4 bits (A100, H100 o L40S como opciones de datacenter). No se especifican requisitos minimos.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; no se declara compatibilidad con RTX 4090 ni con GPUs de menor VRAM.
- Opciones de despliegue: el ejemplo oficial usa `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) junto con `peft` (`PeftModel.from_pretrained`) y cuantizacion `load_in_4bit=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se declaran cifras absolutas. La model card indica un coste aproximado de ~$0,02 por pagina en el duelo de cursiva dificil y afirma una ventaja de ~10x en coste y latencia frente a Gemini `4-neon-xhigh`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `papyri-qwen4-35b-a3b-greek-lora` (este adaptador) | 35,6 M entrenables sobre base 35B-A3B | No disponible | 14,2% sig R@1 en DCLP; 0,606 CER mediano; 57,9% R@1 en Princeton | BSD-3-Clause | Hugging Face (adaptador PEFT) |
| `Qwen3-VL-8B` + LoRA (baseline del autor) | No disponible | No disponible | 3,9% sig R@1 en DCLP | No disponible | No disponible |
| Codex `gpt-6.3-astra` (VLM frontera) | No disponible | No disponible | 9,54 bits en `P.Duk.inv. 772`; 12,93 bits en `P. Oxy. I 5` | Propietaria | API |
| Gemini `4-neon-xhigh` (VLM frontera) | No disponible | No disponible | 346,61 bits en `P.Duk.inv. 772`; 49,59 bits en `P. Oxy. I 5` | Propietaria | API |

La comparativa se limita a los datos declarados por el autor; no se dispone de resultados de benchmarks independientes ni de otros adaptadores papiraceos comparables.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- El CER diplomatico mediano de 0,606 en el conjunto de validacion indica que la transcripcion automatica sigue siendo ruidosa y requiere revision filologica humana.
- El Recall@1 significativo en papiros no transcritos es bajo (0,142), por lo que la identificacion de obras en fragmentos muy danados no es fiable sin revision.
- El adaptador esta entrenado exclusivamente para griego antiguo (`grc`); no se declara soporte para otros idiomas ni para razonamiento general.
- El conjunto de entrenamiento combina datos CC BY-SA 4.0 (Berlin) y CC BY-NC 4.0 (Oxford Bodleian); aunque la licencia del adaptador es BSD-3-Clause, el uso comercial de los datos subyacentes puede estar restringido por la clausula no comercial de Oxford, lo que conviene revisar antes de un despliegue comercial.
- El modelo base `Qwen/Qwen4-35B-A3B` se distribuye bajo su propia licencia, que debe cumplirse adicionalmente.
- La calibracion de `p_char` tiene un AUROC de 0,609, lo que supone una capacidad discriminativa limitada para detectar errores a nivel de caracter.
- La transferencia sin reentrenamiento se ha evaluado en conjuntos pequenos (N=19 a N=41 en los controles de Princeton, Duke y Fragmentarium), por lo que la generalizacion a otras colecciones no esta garantizada.
- No se especifican la longitud de contexto, los requisitos de VRAM ni el rendimiento en GPUs de consumo, lo que dificulta planificar despliegues en entornos limitados.
- El modelo esta disenado para abstenerse ante obras no publicadas; en esos casos devuelve una respuesta de abstención en lugar de una identificacion, lo que puede no ser adecuado para flujos que esperan siempre una hipotesis.

## Enlaces

- Hugging Face: https://huggingface.co/Duflosth/papyri-qwen4-35b-a3b-greek-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del proyecto: https://github.com/Duflosth/papyri-philology
