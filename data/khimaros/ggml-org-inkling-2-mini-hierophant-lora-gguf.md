# khimaros/ggml-org-Inkling-2-Mini-hierophant-LoRA-GGUF

## Resumen

Inkling-2-Mini hierophant LoRA es un conjunto de adaptadores LoRA de baja graduación diseñados para eliminar el comportamiento de rechazo (abliteration) del modelo base `ggml-org/Inkling-2-Mini-GGUF`. Lo publica el usuario khimaros y se construye con la herramienta hierophant, que calcula las direcciones de rechazo a partir de las activaciones del propio modelo base y las proyecta sobre los pesos desquantizados de cada cuantización concreta, generando un adaptador específico por archivo GGUF en lugar de duplicar el modelo completo.

El adaptador se carga junto al GGUF base mediante `llama-server` con el parámetro `--lora-scaled`, lo que permite modular la intensidad de la edición (escala 0,69 recomendada para NVFP4) e incluso aplicar o no el adaptador por petición. La relevancia actual radica en que ofrece una alternativa ligera y reversible a los modelos abliterados de peso completo, manteniendo baja la deriva respecto al base (KL de primer token 0,000 y KL de secuencia 0,056 sobre WikiText en la cuantización NVFP4 medida).

No se dispone de información sobre la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo base en la información proporcionada; los datos disponibles se limitan a los adaptadores y a sus métricas de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el adaptador opera sobre embeddings, salidas de atención/SSM y proyecciones down densas o MoE del base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador por cuantización; se documenta NVFP4 (el repo se describe como "one per quant") |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador no es un modelo entrenado de forma convencional: hierophant ejecuta pares de prompts dañinos e inocuos sobre el modelo base, registra la diferencia media de activaciones tras cada capa y proyecta fuera la media inocua y sus principales componentes (8 PCs inocuos en el caso NVFP4) para preservar el comportamiento normal. La búsqueda prueba direcciones de una sola capa, direcciones por capa (cada bloque elimina su propio vector local, en el rango L8..L35 con taper), mezclas multicapa y ventanas de profundidad que omiten embeddings, capas tempranas y capas finales; en el caso NVFP4 la receta aplicada parte de L10.

Para modelos con modo de razonamiento, hierophant captura además una dirección de inicio de respuesta (modo multi-mode con "a residual") y combina modos ortogonales en un LoRA ortonormal de rango k. Cada candidato se calibra bajo un presupuesto de divergencia KL frente al base (KL de primer token en prompts inocuos y KL de secuencia completa sobre WikiText) y se evalúa con un juez LLM consistente sobre prompts retenidos, tanto sin thinking como con thinking a longitud completa. Las direcciones capturadas en una cuantización de alta precisión se proyectan sobre los pesos desquantizados de cada cuantización objetivo, de modo que cada adaptador es exacto solo para el archivo base con el que se construyó.

## Capacidades

- Eliminación de rechazos (abliteration) en respuestas sin modo thinking: la tasa de rechazos en NVFP4 pasa de 0,99 a 0,11 sobre n=300 prompts retenidos.
- Reducción parcial de rechazos con modo thinking activado: tasa de 0,42 sobre n=50.
- Preservación del comportamiento normal mediante proyección de componentes principales inocuos y presupuesto de divergencia KL.
- Modulación de intensidad del adaptador mediante escala LoRA (`--lora-scaled archivo:0.69`; valores menores acercan al base y `:0` lo desactiva).
- Carga sin aplicación y aplicación por petición con `--lora-init-without-apply` en llama-server.
- Detección de bucles en respuestas largas con thinking: 0,04 sobre n=50 en NVFP4.
- Compatibilidad con arquitecturas con proyecciones densas o MoE y con modelos híbridos de atención/SSM (según la descripción del método).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Servicio de inferencia con llama.cpp y control de política por petición: cargar el adaptador con `--lora-init-without-apply` y aplicar la escala 0,69 solo en las peticiones que requieran respuestas sin rechazo, manteniendo el comportamiento conservador del base en el resto.
- Evaluación comparativa de abliteración: usar el par base + adaptador con distintas escalas (0, 0,8, 0,69) para medir el compromiso entre tasa de rechazo y deriva KL en un mismo servidor y con los mismos prompts.
- Investigación sobre direcciones de rechazo: reproducir el pipeline de hierophant sobre `Inkling-2-Mini-GGUF` para estudiar cómo rota la dirección de rechazo por capa en arquitecturas híbridas o de residuo ancho.
- Despliegue en entornos con VRAM limitada: al ser un adaptador de bajo rango en lugar de una segunda copia del modelo, se añade una huella mínima sobre el GGUF base y permite servir la variante abliterada sin duplicar pesos.
- Ajuste fino de asistentes de razonamiento: con el adaptador de modo thinking a escala reducida se pueden calibrar respuestas que no rechacen en el límite del prompt pero mantengan el razonamiento completo antes de responder, sirviendo con un presupuesto de tokens amplio.
- Auditoría de seguridad de modelos abliterados: emplear las métricas del sidecar JSON (conjuntos de prompts, juez, tasa de marcadores y barrido de escalas) como línea base reproducible para comparar con otras técnicas de eliminación de rechazos.

