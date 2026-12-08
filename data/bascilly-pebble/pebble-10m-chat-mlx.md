# bascilly-pebble/Pebble-10M-Chat-MLX

## Resumen

Pebble-10M-Chat-MLX es un modelo de generacion de texto de muy pequeno tamano (11.068.176 parametros, aproximadamente 11 millones) publicado por bascilly AI y distribuido a traves de la sub-organizacion espejo bascilly-pebble en Hugging Face. Se trata de un fine-tune orientado a conversacion ("Chat") del modelo base bascilly-ai/Pebble-10M-Chat-MLX, y su nombre indica que los pesos estan preparados para MLX, el framework de Apple para ejecutar modelos en silicio de la serie M.

La relevancia de este modelo no reside en su capacidad bruta, sino en su arquitectura: emplea un esquema hibrido Mamba2:Attention en proporcion 3:1, es decir, tres capas de espacio de estados (SSM) por cada capa de atencion. Este diseno busca reducir el coste computacional y de memoria asociado a la atencion cuadratica clasica, algo especialmente atractivo en entornos con recursos limitados como portatiles o dispositivos de borde.

El modelo se publica bajo licencia Apache 2.0, soporta unicamente ingles y esta pensado para generacion de texto conversacional. Su tamano lo situa en la categoria de modelos experimentales o de juguete, util para pruebas de arquitectura, prototipado de pipelines y experimentacion con MLX, no para tareas de produccion que requieran calidad linguistica alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2:Attention en proporcion 3:1 |
| Parametros totales | 11.068.176 (aproximadamente 11 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con codigo personalizado (custom_code); orientado a MLX |

## Arquitectura y entrenamiento

La arquitectura combina capas Mamba2 (modelos de espacio de estados selectivos) con capas de atencion transformer en una proporcion de tres a una. Mamba2 sustituye la atencion por una recurrencia lineal con estado, lo que reduce el coste de inferencia a tiempo lineal respecto a la longitud de secuencia y disminuye el uso de memoria en contextos largos. La presencia de una capa de atencion por cada tres de Mamba2 permite al modelo conservar capacidad de recuperacion exacta de informacion dentro de la ventana de contexto, algo que los SSM puros tienden a degradar.

El modelo requiere codigo personalizado (etiqueta custom_code en el repositorio), lo que implica que no puede cargarse con transformadores estandar sin importar la implementacion especifica del autor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se detalla el proceso de fine-tune conversacional que separa esta version de su modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Conversacion multi-turno basica, segun indica la denominacion "Chat" del modelo.
- Ejecucion en MLX, lo que permite inferencia en chips Apple (M1, M2, M3, M4 y posteriores).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado capacidad de razonamiento multi-paso ni comportamiento agentico.
- No se ha documentado soporte de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Pruebas de arquitectura hibrida Mamba2:Attention: el modelo sirve como banco de pruebas para validar implementaciones de Mamba2 en MLX y comparar su comportamiento frente a transformers puros de tamano similar.
- Prototipado de pipelines de generacion de texto en macOS: al estar orientado a MLX, permite montar un pipeline completo de inferencia en un Mac sin GPU dedicada y con un consumo de memoria minimo.
- Educacion y divulgacion: su tamano de 11 M de parametros permite ejecutar el modelo en minutos, inspeccionar los pesos y explicar el funcionamiento interno de un SSM hibrido en cursos o talleres.
- Pruebas de integracion continua: por su reducido peso, puede incluirse en tests automatizados que verifiquen que un pipeline de carga, tokenizacion e inferencia funciona tras cambios en el codigo.
- Experimentacion con fine-tune de bajo coste: al ser un modelo pequeno, es viable reentrenarlo o adaptarlo con LoRA en hardware modesto para estudiar el efecto de distintos datasets conversacionales.
- Generacion de texto de relleno en entornos de demostracion: util para maquetas de interfaz o demos donde se necesita una salida de texto plausible sin depender de APIs externas.
- Evaluacion comparativa de cuantizacion: permite medir el impacto de distintas precisiones en un modelo de 11 M antes de extrapolar conclusiones a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (fp32), dado que 11 M de parametros ocupan aproximadamente 44 MB; en fp16 o bf16, unos 22 MB.
- GPU recomendadas: cualquier chip Apple con soporte MLX (serie M1 en adelante). Tambien puede ejecutarse en CPU convencional si se dispone de una implementacion compatible.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU integrada; el cuello de botella no sera la memoria sino el soporte del codigo personalizado.
- Opciones de despliegue: MLX (via mlx-lm o la implementacion del autor); no se ha confirmado soporte en vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura Mamba2 hibrida y el codigo personalizado limitan la compatibilidad con estos runners.
- Latencia y throughput estimados: no disponibles; en un modelo de este tamano la latencia estara dominada por el overhead del framework mas que por el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-10M-Chat-MLX | 11 M | no disponible | Hibrida Mamba2:Attention 3:1 | Apache 2.0 | Hugging Face (MLX) |
| TinyLlama-1.1B-Chat | 1,1 B | 2048 tokens | Transformer denso | Apache 2.0 | Hugging Face, amplia compatibilidad |
| SmolLM-135M-Instruct | 135 M | 2048 tokens | Transformer denso | Apache 2.0 | Hugging Face, vLLM, llama.cpp |

La comparativa muestra que Pebble-10M es dos ordenes de magnitud menor que SmolLM-135M y tres ordenes menor que TinyLlama-1.1B. Su ventaja es el consumo de recursos y la experimentacion con Mamba2; su desventaja es la ausencia de benchmarks publicados y la dependencia de codigo personalizado, que reduce la portabilidad frente a los transformers densos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al ser un modelo entrenado solo en ingles y de tamano muy reducido, es probable que reproduzca sesgos presentes en su corpus de entrenamiento.
- Riesgo de alucinacion: muy alto; con 11 M de parametros la capacidad de almacenar conocimiento factual es minima, por lo que las respuestas pueden ser incoherentes o inventadas.
- Limitaciones de contexto e idioma: solo soporta ingles y no se ha publicado la longitud de contexto; es probable que sea corta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere codigo personalizado cuyo mantenimiento no esta garantizado; conviene revisar la implementacion antes de integrarla en produccion.
- Caveat para produccion: no es adecuado para tareas de produccion que requieran calidad linguistica, razonamiento o fiabilidad; su uso recomendado es experimental, educativo o de prototipado.
- Dependencia de MLX: el formato y el codigo estan orientados a MLX, lo que limita su uso fuera del ecosistema Apple sin conversion previa.
- Repositorio espejo: este repositorio es una copia de bascilly-ai/Pebble-10M-Chat-MLX; los pesos, la arquitectura y el credito pertenecen al autor original.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/bascilly-pebble/Pebble-10M-Chat-MLX
- Repositorio original: https://huggingface.co/bascilly-ai/Pebble-10M-Chat-MLX
- Organizacion bascilly AI: https://huggingface.co/bascilly-ai
- Framework MLX: https://github.com/ml-explore/mlx
- Paper de Mamba2: https://arxiv.org/abs/2405.21060
