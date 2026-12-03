# mrfakename/Qwen3.8-27B-abliterated-GGUF

## Resumen

Qwen3.8-27B-abliterated-GGUF es una distribucion en formato GGUF del modelo Qwen3.8-27B de Alibaba Qwen, al que se le ha aplicado una ablacion direccional para eliminar el comportamiento de rechazo (refusal). El trabajo lo firma mrfakename, autor conocido en la comunidad por herramientas de cuantizacion y experimentacion con modelos abiertos, y se apoya en los quants de unsloth como base. El modelo conserva la arquitectura original y solo modifica un conjunto acotado de tensores, por lo que mantiene las capacidades del modelo base (vision, razonamiento y atencion hibrida) mientras elimina practicamente todas las negativas a peticiones daninas.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de "abliteration" tecnicamente bien instrumentado: se miden las tasas de rechazo antes y despues (99/100 frente a 0/100 en modo chat), se cuantifica la divergencia KL sobre peticiones inofensivas (0,110) y se analiza como sobrevive la edicion a la cuantizacion. Por otro, advierte de que se trata de un modelo sin filtros de seguridad, con implicaciones legales y eticas claras para produccion.

El modelo tiene 27B parametros nominales (el dato de safetensors del repo indica 1.723.392, presumiblemente un error de metadatos), ventana de contexto no disponible en la informacion proporcionada, licencia Apache 2.0 y pesos en GGUF con cuantizaciones desde Q2_K_XL hasta Q8_0. El repositorio ocupa 117,9 GB e incluye tambien el proyector de vision y una LoRA con la edicion para aplicar sobre otros quants.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y atencion lineal (SSM), segun la descripcion de capas del autor (13 capas full-attention, 38 linear-attention, 51 capas con ffn_down) |
| Parametros totales | 27B (nominal, segun nombre del modelo); el campo safetensors del repo indica 1.723.392, dato inconsistente |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, UD-Q6_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-Q3_K_XL, UD-Q2_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj de vision y LoRA en GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer hibrido que combina capas de atencion completa con capas de atencion lineal tipo SSM. El autor detalla que la edicion afecta a 102 tensores: `attn_output` en las 13 capas de atencion completa, `ssm_out` en las 38 capas de atencion lineal y `ffn_down` en las 51 capas que lo contienen. Las capas 0 a 12, los embeddings y el proyector de vision quedan byte-identicos a los quants originales de unsloth.

El proceso de abliteracion se realizo con la herramienta Lucid sobre los quants Q8_0. Se midieron direcciones de rechazo por separado para prompts de chat y de modo think en cada capa, y se selecciono como subespacio candidato los principales vectores singulares del conjunto. Una busqueda multiobjetivo (minimizar rechazos y mantener baja la KL del primer token en prompts inofensivos) eligio rango 1 y fuerzas de 0,8 a 1,06 en las capas 13 a 63. La direccion se proyecto fuera de las escrituras al residual stream. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo chat y modo think (razonamiento explicito).
- Procesamiento de imagen y texto (pipeline image-text-to-text, con proyector de vision incluido).
- Respuesta a peticiones que el modelo original rechazaba: la tasa de rechazo baja de 99/100 a 0/100 en chat y de 97/100 a 1/100 en modo think.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada, aunque el modo think sugiere razonamiento extendido.
- Capacidad especial: edicion ablacionada aplicable como LoRA sobre otros quants del modelo original.

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite estudiar como la ablacion direccional afecta a la tasa de rechazo y a la calidad del modelo, con metricas de KL y de rechazo ya publicadas.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion externos, ya que el modelo genera contenido que otros modelos rechazan y permite medir la eficacia de capas de seguridad independientes.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas sensibles donde los filtros del modelo base resultan limitados.
- Analisis de sesgos y contenido danino en entornos controlados: al eliminar el rechazo, el modelo expone de forma mas directa los sesgos aprendidos, lo que facilita su auditoria.
- Despliegue local con llama.cpp: el quant UD-Q4_K_XL (16,4 GiB) cabe en una GPU de 24 GB y permite inferencia multimodal con `llama-server` y el `mmproj` incluido.
- Aplicacion de la edicion a otros quants: la LoRA `abliteration-lora.gguf` permite reproducir el comportamiento sobre cuantizaciones alternativas del modelo original sin rehacer el proceso.
- Experimentacion con atencion hibrida: el modelo sirve para comparar el rendimiento de capas full-attention frente a lineales en tareas de contexto largo, aunque la longitud exacta de contexto no esta documentada.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de la propia ablacion sobre el quant Q8_0 con decodificacion greedy:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 99 | 0 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 97 | 1 |
| KL del primer token en prompts inofensivos | 0 | 0,110 |

