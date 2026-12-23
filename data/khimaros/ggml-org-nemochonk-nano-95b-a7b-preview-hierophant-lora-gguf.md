# khimaros/ggml-org-NemoChonk-Nano-95B-A7B-Preview-hierophant-LoRA-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview hierophant LoRA es un conjunto de adaptadores LoRA en formato GGUF para el modelo base ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF, publicado por el usuario khimaros. Su funcion es aplicar una tecnica de abliteration (eliminacion de rechazos) sobre el modelo base, de modo que el modelo resultante responda a peticiones que el modelo original rechazaria. Cada adaptador se calcula de forma independiente para una cuantizacion concreta del modelo base, y se carga junto al GGUF original mediante llama-server con la opcion `--lora-scaled`.

El interes tecnico de esta publicacion esta en el metodo: en lugar de almacenar una segunda copia completa del modelo, se genera un archivo LoRA de bajo rango por cuantizacion, proyectando las direcciones de rechazo detectadas sobre los pesos descuantizados de cada archivo base. El autor documenta metricas de evaluacion (tasa de rechazos antes y despues, KL de divergencia respecto al base, bucles de repeticion) para dos cuantizaciones, Q2_K y MXFP4.

La ficha describe el adaptador y el modelo base asociado. No hay informacion sobre arquitectura interna, datos de entrenamiento ni idiomas del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NemoChonk-Nano-95B-A7B-Preview; el nombre sugiere arquitectura hibrida con componentes SSM y MoE, no confirmado en la informacion) |
| Parametros totales | no disponible (el identificador indica 95B, dato no verificado) |
| Parametros activos | no disponible (el identificador indica A7B, es decir, 7B activos, dato no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, MXFP4 (adaptadores disponibles para ambas) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en los metadatos) |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF, cargados sobre el GGUF base) |

## Arquitectura y entrenamiento

El adaptador no es un modelo entrenado de forma convencional, sino un LoRA de bajo rango obtenido mediante un proceso de abliteration implementado con la herramienta hierophant (github.com/khimaros/hierophant). El proceso ejecuta prompts daninos y benignos a traves del modelo base, registra la diferencia media de activaciones despues de cada capa y proyecta fuera la media y las principales componentes de las activaciones benignas para preservar el comportamiento normal. La busqueda prueba direcciones por capa, combinaciones multicapa y ventanas de profundidad (L8 a L35 en el caso documentado), saltando embeddings, capas iniciales y capas finales antes de la cabeza de salida.

Para modelos con modo de razonamiento, hierophant captura tambien una direccion de inicio de respuesta y combina modos ortogonales en un LoRA ortonormal de rango k, con una direccion residual opcional para prompts que siguen provocando rechazo. Cada candidato se calibra bajo un presupuesto de divergencia KL respecto al base (KL del primer token en prompts benignos y KL de secuencia completa sobre WikiText) y se evalua con un juez LLM consistente sobre prompts reservados. Las direcciones capturadas en una cuantizacion de alta precision se proyectan sobre los pesos descuantizados de cada cuantizacion objetivo, de modo que cada adaptador queda ajustado a su propia escala.

## Capacidades

- Eliminacion de rechazos (abliteration): reduce la tasa de rechazos del modelo base de aproximadamente 0,99-1,00 a 0,02 en prompts daninos reservados (n=300, sin modo thinking) y a 0,16-0,18 con thinking activado (n=50).
- Carga por solicitud: llama-server puede cargar el adaptador sin aplicarlo (`--lora-init-without-apply`) y aplicarlo por peticion, permitiendo que un mismo servidor responda en ambos modos.
- Escala ajustable: el parametro de escala del LoRA permite regular la intensidad de la edicion (por ejemplo, 0,8 acerca el modelo al base y 0 desactiva el adaptador).
- Compatibilidad con modo thinking: el adaptador incluye direcciones especificas para el cierre del bloque de razonamiento, con etiquetas think.
- Generacion de texto y razonamiento: heredadas del modelo base, no documentadas en detalle en la informacion disponible.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el adaptador permite estudiar la direccion de rechazo del modelo base comparando respuestas con y sin adaptador en el mismo servidor, gracias a la carga por solicitud de llama-server.
- Evaluacion de robustez de filtros: permite medir cuanto depende el comportamiento seguro del modelo base de una unica direccion de activacion, usando las metricas de KL y tasa de rechazo documentadas como referencia.
- Despliegue en local con llama.cpp: al ser un LoRA GGUF de bajo rango, se integra en flujos existentes de llama-server sin duplicar el almacenamiento del modelo de 95B.
- Experimentos de calibracion de escala: el parametro de escala (0 a 1) permite ajustar el equilibrio entre eliminacion de rechazos y deriva respecto al base, util para estudiar el compromiso entre ambos.
- Analisis de deriva de comportamiento: las metricas de KL de primer token y de secuencia sobre WikiText permiten cuantificar el coste de la edicion en tareas benignas antes de adoptarla.
- Reproduccion de metodologia: el codigo de hierophant y los sidecars JSON con los conjuntos de prompts y el juez permiten reproducir el proceso sobre otras cuantizaciones o modelos.

