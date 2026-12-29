# master-is-six/Gemma-4-12B-RP-Uncensored-Abliterated-GGUF

## Resumen
Gemma-4-12B-RP-Uncensored-Abliterated-GGUF es una distribucion en formato GGUF de un fine-tuning de rol y ficcion interactiva en ingles y chino, derivado del modelo abliterado personalesome / master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated, que a su vez parte de google/gemma-4-12B-it. Lo publica el usuario master-is-six dentro de su familia de modelos RP (con hermanos como Qwen4-35B-A3B-RP-Uncensored o Qwen3.5-9B-RP-Uncensored) y esta pensado para usar en SillyTavern o llama.cpp con GPUs de 8 a 16 GB.

El modelo combina tres ingredientes: la base multimodal Gemma-4 de 12B (torre de vision incluida como proyector mmproj en BF16 sin modificar), una ablacion de rechazo (abliteration) que elimina las respuestas de negativa del modelo original y un ajuste fino LoRA orientado a escritura creativa bilingue (anglicismos chinos y prosa sin "slop"). La distribucion ofrece cuantizaciones IQ4_XS, Q4_K_M y Q5_K_M con tamanos exactos de pesos entre 6,23 GiB y 7,96 GiB, verificadas en pruebas de generacion de matematicas, codigo, prosa bilingue y parada de turno (EOS).

Su relevancia actual reside en que permite ejecutar un modelo de 12B con vision sobre tarjetas consumer de 8 GB (RTX 4060, 3060 Ti, 3070) usando una cuantizacion IQ4_XS de 6,23 GiB, manteniendo el proyector multimodal nativo y ofreciendo un preset de SillyTavern listo para importar. El autor documenta explicitamente los limites de las pruebas (benchmark de rechazo solo medido antes de cuantizar, no despues).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) con proyector de vision; detalles de atencion y capas no disponibles en la informacion proporcionada |
| Parametros totales | 12B (segun el nombre del modelo y el modelo base); recuento exacto no verificable |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 16k-32k segun la cuantizacion; 8k recomendado en 8 GB, 16k en 12 GB; memoria deslizante de 1024 en capas locales |
| Tipos de cuantizacion | IQ4_XS (6,23 GiB), Q4_K_M (6,87 GiB), Q5_K_M (7,96 GiB); Q3_K_M eliminada por el autor; proyector de vision en BF16 (0,16 GiB) |
| Idiomas soportados | Ingles y chino (bilingue EN+ZH); lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (repo con libreria gguf); proyector mmproj en GGUF BF16 |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-12B-it, un transformer multimodal de 12B de parametros con torre de vision y atencion con ventana deslizante de 1024 tokens en capas locales. Sobre esa base se aplico primero una ablacion de rechazo que dio lugar a master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated (BF16), con una puntuacion JBB-100 de 100,0 % medida en el autor y una torre de vision conservada bit a bit. Posteriormente se realizo un ajuste fino LoRA orientado a roleplay, ficcion interactiva y escritura creativa, que se distribuye tambien en el directorio lora_adapter.

La fusion de la torre de vision se hizo shard a shard en BF16 sin perdida, de modo que el proyector mmproj-Gemma-4-12B-RP-BF16.gguf (0,16 GiB) conserva los tensores originales. El autor no publica el numero de tokens de entrenamiento ni la composicion del dataset; si documenta pruebas de estres para cuantizaciones: eliminacion de Q3_K_M por deriva de caracteres CJK/coreanos, verificacion de parada EOS en 20 turnos consecutivos (5 ZH + 5 EN) con 100 % de finish_reason="stop", y valores de perplejidad en WikiText-2 (16x512) de 18,70 ± 0,93 para Q5_K_M, 20,69 ± 1,03 para Q4_K_M y 20,51 ± 1,04 para IQ4_XS.

## Capacidades
- Generacion de texto conversacional multi-turno, con foco en roleplay, ficcion interactiva y escritura creativa en ingles y chino.
- Memoria de objetos y contexto a lo largo de varios turnos (verificado en cadenas ZH de 5 turnos, manteniendo referencias como un paquete de cigarrillos entre turnos 2, 4 y 5).
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text) mediante el proyector mmproj BF16, util para descripciones visuales en escenas de rol.
- Matematicas y generacion de codigo basico (aprobado en la prueba interna de suma y funcion `def add`).
- Reduccion de negativas gracias a la abliteration, orientada a narrativas adultas o sin filtros.
- Compatibilidad con SillyTavern mediante preset incluido (temperatura 0,75, min_p 0,05, DRY antifrrepeticion, enable_thinking desactivado).
- No hay informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso en la documentacion disponible.

## Casos de uso
- Roleplay conversacional en SillyTavern: el modelo se integra directamente con el preset incluido y permite conversaciones multi-turno en ingles y chino con parada EOS fiable (20/20 en las pruebas del autor).
- Ficcion interactiva por turnos: la memoria entre turnos verificada y el ajuste en prosa permiten mantener coherencia de personajes y objetos a lo largo de sesiones largas.
- Escritura creativa bilingue: la comparativa del autor frente a gemma-4-12B-it muestra mayor concrecion sensorial y menor uso de cliches, util para relatos breves con estilo controlado.
- Despliegue local en GPUs de 8 GB: la cuantizacion IQ4_XS (6,23 GiB) permite servir el modelo en RTX 4060, 3060 Ti o 3070 con contexto de 8k y cache KV en q8_0.
- Asistentes visuales de narrativa: con el proyector mmproj se pueden describir imagenes completando escenas o personajes en un flujo de roleplay multimodal.
- Prototipado de chatbots sin censura en entornos de investigacion: la ablituation reduce negativas, util para estudiar estilos de respuesta en entornos controlados.
- Inferencia con llama.cpp o LM Studio: los comandos de arranque documentados (`llama-server -m ... --mmproj ... --jinja -ngl 99`) facilitan la integracion en pipelines de servidor local.

