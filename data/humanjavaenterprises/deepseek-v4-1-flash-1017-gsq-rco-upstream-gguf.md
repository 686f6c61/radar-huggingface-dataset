# HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF

## Resumen
DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF es una cuantizacion GGUF del modelo DeepSeek-V4.1-Flash-1017 (748.494.628.464 parametros) publicada por HumanjavaEnterprises bajo licencia MIT. Se trata de la cuantizacion IQ2_XXS generada por ISTA-DASLab con el metodo GSQ-RCO, reempaquetada en el formato `deepseek41` de llama.cpp upstream para que pueda cargarse en el motor estandar sin depender de Strata ni de forks de terceros. Segun la model card, no se recuantizo ningun tensor: cada tensor cuantizado es identico byte a byte al de ISTA.

El modelo base es un MoE de la familia DeepSeek-V4.1 en su variante Flash, con 748B de parametros totales. La relevancia practica de esta ficha radica en que la tabla Engram de 103 GB del cuant original es un unico tensor `per_layer_token_embd` que llama.cpp upstream lee de forma perezosa desde disco, lo que permite inferencia con unos 138 GB residentes y un despiece en cuatro ficheros de 48,3 GB, 48,9 GB, 41,0 GB y 110,6 GB (248,8 GB en total).

Es una publicacion reciente (creada el 2026-10-27, actualizada el 2027-01-01) con 1059 descargas y 0 likes, orientada a despliegues locales de gran escala con llama.cpp de 2026-11-03 o posterior, incluyendo soporte de cache de expertos (`--moe-cache-mib`) y decodificacion especulativa con el drafter DSpark de unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (formato GGUF `deepseek41`, etiquetado `moe` en los tags) |
| Parametros totales | 748.494.628.464 (748B, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada en la ficha del cuantizador; los comandos de ejemplo usan `-c 32768` y `-c 16384` |
| Tipos de cuantizacion | IQ2_XXS (GSQ-RCO, generada por ISTA-DASLab); drafter opcional DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en 4 shards (`-00001-of-00004` a `-00004-of-00004`), 248,8 GB en disco |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017; quant intermedio ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF |
| Libreria | gguf (llama.cpp) |
| Tamano del repo | 248.8 GB |
| Descargas / likes | 1059 / 0 |

## Arquitectura y entrenamiento
La arquitectura corresponde a un transformer con mezcla de expertos (MoE) de la familia DeepSeek-V4.1-Flash, con 748B de parametros totales. La model card de este repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion pertenece a la ficha del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017 y no se reproduce aqui.

La peculiaridad tecnica de esta publicacion es de formato, no de entrenamiento. El cuant original de ISTA-DASLab usa el metodo GSQ-RCO con cuantizacion IQ2_XXS y se distribuye en el layout de Strata junto a un fichero Engram separado de 103 GB; llama.cpp upstream no puede cargarlo. HumanjavaEnterprises convierte los pesos al layout `deepseek41` de upstream sin recuantizar. La tabla Engram queda como un unico tensor `per_layer_token_embd` que upstream lee de forma perezosa desde disco durante la generacion, lo que la mantiene fuera de la RAM y en el SSD.

El rendimiento del cuant se apoya en dos innovaciones de llama.cpp: la cache de expertos en VRAM (`--moe-cache-mib`), que mantiene en GPU los expertos mas usados mientras todos los expertos residen en RAM, y la decodificacion especulativa con el drafter DSpark de unsloth (`--spec-type draft-dspark`, `--spec-draft-n-max 2` o `3`), que acelera especialmente la generacion de codigo. La model card advierte de que la salida especulativa a temperatura 0 no es identica bit a bit a la decodificacion normal (issue #31472), por lo que recomienda desactivarla al ejecutar evaluaciones.

## Capacidades
- Generacion de texto conversacional (tag `conversational`, pipeline `text-generation`) con plantilla de chat y soporte de `enable_thinking` configurable via `--chat-template-kwargs`.
- Razonamiento y matematicas: la model card reporta evaluaciones en GSM8K (97,2% en el build abliterado) y MMLU (83,6% en el build abliterado; 415-418/500 en las pruebas del cuant con y sin drafter).
- Generacion de codigo: con el drafter DSpark la model card mide 80-102 tok/s en codigo con una GPU de 96 GB y alrededor de 163 tok/s con dos GPU de 96 GB.
- Soporte de llama.cpp upstream con la concrecion de `--chat-template-kwargs`, lo que permite activar o desactivar el modo de pensamiento por llamada.
- Capacidades multilingues: no disponibles en la informacion del repositorio.
- No se describe soporte explicito de tool calling, vision, audio ni agentes multi-paso en la model card de este cuantizador; esas capacidades dependerian del modelo base y no estan documentadas en la informacion proporcionada.

## Casos de uso
- Generacion de codigo asistida en local: con llama-server y el drafter DSpark (Q8_0, 8 GB) sobre una GPU de 96 GB se alcanzan 80-102 tok/s en codigo, suficiente para autocompletado y generacion de funciones en entornos donde no se puede enviar codigo a un servicio externo.
- Despliegue de un modelo de 748B en un unico nodo con 96 GB de VRAM y unos 130 GB de RAM libre: cargando expertos en RAM y una cache de expertos calientes de 80 GB (`--moe-cache-mib 80000`) se obtienen 66-72 tok/s de decodificacion, lo que permite servir conversaciones interactivas a usuarios internos con un solo equipo.
- Evaluacion reproducible de modelos: los commandos de la model card con `-c 32768`, `-lm none` y `--chat-template-kwargs '{"enable_thinking":false}'` permiten fijar el modo de pensamiento y comparar el cuant frente a otros modelos en una misma GPU, desactivando el drafter para garantizar salidas deterministas.
- Servicio de codigo a gran volumen con dos GPU de 96 GB: colocando todos los expertos en VRAM (`-ts 1,1`) se alcanzan ~163 tok/s en codigo y ~100 en prosa con el drafter, lo que reduce las latencias por peticion en entornos de CI/CD o revisiones automaticas de codigo.
- Investigacion sobre cuantizacion de gran escala: al ser una conversion que no recuantiza nada (tensores byte a byte identicos a ISTA), sirve para reproducir resultados de GSQ-RCO IQ2_XXS sobre llama.cpp upstream y comparar con otras cuantizaciones del mismo modelo, como UD-IQ1_M de unsloth (~140 GB residentes) o el build abliterado del mismo autor.
- Analisis de textos largos en intranet: la model card usa ventanas de 32768 tokens, por lo que un despliegue con `-ngl 99 -ub 2048 -fa on` permite resumir documentos extensos con todos los expertos en RAM y la cache de expertos en GPU.
- Experimentos de razonamiento con modo de pensamiento desacoplado: la plantilla de chat del modelo acepta `enable_thinking`, de modo que un equipo de investigacion puede hacer pruebas A/B de prompts con y sin traza de razonamiento sobre el mismo modelo y cuantizacion.

## Benchmarks y rendimiento
La model card de este cuantizador no publica una tabla propia de benchmarks del modelo base; los datos disponibles son mediciones del build abliterado hermano y comparativas del cuant con y sin decodificacion especulativa.

| Metrica | Resultado | Contexto |
|---|---|---|
| GSM8K (abliterado, sin drafter) | 97,2% | Build abliterado cuantizado por el mismo autor |
| MMLU (abliterado, sin drafter) | 83,6% | Build abliterado cuantizado por el mismo autor |
| GSM8K, con drafter | 243/250 frente a 242 | Una GPU de 96 GB, mismas preguntas |
| MMLU, con drafter | 418/500 frente a 415 | Una GPU de 96 GB, mismas preguntas |
| Rechazos de politica | 19/20 | Idem con y sin drafter |
| Decode, una GPU de 96 GB + RAM (2026-11-03) | 66-72 tok/s | Expertos en RAM, cache 80 GB, sin drafter |
| Decode, una GPU de 96 GB + RAM (build 29bf7a1b) | 82 tok/s sin drafter; 127 codigo / 97 prosa con drafter | `--moe-cache-mib` ajustado |
| Decode, dos GPU de 96 GB (2026-12-25) | ≈86 sin drafter; ≈100 prosa y ≈163 codigo con drafter | `--spec-draft-n-max 3`; 175 codigo con 4 |
| Decode, consola con split por capas | ~32-38 tok/s | Metodo antiguo de split por capas |
| Decode con Engram en HDD | 17-21 tok/s | Prompts cortos con texto nuevo |
| Aceptacion del drafter | 78-84% | Unas 2-3 propuestas por paso |
| VRAM residente esperada | ~138 GB | Tamano estimado en la model card (no medicion de VRAM) |
| VRAM medida en dos GPU | ≈75 + ≈73 GiB | Medido el 2026-12-25 con llama.cpp `29bf7a1b` |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K del DeepSeek-V4.1-Flash-1017 original) en la informacion disponible de este repositorio.

## Requisitos de hardware
- VRAM y RAM: la model card indica unos 138 GB residentes en el escenario base, con la tabla Engram de 103 GB leida de forma perezosa desde disco. El comando recomendado para una GPU de 96 GB usa unos 130 GB de RAM libre y una cache de expertos de 80 GB (`--moe-cache-mib 80000`), reducible a 72000 si se anade el drafter DSpark de 8 GB. Con dos GPU de 96 GB se midieron ≈75 + ≈73 GiB de VRAM en uso.
- GPU recomendadas: una GPU de 96 GB (familia H100/H200 o MI300X) es el minimo practico para el perfil de 66-72 tok/s; dos GPU de 96 GB habilitan el modo sin `-ot` y sin cache de expertos, con casi cero RAM de sistema.
- Cabe en GPU de consumo: no. El cuant ocupa 248 GB en disco y necesita decenas de GB de VRAM y RAM; no es viable en RTX 4090 y similares. La model card menciona que con una GPU mas pequena se puede reducir `--moe-cache-mib` o eliminarlo, pero no da cifras para GPUs por debajo de 96 GB.
- Almacenamiento: 248,8 GB de espacio; el fichero `…-00004-of-00004.gguf` (110,6 GB) debe residir en SSD porque se lee durante la generacion. Hay sumas SHA-256 en `SHA256SUMS`.
- Software: llama.cpp upstream de 2026-11-03 o posterior (la model card usa `ca8daad1` por `--moe-cache-mib` y el arreglo de cache de prompt #30944; `de5122d8` del 2026-10-27 funciona mas despacio). Para el drafter: DSpark Q8_0 de unsloth (8 GB, MIT).
- Opciones de despliegue: `llama-server` con `-ngl 99 -ub 2048 -fa on -t <nucleos fisicos>` y `-ot '_exps=CPU'` cuando los expertos no caben en VRAM; sin `-ot` y con `--cache-ram 0` cuando todos los expertos caben en dos GPU. No hay soporte documentado para vLLM, TGI u Ollama en esta ficha.
- Latencia y throughput: decodificacion de 66-72 tok/s (una GPU de 96 GB + RAM), ~82 tok/s con llama.cpp mas reciente, 80-102 tok/s en codigo con drafter, ~163 tok/s en codigo con dos GPU de 96 GB, y 17-21 tok/s si el fichero Engram se lee de un disco duro.
- Hilos: arrancar con tantos hilos como nucleos fisicos; la model card indica que, para este cuant, los hyperthreads empeoran el rendimiento porque el decode esta limitado por el ancho de banda de memoria (recomienda medirlo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este cuant (HumanjavaEnterprises, IQ2_XXS GSQ-RCO, upstream) | 748B totales | 32768 en los ejemplos de la model card | 66-72 tok/s una GPU 96 GB; ~163 tok/s codigo con dos GPU y drafter; 97,2% GSM8K y 83,6% MMLU (medidos en el build abliterado) | MIT | Hugging Face, llama.cpp upstream |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 748B totales | no disponible | Requiere Strata; mismo cuant con fichero Engram de 103 GB | no disponible en la informacion proporcionada | Hugging Face, motor Strata |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF (UD-IQ1_M) | 748B totales | no disponible | ~140 GB residentes, similar en tamano a este cuant | no disponible en la informacion proporcionada | Hugging Face; su drafter DSpark Q8_0 es compatible con esta receta |
| DeepSeek-V4.1-Flash-1017-obliterated (HumanjavaEnterprises, upstream) | 748B totales | no disponible | 97,2% GSM8K, 83,6% MMLU; rechazos 7/20 frente a 19/20 | MIT | Hugging Face, llama.cpp upstream |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos en la informacion del repositorio; el modelo base es un DeepSeek-V4.1 y el cuantizador no publica evaluaciones de sesgo.
- Riesgo de alucinacion: la ficha no aporta datos especificos; las mediciones de MMLU (415-418/500) y GSM8K (242-243/250) son la unica referencia de exactitud disponible.
- Idioma: la model card no declara idiomas soportados ni evalua calidad multilingue.
- Licencia: MIT segun los metadatos del repo y la model card; conviene verificar las condiciones de la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017 antes de uso comercial, ya que la model card no las reproduce.
- Dependencia de version de llama.cpp: la model card fija minimo 2026-11-03 (`ca8daad1`, `29bf7a1b` en las mediciones posteriores). Versiones anteriores como `de5122d8` cargan el modelo pero mas despacio.
- El fichero Engram (`…-00004-of-00004.gguf`, 110,6 GB) no debe ir en HDD: la decodificacion cae a 17-21 tok/s con prompts cortos.
- La salida con decodificacion especulativa a temperatura 0 no es bit a bit identica a la decodificacion normal (issue #31472 de llama.cpp): hay que desactivar el drafter para evaluaciones comparativas.
- `--spec-draft-n-max 4` acelera el codigo hasta 175 tok/s pero ralentiza la prosa a 93 tok/s; `--spec-draft-n-max 3` fue mas lento que 2 en el escenario de una GPU; `ngram-mod` no aporto nada con la cache activada.
- Los benchmarks de 97,2% en GSM8K y 83,6% en MMLU corresponden al build abliterado hermano, no a este cuant; el cuantizador indica que la calidad del drafter se probo sobre ese build por tener la misma arquitectura.
- Rendimiento sensible al numero de hilos: los hyperthreads no ayudan y reducen el decode, que esta limitado por ancho de banda de memoria.
- La model card no documenta la longitud de contexto nativa del modelo: los valores de 32768 y 16384 son los usados en los comandos de ejemplo, no una especificacion oficial del cuant.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1017 (sin URL incluida en la informacion proporcionada)
- Cuant original de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Repositorio de conversion y documentacion: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream
- Receta de construccion: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/build/README.md
- Evaluaciones: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/EVALS.md
- Build abliterado: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated
- Cuant abliterado en formato upstream: https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF
- Drafter DSpark: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Issue de cache de prompt: https://github.com/ggml-org/llama.cpp/issues/30944
- Issue de decodificacion especulativa: https://github.com/ggml-org/llama.cpp/issues/31472
