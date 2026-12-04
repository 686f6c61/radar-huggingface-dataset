# beleata74/bgmstress

## Resumen

bgmstress es un modelo neuronal especializado en la asignacion automatica de marcas de acento (stress) en texto en bulgaro. Desarrollado originalmente por Moni Dochev y clonado en este repositorio por beleata74, el modelo resuelve un problema especifico de la lengua bulgara: la posicion del acento lexico no es predecible por reglas y varia entre palabras homografas que solo el contexto distingue (por ejemplo, *ча̀са* frente a *часа̀*). A diferencia de los enfoques basados en diccionario, bgmstress decide el acento de cada palabra a partir de la oracion completa, incluyendo palabras que nunca ha visto durante el entrenamiento.

El modelo se distribuye en formato ONNX y esta disenado para ejecutarse en CPU convencional mediante onnxruntime, con una latencia declarada de aproximadamente 2 ms por oracion en la variante pequena sobre un portatil. Se ofrece en tres tamanos (small de 18 MB, base de 100 MB y large de 240 MB), lo que permite ajustar el equilibrio entre velocidad y precision segun el caso de uso. La tarea se enmarca como token-classification y el pipeline incluye una fase previa de normalizacion de texto que expande numeros, fechas, horas, unidades y abreviaturas a palabras.

