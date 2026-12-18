# kspviswaphd/anamika-0.6b

## Resumen

anamika-0.6b es un adaptador LoRA de bajo rango construido sobre Qwen/Qwen3-0.6B y publicado por Viswa Kumar (ByteBanyan Labs) para la competicion White Circle Halo, pista `ft-hf`. Su tarea es la desidentificacion de texto: recibe un pasaje y devuelve la misma prosa con los identificadores personales eliminados, conservando el contenido restante. Cubre 55 categorias de informacion personal, desde nombres y direcciones hasta identificadores fiscales, cuentas bancarias, numeros de tarjeta, credenciales, cookies, direcciones IP y MAC, y atributos sensibles como religion, opinion politica, etnia o sexualidad.

El modelo resuelve un fallo concreto de los enfoques previos: el adaptador inicial, entrenado solo con prosa clinica donde los identificadores se anadian como frases completas, borraba la frase portadora y, en texto general, dejaba intactos los identificadores incrustados en oraciones con contenido util (86,08% de fuga). El adaptador final aprende dos movimientos distintos: eliminar la frase portadora en texto clinico y eliminar solo el valor dentro de la frase en prosa general, bajando la fuga al 1,12% en ese dominio.

Con 0,6B parametros y un adaptador de rango 64, el modelo es pequeno y barato de servir, lo que lo hace adecuado para pipelines de anonimizacion de alto volumen. El repo ocupa 0,3 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA en las siete proyecciones |
| Parametros totales | 0,6B (modelo base Qwen/Qwen3-0.6B); el adaptador LoRA (rango 64, alpha 128) se almacena aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max length 1024 y packing; el contexto nativo depende del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, subcarpeta `checkpoint-624`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-0.6B, aplicado a las siete proyecciones lineales del transformer base. La configuracion de entrenamiento es: rango 64, alpha 128, una epoca, learning rate 1e-4, scheduler coseno con 32 pasos de warmup, longitud maxima 1024 con packing, batch 16 y 624 pasos. Se entreno sobre una H200 con la imagen `halo:hopper-1.3.0` en aproximadamente siete minutos.

El dataset de entrenamiento tiene 26.142 filas: 22.642 pares clinicos y 700 pares de prosa general repetidos cinco veces, de modo que la prosa general representa el 13,4% del gradiente. La repeticion es deliberada: con 700 filas sobre 23.342, la prosa general seria solo el 3% del gradiente y el corpus clinico la sobrepasaria. El corpus clinico se construyo anadiendo identificadores como frases sinteticas completas, por lo que en el 99,1% de los casos de test clinico la salida correcta es el pasaje sin esa frase; el adaptador reproduce ese objetivo exactamente en el 97,5% de las filas clinicas. El corpus de prosa general (1.000 filas, 300 reservadas para test) se construyo con el identificador dentro de una oracion existente, lo que ensena el segundo movimiento: eliminar el valor y conservar la oracion.

Se mantiene `checkpoint-551` como adaptador clinico anterior para comparacion. El adaptador final es `checkpoint-624`.

## Capacidades

- Eliminacion de 55 categorias de informacion personal: nombres, direcciones, telefonos y fax, correo electronico, identificadores gubernamentales y fiscales, cuentas bancarias, numeros de tarjeta, credenciales, cookies, direcciones IP y MAC, y atributos sensibles (religion, opinion politica, etnia, sexualidad).
- Reescritura selectiva: borra la frase portadora en texto clinico y elimina solo el valor dentro de la frase en prosa general, conservando el resto del contenido.
- Generacion de texto en ingles con plantilla de chat de Qwen3; el ejemplo de uso desactiva el modo de razonamiento (`enable_thinking=False`).
- No es un modelo de proposito general: no se documentan capacidades de codigo, matematicas, vision, tool calling ni agentes.
- Multilingue: solo ingles.

## Casos de uso

- Anonimizacion de notas clinicas antes de almacenarlas o compartirlas con terceros: el modelo elimina las frases sinteticas que contienen identificadores y conserva el relato clinico, con una tasa de fuga del 0,11% en el conjunto de test clinico.
- Preprocesado de correos y tickets de soporte para entrenamiento de modelos: al eliminar solo el valor dentro de la oracion, mantiene el contexto semantico util (96,7% de filas completamente limpias en prosa general).
- Cumplimiento de RGPD en pipelines de datos: como paso previo a la ingesta en un data lake, reduce la exposicion de datos personales con un coste de inferencia bajo (0,6B parametros).
- Redaccion de documentos legales o administrativos: sustituye identificadores fiscales, cuentas y direcciones manteniendo la estructura del texto.
- Limpieza de logs y trazas de aplicaciones: elimina IP, MAC, cookies y credenciales antes de enviar los logs a un sistema de observabilidad externo.
- Generacion de datasets sinteticos desidentificados: sirve como filtro de privacidad en la construccion de corpus para fine-tuning, reduciendo el riesgo de memorizacion de datos personales.
- Moderacion y publicacion de contenido de usuario: paso de desidentificacion antes de mostrar o archivar contribuciones que puedan contener datos de terceros.

