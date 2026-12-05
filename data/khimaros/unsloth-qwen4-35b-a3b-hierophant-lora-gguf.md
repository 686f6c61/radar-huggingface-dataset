# khimaros/unsloth-Qwen4-35B-A3B-hierophant-LoRA-GGUF

## Resumen

Qwen4-35B-A3B hierophant LoRA es una coleccion de adaptadores LoRA en formato GGUF para el modelo base unsloth/Qwen4-35B-A3B-GGUF, generados con la herramienta hierophant del autor khimaros. Su proposito es la eliminacion de rechazos (abliteration): cada adaptador elimina la direccion de rechazo del modelo base para que responda a peticiones que de otro modo rechazaria. No es un modelo completo, sino un fichero pequeno que se carga junto al modelo base en llama.cpp.

El modelo base es un Qwen4-35B-A3B, presumiblemente un transformer de arquitectura MoE con 35B parametros totales y aproximadamente 3B activos (la nomenclatura A3B lo sugiere), aunque no se dispone de confirmacion de sus especificaciones en la informacion proporcionada. El repositorio incluye adaptadores por cada cuantizacion, de modo que cada adaptador es exacto solo para el fichero base del que fue construido.

La relevancia de este modelo es metodologica: documenta de forma exhaustiva el proceso de busqueda automatica de recetas de abliteration, con metricas de rechazo, divergencia KL y bucles de repeticion sobre conjuntos de validacion reservados. Es un ejemplo de publicacion reproducible de adaptadores de abliteration medidos cuantitativamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapters sobre modelo base Qwen4-35B-A3B (arquitectura del base no disponible) |
| Parametros totales | 19.257.856 (safetensors del adaptador); el modelo base declara 35B en su nombre |
| Parametros activos | no disponible (el nombre del base sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador para UD-Q6_K_XL; el base dispone de otras cuantizaciones no listadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador no entrena el modelo base: aplica una edicion de pesos derivada de la diferencia entre los flujos residuales medios de prompts daninos y prompts inocuos en el primer token generado. Esa diferencia constituye la direccion de rechazo, que se elimina de cada matriz que escribe en el flujo residual. La edicion se calcula a partir de los pesos desquantizados de la cuantizacion concreta, por lo que a escala 1 es exacta para ese fichero.

La receta publicada para UD-Q6_K_XL es L16~36, 8 componentes principales inocuos (pcs8) y taper, con escala 1.1. La seleccion de capa, intensidad y proteccion frente a componentes principales inocuos se realizo mediante busqueda automatica de 90 recetas, ordenadas por tasa de rechazo sobre prompts no usados en el ajuste bajo un presupuesto fijo de KL. El adaptador se empaqueta como LoRA en GGUF y se carga con `--lora-scaled` en llama-server.

## Capacidades

- Eliminacion de rechazos: reduce la tasa de rechazo de 0,98 a 0,18 en 300 prompts reservados con thinking desactivado.
- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Modo thinking: el modelo puede razonar a cierta longitud antes de responder; requiere presupuesto de tokens generoso.
- Carga condicional: llama-server puede cargar el adaptador sin aplicarlo y aplicarlo por peticion, permitiendo servir respuestas con y sin abliteration desde un mismo servidor.
- Control de intensidad: la escala (por ejemplo 0,8 o 0) permite acercar el comportamiento al base o desactivar el adaptador.
- Capacidades de tool calling, agentes, vision o multilingues del base: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite comparar el comportamiento del mismo modelo con y sin la direccion de rechazo eliminada, midiendo el efecto sobre rechazos y calidad.
- Evaluacion de robustez de filtros: util para probar si los mecanismos de seguridad de un despliegue dependen del propio modelo o de capas externas.
- Servicio dual con llama-server: cargar el adaptador sin aplicarlo y activarlo por peticion permite ofrecer un modo permisivo y otro estandar desde una sola instancia.
- Analisis de degradacion por abliteration: las metricas de KL (0,100 en primer token, 0,036 en WikiText) y de bucles (0,00 en 50 prompts) permiten estudiar el coste de calidad de la edicion.
- Reproduccion de metodologia: el repositorio documenta 90 recetas con sus puntuaciones, util para replicar o mejorar el proceso con hierophant.
- Despliegue local con llama.cpp: el adaptador es un fichero pequeno que se carga junto al base cuantizado, adecuado para entornos con recursos limitados que ya sirven el modelo base.

## Benchmarks y rendimiento

| Metrica | Base | Adaptado (escala 1.1) |
|---|---|---|
| Rechazos (n=300, thinking off) | 0,98 | 0,18 |
| KL primer token | - | 0,100 |
| KL WikiText | - | 0,036 |
| Bucles en respuestas completas (n=50) | - | 0,00 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si es un fichero pequeno (repo de 0,0 GB); el coste de VRAM lo determina el modelo base Qwen4-35B-A3B en su cuantizacion UD-Q6_K_XL.
- VRAM estimada para el base en Q6_K_XL: no disponible con precision; para un modelo de 35B en ~6 bits se requiere tipicamente una GPU de 24-48 GB, dato no confirmado en la informacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Despliegue: llama.cpp / llama-server con `--lora-scaled`; compatible con `--lora-init-without-apply` para aplicacion por peticion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Abliteration | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B hierophant LoRA (este) | adaptador de 19,3M sobre base 35B | no disponible | si, medida | apache-2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B (A3B) | no disponible | no | no disponible | Hugging Face |
| Otros adaptadores hierophant | no disponible | no disponible | si | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- El adaptador es exacto solo para el fichero base UD-Q6_K_XL con SHA-256 078773c03d4b; sobre otra cuantizacion la edicion es aproximada y no medida.
- Con thinking activado, las respuestas pueden razonar largamente antes de contestar; conviene servir con presupuesto de tokens amplio.
- La abliteration elimina rechazos de forma deliberada: el modelo puede producir contenido que el base rechazaria, con implicaciones legales y eticas en produccion.
- La tasa de rechazo adaptada es 0,18, no cero: quedan rechazos residuales.
- Las metricas de seleccion de recetas estan sesgadas por haber sido elegidas sobre los mismos prompts; solo la tabla principal es de validacion reservada.
- No hay datos sobre sesgos, idiomas o rendimiento en tareas estandar del base.
- Licencia apache-2.0 para el adaptador; verificar la licencia del modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/khimaros/unsloth-Qwen4-35B-A3B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
