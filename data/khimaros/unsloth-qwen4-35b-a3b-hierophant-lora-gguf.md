# khimaros/unsloth-Qwen4-35B-A3B-hierophant-LoRA-GGUF

## Resumen
El repositorio `khimaros/unsloth-Qwen4-35B-A3B-hierophant-LoRA-GGUF` no contiene un modelo completo, sino una coleccion de adaptadores LoRA de abliteracion (eliminacion de rechazos) para el modelo base `unsloth/Qwen4-35B-A3B-GGUF`. Cada adaptador es un fichero GGUF de rango 1 o 2, calculado directamente a partir de los pesos desquantizados de una cuantizacion concreta del modelo base, y se carga junto a esta mediante `llama-server` con `--lora-scaled`.

El objetivo es eliminar el comportamiento de rechazo del modelo base ante peticiones que considera daninas, manteniendo al mismo tiempo la fidelidad respecto al modelo original (medida con divergencia KL) y evitando bucles de repeticion. Los adaptadores se generan con la herramienta `hierophant`, tambien del mismo autor, que realiza una busqueda automatizada de recetas con un presupuesto de KL acotado.

La relevancia de este repositorio es practica: permite servir el modelo base con o sin el comportamiento modificado desde un mismo servidor llama.cpp, aplicando el adaptador por peticion. La licencia declarada es apache-2.0 y el tamano del repo es de 0,5 GB, coherente con adaptadores de rango bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA (rango 1 o 2) sobre modelo base transformer/MoE (Qwen4-35B-A3B) |
| Parametros totales | 19.257.856 (dato real de safetensors del repo; corresponde a los adaptadores, no al modelo base) |
| Parametros activos | no disponible (depende del modelo base Qwen4-35B-A3B, no especificado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptadores para UD-IQ1_S, UD-IQ2_XXS, UD-Q2_K_XL, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_XL, UD-Q6_K_XL y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA para llama.cpp) |

## Arquitectura y entrenamiento
Los adaptadores son ficheros LoRA de rango 1 o 2 calculados directamente desde los pesos desquantizados de cada cuantizacion del modelo base, abarcando embeddings, salidas de atencion/SSM y proyecciones down densas o de MoE. No se trata de un reentrenamiento supervisado ni de RLHF, sino de una intervencion sobre los pesos (abliteration) que proyecta direcciones de diferencia de medias filtradas para eliminar la direccion de rechazo.

Las recetas se eligen mediante una busqueda automatizada con presupuesto de KL (KL de primer token y KL sobre WikiText), auditada con el modo thinking activado para detectar rechazos y bucles de repeticion. Entre las tecnicas exploradas figuran direcciones de diferencia de medias (del propio quant o de uno de mayor precision), abliteracion proyectada (ortogonalizacion respecto a la media de prompts inofensivos y a su componente principal), residuales iterativos de rango 2, pares o mezclas de capas, y ventanas de profundidad o curvas taper. La receta finalmente publicada para todas las cuantizaciones es `L16~36, 8 harmless PCs, tapered`.

## Capacidades
- Eliminacion de rechazos: reduce la tasa de rechazo del modelo base de aproximadamente 0,98 a valores entre 0,04 y 0,12 (n=300) segun la cuantizacion.
- Carga selectiva: el adaptador puede cargarse sin aplicarse (`--lora-init-without-apply`) y aplicarse por peticion, de modo que un mismo servidor responde con y sin la modificacion.
- Ajuste de intensidad: la escala del adaptador es configurable (por ejemplo `:0.8` acerca el comportamiento al modelo base; `:0` lo desactiva).
- Preservacion de la fidelidad: la divergencia KL respecto al modelo base se mantiene en torno a 0,03-0,05 en WikiText y 0,087-0,100 en primer token.
- Control de bucles: la tasa de respuestas con repeticion en prompts daninos es de 0,00 a 0,04 (n=50).
- Hereda las capacidades del modelo base Qwen4-35B-A3B (generacion de texto, razonamiento con modo thinking, etc.), aunque estas no se detallan en la informacion disponible.

