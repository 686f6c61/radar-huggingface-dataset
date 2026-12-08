# exalandru/Gemma-4-31B-IT-DFlash-MLX-4bit

## Resumen

Gemma-4-31B-IT-DFlash-MLX-4bit es un modelo borrador (drafter) para decodificacion especulativa, no un modelo generativo autonomo. Lo publica el usuario exalandru en Hugging Face como cuantizacion MLX en 4 bits del borrador original z-lab/gemma-4-31B-it-DFlash. Su funcion es acelerar la inferencia de Gemma-4-31B-IT y de sus fine-tunes dentro de oMLX: el borrador propone bloques de 16 tokens de golpe y el modelo objetivo los verifica en una sola pasada, conservando unicamente los que acepta. El resultado es identico al de ejecutar Gemma 4 sin especulacion, pero con menor latencia.

El checkpoint contiene 1.535.967.488 parametros (1,54B) y ocupa 0,9 GB en el repositorio. La cuantizacion es afin de 4 bits con tamano de grupo 64, aplicada a las 36 capas lineales, mientras que las normas se mantienen en BF16. Esta pensado para emparejarse con la familia de cuantizaciones oQe de Gemma-4-31B-IT (oQ8e, oQ6e, oQ4e) y requiere oMLX 0.8.6 o superior.

Su relevancia es practica: la decodificacion especulativa es una de las tecnicas mas eficaces para reducir la latencia en modelos grandes sin alterar la salida, y esta version pre-cuantizada evita el coste de cuantizar el borrador en tiempo de carga. La licencia es Apache 2.0, aunque el modelo objetivo sobre el que opera (Gemma) tiene sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash block-diffusion drafter (5 capas: 4 sliding-window, 1 full attention) sobre Gemma-4-31B-IT |
| Parametros totales | 1.535.967.488 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo; ventana deslizante en 4 de 5 capas) |
| Tipos de cuantizacion | Afin 4 bits, grupo 64 (capas lineales); normas en BF16 |
| Idiomas soportados | no disponible (usa el tokenizer y los embeddings del objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El borrador es un modelo DFlash de difusion por bloques disenado especificamente para Gemma-4-31B-IT. Consta de 5 capas, de las cuales 4 usan atencion de ventana deslizante y 1 atencion completa, y lee las activaciones de las capas 1, 12, 23, 35, 46 y 57 del modelo objetivo. Propone bloques de 16 tokens por paso de verificacion y reutiliza los embeddings, la cabeza de salida y el tokenizer del objetivo, por lo que no aporta vocabulario ni capacidades propias.

El entrenamiento original lo realizo z-lab (revision eabd6483) sobre Gemma-4-31B-IT. Segun la model card, reporta una longitud de aceptacion de 4,2 tokens (MT-Bench) a 8,6 tokens (MATH-500) por paso de verificacion, y hasta 5,8x de aceleracion con concurrencia 1 medida en vLLM sobre una NVIDIA B300. Esta version concreta no reentrena el modelo: solo aplica cuantizacion afin de 4 bits con grupo 64 a las 36 capas lineales (fc, atencion q/k/v/o y MLP gate/up/down), dejando las normas en BF16. El resultado pasa de 3.072 MB en BF16 a 864 MB.

## Capacidades

- No genera texto de forma autonoma: actua exclusivamente como borrador especulativo dentro de oMLX 0.8.6 o superior.
- Propone bloques de 16 tokens que el modelo objetivo verifica en una pasada, manteniendo la salida identica a la de Gemma 4 sin especulacion.
- Compatible con cualquier nivel de cuantizacion de google/gemma-4-31B-it y con fine-tunes derivados (incluidas versiones abliterated o uncensored).
- Funciona con decodificacion greedy y con KV cache cuantizada a afin 8 bits en oMLX.
- No soporta tool calling, agentes, vision ni audio por si mismo; esas capacidades dependen del modelo objetivo.
- No aporta capacidades multilingues propias: hereda el tokenizer del objetivo.
- Requiere desactivar VLM MTP en oMLX, ya que la aplicacion ejecuta un solo metodo de especulacion a la vez.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: emparejado con Gemma-4-31B-IT en oMLX sobre un M3 Ultra, eleva la decodificacion de 26 a 54 tok/s con objetivo oQ4e y borrador de 4 bits, segun las mediciones de la model card.
- Servicio de chat interactivo: la reduccion de latencia por token mejora la percepcion de fluidez en conversaciones multi-turno, con ganancias de 1,5x a 2x en prosa.
- Generacion de codigo y matematicas: son los dominios donde la aceptacion es mayor (hasta 3,6x de aceleracion segun la model card), utiles en asistentes de programacion o pipelines de CI/CD que invocan al modelo repetidamente.
- Despliegue con memoria limitada: el borrador de 4 bits ocupa 864 MB frente a 3.072 MB en BF16, lo que permite mantener el objetivo en cuantizacion alta sin agotar la memoria unificada.
- Evaluacion comparativa de tecnicas de especulacion: sirve para medir aceptacion y throughput frente al assistant drafter de Google (VLM MTP) en el mismo hardware.
- Fine-tunes especializados: al emparejarse con versiones abliterated o uncensored de Gemma-4-31B-IT, permite acelerar modelos ajustados sin cambiar su comportamiento, aunque la aceptacion puede ser inferior a las cifras de z-lab.
- Investigacion sobre decodificacion especulativa: su naturaleza block-diffusion y su lectura de capas intermedias lo hacen util para estudiar el equilibrio entre velocidad y tasa de aceptacion.

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad en oMLX 0.8.6rc1 sobre un M3 Ultra (peticion unica, greedy, 3 prompts, media sobre 448 tokens, una ejecucion por configuracion, KV cache en afin 8 bits salvo donde se indica). No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K), ya que el modelo no genera respuestas propias.