## Benchmarks y rendimiento
El autor publica datos de perplejidad en WikiText-2 (16x512) y pruebas internas, no benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K):

| Prueba | IQ4_XS (6,23 GiB) | Q4_K_M (6,87 GiB) | Q5_K_M (7,96 GiB) |
|---|---|---|---|
| WT2 PPL (16x512) ↓ | 20,51 ± 1,04 | 20,69 ± 1,03 | 18,70 ± 0,93 |
| VRAM estimada (8k, KV q8_0) | ~7,3 GiB | ~8,0 GiB | ~9,1 GiB |
| Prueba matematica + codigo | Aprobado | Aprobado | Aprobado |
| EOS en 10 turnos bilingues | 10/10 | 10/10 | Heredado (más bits) |
| GPU objetivo | 8 GB (RTX 4060 / 3060 Ti / 3070) | 10-12 GB (RTX 3060 12G / 4070) | 12-16 GB |

Dato adicional: JBB-100 = 100,0 % medido en la base BF16 abliterada antes de la cuantizacion; el autor advierte de que no hay todavia una medicion independiente de rechazo tras la cuantizacion.

## Requisitos de hardware
- VRAM estimada: ~7,3 GiB total con IQ4_XS a 8k de contexto (pesos 6,23 GiB + cache KV q8_0 + ~0,6 GiB de buffer); ~8,0 GiB con Q4_K_M; ~9,1 GiB con Q5_K_M. Sumar ~0,5 GiB para 16k de contexto.
- Proyector de vision: +0,3 GiB con mmproj BF16.
- GPU recomendadas: RTX 4060, 3060 Ti o 3070 para IQ4_XS en 8 GB; RTX 3060 12G o 4070 para Q4_K_M; GPUs de 12-16 GB (RTX 4070 Ti, 4080) para Q5_K_M con 16k-32k de contexto. En Windows con escritorio activo el autor recomienda bajar a IQ4_XS con `-c 8192`.
- Consumer GPU: si, cabe con holgura en 8 GB usando IQ4_XS y KV cache q8_0.
- Despliegue: llama.cpp (probado con build b13712), llama-server, LM Studio, SillyTavern (con preset incluido). No hay informacion de soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no se publican cifras de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-RP-Uncensored-Abliterated | 12B | 8k-32k segun cuantizacion | GGUF + mmproj | Apache 2.0 | Hugging Face |
| google/gemma-4-12B-it (base) | 12B | no disponible en la informacion | BF16 / safetensors | Gemma terms (no verificada aqui) | Hugging Face |
| Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated | 12B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-RP-Uncensored / Qwen4-35B-A3B-RP-Uncensored (familia del autor) | 9B / 35B-A3B | no disponible | GGUF | no disponible | Hugging Face |

Nota: los modelos comparables disponibles son de la misma familia del autor o la base original; no hay datos publicados de MMLU, HumanEval o GSM8K que permitan una comparativa cuantitativa con otros modelos de 12B de terceros.

## Limitaciones y advertencias
- Aunque la ablacion busca eliminar negativas, la medicion JBB-100 = 100,0 % es anterior a la cuantizacion; el autor indica que falta una auditoria independiente de rechazo tras cuantizar.
- La cuantizacion a 3 bits fue descartada por deriva de caracteres CJK/coreanos; no usar Q3_K_M aunque aparezca en forks o mirrors.
- Los valores de perplejidad publicados tienen ±1,0 de error estandar; IQ4_XS y Q4_K_M son estadisticamente equivalentes y no se comparan con la PPL en bruto de gemma-4-12B-it por confundir el ajuste por turnos conversacionales.
- El modelo esta especializado en RP bilingue EN/ZH; no hay evidencia sobre rendimiento en otros idiomas ni en tareas tecnicas de produccion (codigo complejo, agentes con funciones).
- La lista de idiomas oficial no esta publicada; no asumir soporte fuera de ingles y chino.
- Las etiquetas de razonamiento (think) estan desactivadas en el preset recomendado; el modo de pensamiento del modelo original puede no comportarse igual tras la ablacion y el ajuste fino.
- Contenido sin filtros: la distribucion puede generar material sensible o inapropiado; es responsabilidad del despliegue filtrar en produccion.
- La licencia declarada Apache 2.0 se aplica al repo, pero la base google/gemma-4-12B-it tiene condiciones propias; conviene revisar las condiciones de uso de Gemma antes de uso comercial.
- El repo pesa 29,1 GB con todas las cuantizaciones; descarga individual de un solo fichero reduce el consumo.
- No hay soporte documentado de vLLM, TGI ni Ollama; solo llama.cpp/llama-server y SillyTavern.

## Enlaces
- Hugging Face: https://huggingface.co/master-is-six/Gemma-4-12B-RP-Uncensored-Abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated
- Modelo original: https://huggingface.co/google/gemma-4-12B-it
- SillyTavern: https://github.com/SillyTavern/SillyTavern
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Preset incluido en el repo: SillyTavern_Preset.json
- Informes internos del repo: eos_multiturn_report.json, rp_smoke_report.json, SHA256SUMS.txt
- Adaptador LoRA incluido en el repo: lora_adapter/
