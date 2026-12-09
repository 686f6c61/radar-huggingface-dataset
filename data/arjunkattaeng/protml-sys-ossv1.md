# ArjunKattaEng/Protml-Sys-OSSV1

## Resumen

ProtML-Sys OSS v1 es un modelo de aprendizaje automatico para proteinas desarrollado por Arjun Katta, disenado para predecir funcion proteica, anotaciones a nivel de residuo, interacciones proteina-proteina y relaciones biologicas a partir de la secuencia. Se presenta como un modelo multi-tarea construido sobre una arquitectura propia denominada MIN (Multi-scale Interaction Network), que combina paso de mensajes geometrico, enrutamiento adaptativo de patrones y dinamicas a nivel de sistema.

El modelo cuenta con 10,9 millones de parametros y fue entrenado sobre proteinas humanas utilizando datos de UniProt, STRING y AlphaFold. Su relevancia radica en la ambicion de unificar varias tareas de biologia computacional en un unico modelo de secuencia, algo que tradicionalmente se aborda con pipelines separados y modelos especializados por tarea.

Se trata de un lanzamiento inicial (v1) publicado bajo licencia MIT, con un repositorio de 0,4 GB en formato PyTorch. El autor indica que un articulo cientifico esta en preparacion, por lo que la documentacion tecnica disponible es limitada y no se han publicado resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIN (Multi-scale Interaction Network): paso de mensajes geometrico, enrutamiento adaptativo de patrones y dinamicas de sistema; red neuronal de grafos equivariante |
| Parametros totales | 10,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de proteinas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

La arquitectura MIN (Multi-scale Interaction Network) es una red neuronal de grafos equivariante que integra tres componentes: paso de mensajes geometrico para capturar relaciones espaciales entre residuos, enrutamiento adaptativo de patrones para modular el flujo de informacion segun el contexto de la secuencia, y dinamicas a nivel de sistema para modelar interacciones de mayor escala. El modelo opera sobre representaciones de secuencia y se presenta como multi-tarea, con cabeceras para prediccion de funcion, anotacion de residuos, interacciones proteina-proteina y relaciones biologicas.

El entrenamiento se realizo sobre proteinas humanas combinando datos de UniProt (secuencias y anotaciones), STRING (interacciones proteina-proteina) y AlphaFold (estructuras predichas). No se especifica en la informacion disponible el numero de tokens o residuos de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado adicional. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal, dado que no es un modelo autoregresivo de lenguaje.

## Capacidades

- Prediccion de funcion proteica a partir de la secuencia de aminoacidos.
- Anotacion a nivel de residuo (etiquetado por posicion dentro de la proteina).
- Prediccion de interacciones proteina-proteina.
- Prediccion de relaciones biologicas de nivel superior entre proteinas.
- Modelo multi-tarea: una unica red con cabeceras para varias tareas.
- Arquitectura equivariante con paso de mensajes geometrico, adecuada para representar estructura y geometria molecular.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingues ni de generacion de texto: su dominio es exclusivamente biologico.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Anotacion funcional de proteinas no caracterizadas: dado un proteoma recien secuenciado, el modelo puede asignar funciones candidatas a proteinas sin anotacion experimental, acelerando la curacion de bases de datos como UniProt.
- Prediccion de sitios funcionales a nivel de residuo: util para identificar regiones de una proteina implicadas en catálisis, union o modificacion postraduccional antes de disenar experimentos de mutagénesis.
- Interactomica a gran escala: el modelo puede predecir pares de proteinas que probablemente interactuen, sirviendo como filtro previo a experimentos de inmunoprecipitacion o de doble hibrido.
- Priorizacion de dianas terapeuticas: al predecir relaciones biologicas e interacciones, puede ayudar a construir redes de interaccion para identificar nodos relevantes en una enfermedad.
- Analisis de variantes: combinado con anotaciones por residuo, permite evaluar si una mutacion afecta a una region funcional predicha, orientando estudios de asociacion.
- Docencia e investigacion metodologica: al ser un modelo pequeno (10,9 M de parametros) y de licencia MIT, es adecuado como base reproducible para experimentar con arquitecturas de grafos equivariantes en proteinas.
- Integracion en pipelines bioinformaticos: su API de inferencia en Python permite incorporarlo como paso de anotacion dentro de flujos existentes de analisis proteomico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en precision completa (10,9 M de parametros, ~44 MB en fp32), mas el overhead de activaciones y grafos; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3050, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes. Tambien puede ejecutarse en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo mediante la clase `ProtMLPredictor` incluida en el paquete `protml_sys`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtML-Sys OSS v1 | 10,9 M | no disponible | Funcion, residuos, PPI, relaciones | MIT | Hugging Face |
| ESM-2 (Meta) | 8 M - 15 B | ~1024 residuos | Representacion y prediccion estructural | MIT | Hugging Face |
| ProtBERT (Rostlab) | ~420 M | 512 residuos | Representacion de secuencias | MIT | Hugging Face |
| AlphaFold2 (DeepMind) | ~93 M | no aplica | Prediccion estructural | MIT (codigo) | GitHub |

La comparativa se ofrece a titulo orientativo: ProtML-Sys se posiciona como un modelo pequeno y multi-tarea, mientras que ESM-2 y ProtBERT son modelos de representacion general y AlphaFold2 esta especializado en estructura. No se dispone de datos de rendimiento comparativo para ProtML-Sys.

## Limitaciones y advertencias

- Modelo en version inicial (v1) sin articulo cientifico publicado ni benchmarks verificables; la validacion empirica es inexistente en la informacion disponible.
- Entrenado exclusivamente con proteinas humanas: el rendimiento en organismos no humanos es incierto y probablemente degradado.
- Riesgo de alucinacion biologica: las predicciones de funcion e interacciones son hipotesis computacionales y requieren validacion experimental.
- Sesgos derivados del dataset: UniProt, STRING y AlphaFold sobrerrepresentan proteinas bien estudiadas, lo que puede infravalorar proteinas poco caracterizadas.
- Documentacion tecnica escasa: no se detallan hiperparametros, composicion del dataset, ni protocolo de evaluacion.
- La API de inferencia depende del paquete `protml_sys`, cuya disponibilidad publica no se confirma en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero al no haber benchmarks ni validacion independiente, no se recomienda su uso en produccion clinica o farmaceutica sin evaluacion previa.
- No es un modelo de lenguaje: no procesa texto libre ni mantiene conversaciones; cualquier uso fuera del dominio proteico carece de sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArjunKattaEng/Protml-Sys-OSSV1
- Contacto del autor: thunderedstudios605@gmail.com (indicado en la model card)
- Articulo cientifico: no disponible (el autor indica que esta en preparacion)
- Repositorio de codigo: no disponible en la informacion proporcionada
