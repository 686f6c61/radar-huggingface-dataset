# ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B

## Resumen

DeepSeek-R1-Distill-Qwen-32B es un modelo de razonamiento de 32.763.876.352 parametros obtenido por destilacion de DeepSeek-R1 sobre la base Qwen2.5-32B, desarrollado originalmente por DeepSeek AI y distribuido bajo licencia MIT. El repositorio analizado, `ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B`, es una republicacion de terceros (EXCLUSIVE MOVIES LTD.) de los pesos oficiales en la revision `711ad2ea6aa40cfca18895e8aca02ab92df1a746`, sin entrenamiento ni evaluacion propia por parte del republicador.

El modelo resuelve tareas de razonamiento multi-paso, matematicas, generacion de codigo y dialogo conversacional, con un modo de razonamiento explicito basado en etiquetas think que el modelo emite antes de la respuesta final. Su relevancia practica radica en que ofrece capacidad de razonamiento cercana a modelos mucho mayores en un tamano de 32B ejecutable en GPU de gama alta de consumo o en una unica A100/H100, con licencia MIT permisiva.

Advertencia critica sobre este repositorio concreto: el shard `model-00008-of-00008.safetensors` sirve bytes incorrectos (28.879.938 bytes distintos en el rango 48.000.000-111.999.999, sha256 `edd785e4...`); el modelo carga sin error pero produce resultados erroneos. El repositorio publica una version troceada (`sharded/`) con los bytes verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (`qwen2`) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors de precision completa; el repo ocupa 69,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (8 shards, indexados) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2, con 32.763.876.352 parametros en pesos safetensors repartidos en 8 shards. Es un modelo destilado: DeepSeek AI obtiene los pesos a partir de DeepSeek-R1 (referencia arXiv:2501.12948) y los destila sobre la arquitectura base Qwen2.5-32B, de modo que el resultado hereda la estructura Qwen2 pero incorpora los patrones de razonamiento de R1.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas de inferencia: esa informacion no aparece en la informacion proporcionada. El repositorio de terceros no ha realizado entrenamiento, ajuste fino, evaluacion ni modificacion alguna; se limita a republicar los pesos con una advertencia sobre el shard 8.

## Capacidades

- Generacion de texto conversacional y modo chat (pipeline `text-generation`, tag `conversational`).
- Razonamiento multi-paso con modo de razonamiento explicito mediante etiquetas think antes de la respuesta final.
- Resolucion de problemas matematicos y de logica, segun la linea de modelos R1 distilados.
- Generacion de codigo, implicita en la categoria del modelo, sin datos cuantitativos publicados en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o multi-step reasoning encadenado fuera del bucle de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidad especial: modo de razonamiento activado por etiquetas think; sin vision ni audio declarados.

## Casos de uso

- Asistente conversacional de razonamiento en producto: el modelo puede atender conversaciones multi-turno con respuestas razonadas, usando un chat template con marcadores de turno; la ventana de contexto efectiva debe verificarse antes de fijar el limite operativo, ya que no esta informada.
- Resolucion de problemas matematicos y estadisticos en herramientas educativas: el modo de razonamiento explicito permite mostrar el desarrollo antes del resultado final, lo que resulta util para evaluacion y supervision humana.
- Generacion de codigo asistida con razonamiento previo en entornos de desarrollo: el modelo puede justificar decisiones de diseno antes de emitir el codigo, integrable mediante `transformers` o `text-generation-inference` (endpoints compatibles segun los tags).
- Analisis de incidencias tecnicas y diagnostico de errores: el modelo puede estructurar hipotesis y descartarlas paso a paso, adecuado para triage de logs o tickets tecnicos con textos largos.
- Servicio de inferencia autoalojado con licencia permisiva: al ser MIT y tener 32,7B parametros, encaja en despliegues on-premise donde se exige no depender de APIs externas y en los que una A100/H100 o varias GPU consumer son suficientes.
- Evaluacion comparativa de metodos de destilacion en investigacion: el modelo sirve como referencia reproducible de razonamiento destilado a escala 32B, aunque en este repositorio debe usarse la version `sharded/` para garantizar integridad de bytes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye tablas de resultados; las afirmaciones de evaluacion originales de DeepSeek AI son de los autores de la fuente y no estan cuantificadas aqui.