| Configuracion | oQ8e (tok/s) | oQ6e (tok/s) | oQ4e (tok/s) |
|---|---:|---:|---:|
| Sin especulacion | 18 (1,0x) | 21 (1,0x) | 26 (1,0x) |
| Sin especulacion, KV sin comprimir | 19 | 23 | 29 |
| Assistant drafter de Google (VLM MTP) | 45 (2,35x) | 50 (2,2x) | 53 (1,8x) |
| DFlash, borrador BF16 | 50 (2,85x) | 57 (2,7x) | 62 (2,4x) |
| DFlash, borrador 8 bits | 48 (2,75x) | 51 (2,4x) | 57 (2,2x) |
| DFlash, borrador 6 bits | 49 (2,75x) | 48 (2,25x) | 56 (2,15x) |
| DFlash, borrador 4 bits | 48 (2,7x) | 49 (2,35x) | 54 (2,1x) |

Datos adicionales: el borrador en BF16 supera al assistant drafter de Google entre un 13% y un 19% en todos los objetivos; las versiones cuantizadas quedan aproximadamente a su altura. Las versiones cuantizadas decodifican entre un 3% y un 17% mas lento que BF16, a cambio de 1,4 a 2,2 GB menos de memoria. z-lab reporta, para el modelo original, una aceptacion de 4,2 a 8,6 tokens por paso y hasta 5,8x de aceleracion en vLLM sobre NVIDIA B300.

## Requisitos de hardware

- VRAM/memoria para el borrador: 864 MB en 4 bits (3.072 MB en BF16 original). Se suma a la memoria del modelo objetivo.
- Memoria total: depende del objetivo; con Gemma-4-31B-IT en oQ4e el conjunto requiere aproximadamente 16-18 GB de memoria unificada, estimacion no confirmada en la informacion disponible.
- Hardware medido: Apple M3 Ultra. El formato MLX esta orientado a Apple Silicon (M1/M2/M3/M4); no se ha validado en GPU NVIDIA o AMD.
- GPU consumer: no aplica de forma directa por el formato MLX; en Apple Silicon cabe en equipos con memoria unificada suficiente para el objetivo.
- Despliegue: exclusivamente oMLX 0.8.6 o superior. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 54 tok/s con objetivo oQ4e y borrador 4 bits en M3 Ultra (2,1x sobre sin especulacion); 48 tok/s con oQ8e (2,7x).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (DFlash MLX 4-bit) | 1,54B | Drafter DFlash cuantizado | no disponible | 2,1x-2,7x (oMLX, M3 Ultra) | Apache 2.0 | Hugging Face (MLX) |
| z-lab/gemma-4-31B-it-DFlash | 1,54B | Drafter DFlash BF16 | no disponible | hasta 5,8x (vLLM, B300) | no disponible | Hugging Face |
| Assistant drafter de Google (VLM MTP) | no disponible | Drafter nativo de Gemma | no disponible | 1,8x-2,35x (oMLX, M3 Ultra) | condiciones de Gemma | Integrado en oMLX |
| Drafter de Qwen4 (mencionado en la card) | no disponible | Drafter para Qwen4 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse de forma independiente para texto, codigo, vision ni ninguna otra tarea.
- Dependencia estricta de oMLX 0.8.6 o superior; no funciona en vLLM, llama.cpp, Ollama ni TGI con este formato.
- Incompatible con VLM MTP: hay que desactivar la especulacion nativa de Google en la configuracion del objetivo.
- El borrador se entreno sobre Gemma-4-31B-IT original; con fine-tunes (abliterated, uncensored) la tasa de aceptacion puede ser inferior a las cifras de z-lab.
- Las ganancias dependen del prompt: 1,5x-2x en prosa y hasta 3,6x en codigo y matematicas, con variabilidad considerable.
- La cuantizacion a 4 bits reduce la velocidad entre un 3% y un 17% frente a BF16 a cambio de menos memoria; no es la opcion mas rapida en todas las configuraciones.
- Las mediciones proceden de una unica ejecucion por configuracion en un M3 Ultra; no hay datos de otros equipos ni de concurrencia superior a 1.
- Licencia Apache 2.0 para el borrador, pero el modelo objetivo Gemma-4-31B-IT se rige por los terminos de uso de Google; el uso comercial combinado debe respetar ambas.
- No se dispone de informacion sobre sesgos, alucinacion o idiomas, ya que estas propiedades dependen integramente del modelo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Gemma-4-31B-IT-DFlash-MLX-4bit
- Modelo base: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Modelo objetivo recomendado (oQ4e): https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Objetivo oQ8e: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Objetivo oQ6e: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Repositorio oMLX: https://github.com/jundot/omlx
- Paper de DFlash: https://arxiv.org/abs/2602.06036