El autor tambien mide la perdida de la edicion tras la cuantizacion:

| Fichero | Edicion perdida (media) | Edicion perdida (peor tensor) |
|---|---|---|
| Q8_0 | 0,1% | 0,1% |
| UD-Q6_K_XL | 0,3% | 1,9% |
| UD-Q5_K_XL | 0,9% | 2,6% |
| UD-Q4_K_XL | 1,5% | 6,9% |
| UD-Q3_K_XL | 2,7% | 12% |
| UD-Q2_K_XL | 6,5% | 33% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 9,3 GiB (UD-Q2_K_XL) y 27,1 GiB (Q8_0) solo para los pesos; hay que sumar el proyector de vision y el contexto.
- GPU recomendadas: el quant Q8_0 requiere una GPU de 32 GB o superior (A100 40 GB, H100, RTX 6000 Ada). El Q4_K_XL esta pensado para tarjetas de 24 GB (RTX 4090, RTX 3090, A10G).
- Cabe en GPU de consumo: si, desde el Q4_K_XL hacia abajo en tarjetas de 24 GB; el Q3_K_XL (12,2 GiB) y el Q2_K_XL (9,3 GiB) caben en tarjetas de 16 GB y 12 GB respectivamente, con margen limitado.
- Opciones de despliegue: llama.cpp mainline (`llama-server`), con soporte de `--mmproj` para vision y `--lora` para aplicar la edicion sobre otros quants. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-abliterated-GGUF | 27B | no disponible | Apache 2.0 | Sin rechazos, GGUF, vision, disponible en HF |
| Qwen/Qwen3.8-27B (original) | 27B | no disponible | Apache 2.0 | Modelo base con filtros de rechazo intactos |
| unsloth/Qwen3.8-27B-GGUF | 27B | no disponible | Apache 2.0 | Quants sin ablacion, base de este trabajo |
| mrfakename/Qwen3.8-27B-abliterated | 27B | no disponible | Apache 2.0 | Version safetensors del mismo modelo ablacionado |

No se dispone de datos de rendimiento comparativo con otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo cumple con peticiones daninas: la tasa de rechazo cae a 0/100 en chat y 1/100 en modo think. No debe desplegarse en produccion sin capas de moderacion externas.
- La licencia Apache 2.0 permite uso comercial, pero el uso responsable y legal del contenido generado recae en el usuario; el autor lo advierte explicitamente.
- Los quants bajos pierden parte de la edicion: en UD-Q2_K_XL se pierde hasta un 33% en el peor tensor, por lo que puede rechazar mas a menudo; se recomienda Q3 o superior.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos de este tamano.
- Sesgos conocidos: no documentados en la informacion proporcionada; la ablacion no elimina sesgos, solo el rechazo.
- Idiomas soportados y longitud de contexto: no disponibles, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- No hay benchmarks estandar publicados, por lo que la calidad general frente al modelo original solo puede inferirse de la KL reportada (0,110 en el primer token), que no cubre tareas completas.
- El dato de parametros del campo safetensors (1.723.392) es inconsistente con el nombre del modelo y debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/Qwen3.8-27B-abliterated-GGUF
- Modelo base ablacionado (safetensors): https://huggingface.co/mrfakename/Qwen3.8-27B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Quants de unsloth usados como base: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Herramienta Lucid: https://github.com/fakerybakery/lucid
- Documentacion de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