## Requisitos de hardware

- VRAM para inferencia en FP16/BF16: aproximadamente 65 GB por la suma de pesos y estado de ejecucion razonable, consistente con la nota de la model card de que cargar el modelo completo requiere unos 65 GB de RAM; en GPU se puede repartir entre varias tarjetas.
- VRAM con cuantizacion: no disponible en la informacion proporcionada; los pesos publicados son de precision completa en safetensors, sin GGUF ni pesos cuantizados en el repositorio.
- GPU recomendadas: A100 80 GB o H100 80 GB para FP16 en una sola tarjeta; configuraciones multi-GPU con reparto de tensores en caso contrario. RTX 4090 (24 GB) no puede cargar los pesos en FP16 sin cuantizar.
- GPU de consumo: solo viable con cuantizacion de 4-5 bits, cuyos ficheros no estan publicados en este repositorio; en ese caso el modelo no lo proporciona directamente.
- Opciones de despliegue: `transformers` (biblioteca declarada), `text-generation-inference` y endpoints compatibles segun los tags del repositorio; el repositorio declara `endpoints_compatible`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B (este repo) | 32.763.876.352 | no disponible | MIT | Hugging Face, copia de terceros con defecto en shard 8 | Republicacion; usar `sharded/` |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B (fuente) | 32.763.876.352 | no disponible | MIT | Hugging Face, repositorio oficial | Origen de esta copia, revision `711ad2ea...` |
| Otras destilaciones de DeepSeek-R1 (base Qwen o Llama de menor tamano) | no disponible | no disponible | MIT segun el repositorio | Hugging Face | No hay datos de rendimiento en la informacion proporcionada |

Comparativa cuantitativa de rendimiento: no disponible.

## Limitaciones y advertencias

- Defecto de integridad grave en este repositorio: `model-00008-of-00008.safetensors` sirve bytes distintos a los registrados en el LFS (28.879.938 bytes alterados, sha256 `edd785e4da57fb38ce1005f7490b779e665dff01cc3f0f8a46d5b1e5573b6e35`). El modelo carga sin errores y produce salidas incorrectas sin aviso visible. No debe usarse ese shard; hay que emplear la version troceada en `sharded/` con su `model-00008-of-00008.safetensors.index.json`.
- La solucion `sharded/` no ha sido probada de carga completa por el republicador (requiere unos 65 GB de RAM); solo los bytes han sido verificados.
- El repositorio no ha sido evaluado ni ajustado por el republicador: no hay garantia propia sobre calidad de salida, sesgos o alucinaciones.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos de razonamiento destilados pueden generar cadenas de razonamiento plausibles pero incorrectas.
- Longitud de contexto no informada: impide fijar limites operativos seguros para entradas largas.
- Idiomas soportados no informados: no se puede asumir cobertura multilingue verificada.
- Licencia MIT permisiva, sin restricciones contractuales de uso comercial declaradas en la informacion proporcionada, pero la atribucion al autor original (DeepSeek AI) debe mantenerse.
- Al ser una copia de terceros, conviene preferir el repositorio oficial `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B` para despliegues de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B
- Repositorio fuente oficial: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Revision de origen de los pesos: `711ad2ea6aa40cfca18895e8aca02ab92df1a746`
- Articulo citado en los tags: https://arxiv.org/abs/2501.12948
- Pagina de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organizacion en Hugging Face: https://huggingface.co/deepseek-ai
- Repositorio de figuras/logo de DeepSeek: https://github.com/deepseek-ai/DeepSeek-V2
