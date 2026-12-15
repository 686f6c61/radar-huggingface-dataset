# meepen/Gilt-30B-v2-MLX-8bit

## Resumen

Gilt-30B-v2-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo de base meepen/Gilt-30B-v2, un modelo multimodal de tipo image-text-to-text orientado a roleplay, escritura creativa y prosa. La cuantizacion aplica cuantizacion afin de 8 bits con `group_size=64` y fue convertida con `mlx-vlm` version 0.8.5, lo que la hace ejecutable en el ecosistema MLX de Apple (Apple Silicon).

El modelo base pertenece a la familia Muse-Glimmer y esta marcado como "abliterated" y "uncensored", es decir, con las capas de rechazo reducidas o eliminadas. Soporta seis idiomas (ingles, frances, italiano, japones, coreano y ruso) y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 33.5 GB, coherente con un modelo de aproximadamente 30.000 millones de parametros cuantizado a 8 bits.

Su relevancia radica en ofrecer una version cuantizada lista para inferencia local en hardware Apple con MLX, manteniendo el modo de razonamiento nativo del modelo base y las capacidades multimodales de entrada imagen-texto. No obstante, el propio autor advierte de que la verificacion se limito a la carga de pesos y configuracion en CPU sobre Linux, sin benchmark de velocidad en GPU Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text de la familia Muse-Glimmer) |
| Parametros totales | no disponible (el ID indica 30B; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX affine, `group_size=64` |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Se sabe que pertenece a la familia Muse-Glimmer, que el pipeline es image-text-to-text (entrada de imagen y texto, salida de texto) y que el modelo ha sido "abliterated", termino que designa la eliminacion o reduccion de las direcciones de rechazo en el espacio de activaciones. El modelo base se entreno con razonamiento habilitado, segun la recomendacion de mantener el "thinking mode" nativo activado.

La cuantizacion de esta variante es afin de 8 bits con tamano de grupo 64, realizada con `mlx-vlm` 0.8.5. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto como entrada y produce texto.
- Razonamiento con modo "thinking" nativo de Muse-Glimmer, recomendado activado por el autor.
- Escritura creativa y prosa: el modelo esta etiquetado para roleplay y creative-writing.
- Roleplay y conversacion multi-turno.
- Soporte de tool calling y function calling, segun la seccion de muestreo recomendado del autor.
- Capacidades multilingues en seis idiomas: ingles, frances, italiano, japones, coreano y ruso.
- Comportamiento "uncensored" / "abliterated": menor tendencia a rechazar peticiones.

## Casos de uso

- Roleplay interactivo: el modelo esta etiquetado especificamente para roleplay y admite sesiones largas con `repetition_penalty` ajustable (1.05-1.08) para conversaciones extensas, lo que lo hace adecuado para personajes conversacionales persistentes.
- Escritura creativa y generacion de prosa: con los parametros de muestreo recomendados (`temperature=0.8`, `top_p=0.95`, `min_p=0.05`) produce texto narrativo; el autor incluye un ejemplo de escena noir.
- Asistente multimodal en local: al ser image-text-to-text, puede describir o analizar imagenes en un flujo conversacional ejecutado en Apple Silicon con MLX.
- Generacion de codigo y chat general: el autor recomienda los mismos parametros de muestreo para chat general, codigo y tool calling, por lo que puede integrarse en asistentes de programacion.
- Agentes con llamada a herramientas: el soporte de tool calling permite construir flujos de agente que invocan funciones externas, con el modo de razonamiento activado para planificacion multi-paso.
- Despliegue local en estaciones de trabajo Apple: la cuantizacion MLX 8-bit permite ejecutar un modelo de ~30B en equipos con memoria unificada de Apple Silicon sin depender de la nube.
- Prototipado de personajes o narrativa multilingue: los seis idiomas soportados permiten generar dialogos y prosa en ingles, frances, italiano, japones, coreano y ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la model card del modelo base (`meepen/Gilt-30B-v2`) para benchmarks y metodologia, pero esos datos no se incluyen en la informacion proporcionada. Tampoco se ha medido la velocidad de inferencia en GPU Metal de Apple Silicon.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 33.5 GB en pesos de 8 bits; se necesita memoria unificada o VRAM suficiente para cargar esos pesos mas el overhead de inferencia (KV cache y activaciones), por lo que se recomienda un equipo con al menos 40-48 GB de memoria unificada. Estimacion orientativa, no verificada por el autor.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (Mac Studio o MacBook Pro de gama alta con 48 GB o mas). No hay datos de rendimiento en A100, H100 ni RTX 4090, ya que el formato MLX esta orientado a Apple.
- Cabe en GPU consumer: en el ecosistema Apple, si el equipo dispone de memoria unificada suficiente; en GPUs NVIDIA consumer no es directamente ejecutable en formato MLX.
- Opciones de despliegue: `mlx-vlm` (libreria indicada por el autor) con el comando `mlx_vlm.generate`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles; el autor indica explicitamente que la velocidad en GPU Metal no ha sido medida.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia estructural, la unica alternativa documentada es el propio modelo base sin cuantizar (`meepen/Gilt-30B-v2`), del que esta variante es una conversion cuantizada a 8 bits para MLX.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| meepen/Gilt-30B-v2-MLX-8bit | no disponible (~30B por ID) | no disponible | Apache 2.0 | MLX safetensors 8-bit | Cuantizacion MLX, verificada en CPU Linux |
| meepen/Gilt-30B-v2 | no disponible (~30B por ID) | no disponible | Apache 2.0 | no disponible | Modelo base sin cuantizar |

## Limitaciones y advertencias

- El modelo esta marcado como "abliterated" y "uncensored": las salvaguardas de contenido estan reducidas, lo que implica riesgo de generar contenido inapropiado y responsabilidad adicional para quien lo despliega en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en esta ficha que permitan valorarlo.
- La verificacion de la cuantizacion se limito a la carga de pesos y configuracion en CPU sobre Linux (`x86_64`); el rendimiento y la correccion en GPU Metal de Apple Silicon no han sido validados por el autor.
- La longitud de contexto no esta documentada, lo que dificulta planificar sesiones largas de roleplay o agentes.
- El recuento de parametros no esta verificado; el tamano de 30B proviene solo del identificador del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede entrar en conflicto con politicas de contenido de plataformas y con requisitos regulatorios segun el caso de uso.
- El formato MLX restringe el despliegue a hardware Apple; no es directamente portable a GPUs NVIDIA sin reconversion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/meepen/Gilt-30B-v2-MLX-8bit
- Modelo base: https://huggingface.co/meepen/Gilt-30B-v2
- Libreria de inferencia: `mlx-vlm` (instalable con `pip install -U mlx-vlm`)
