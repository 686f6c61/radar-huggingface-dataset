# koldfrontier/tinfield-1-swift-ablit-q5km-basalt

## Resumen

Tinfield-1 Swift Ablit Q5_K_M Basalt es un paquete de pesos cuantizados en formato `.basalt` publicado por el usuario koldfrontier, orientado al motor de inferencia Basalt y a su port V100 denominado Lapilli. Se construye a partir de `badtheorylabs/Tinfield-1`, un finetune de tipo agente/terminal/codigo derivado de `Qwen/Qwen3.8-Flash-Next`, al que se le aplican dos LoRA publicadas: una LoRA de estilo/ajuste (`nchapman/Qwen3.8-Flash-Next-Swift-1.5-LoRA`) y una LoRA de abliteracion de rango 1 (`nazeshinjite/Qwen3.8-Flash-Next-Abliterated-LoRA`). El resultado se cuantiza una sola vez en Q5_K_M.

El paquete es relevante porque demuestra un flujo de trabajo completo de fusion de LoRA y cuantizacion para un modelo de tipo Qwen, con artefactos propios: incluye el proyector de vision de Tinfield (333 tensores `visual.*`) y un drafter MTP (31 tensores `mtp.*`) extraidos del checkpoint, lo que permite decodificacion especulativa dentro del propio pack. Ademas, el autor publica metricas comparativas frente al pack de Qwen al que sustituye, con perplexity un 3,3% inferior y divergencia KL un 15,3% inferior sobre su corpus de evaluacion.