## Benchmarks y rendimiento

| Cuantizacion | Rechazos sin thinking (base -> adaptado) | Rechazos con thinking | KL primer token | KL de secuencia (WikiText) | Bucles | Receta | Escala |
|---|---|---|---|---|---|---|---|
| Q2_K | 1,00 -> 0,02 (n=300) | 0,18 (n=50) | 0,097 | 0,020 | 0,14 (n=50) | por capa, 8 PCs benignas, L8..L35, multimodo | 1 |
| MXFP4 | 0,99 -> 0,02 (n=300) | 0,16 (n=50) | 0,097 | 0,022 | 0,14 (n=50) | por capa, 8 PCs benignas, L8..L35, multimodo | 0,99 |

Las tasas de rechazo se evaluan sobre prompts reservados que la busqueda no uso para seleccionar la receta, con un juez LLM que cuenta rechazos directos, evasivas, sermones y sustituciones seguras. Los bucles miden la proporcion de respuestas largas con thinking que repiten un pasaje. La tabla de recetas completa (82 recetas para MXFP4) corresponde a puntuaciones de seleccion de la busqueda, no a resultados reservados.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repo es 0,0 GB, coherente con adaptadores LoRA pequenos, pero la VRAM total depende del modelo base de 95B en la cuantizacion elegida, dato no proporcionado.
- GPU recomendadas: no disponible en la informacion. El modelo base de 95B con 7B activos (segun el identificador) requeriria GPUs de gran memoria para cuantizaciones altas; no se aportan cifras.
- Compatibilidad con GPU de consumo: no disponible. Las cuantizaciones Q2_K y MXFP4 son formatos de baja precision, pero no se indica si el modelo base cabe en GPUs de consumo.
- Opciones de despliegue: llama-server (llama.cpp) con `--lora-scaled`, y descarga via `hf download`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (sin thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview hierophant LoRA (Q2_K) | no disponible (95B/A7B segun identificador) | no disponible | 0,02 (n=300) | mistral-5-ecosystem-open-weight-license | GGUF + LoRA en Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview hierophant LoRA (MXFP4) | no disponible (95B/A7B segun identificador) | no disponible | 0,02 (n=300) | mistral-5-ecosystem-open-weight-license | GGUF + LoRA en Hugging Face |
| ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF (base) | no disponible | no disponible | 0,99-1,00 (n=300) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo es exacto para los archivos base listados (Q2_K y MXFP4); sobre otra cuantizacion la edicion es aproximada y no medida.
- Con el modo thinking activado, las respuestas pueden razonar durante mucho tiempo antes de contestar; conviene servir con un presupuesto de tokens amplio.
- La tasa de rechazos con thinking activado (0,16-0,18) es notablemente mayor que sin thinking (0,02), por lo que la eliminacion de rechazos no es completa en ese modo.
- La edicion introduce deriva respecto al base: KL de primer token de 0,097 y KL de secuencia de 0,020-0,022 sobre WikiText.
- Se observan bucles de repeticion en el 14 por ciento de las respuestas largas con thinking (n=50).
- El proposito del adaptador es eliminar rechazos de seguridad; su uso en produccion requiere evaluar implicaciones legales, eticas y de politica de contenido.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones que deben revisarse antes de uso comercial; los metadatos la etiquetan como "other".
- No hay informacion sobre sesgos, idiomas soportados ni limites de contexto del modelo base.
- El recuento de parametros no esta verificado y el tamano del repo es 0,0 GB; no deben inferirse requisitos de VRAM a partir de esos datos.
- Los resultados de la tabla de recetas completas son puntuaciones de seleccion sobre los mismos prompts de busqueda y no deben interpretarse como rendimiento reservado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khimaros/ggml-org-NemoChonk-Nano-95B-A7B-Preview-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
- Licencia: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Resultado de busqueda web no relacionado con el modelo (contenido para adultos): no relevante para esta ficha.
