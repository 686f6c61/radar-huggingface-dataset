# mradermacher/Qwen4-35B-A3B-Unbound-v1.0-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-v1.0-GGUF es una coleccion de cuantizaciones GGUF del modelo base igorls/Qwen4-35B-A3B-Unbound-v1.0, publicada por el cuantizador mradermacher. El modelo original es un derivado de la familia Qwen4 en configuracion MoE (Mixture of Experts), con un total de 56.376.690.560 parametros segun los safetensors del repositorio, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales y 3 mil millones activos por token. Esta discrepancia entre el nombre y el recuento real de parametros conviene tenerla en cuenta al planificar el despliegue.

El modelo incorpora etiquetas propias como "unbound", "ninfer", "surgical-alignment" y "auditable", que apuntan a un proceso de alineacion quirurgica orientado a la auditabilidad del comportamiento. La model card no detalla en que consiste dicho proceso ni que modificaciones concretas se aplicaron sobre la base Qwen4 original. El repositorio esta marcado como "not-for-all-audiences", lo que indica que el contenido generado puede no ser apto para todas las audiencias.

La relevancia de esta publicacion es practica: mradermacher ofrece un conjunto completo de cuantizaciones estaticas (desde Q2_K hasta Q8_0) mas suplementos multimodales mmproj, lo que permite ejecutar el modelo en hardware muy diverso mediante llama.cpp y herramientas compatibles. No se han publicado resultados de benchmarks ni datos de rendimiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun etiquetas del repositorio; detalles no disponibles |
| Parametros totales | 56.376.690.560 (safetensors); la nomenclatura indica 35B |
| Parametros activos | 3B (segun nomenclatura "A3B"); no confirmado en model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo es de tipo MoE y que deriva de la familia Qwen4, pero no se detallan la composicion exacta de expertos, el numero de capas ni la dimension del modelo. Las etiquetas "unbound", "ninfer" y "surgical-alignment" sugieren un proceso de ajuste posterior sobre la base Qwen4 orientado a modificar selectivamente ciertos comportamientos, pero la model card no describe la metodologia, los datos de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). La presencia de archivos mmproj en el repositorio indica capacidades multimodales en el modelo base, aunque no se detalla que modalidades cubre. Toda la informacion sobre el proceso de entrenamiento y alineacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Capacidades multimodales: el repositorio incluye suplementos mmproj, lo que sugiere soporte de entrada visual, aunque no se detalla el alcance.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo en estaciones de trabajo con 48 GB de VRAM o en configuraciones con offloading a RAM mediante llama.cpp, algo inviable con los pesos en f16.
- Experimentacion con modelos MoE de gran tamano: investigadores que quieran estudiar el comportamiento de un MoE de ~56B parametros con activacion dispersa pueden usar las cuantizaciones Q2_K o Q3_K para reducir requisitos de memoria en entornos de laboratorio.
- Evaluacion de alineacion quirurgica: dado el enfasis del autor en "surgical-alignment" y "auditable", el modelo puede emplearse en estudios comparativos sobre como distintos procesos de alineacion afectan al comportamiento generativo.
- Procesamiento multimodal en local: los archivos mmproj permiten combinar el modelo con entradas visuales en pipelines de llama.cpp, util para prototipos de analisis de imagenes sin depender de APIs externas.
- Generacion de texto en ingles para prototipos: la licencia Apache 2.0 facilita su integracion en proyectos comerciales o de investigacion que requieran un modelo conversacional desplegable en infraestructura propia.
- Pruebas de robustez y seguridad: la marca "not-for-all-audiences" lo hace adecuado para estudiar comportamientos no filtrados en entornos controlados de red teaming, siempre con las salvaguardas adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Los suplementos mmproj anaden 0,7-1,0 GB.
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0; A100 40 GB o RTX 6000 Ada (48 GB) para Q4_K_M; configuraciones multi-GPU para cuantizaciones altas.
- GPU de consumo: las cuantizaciones Q2_K y Q3_K_S podrian caber en GPUs de 24-32 GB (RTX 3090/4090) con offloading parcial; Q4_K_M requiere al menos 48 GB o repartir entre VRAM y RAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el repositorio incluye la etiqueta "endpoints_compatible".
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B parametros activos, se espera un throughput superior al de un modelo denso de tamano similar, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v1.0-GGUF (este) | ~56B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas, multimodal via mmproj |
| Modelo base igorls/Qwen4-35B-A3B-Unbound-v1.0 | ~56B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Sin cuantizar, requiere hardware de gama alta |
| Otros MoE de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta el proceso de alineacion "surgical-alignment" ni que comportamientos se modificaron respecto a la base Qwen4; la auditabilidad declarada no esta respaldada por documentacion tecnica en la informacion disponible.
- La etiqueta "not-for-all-audiences" indica que el modelo puede generar contenido inapropiado; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Solo soporta ingles, lo que limita su uso en entornos en castellano u otros idiomas.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- La discrepancia entre el nombre "35B" y los 56.376.690.560 parametros de los safetensors debe verificarse antes de dimensionar infraestructura.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o superior para uso practico.
- Aunque la licencia es Apache 2.0, el modelo base y sus derivados pueden estar sujetos a terminos adicionales no reflejados en la model card; conviene revisar el repositorio original.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-v1.0-GGUF
- Modelo base: https://huggingface.co/igorls/Qwen4-35B-A3B-Unbound-v1.0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-v1.0-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
