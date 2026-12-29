# Nanthasit/sakthai-coder-browser-gguf

## Resumen
SakThai Coder Browser GGUF es una cuantizacion en formato GGUF del modelo Nanthasit/sakthai-coder-browser, orientado a generacion de texto con enfasis en automatizacion de navegador y codigo. Lo publica el usuario de Hugging Face Nanthasit, autor de la coleccion "SakThai Model Family", y deriva de la familia Qwen 2.5 segun las etiquetas del repositorio.

El modelo es relevante sobre todo por su estado documentado: el propio autor lo marca explicitamente como "broken" (roto) y desaconseja su uso, ya que en todas las pruebas realizadas el 31 de julio de 2026 devolvio respuestas vacias o en blanco y ninguna llamada a herramienta valida. La model card indica que la causa es desconocida y corrige una explicacion anterior sobre valores de sesgo (bias) en las capas de atencion, que resulto ser erronea.

Con 1.777 millones de parametros segun los metadatos del Hub y un unico fichero de 7,1 GB (etiquetado como F16 pese a que el tamano corresponde a pesos de 32 bits), el modelo no es apto para produccion. Se incluye esta ficha por rigor y como referencia del ecosistema, no como recomendacion de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 2.5 (derivada de las etiquetas del repo); detalles de capas y atencion no disponibles |
| Parametros totales | 1.777.088.000 (1,78 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Unico fichero GGUF etiquetado como F16, aunque su tamano (7,1 GB) corresponde a pesos de 32 bits; el autor advierte de esta discrepancia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (sakthai-coder-browser-f16.gguf); incluye Modelfile para Ollama |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna, el dataset de entrenamiento, el numero de tokens procesados ni el uso de tecnicas de alineamiento (RLHF, DPO). Las etiquetas del repositorio lo clasifican como Qwen 2.5 y con especializacion en automatizacion de navegador (browser-automation), lo que apunta a un fine-tuning de un modelo Qwen 2.5 de aproximadamente 1,8 mil millones de parametros, pero no hay documentacion publicada que confirme la receta.

La unica innovacion tecnica documentada por el autor es negativa: la model card corrige una version anterior que atribuia los fallos a valores de bias no nulos en las capas de atencion, indicando que esa explicacion era incorrecta y que ponerlos a cero danaria un modelo sano. No se describe ninguna tecnica de decodificacion especulativa, atencion lineal ni entrenamiento diferencial.

## Capacidades
- Generacion de texto en ingles (capacidad nominal; en las pruebas documentadas no produce salida util).
- Llamada a herramientas (tool calling) prevista para automatizacion de navegador, aunque el autor confirma que no genera llamadas validas.
- Especializacion declarada en tareas de programacion y control de navegador (codigo y browser automation).
- Multilingue: no, solo ingles segun los metadatos.
- Modelo de solo texto; sin capacidades de vision, audio ni modo de pensamiento documentadas.

## Casos de uso
- Evaluacion de cuantizaciones GGUF defectuosas: sirve como caso de estudio para comprobar como se detectan artefactos de cuantizacion mediante generacion de prueba y validacion de esquemas de tool calling.
- Reproduccion de fallos en entornos Ollama: el Modelfile incluido permite cargar el modelo y observar los sintomas de salida vacia descritos por el autor.
- Analisis de diferencias entre el modelo base y su version cuantizada, comparando metadatos de pesos y comportamiento en el repositorio base.
- Documentacion de incidencias en cadenas de herramientas de IA generativa: puede citarse como ejemplo de un artefacto retirado del uso recomendado.
- Investigacion sobre tamano de fichero y precision nominal: el caso ilustra la inconsistencia entre la etiqueta F16 y un fichero de 7,1 GB compatible con pesos de 32 bits.
- Referencia para decidir alternativas: la model card enlaza a SakThai 3B v8.1 como sustituto operativo para portatiles. En ningun escenario de produccion se recomienda este modelo, dado que el propio autor indica que no debe usarse.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion descrita por el autor concluye que, a 31 de julio de 2026, el modelo devolvia respuestas vacias o en blanco y ninguna llamada a herramienta valida en todos los casos probados.

## Requisitos de hardware
- Tamano del repositorio: 7,1 GB, con un unico fichero GGUF de ese mismo tamano.
- VRAM estimada para inferencia: aproximadamente 7-8 GB para cargar el fichero con la precision declarada y margen para contexto; no es posible dar una estimacion por cuantizacion porque no se publican variantes de 4 o 8 bits.
- GPU recomendadas: ninguna recomendacion por parte del autor, que desaconseja su uso; tecnicamente el fichero cabe en tarjetas con 8 GB o mas de VRAM, como una RTX 3070/4060 o superiores.
- GPU de consumo: si cabe en tarjetas de 8 GB en adelante; el autor recomienda usar SakThai 3B v8.1 (ficheros de 1,9 GB y 2,5 GB) si se busca un modelo ejecutable en portatil.
- Opciones de despliegue: Ollama (se incluye Modelfile); el formato GGUF es compatible en principio con llama.cpp y por extension con interfaces que lo usan. No se indica soporte verificado en vLLM o TGI.
- Latencia y throughput: no disponibles; el fallo documentado de salidas vacias invalida cualquier medicion de utilidad practica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanthasit/sakthai-coder-browser-gguf | 1,78 mil millones | No disponible | Roto (no usar) | Apache 2.0 | Hugging Face |
| Nanthasit/sakthai-coder-browser | No disponible | No disponible | Con el mismo problema segun el autor | Apache 2.0 | Hugging Face |
| Nanthasit/sakthai-context-3b-merged-v8.1 | No disponible (3 mil millones segun el nombre) | No disponible | Funcional segun el autor | No disponible en la informacion | Hugging Face, ficheros de 1,9 GB y 2,5 GB |

Otras alternativas de la misma categoria (modelos de ~1,8 mil millones de parametros en GGUF, como la serie Qwen 2.5) no tienen datos comparativos en la informacion disponible.

## Limitaciones y advertencias
- El autor declara el modelo explicitamente roto y pide que no se use: en todas las pruebas genero salidas vacias o en blanco sin llamadas a herramientas validas.
- La causa del fallo es desconocida; la hipotesis anterior sobre valores de bias fue retirada por el propio autor el 25 de diciembre de 2026.
- La model card advierte de que modificar a mano valores de bias del modelo base Qwen danaria un modelo sano, por lo que no debe intentarse como parche.
- El fichero se etiqueta como F16 pero su tamano de 7,1 GB concuerda con pesos de 32 bits; hay una inconsistencia de precision que afecta a la estimacion de recursos.
- Solo se soporta ingles; no hay capacidades multilingues.
- No hay variantes mas pequenas ni datos de benchmarks; tampoco se detalla el contexto maximo.
- Licencia Apache 2.0, permisiva para uso comercial en teoria, pero el estado roto del artefacto lo invalida para cualquier despliegue real.
- Las frases de la model card sobre construccion con presupuesto cero desde Cork no afectan a la evaluacion tecnica ni modifican las limitaciones anteriores.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/Nanthasit/sakthai-coder-browser-gguf
- Modelo base: https://huggingface.co/Nanthasit/sakthai-coder-browser
- Alternativa recomendada por el autor: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