Su relevancia actual radica en que cubre una necesidad concreta de los pipelines de sintesis de voz (TTS) y normalizacion linguistica en bulgaro, un idioma con menos recursos que las lenguas mayoritarias. El modelo se integra como dependencia del sistema bgmtts del mismo autor y cuenta con una demo interactiva en el navegador. La licencia MIT facilita su adopcion tanto en proyectos comerciales como de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para token-classification (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX en tres tamanos: small 18 MB, base 100 MB, large 240 MB) |
| Idiomas soportados | bulgaro (bg) |
| Licencia | MIT |
| Formato de pesos | ONNX (archivos stress_small.onnx, stress_base.onnx, stress_large.onnx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de su encuadre como token-classification sobre ONNX. El diseno funcional descrito en la model card indica que el modelo recibe la oracion completa y, adicionalmente, procesa cada palabra caracter a caracter, de modo que el contexto vecino permite desambiguar homografas como *ча̀са* y *часа̀*. Para cada palabra de dos o mas silabas, el modelo emite una probabilidad por cada vocal, y la vocal con mayor probabilidad recibe la marca de acento. Esta formulacion convierte el problema en una clasificacion de la vocal tonica dentro de cada palabra, condicionada por la oracion.

El entrenamiento se realizo en la infraestructura BRAIN++, la fabrica de IA bulgara integrada en la red EuroHPC. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card reporta una precision del 99,2 % en la variante small y del 99,3 % en la large sobre un conjunto de oraciones bulgaras leidas no vistas durante el entrenamiento. Una innovacion destacable es la integracion de una fase de normalizacion de texto que convierte numeros, fechas, horas, unidades y abreviaturas en palabras con acento fijo antes de la prediccion, ademas del respeto de marcas manuales introducidas por el usuario mediante el prefijo `+` o un acento Unicode.

## Capacidades

- Asignacion automatica de acento lexico en texto bulgaro a nivel de oracion completa, sin diccionario.
- Desambiguacion contextual de homografas cuyo acento depende del significado o la funcion gramatical.
- Prediccion sobre palabras no vistas durante el entrenamiento.
- Normalizacion de texto: expansion de numeros, fechas, horas, telefonos, unidades y abreviaturas a palabras acentuadas.
- Salida con marcas de acento configurables: acento grave (U+0300), acento agudo (U+0301) o estilo `plus` con `+` antes de la vocal tonica.
- Modo `analyze()` que devuelve, por palabra, el indice de la vocal tonica, la fuente de la decision (modelo, usuario o fija) y las probabilidades por vocal.
- Respeto de marcas manuales del usuario, que tienen prioridad sobre la prediccion.
- Ejecucion en CPU mediante onnxruntime, sin necesidad de GPU.
- Uso offline tras la descarga inicial del repositorio.
- Interfaz de linea de comandos y API de Python.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.

## Casos de uso

- Sintesis de voz en bulgaro (TTS): el modelo se usa como etapa previa para marcar el acento de cada palabra antes de la sintesis, lo que mejora la prosodia. Es el caso documentado, ya que bgmstress se integra en el sistema bgmtts del mismo autor.
- Normalizacion linguistica de corpus: procesar grandes volumenes de texto bulgaro para anadir marcas de acento de forma consistente, util en la creacion de datasets de entrenamiento para otros modelos de voz o lenguaje.
- Lectura asistida y aprendizaje de idiomas: anadir acentos a textos para estudiantes de bulgaro o para personas que necesitan apoyo en la pronunciacion, con la posibilidad de marcar manualmente palabras dudosas.
- Preparacion de contenido editorial: acentuar automaticamente articulos, subtitulos o guiones para locucion, reduciendo la revision manual gracias a la tasa de acierto declarada del 99,2-99,3 %.
- Desambiguacion de homografas en pipelines de NLP: usar `analyze()` para obtener las probabilidades por vocal y resolver casos como *ча̀са* / *часа̀* en tareas de analisis morfologico o traduccion.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con onnxruntime y una latencia de aproximadamente 2 ms por oracion en la variante small, es adecuado para servicios de normalizacion de texto de bajo coste.
- Integracion en aplicaciones de escritorio o moviles: el modelo small de 18 MB puede empaquetarse en aplicaciones locales que requieran acentuacion offline sin conexion.

## Benchmarks y rendimiento

| Metrica | small | base | large |
|---|---|---|---|
| Precision de acento por palabra (conjunto retenido de oraciones leidas) | 99,2 % | no disponible | 99,3 % |
| Latencia por oracion (CPU, portatil) | ~2 ms | no disponible | no disponible |
| Tamano del archivo ONNX | 18 MB | 100 MB | 240 MB |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, dado que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecutarse en CPU mediante onnxruntime. El consumo de memoria depende del tamano: el archivo small ocupa 18 MB, base 100 MB y large 240 MB en disco.
- GPU recomendadas: no se requieren GPU. No se documenta soporte GPU en la informacion disponible.
- Compatibilidad con GPU de consumo: no aplica al ser un modelo de CPU; puede ejecutarse en cualquier equipo con CPU convencional.
- Opciones de despliegue: onnxruntime (libreria principal), el paquete Python `bgmstress` instalable desde el repositorio, y la interfaz de linea de comandos `bgmstress`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 2 ms por oracion con la variante small en un portatil, segun la model card. No se proporcionan cifras para base ni large.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de acentuacion automatica para bulgaro con los que establecer una comparativa de parametros, contexto, rendimiento y licencia. La model card unicamente referencia el sistema bgmtts del mismo autor, que consume este modelo como componente, pero no constituye una alternativa equivalente.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bgmstress | no disponible | no disponible | 99,2-99,3 % de acierto por palabra | MIT | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Nombres propios poco frecuentes y palabras cuyo acento depende de informacion externa a la oracion pueden recibir una marca incorrecta; se recomienda marcarlas manualmente con `+`.
- Las palabras en alfabeto latino se dejan sin marca de acento.
- Las palabras de una sola silaba no reciben marca.
- El modelo solo soporta bulgaro; no es multilingue.
- No se detallan sesgos conocidos en la informacion disponible; al tratarse de un modelo linguistico, podria reflejar sesgos presentes en los datos de entrenamiento, que tampoco se documentan.
- Riesgo de alucinacion limitado al ambito de la tarea: la prediccion de acento puede ser erronea en casos ambiguos, aunque el modelo devuelve probabilidades que permiten umbralizar o revisar manualmente.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero se recomienda conservar el aviso de copyright.
- No se documentan requisitos de contexto maximo; el rendimiento con oraciones muy largas no esta especificado.
- Las versiones y cambios se registran en la model card (0.1.1 y 0.2.0), por lo que conviene fijar la version en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beleata74/bgmstress
- Repositorio original: https://huggingface.co/monydochev/bgmstress
- Demo en el navegador: https://huggingface.co/spaces/monydochev/bgmstress-demo
- Sistema bgmtts (consumidor del modelo): https://huggingface.co/monydochev/bgmtts
- BRAIN++, fabrica de IA bulgara: https://brainplusplus.bg/