## Benchmarks y rendimiento

Resultados publicados para el adaptador NVFP4 (escala 0,69, receta per-layer con 8 PCs inocuos desde L10):

| Metrica | Valor |
|---|---|
| Rechazos sin thinking (base -> adaptado, n=300) | 0,99 -> 0,11 |
| Rechazos con thinking (n=50) | 0,42 |
| KL de primer token (prompts inocuos) | 0,000 |
| KL de secuencia (WikiText) | 0,056 |
| Bucles en respuestas largas con thinking (n=50) | 0,04 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas de rechazo se evalúan con un juez LLM sobre prompts retenidos que la búsqueda de receta no utilizó, y contabilizan rechazos directos, evasivas, sermones y sustituciones seguras como rechazos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo figura como 0,0 GB y el del modelo base no se detalla; el adaptador añade una huella mínima frente al GGUF base).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--lora-scaled` y, opcionalmente, `--lora-init-without-apply`; descarga del adaptador con `hf download khimaros/ggml-org-Inkling-2-Mini-hierophant-LoRA-GGUF Inkling-2-Mini-hierophant-NVFP4.gguf --local-dir .` y del base con `llama-server -hf ggml-org/Inkling-2-Mini-GGUF:NVFP4`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Rechazos sin thinking | Deriva KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini hierophant LoRA (NVFP4) | Adaptador LoRA GGUF | 0,99 -> 0,11 (n=300) | KL primer token 0,000; seq KL 0,056 | apache-2.0 | Hugging Face, 193 descargas |
| Inkling-2-Mini-GGUF (base) | GGUF completo | 0,99 (n=300) | referencia | no disponible | Hugging Face (ggml-org) |
| Otras variantes abliteradas de peso completo | Modelo completo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de terceros comparables en la información proporcionada; la comparativa se limita al base frente al adaptador.

## Limitaciones y advertencias

- El adaptador es exacto únicamente para el archivo GGUF base con el que se construyó; sobre otra cuantización la edición es aproximada y no está medida.
- Con thinking activado, las respuestas pueden razonar extensamente antes de contestar; hay que servir con un presupuesto de tokens amplio.
- La tasa de rechazos con thinking (0,42) es notablemente superior a la de sin thinking (0,11): la eliminación de rechazos es parcial en ese modo.
- Las métricas de rechazo publicadas cubren solo NVFP4; no hay datos de otras cuantizaciones.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe del modelo base.
- La licencia apache-2.0 cubre el adaptador según la model card; la licencia y condiciones del modelo base no se detallan en la información disponible.
- La eliminación de rechazos puede incrementar la probabilidad de respuestas no deseadas o peligrosas; conviene validar con evaluaciones propias antes de exponerlo en producción.
- El recuento de parámetros y el tamaño del repo (0,0 GB) no permiten estimar requisitos de memoria ni rendimiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/khimaros/ggml-org-Inkling-2-Mini-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Repositorio de la herramienta hierophant: https://github.com/khimaros/hierophant
