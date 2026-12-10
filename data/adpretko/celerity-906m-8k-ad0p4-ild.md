# adpretko/celerity-906m-8k-ad0p4-ild

## Resumen

Celerity 906M — 8k — ad0p4-ild es un checkpoint de un modelo de lenguaje de aproximadamente 906 millones de parametros, desarrollado por el usuario adpretko y publicado en Hugging Face. Se trata de la conversion a formato Hugging Face de un checkpoint originalmente entrenado en formato CS de Cerebras (runtime cbcore 2.6.0), concretamente el checkpoint_29117. El modelo esta configurado para una longitud de secuencia de 8k tokens y emplea una variante de attention dropout denominada ad0p4-ild.

La relevancia de esta revision radica en que sustituye a una version anterior del modelo 906M/8K que fue entrenada sobre un pool HDF5 de tamano insuficiente y con repeticion de datos. Esta version se ha reentrenado sobre un experimento CommonPile "no-repeat" corregido, lo que en teoria mejora la calidad del entrenamiento al evitar la duplicacion de datos. El modelo requiere cargarse con codigo personalizado (trust_remote_code=True) debido a que utiliza la implementacion de modelado Celerity propia.

La informacion publica disponible es muy limitada: la model card es escueta y no detalla arquitectura interna, composicion del dataset, licencia ni idiomas soportados. El repositorio ocupa 3,6 GB y acumula 49 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codigo custom Celerity; transformer presumiblemente, sin confirmar) |
| Parametros totales | 906M (aproximado, segun nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (8k) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 3,6 GB; requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de indicar que se usa codigo de modelado Celerity personalizado y que el checkpoint se convirtio desde el formato CS de Cerebras con coincidencia estricta de claves. El nombre "ad0p4-ild" sugiere una variante con attention dropout de 0,4, aunque no se detalla el significado de "ild". La longitud de secuencia de entrenamiento es de 8k tokens.

En cuanto a datos, el modelo se entrena sobre CommonPile (un corpus abierto de contenido de dominio publico), en un experimento etiquetado como cp_906_msl8k_norepeat. La model card indica explicitamente que esta revision corrige el problema de la version anterior, que usaba un pool HDF5 de tamano insuficiente con repeticion de datos. No se especifica el numero total de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o instruccion tuning.

## Capacidades

- Generacion de texto autoregresiva basica, dado que es un modelo de lenguaje entrenado sobre CommonPile.
- Longitud de contexto de 8192 tokens, adecuada para documentos de longitud media.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el corpus CommonPile es predominantemente en ingles.
- No se documentan capacidades especiales (modo thinking, vision, audio).
- No se documenta ajuste por instrucciones, por lo que su uso esperado es como modelo base.

## Casos de uso

- Investigacion sobre entrenamiento con CommonPile: el modelo sirve como referencia reproducible de un experimento de 906M parametros con contexto de 8k y sin repeticion de datos, util para estudiar el efecto de la duplicacion de datos en modelos pequenos.
- Experimentos de conversion de formato Cerebras CS a Hugging Face: el checkpoint y su codigo permiten validar pipelines de conversion con coincidencia estricta de claves.
- Fine-tuning como modelo base: al ser presumiblemente un modelo base sin instruccion tuning, puede servir de punto de partida para ajuste supervisado en tareas especificas de dominio con recursos limitados (un solo GPU consumer de gama alta).
- Generacion de texto en ingles para prototipos: con 8k de contexto puede emplearse en tareas de continuacion de texto y resumen extractivo en entornos de investigacion.
- Estudio de attention dropout: la variante ad0p4 permite comparar el efecto de un dropout de atencion de 0,4 frente a otras configuraciones del mismo modelo.
- Benchmarking de infraestructura de inferencia: su tamano moderado permite probar frameworks de despliegue (llama.cpp, vLLM) en hardware asequible antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,6 GB solo para pesos, mas overhead de activaciones y cache KV para 8k tokens.
- En fp16/bf16: alrededor de 1,8-2 GB para pesos, mas cache KV; cabe comodamente en GPUs consumer con 8 GB o mas.
- En cuantizacion de 8 bits: aproximadamente 1 GB de pesos; en 4 bits, en torno a 0,5-0,6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para entrenamiento y fine-tuning.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 8 GB o mas para inferencia en fp16.
- Opciones de despliegue: al requerir codigo custom (trust_remote_code=True), la compatibilidad con llama.cpp, Ollama o vLLM no esta garantizada; la via mas segura es transformers con el codigo del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M — 8k — ad0p4-ild | ~906M | 8k | no disponible | Hugging Face (custom code) |
| TinyLlama 1.1B | 1,1B | 2k-4k | Apache 2.0 | Hugging Face, ampliamente soportado |
| Qwen2.5 0.5B | 0,5B | 32k | Apache 2.0 | Hugging Face, vLLM, llama.cpp |
| SmolLM2 1.7B | 1,7B | 8k | Apache 2.0 | Hugging Face, llama.cpp |

La comparativa se limita a parametros, contexto y licencia, ya que no hay benchmarks publicados para Celerity 906M. Frente a alternativas como TinyLlama o Qwen2.5, la principal desventaja de Celerity es la falta de licencia declarada y la dependencia de codigo custom, lo que complica su integracion en toolchains estandar.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Modelo base sin instruccion tuning documentado: no es fiable para seguir instrucciones sin fine-tuning previo.
- Idiomas no declarados: el entrenamiento sobre CommonPile sugiere predominancia del ingles; el rendimiento en castellano es incierto.
- Riesgo de alucinacion inherente a modelos de este tamano y a la ausencia de alineacion (RLHF/DPO) documentada.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de cargarlo en entornos sensibles.
- Compatibilidad limitada con frameworks de inferencia estandar (llama.cpp, vLLM) al usar codigo de modelado propio.
- La model card advierte de que revisiones anteriores del repositorio estaban entrenadas con datos repetidos; verificar que se descarga la revision correcta.
- Contexto de 8k: insuficiente para documentos largos o conversaciones muy extensas en comparacion con modelos actuales de 32k-128k.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-ad0p4-ild
- CommonPile (corpus de entrenamiento referenciado): no se proporciona enlace directo en la informacion disponible
- Cerebras (runtime cbcore 2.6.0): no se proporciona enlace directo en la informacion disponible
