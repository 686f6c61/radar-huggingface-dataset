# GPTrepublic/GPTrepublic-aLoRA-Wiki-Arithmetic-IT02-General-0.2.0-Candidate

## Resumen

GPTrepublic-aLoRA-Wiki-Arithmetic-IT02-General-0.2.0-Candidate es un adaptador experimental de tipo aLoRA (adaptador de bajo rango activado) publicado por GPTrepublic sobre un modelo padre congelado de su propia familia, GPTrepublic-General-Multilingual-IT02-0.1.0, que a su vez se apoya en GPTrepublic-Instruct-IT-1.2B-0.2.0. No se trata de un modelo completo, sino de un especialista de aritmetica y contenido tipo Wikipedia que se activa sobre el modelo base sin reentrenarlo: el adaptador contiene 9.142.272 parametros (unos 9,1 millones) y el repositorio ocupa 0,1 GB. El modelo se distribuye como candidato, no como version cualificada para produccion.

El objetivo declarado es continuar un especialista previo en Wikipedia (version 0.1.0) mediante un entrenamiento SFT continuado (continued-SFT) sobre pares problema/solucion publicos, extractos introductorios de Wikipedia atribuidos y ejercicios programaticos con resultados exactos. El autor insiste en que no se ha usado un LLM profesor ni Qwen para generar las soluciones de los ejercicios, y que las justificaciones de fuentes publicas no estan verificadas formalmente en su totalidad.

