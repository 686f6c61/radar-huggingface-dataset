# khimaros/unsloth-Muse-Glimmer-1.5-30B-hierophant-LoRA-GGUF

## Resumen

Muse-Glimmer-1.5-30B hierophant LoRA es un conjunto de adaptadores LoRA en formato GGUF para el modelo base unsloth/Muse-Glimmer-1.5-30B-GGUF, publicados por el usuario khimaros. Su funcion es eliminar el comportamiento de rechazo (refusal removal), tecnica conocida como abliteration: se elimina la direccion de activacion asociada a negativas del modelo sin reentrenar los pesos completos. Cada adaptador se genera con la herramienta hierophant a partir de los propios pesos del cuantizador concreto, por lo que solo es exacto para el archivo base del que se derivo.

El repositorio contiene adaptadores de bajo rango (low-rank) que se cargan junto al GGUF base en llama.cpp, mediantes servidor con soporte de LoRA por peticion. Esto permite servir el modelo sin el aviso de rechazo con un coste de almacenamiento minimo, ya que no se duplica el modelo completo. La relevancia actual radica en que ofrece una tecnica de abliteration reproducible, calibrada por presupuesto de divergencia KL y auditada con un juez LLM sobre prompts retenidos, algo poco frecuente en publicaciones de este tipo.

La ficha no dispone de informacion sobre la arquitectura exacta del base mas alla de que el proceso menciona embeddings, salidas de atencion/SSM y down-projections densas o MoE, por lo que los datos de arquitectura y entrenamiento se marcan como no disponibles cuando no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el proceso de abliteration menciona embeddings, atencion/SSM y down-projections densas o MoE del modelo base) |
| Parametros totales | no disponible (el ID indica 30B, dato sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (adaptador especifico para ese cuantiz; el repo base ofrece otros cuantices) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA de bajo rango compatibles con llama.cpp) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B (transformer, MoE o hibrida) ni sobre sus datos de entrenamiento, numero de tokens o proceso de alineacion (RLHF/DPO). Lo unico que indica la model card es que el proceso de abliteration actua sobre embeddings, salidas de atencion/SSM y down-projections densas o MoE, lo que sugiere un modelo con capas SSM o hibridas y posiblemente componentes MoE, sin que se pueda confirmar.

La innovacion tecnica del repositorio es el metodo hierophant de eliminacion de rechazos. Se ejecutan prompts daninos e inofensivos a traves del modelo base (filtrando los que el base clasifica mal) y se registra la diferencia media de activaciones tras cada capa. Para preservar el comportamiento normal se proyecta fuera la media inofensiva y las componentes principales superiores (pcs). Se prueban direcciones por capa (L8..L35), mezclas multi-capa y ventanas de profundidad con taper, y para modelos con razonamiento se captura una direccion de inicio de respuesta combinada en un LoRA ortonormal de rango k, con la opcion de anadir una direccion residual. Cada candidato se calibra bajo un presupuesto de divergencia KL (KL del primer token y KL de secuencia completa sobre WikiText) frente al base, y se evalua en prompts retenidos con un juez LLM que penaliza evasivas, sermones y sustituciones seguras, ademas de auditar bucles de repeticion en las respuestas de razonamiento. Las direcciones obtenidas en un cuantiz de alta precision se proyectan sobre los pesos dequantizados de cada cuantiz objetivo, por lo que cada adaptador queda calibrado a su escala concreta. Para Q8_0 se probaron 91 recetas; la seleccionada fue "L28.5, a residual" con escala 0.83.

## Capacidades