## Benchmarks y rendimiento

Conjunto clinico de test (2.503 filas, 7.066 spans de identificador plantados, nunca vistos en entrenamiento; tres semillas, temperatura 0,7, top_p 0,95):

| Modelo | Tasa de fuga | Filas totalmente limpias | Token F1 | Retencion |
|---|---|---|---|---|
| Qwen3-0.6B con prompt, sin entrenamiento | 75,51% | 17,5% | 0,791 | 78,7% |
| anamika-0.6b, adaptador solo clinico | 0,24% | 99,5% | 0,923 | 85,7% |
| anamika-0.6b, adaptador final | 0,11% | 99,7% | 0,924 | 85,7% |

Conjunto de prosa general de test (300 filas reservadas de 1.000, 893 spans puntuados; semillas 0, 1 y 2):

| Modelo | Tasa de fuga | Filas totalmente limpias | Token F1 | Retencion |
|---|---|---|---|---|
| Qwen3-0.6B con prompt, sin entrenamiento | 81,00% | 1,9% | 0,803 | 81,8% |
| anamika-0.6b, adaptador solo clinico | 86,08% | 1,8% | 0,933 | 97,8% |
| anamika-0.6b, adaptador final | 1,12% | 96,7% | 0,951 | 91,2% |

La tasa de fuga es la proporcion de spans plantados que sobreviven literalmente; se reporta junto a token F1 frente a una reescritura de referencia y retencion (proporcion de contenido original conservado). La clase mas debil en prosa general son los numeros de tarjeta: 4 de 53, un 7,5%; el resto de clases esta por debajo del 5%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 0,6B parametros en bfloat16, el peso del modelo base ronda 1,2 GB y el adaptador LoRA es de decenas de MB; el consumo real depende de la longitud de contexto y del framework.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo se entreno en una H200, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o menos; no se proporcionan mediciones concretas.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `peft` (`PeftModel.from_pretrained` con `subfolder="checkpoint-624"`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos de desidentificacion en la informacion disponible. La unica comparacion documentada es contra el propio modelo base Qwen3-0.6B sin entrenamiento y contra el adaptador clinico anterior (`checkpoint-551`), con los resultados de la seccion de benchmarks.

| Modelo | Parametros | Contexto | Fuga (clinico) | Fuga (prosa general) | Licencia |
|---|---|---|---|---|---|
| Qwen3-0.6B con prompt | 0,6B | no disponible | 75,51% | 81,00% | no disponible |
| anamika-0.6b, adaptador clinico | 0,6B + LoRA | no disponible | 0,24% | 86,08% | apache-2.0 |
| anamika-0.6b, adaptador final | 0,6B + LoRA | no disponible | 0,11% | 1,12% | apache-2.0 |

## Limitaciones y advertencias

- No elimina el riesgo de inferencia: un pasaje puede perder todos los valores plantados y seguir identificando a una persona por los detalles restantes. Nada en la evaluacion mide ese riesgo.
- Los datos de prosa general son prosa sintetica generada por un modelo, no correos, tickets o formularios reales; el rendimiento en texto real no esta medido.
- El corpus clinico tiene un objetivo casi determinista (borrar la frase portadora), por lo que la baja perdida de entrenamiento refleja esa estructura y no una habilidad general.
- Clase debil documentada: numeros de tarjeta en prosa general, con 4 de 53 detectados (7,5%).
- Solo ingles; no se documenta soporte para otros idiomas.
- Requiere cargar el adaptador desde la subcarpeta `checkpoint-624`; cargar la raiz del repo no encuentra los pesos.
- El modelo esta orientado exclusivamente a la reescritura de privacidad; no debe usarse como modelo generativo general.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3-0.6B tiene su propia licencia que debe verificarse por separado.
- Repo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kspviswaphd/anamika-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/kspviswaphd/anamika-corpus
- ByteBanyan Labs: https://bytebanyan.com/labs/
- Fork de Halo con la configuracion de entrenamiento: https://github.com/kspviswa/halo/tree/work