La relevancia de esta ficha es doble: por un lado documenta un patron de publicacion poco habitual (adaptadores aLoRA con protocolo de carga propio y sin fusion con el padre); por otro, advierte de que el estado de validacion es pendiente (revision semantica humana pendiente, activacion automatica en catalogo desactivada, cualificacion de produccion falsa). Cualquier evaluacion debe hacerse contra el commit exacto y con el codigo de carga incluido, no con `AutoPeftModel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador aLoRA (PEFT) sobre transformer decoder-only congelado (modelo base GPTrepublic-Instruct-IT-1.2B-0.2.0) |
| Parametros totales | 9.142.272 (solo adaptador; el modelo base no se incluye en el repo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF incluido (`adapter.gguf`, protocolo nativo residente 3); cuantizaciones adicionales no disponibles |
| Idiomas soportados | it, en, ar, zh, fr, de, ja, ko, es |
| Licencia | lfm1.0 (etiquetada como `license: other` con `license_name: lfm1.0`) |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Modelo base | GPTrepublic-Instruct-IT-1.2B-0.2.0 y GPTrepublic-General-Multilingual-IT02-0.1.0 |
| Estado | Candidato experimental; revision semantica humana pendiente |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango con activacion (aLoRA) que se monta sobre un modelo padre congelado. Segun la model card, el entrenamiento es un SFT continuado sobre el especialista de Wikipedia existente (0.1.0), sin reentrenar el padre IT02 + General. El dataset combina pares publicos problema/solucion, extractos introductorios de Wikipedia con atribucion y ejercicios programaticos divulgados con resultados exactos; el autor afirma explicitamente que ninguna solucion de ejercicios fue generada por un LLM profesor ni por Qwen. Las licencias y atribuciones de los datos se registran fila a fila en `SOURCES.md` y en `licenses/`.

La innovacion tecnica principal no esta en la arquitectura del transformer, sino en el protocolo de carga: no se debe usar `AutoPeftModel` directamente, sino reconstruir primero el modelo General y llamar a `load_candidate.load(repository, revision=COMMIT_SHA)` con los ficheros Python y los locks descargados junto al adaptador. El tokenizer devuelto y la invocacion deben usarse con la invocacion inmediatamente anterior a la cabecera final del asistente, siguiendo el formato de GPTrepublic 0.21.97. El autor prohibe explicitamente fusionar el especialista activado con el padre. El `adapter.gguf` emplea el protocolo nativo residente 3.

## Capacidades

- Generacion de texto en 9 idiomas (italiano, ingles, arabe, chino, frances, aleman, japones, coreano y espanol).
- Razonamiento aritmetico basico y resolucion de ejercicios con resultado exacto, segun el dataset de entrenamiento declarado.
- Recuperacion y reproduccion de contenido enciclopedico tipo Wikipedia (extractos introductorios).
- Explicaciones abiertas de problemas: la model card advierte de que requieren revision humana.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Capacidad de cuantizacion GGUF mediante el adaptador incluido.

## Casos de uso

- Evaluacion de adaptadores aLoRA en investigacion: el repositorio sirve como caso de estudio reproducible para medir como un adaptador de 9,1 M de parametros modifica el comportamiento aritmetico de un padre congelado, cargandolo con `load_candidate.load` contra un commit fijo.
- Prototipado de asistentes de matematicas escolares: el adaptador puede resolver ejercicios con resultado exacto sobre el modelo base, util para generar borradores de soluciones que luego se validan con un motor simbolico.
- Enriquecimiento de respuestas enciclopedicas: para sistemas que necesitan respuestas breves con estilo de introduccion de Wikipedia en varios idiomas, el adaptador especializa al padre en ese registro sin reentrenarlo.
- Despliegue en CPU con GGUF: el `adapter.gguf` con protocolo nativo 3 permite probar el especialista en entornos sin GPU, util para demos y validacion interna.
- Pipeline de control de calidad de datos: los ficheros `comparison.html` y `summary.json` permiten auditar las comprobaciones numericas limitadas y marcar las explicaciones abiertas para revision humana antes de publicar.
- Base para futuros especialistas de la familia GPTrepublic: al no fusionarse con el padre, el adaptador puede activarse y desactivarse para comparar comportamientos en un mismo entorno de inferencia.
- Traduccion y generacion multilingue de contenido tecnico: con cobertura declarada de nueve idiomas, puede emplearse para borradores de documentacion en italiano, arabe, chino, frances, aleman, japones, coreano y espanol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las respuestas GPU/HF y CPU/Q4 incluidas son salidas medidas de esta ejecucion concreta, no certificados de correccion general, y que las comprobaciones numericas son limitadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 9,1 M de parametros, pero requiere cargar el modelo base de 1,2 B de parametros, lo que domina el consumo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabida en GPU de consumo: no confirmada; el padre de 1,2 B es compatible en teoria con GPUs de consumo, pero el autor no publica requisitos.
- Opciones de despliegue: carga mediante `load_candidate.load` con PEFT y PyTorch compatible; variante GGUF con protocolo nativo residente 3 para CPU/Q4. vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| GPTrepublic-aLoRA-Wiki-Arithmetic-IT02-General-0.2.0-Candidate | 9,1 M (adaptador) sobre base de 1,2 B | no disponible | lfm1.0 | Candidato experimental | Requiere protocolo de carga propio; no fusionable |
| GPTrepublic-General-Multilingual-IT02-0.1.0 | no disponible | no disponible | no disponible | Padre congelado | Modelo base sobre el que se monta el adaptador |
| GPTrepublic-Instruct-IT-1.2B-0.2.0 | 1,2 B (segun nombre) | no disponible | lfm1.0 (enlazada) | Modelo base de la familia | Referencia de tamano del padre |

No se dispone de datos de rendimiento comparado con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de validacion incompleto: revision semantica humana pendiente, activacion automatica en catalogo desactivada y cualificacion de produccion falsa.
- Las comprobaciones numericas son limitadas y las explicaciones abiertas necesitan revision humana; las justificaciones de fuentes publicas no estan todas verificadas formalmente.
- Riesgo de alucinacion en contenido enciclopedico y en explicaciones no verificadas.
- No debe usarse `AutoPeftModel` ni fusionarse el especialista con el padre; hacerlo invalida el comportamiento esperado.
- La licencia lfm1.0 debe revisarse antes de cualquier uso comercial; el repositorio la etiqueta como `license: other`.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo.
- Cobertura multilingue declarada pero sin evaluacion publicada por idioma.
- Sin soporte documentado de tool calling, agentes o modos de razonamiento explicito.
- El modelo base no se incluye en el repositorio; el adaptador por si solo no es ejecutable.

## Enlaces

- Hugging Face: https://huggingface.co/GPTrepublic/GPTrepublic-aLoRA-Wiki-Arithmetic-IT02-General-0.2.0-Candidate
- Modelo base GPTrepublic-Instruct-IT-1.2B-0.2.0: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0
- Licencia lfm1.0 (enlace de la model card): https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0/blob/c81bb158af48599710baaef8b03b9abc79a07a5e/LICENSE
- Modelo base GPTrepublic-General-Multilingual-IT02-0.1.0: https://huggingface.co/GPTrepublic/GPTrepublic-General-Multilingual-IT02-0.1.0
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
