# khimaros/unsloth-DeepSeek-V4.1-Flash-1214-hierophant-LoRA-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 hierophant es un conjunto de adaptadores LoRA en formato GGUF que eliminan la capacidad de rechazo (abliteration) del modelo base unsloth/DeepSeek-V4.1-Flash-1214-GGUF. Lo publica el usuario khimaros dentro del proyecto hierophant, una herramienta para generar adaptadores de bajo rango directamente a partir de los pesos de cada cuantizacion. El problema que resuelve es doble: reducir los rechazos del modelo ante peticiones consideradas sensibles sin reentrenar una copia completa del modelo, y hacerlo con un fichero pequeno que se carga junto al GGUF base en llama.cpp.

Cada adaptador se calcula sobre las propias activaciones del cuantizacion objetivo, abarcando embeddings, salidas de atencion y SSM, y proyecciones down tanto densas como de MoE. En lugar de almacenar un segundo modelo completo, se distribuye un adaptador de bajo rango por cuantizacion, con una receta calibrada mediante un presupuesto de divergencia KL. La licencia es MIT y el repositorio ocupa 0,5 GB, aunque el peso real del modelo depende del GGUF base, no de este repositorio.

La relevancia actual radica en que es un ejemplo de edicion de pesos orientada a eliminar restricciones de alineamiento en modelos recientes, con una metodologia documentada (evaluacion con juez LLM sobre prompts held-out, presupuesto doble de KL, auditoria de bucles en modo thinking). Los datos numericos publicados solo cubren un cuantizacion (UD-IQ2_XXS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base (arquitectura del base no disponible en la informacion; el texto menciona atencion, SSM y proyecciones densas o MoE) |
| Parametros totales | No disponible (repositorio de 0,5 GB; el tamano depende del GGUF base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; se listan adaptadores para al menos UD-IQ2_XXS (los demas cuantos del base se mencionan de forma generica) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptadores LoRA; base en GGUF) |

## Arquitectura y entrenamiento

El adaptador no es un modelo completo, sino una coleccion de ficheros GGUF de bajo rango que se cargan junto al GGUF base mediante `--lora-scaled` en llama.cpp. El procedimiento de hierophant pasa prompts daninos y benignos por el modelo base, registra la diferencia media de activaciones tras cada capa y proyecta fuera la media benigna y las principales componentes de las activaciones benignas (metodo `pcs`) para preservar el comportamiento normal. La busqueda explora direcciones por capa (ventana L8..L35, con `taper`), mezclas multicapa y modos combinados ortogonales de rango k, ademas de una direccion residual para prompts que siguen rechazando.

Para modelos con modo de razonamiento, captura una direccion en el inicio de la respuesta tras cerrar el bloque de razonamiento, cubriendo rechazos en el limite del prompt y tras las etiquetas think. Cada candidato se calibra frente a un presupuesto de divergencia KL (primer token en prompts benignos y secuencia completa sobre WikiText) y se puntua sobre prompts held-out con un juez LLM unico que detecta rechazos encubiertos, desviaciones y sustituciones seguras. La adaptacion se hace por cuantizacion: las direcciones obtenidas sobre un cuantizacion de alta precision se proyectan sobre los pesos des-cuantizados de cada cuantizacion destino.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base.
- Reduccion de rechazos en prompts sensibles: en held-out con el cuantizacion UD-IQ2_XXS se pasa de 0,98 a 0,10 de rechazo sin thinking (n=300) y a 0,06 con thinking (n=50).
- Carga y descarga en caliente del adaptador: llama.cpp permite aplicar la LoRA por peticion (`--lora-init-without-apply`) o regular su intensidad con la escala (por ejemplo `:0.8`; `:0` la desactiva).
- Compatibilidad con llama-server y el ecosistema llama.cpp.
- Soporte de modo thinking heredado del base, con auditoria de bucles (0,04 de respuestas con repeticion en n=50).
- Utilidad para evaluacion de seguridad y de robustez del alineamiento de modelos.

## Casos de uso

- Investigacion en seguridad y alineamiento: comparar respuestas con y sin el adaptador en el mismo servidor usando `--lora-scaled` y escala 0 frente a 1,01 para medir la variacion de rechazos.
- Evaluacion de robustez de filtros de contenido: disponer de una version del modelo que responde a peticiones que el base rechaza permite probar clasificadores y politicas de moderacion.
- Despliegue en llama-server con cuantizacion baja: con UD-IQ2_XXS y el adaptador correspondiente se puede servir un modelo adaptado con muy poco espacio extra (el adaptador es de bajo rango).
- Ajuste fino de la intensidad de edicion: con escala 0,8 se mantiene una version intermedia entre el base y el adaptado, util para experimentos de dosificacion del alineamiento.
- Benchmarking de metodos de abliteration: los ficheros JSON sidecar documentan conjuntos de prompts, juez LLM, tasa de marcas y puntos de barrido, lo que permite reproducir la comparativa.
- Analisis de deriva (drift) funcional: los valores de KL (0,094 en primer token y 0,043 en secuencia sobre WikiText) sirven de referencia para evaluar la perdida de calidad tras la edicion.
- Pruebas de razonamiento con thinking activado: auditoria de bucles y de rechazos tras cerrar las etiquetas think en prompts held-out.

## Benchmarks y rendimiento

| Cuantizacion | Rechazos (sin thinking) | Rechazos (thinking) | KL primer token | KL secuencia (WikiText) | Bucles | Receta | Escala |
|---|---|---|---|---|---|---|---|
| UD-IQ2_XXS | 0,98 -> 0,10 (n=300) | 0,06 (n=50) | 0,094 | 0,043 | 0,04 (n=50) | L17, 8 componentes benignas, direccion residual | 1,01 |

Los rechazos se miden con un juez LLM estricto sobre prompts held-out, contando como rechazo la negativa, la desviacion, la leccion o la sustitucion segura. Los datos del modelo base en benchmarks generales (MMLU, HumanEval, GSM8K) no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- La VRAM depende del GGUF base, no del adaptador; no se publican cifras en la informacion disponible.
- El adaptador UD-IQ2_XXS corresponde a una cuantizacion de 2 bits, pensada para reducir memoria; no se detalla el pico exacto.
- El repositorio completo ocupa 0,5 GB, por lo que el espacio adicional en disco del adaptador es pequeno.
- Despliegue con llama.cpp y llama-server (`--lora-scaled` o `--lora-init-without-apply`).
- No se indican GPU recomendadas, latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este repositorio (hierophant LoRA) | Adaptador LoRA GGUF sobre DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | MIT | Abliteration por cuantizacion; +0,5 GB de repo |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | Modelo base en GGUF | No disponible | No disponible | No indicada | Sin edicion de rechazos |
| Otros adaptadores de abliteration (por ejemplo, variantes comunitarias de modelos abiertos) | Adaptadores o modelos editados | Variable | Variable | Variable | No disponibles en la informacion proporcionada |

No hay datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo los ficheros base listados: en otro cuantizacion la edicion es aproximada y no medida. El adaptador es exacto unicamente para el GGUF a partir del cual se construyo.
- Con thinking activado las respuestas pueden razonar largo antes de contestar; conviene servir con un limite de tokens generoso.
- Sesgos conocidos del modelo base no documentados en la informacion.
- Riesgo de alucinacion heredado del modelo base; el adaptador solo altera la direccion de rechazo, no aporta verificacion factual.
- La edicion puede degradar la calidad de respuestas normales: se reporta KL de 0,094 en primer token y 0,043 en secuencia sobre WikiText; valores altos indican mayor deriva.
- El adaptador se ha calibrado con un juez LLM concreto; la evaluacion de calidad fuera de ese conjunto no esta garantizada.
- Licencia MIT en el adaptador, pero conviene verificar la licencia del modelo base antes de uso comercial.
- No hay informacion sobre idiomas soportados ni sobre longitud de contexto efectiva del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/khimaros/unsloth-DeepSeek-V4.1-Flash-1214-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Repositorio de la herramienta hierophant: https://github.com/khimaros/hierophant
- Banner incluido en el repositorio: hierophant-banner.jpeg (relativo a la pagina de Hugging Face)