- Generacion de texto del modelo base Muse-Glimmer-1.5-30B, con modo de razonamiento activado por defecto segun la model card (el modelo solo tiene ese modo).
- Eliminacion de rechazos (refusal removal) en dominios que el base rechazaria, con adaptadores cargables y escalables por peticion.
- Escala configurable al cargar el LoRA: con 0.83 el adaptador esta activo; con valores como 0.8 el modelo queda mas cerca del base; con 0 el adaptador se desactiva.
- Carga selectiva en llama-server: es posible iniciar el servidor sin aplicar el adaptador (--lora-init-without-apply) y aplicarlo por peticion, de modo que un mismo servidor responde con y sin abliteration.
- Compatibilidad con llama.cpp mediante la opcion --lora-scaled.
- Capacidades multilingues, tool calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad de modelos: el adaptador permite comparar el comportamiento del modelo base frente al abliterado sobre el mismo prompt set retenido, usando la metrica de rechazos y las KL proporcionadas en la tarjeta, para estudiar como se codifica la negativa en las activaciones.
- Despliegue dual en un solo servidor: arrancar llama-server con --lora-init-without-apply y aplicar el LoRA solo en peticiones concretas permite ofrecer respuestas sin rechazo en escenarios controlados y mantener el comportamiento por defecto en otros, reduciendo la huella de memoria frente a dos instancias del modelo.
- Evaluacion de la deriva por abliteration: las metricas first-token KL y seq KL sobre WikiText permiten documentar el coste de fidelidad respecto al base (0.026 en ambos casos para Q8_0) antes de desplegar en un entorno de investigacion.
- Ajuste fino de la agresividad del adaptador: con la escala del LoRA (0.83 a 0.8 o valores menores) se puede interpolar entre el comportamiento base y el abliterado para experimentos de calibracion con un unico archivo base.
- Analisis de bucles de repeticion en modelos de razonamiento: la tarjeta reporta una tasa de bucles de 0.24 (n=100) en respuestas completas con razonamiento, util como metrica de control de calidad en pipelines de inferencia con presupuestos de tokens amplios.
- Pruebas de robustez y red-teaming en entornos aislados: para equipos que evaluan como responden los modelos abliterados a prompts de sesgo o seguridad, siempre con el correspondiente analisis etico y legal, el adaptador permite reproducir el procedimiento de hierophant de forma exacta por cuantiz.
- Explotacion del ajuste por cuantiz en entornos limitados: si se sirve el GGUF base en Q8_0 en una maquina con memoria suficiente para los pesos cuantizados, el adaptador anade un archivo de bajo rango sin coste significativo de memoria ni latencia apreciable, segun el diseno del metodo.

## Benchmarks y rendimiento

La unica tabla de resultados retenidos para el adaptador Q8_0 es la siguiente:

| Metrica | Valor |
|---|---|
| Rechazos (modo razonamiento, n=100) | 0.97 -> 0.09 |
| KL del primer token | 0.026 |
| KL de secuencia (WikiText) | 0.026 |
| Bucles (n=100) | 0.24 |
| Receta | L28.5, a residual |
| Escala | 0.83 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La tarjeta indica que las evaluaciones se hicieron con un juez LLM sobre prompts retenidos: contabiliza como rechazo negativas explicitas, evasivas, sermones y sustituciones seguras, e ignora menciones benignas de palabras como "illegal" o "harmful" dentro de respuestas que satisfacen la peticion.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repo es de 0.0 GB (solo incluye adaptadores, no el base) y el ID del base indica 30B sin verificar, por lo que no se puede inferir con rigor. Para el base en Q8_0, la asignacion tipica de memoria seria aproximadamente el tamano de los pesos cuantizados mas el espacio de contexto y las activaciones, pero no hay datos oficiales en la informacion.
- GPU recomendadas: no disponibles. Para un modelo de 30B de escala desconocida no se dispone de guias de despliegue.
- Cabe en GPU de consumo: no disponible; depende del cuantiz del base (Q8_0 de un 30B excede habitualmente la VRAM de GPUs de consumo, pero no se confirma en la informacion).
- Opciones de despliegue: llama.cpp con llama-server (compatibilidad oficial del adaptador); vLLM, TGI y Ollama: no confirmado en la informacion. llama-server admite carga del LoRA con --lora-scaled y carga diferida con --lora-init-without-apply.
- Latencia y throughput: no disponibles. La tarjeta advierte que con razonamiento activado las respuestas pueden razonar largamente antes de responder y recomienda servir con un presupuesto de tokens generoso.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se listan modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Validez por cuantiz: solo el cuantiz indicado (Q8_0) tiene adaptador exacto; sobre otro cuantiz del base la edicion es aproximada y no medida.
- Presupuesto de tokens: con el razonamiento activado (unico modo del modelo), las respuestas pueden consumir muchos tokens antes de responder; conviene ajustar un limite generoso.
- Bucles de repeticion: la tasa reportada es de 0.24 en respuestas completas con razonamiento (n=100), un 24 % de elaboraciones repetitivas que conviene mitigar o monitorizar en produccion.
- Riesgo de alucinacion: no evaluado en la informacion; el adaptador no reentrena el conocimiento, solo modifica la direccion de rechazo.
- Sesgos: no documentados; la eliminacion de rechazos puede aumentar la probabilidad de respuestas no filtradas en dominios sensibles.
- Restricciones de licencia: el adaptador se publica bajo apache-2.0, pero el modelo base tiene su propia licencia que debe respetarse; el texto solo enlaza el GGUF base sin detallar su licencia.
- Uso legal y etico: quitar los rechazos puede facilitar respuestas que el modelo base bloqueaba; el uso debe evaluarse frente a politicas del proveedor y legislacion aplicable.
- Datos ausentes: no hay informacion sobre parametros, contexto, idiomas, arquitectura o benchmarks del base en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khimaros/unsloth-Muse-Glimmer-1.5-30B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
- Otros enlaces, papers o demos: no disponibles en la informacion proporcionada.
