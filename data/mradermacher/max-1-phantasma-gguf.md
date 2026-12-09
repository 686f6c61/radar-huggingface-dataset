# mradermacher/Max-1-phantasma-GGUF

## Resumen

Max-1-phantasma-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Max-1-phantasma, publicado originalmente por MaximusAILabs. El repositorio lo mantiene mradermacher, un autor habitual en la comunidad de cuantizacion que convierte pesos de modelos recientes a formatos optimizados para inferencia local con llama.cpp y derivados. El modelo base no incluye en la informacion disponible una model card detallada, por lo que la mayor parte de sus especificaciones tecnicas (arquitectura, tamano, contexto de entrenamiento) no se pueden confirmar.

El interes de esta publicacion es practico: permite ejecutar el modelo en hardware de consumo mediante cuantizaciones de 2 a 8 bits, algo imposible con los pesos originales en precision completa. Al tratarse de una conversion y no de un modelo nuevo, sus capacidades son las del modelo base Max-1-phantasma, del que no se han publicado datos verificables en la informacion proporcionada.

La relevancia actual es limitada pero clara para el ecosistema open source: amplia la accesibilidad del modelo original a entornos con VRAM reducida, a cambio de una perdida de calidad que depende del nivel de cuantizacion elegido. No hay descargas ni interacciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en formato Hugging Face (convert_type: hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Max-1-phantasma: ni el tipo de transformer, ni si emplea mezcla de expertos, ni el numero de parametros. La model card del repositorio GGUF se limita a metadatos del proceso de conversion (version de cuantizacion 2, cuantizacion de tensores de salida activada, tipo de conversion hf) y a la lista de cuantizaciones generadas.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica innovacion tecnica documentada es la propia cadena de cuantizacion estatica, que genera variantes desde f16 hasta Q2_K e IQ4_XS para cubrir distintos presupuestos de memoria.

## Capacidades

- Generacion de texto: capacidad esperada por herencia del modelo base, sin verificacion documentada.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en equipos de sobremesa: las cuantizaciones Q4_K_M y Q5_K_M permiten cargar el modelo en GPUs de consumo con llama.cpp u Ollama, siempre que el numero de parametros del modelo base encaje en la VRAM disponible.
- Despliegue en portatiles con GPU integrada: las variantes Q2_K y Q3_K_S reducen el peso del modelo al minimo y posibilitan pruebas funcionales aunque la calidad se degrade de forma notable.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes del mismo modelo, lo que permite medir la perdida de calidad frente al coste de memoria en un pipeline de evaluacion propio.
- Prototipado offline sin conexion: al ser pesos GGUF autocontenidos, el modelo se puede distribuir en entornos aislados y ejecutar sin dependencias de servicios en la nube.
- Servidores de inferencia con llama.cpp server: la variante Q8_0 o f16 sirve como referencia de maxima calidad cuando la VRAM no es una restriccion.
- Integracion en aplicaciones de escritorio: librerias como llama-cpp-python permiten incrustar el modelo en herramientas locales de generacion de texto, sujeto a las capacidades reales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al desconocerse el numero de parametros del modelo base. Como referencia general, una cuantizacion Q4_K_M ocupa aproximadamente 4,5 bits por parametro, por lo que un modelo de 7B rondaria los 4 GB y uno de 13B los 7,5 GB.
- GPU recomendadas: no disponible. La eleccion depende del tamano del modelo base.
- Cabe en GPU de consumo: probable en las cuantizaciones bajas (Q2_K a Q4_K_S) si el modelo base es de tamano pequeno o mediano; no confirmable sin los datos de parametros.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para estos pesos, aunque vLLM admite GGUF de forma experimental.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque se desconoce la categoria, el tamano y el rendimiento del modelo base Max-1-phantasma.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial. Conviene consultar el repositorio original de MaximusAILabs antes de cualquier despliegue en produccion.
- Las cuantizaciones de 2 y 3 bits introducen degradacion de calidad medible en tareas de razonamiento y codigo; no se recomiendan para produccion salvo que la memoria sea el factor limitante.
- El repositorio no registra descargas ni interacciones, lo que impide validar la calidad de la conversion mediante evidencia de la comunidad.
- Al no haber model card del modelo base, se desconocen sesgos, riesgo de alucinacion y limitaciones idiomaticas.
- La fecha de creacion del repositorio (diciembre de 2026) es posterior a la fecha habitual de publicacion de modelos; conviene verificar la integridad de los pesos antes de usarlos.
- No se garantiza que las etiquetas think del modelo base se conserven correctamente tras la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Max-1-phantasma-GGUF
- Modelo base: https://huggingface.co/MaximusAILabs/Max-1-phantasma