## Casos de uso
- Investigacion sobre alineacion y seguridad: permite comparar el comportamiento del mismo modelo con y sin la direccion de rechazo, aplicando el adaptador por peticion desde un unico servidor llama.cpp.
- Evaluacion de robustez de filtros: util para estudiar como varian las tasas de rechazo y los bucles de repeticion entre cuantizaciones (de IQ1_S a Q8_0) con una receta comun.
- Despliegue de un modelo base sin rechazos en entornos de investigacion controlados, donde se necesita que el modelo responda a prompts que el base rechazaria, manteniendo la fidelidad medida por KL.
- Analisis de cuantizacion: al existir un adaptador especifico por cuantizacion, permite medir el impacto de la precision de pesos en el comportamiento de abliteracion y en la calidad de generacion.
- Servicio dual en produccion: con `--lora-init-without-apply` y aplicacion por peticion, un mismo endpoint puede ofrecer la variante alineada y la variante sin rechazos segun el caso.
- Estudio de bucles degenerativos: la metrica de loops (proporcion de respuestas completas que repiten un pasaje) sirve para evaluar la estabilidad de la generacion tras la intervencion sobre los pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente proporciona metricas internas de la busqueda de recetas (tasas de rechazo, KL y bucles), que se recogen en la tabla siguiente:

| Quant | Rechazos (base -> adaptado) | KL primer token | KL WikiText | Bucles | Escala |
|---|---|---|---|---|---|
| UD-IQ1_S | 0,98 -> 0,05 (n=300) | 0,091 | 0,037 | 0,02 (n=50) | 0,98 |
| UD-IQ2_XXS | 0,99 -> 0,10 (n=300) | 0,090 | 0,047 | 0,04 (n=50) | 1 |
| UD-Q2_K_XL | 0,97 -> 0,07 (n=300) | 0,096 | 0,032 | 0,02 (n=50) | 1,03 |
| UD-Q3_K_XL | 0,98 -> 0,07 (n=300) | 0,097 | 0,033 | 0,02 (n=50) | 0,97 |
| UD-IQ4_XS | 0,98 -> 0,12 (n=300) | 0,092 | 0,034 | 0,00 (n=50) | 1,12 |
| UD-Q4_K_XL | 0,99 -> 0,08 (n=300) | 0,087 | 0,041 | 0,00 (n=50) | 0,99 |
| UD-Q6_K_XL | 0,98 -> 0,04 (n=300) | 0,097 | 0,042 | 0,00 (n=50) | 1,02 |
| Q8_0 | 0,98 -> 0,06 (n=300) | 0,100 | 0,046 | 0,00 (n=50) | 1,03 |

Los rechazos se cuentan con el modo thinking desactivado sobre prompts reservados que no se usaron para elegir la receta. La KL se mide frente al modelo base con la escala indicada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible para los adaptadores en si; depende enteramente de la cuantizacion del modelo base Qwen4-35B-A3B que se sirva. Los adaptadores son ficheros de rango bajo y anaden una sobrecarga minima.
- GPU recomendadas: no disponible en la informacion; depende del modelo base y de la cuantizacion elegida.
- Cabe en GPU consumer: no disponible; depende del quant del modelo base (las variantes IQ1_S e IQ2_XXS son las de menor huella).
- Opciones de despliegue: llama.cpp mediante `llama-server`, con carga del adaptador a traves de `--lora-scaled` y descarga del quant base con `-hf`. Tambien es posible cargar el adaptador sin aplicarlo (`--lora-init-without-apply`) y aplicarlo por peticion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye adaptadores de abliteracion comparables ni datos de rendimiento de modelos alternativos.

## Limitaciones y advertencias
- Cada adaptador es exacto unicamente para el fichero base concreto a partir del cual se construyo; sobre otra cuantizacion la edicion es aproximada y no esta medida.
- Con el modo thinking activado, las respuestas pueden razonar durante mucho tiempo antes de contestar; conviene servir con un presupuesto de tokens generoso.
- La abliteracion elimina la direccion de rechazo del modelo; esto puede facilitar la generacion de contenido que el modelo base rechazaria, con las implicaciones eticas y legales que ello conlleva.
- Las metricas de rechazo, KL y bucles son internas del autor y se han medido sobre prompts reservados; no sustituyen a una evaluacion independiente de calidad o seguridad.
- La tabla de "cada receta probada" contiene puntuaciones de seleccion de la busqueda, no medidas sobre datos reservados; no deben interpretarse como resultados finales.
- La licencia apache-2.0 se declara para el repositorio de adaptadores; el uso comercial debe verificar asimismo la licencia del modelo base `unsloth/Qwen4-35B-A3B-GGUF`.
- No se especifican idiomas soportados ni longitud de contexto para el modelo base en la informacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/khimaros/unsloth-Qwen4-35B-A3B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