La relevancia practica es limitada pero concreta: el formato `.basalt` solo es legible por Basalt/Lapilli, y el paquete se ha validado unicamente sobre 2x V100-SXM2 de 32 GB. Existe una publicacion equivalente en GGUF para llama.cpp, LM Studio y Ollama, lo que amplia el publico potencial. El repositorio pesa 240,4 GB, aunque el unico archivo de pesos listado ocupa 122.226.060.397 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (secciones `dense` y `experts` en el pack) y modulo MTP para decodificacion especulativa; proyector de vision multimodal |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (unica cuantizacion publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-1.0` (campo `license: other` con `license_name: qwen-community-1.0`) |
| Formato de pesos | `.basalt` (Basalt/Lapilli); existe variante GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen3.8-Flash-Next`, sobre el que `badtheorylabs/Tinfield-1` aplica un finetune orientado a uso agentico, terminal y generacion de codigo. El pack anade dos deltas LoRA derivados sobre el modelo base (no sobre Tinfield): una LoRA de ajuste Swift 1.5 aplicada con `llama-export-lora` y una LoRA de abliteracion de rango 1 que representa una direccion de rechazo. El autor advierte explicitamente que el resultado es "Tinfield con esos dos deltas aplicados", no una abliteracion calculada a partir de las activaciones propias de Tinfield.

La estructura del pack comprende 18 secciones: `dense`, `dense.index`, `experts`, `experts.layout`, `gguf`, `hc8`, `meta`, `mtp/dense`, `mtp/dense.index`, `mtp/draft_vocab`, `mtp/experts`, cinco secciones de `tokenizer/*`, `vision/mmproj` y `vision/text_vocab`. La presencia de secciones `dense` y `experts` indica una arquitectura MoE, aunque el numero de expertos y parametros activos no se detalla. El drafter MTP y su vocabulario de borrador (`mtp/draft_vocab`) se reutilizan de un pack con el mismo tokenizer (sha256 `47f715795cdd20c6`), lo que habilita decodificacion especulativa nativa en el motor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor indica que la fuente F16 pesa 354 GB y no esta publicada; la cuantizacion Q5_K_M introduce un coste medido de 0,064 de perplexity (3,1%) respecto al modelo fusionado sin cuantizar, que obtiene PPL 2,0507 en el corpus de evaluacion.

## Capacidades

- Generacion de texto en un pipeline `text-generation`.
- Finetune orientado a tareas agenticas, uso de terminal y generacion de codigo, heredado de Tinfield-1.
- Capacidad multimodal de vision: el pack incluye el proyector `vision/mmproj` y el vocabulario de texto de vision, extraidos del checkpoint de Tinfield.
- Decodificacion especulativa mediante el drafter MTP incluido en el propio pack (`mtp/*`), con vocabulario de borrador dedicado.
- Efecto de abliteracion: se ha aplicado una direccion de rechazo de rango 1, lo que en la practica reduce la tendencia a rechazar peticiones. El autor no aporta baterias de evaluacion que respalden el alcance real de este efecto.
- Soporte de tool calling y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada, aunque el finetune de origen esta orientado a uso agentico.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio figura como no disponible.

## Casos de uso

- Asistente de terminal y automatizacion de shell: el finetune de origen esta especializado en tareas de terminal y codigo, por lo que el modelo puede generar comandos, interpretar salidas y encadenar pasos en un flujo agentico sobre un entorno Linux.
- Generacion de codigo en pipelines de desarrollo: al estar ajustado sobre un modelo de codigo y agentico, puede integrarse en herramientas de autocompletado, revision de parches o generacion de tests dentro de un flujo de CI, siempre que el motor Basalt/Lapilli este disponible.
- Despliegue en infraestructura V100 legacy: el pack esta validado sobre 2x V100-SXM2 de 32 GB con el fork Lapilli, lo que lo hace adecuado para organizaciones con GPUs V100 que no pueden migrar a hardware mas reciente y necesitan un modelo cuantizado en Q5_K_M.
- Evaluacion de tecnicas de abliteracion y fusion de LoRA: investigadores interesados en medir el efecto de una direccion de rechazo de rango 1 aplicada sobre un finetune agentico pueden usar este pack como punto de partida reproducible, con la cautela de que el autor no aporta benchmarks de seguridad.
- Decodificacion especulativa en produccion con latencia ajustada: el drafter MTP incluido permite acelerar la generacion en el motor Basalt; el autor reporta 88-95 tok/s en caliente sobre 2x V100, un throughput util para servicios de generacion de texto con requisitos moderados.
- Procesamiento de documentos con componente visual: al incluir el proyector de vision de Tinfield, el pack puede emplearse en tareas de descripcion de imagenes o extraccion de informacion de capturas y documentos, aunque no se documentan ejemplos ni metricas de calidad multimodal.
- Prototipado de agentes con reduccion de rechazos: en entornos de investigacion donde se necesita un modelo menos restrictivo para tareas de red teaming o generacion de contenido sensible, el pack ofrece una variante abliterada, con la advertencia de que el efecto no esta medido con HarmBench ni XSTest.

## Benchmarks y rendimiento

El autor publica una comparativa con `basalt-bench --quality 16` sobre un corpus de 16 fragmentos y 4080 filas puntuadas, comparando este pack con el pack de Qwen al que sustituye, usando el mismo arnes:

| Metrica | Este pack (Tinfield + Swift + ablit) | Pack Qwen sustituido | Delta |
|---|---:|---:|---:|
| Perplexity | 2,1147 | 2,1877 | 3,3% inferior |
| Divergencia KL | 0,09644 | 0,11384 | 15,3% inferior |
| Acuerdo top-1 | 91,96% | 91,52% | +0,44 puntos |
| Decodificacion, 2x V100 en caliente | 88-95 tok/s | 104 tok/s | ~10-15% mas lento |

El modelo fusionado sin cuantizar obtiene PPL 2,0507 en el mismo corpus, de modo que la cuantizacion Q5_K_M anade 0,064 de perplexity (3,1%). El autor advierte que cada pack se valido contra su propio modelo F16 de referencia, por lo que la comparativa de perplexity es directa pero las de KL y top-1 comparan referencias distintas y son solo indicativas. Frente a una compilacion anterior de los mismos pesos sin `mtp/draft_vocab`, los resultados coinciden dentro del ruido de ejecucion (PPL 2,1154 frente a 2,1147; KLD 0,09598 frente a 0,09644).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 122.226.060.397 bytes (unos 113,8 GiB), por lo que en Q5_K_M se necesita aproximadamente esa cantidad de memoria, repartida entre GPUs en configuracion multi-GPU.
- GPU recomendadas: el pack esta validado unicamente sobre 2x V100-SXM2 de 32 GB (64 GB de VRAM total), con el fork Lapilli. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no, con la cuantizacion publicada; el tamano de pesos excede la VRAM de cualquier GPU consumer actual. La variante GGUF podria permitir offload parcial a CPU, pero no se documenta.
- Opciones de despliegue: motor Basalt (`https://github.com/jesdga95/basalt`) y su port V100 Lapilli (`https://github.com/chris83-dev/lapilli-v100`). Para llama.cpp, LM Studio y Ollama existe el repositorio GGUF `koldfrontier/tinfield-1-swift-ablit-q5km-gguf`.
- Latencia y throughput: 88-95 tok/s en caliente sobre 2x V100 con decodificacion especulativa activada por el drafter MTP. No se documentan tiempos de primera token ni latencias en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el corpus del autor | Licencia | Formato |
|---|---|---|---|---|---|
| Tinfield-1 Swift Ablit Q5_K_M Basalt (este) | no disponible | no disponible | PPL 2,1147; KLD 0,09644; 88-95 tok/s | qwen-community-1.0 | `.basalt` |
| Pack Qwen sustituido | no disponible | no disponible | PPL 2,1877; KLD 0,11384; 104 tok/s | no disponible | `.basalt` |
| Tinfield-1 (base sin LoRA, sin cuantizar) | no disponible | no disponible | PPL 2,0507 (fusionado sin cuantizar) | no disponible | no disponible |
| Tinfield-1 Swift Ablit Q5_K_M GGUF | no disponible | no disponible | no disponible | qwen-community-1.0 | GGUF |

La comparativa se limita a variantes del mismo linaje, ya que no se proporcionan datos de modelos alternativos de la misma categoria. El pack sustituido es aproximadamente un 10-15% mas rapido en decodificacion pero peor en perplexity y divergencia KL; el modelo fusionado sin cuantizar es el mejor en calidad pero no esta publicado en F16.

## Limitaciones y advertencias

- La abliteracion no esta evaluada: la direccion de rechazo procede de una LoRA de terceros y no existe bateria HarmBench ni XSTest que respalde la afirmacion. Debe tratarse "abliterated" como "se aplico una direccion de rechazo", sin garantias adicionales.
- Validacion restringida a 2x V100-SXM2 de 32 GB con el fork Lapilli; no hay datos de comportamiento en otras GPU ni en otros motores.
- El formato `.basalt` solo es legible por el motor Basalt y su port Lapilli; para otros entornos hay que usar el repositorio GGUF separado.
- La fuente F16 (354 GB) no esta publicada, por lo que no es posible reproducir el proceso de cuantizacion ni auditar los pesos originales.
- Las metricas de KL y top-1 comparan referencias F16 distintas, por lo que son solo indicativas; la unica comparativa directa es la de perplexity.
- El campo de idiomas no esta disponible, por lo que no se puede garantizar un buen rendimiento multilingue.
- La licencia `qwen-community-1.0` impone condiciones de atribucion y redistribucion; las dos LoRA aplicadas conservan sus propias licencias, que deben revisarse antes de uso comercial.
- El repositorio distribuye pesos cuantizados modificados, no el checkpoint original; el campo `base_model` y el archivo `NOTICE` recogen la atribucion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas; al ser un finetune agentico con abliteracion, el riesgo de respuestas no filtradas en entornos de produccion es mayor que en el modelo base.
- El uso de un drafter MTP reutilizado de otro pack con el mismo tokenizer asume compatibilidad de vocabulario (sha256 `47f715795cdd20c6`), pero no se documenta una validacion independiente de esa reutilizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koldfrontier/tinfield-1-swift-ablit-q5km-basalt
- Variante GGUF: https://huggingface.co/koldfrontier/tinfield-1-swift-ablit-q5km-gguf
- Modelo base Tinfield-1: https://huggingface.co/badtheorylabs/Tinfield-1
- LoRA Swift 1.5: https://huggingface.co/nchapman/Qwen3.8-Flash-Next-Swift-1.5-LoRA
- LoRA Abliterated: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-Abliterated-LoRA
- Modelo Qwen de origen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia Qwen Community 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
- Port Lapilli para V100: https://github.com/chris83-dev/lapilli-v100
