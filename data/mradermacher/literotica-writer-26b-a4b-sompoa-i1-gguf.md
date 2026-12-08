# mradermacher/Literotica-Writer-26B-A4B-SOMPOA-i1-GGUF

## Resumen

Literotica-Writer-26B-A4B-SOMPOA-i1-GGUF es una cuantizacion en formato GGUF del modelo Literotica-Writer-26B-A4B-SOMPOA, publicado por el usuario mradermacher, especializado en producir versiones cuantizadas de modelos abiertos. El modelo base pertenece a 26B-Suite y, por su nombre y origen, esta orientado a la generacion de narrativa de ficcion adulta y conversacional en ingles. La informacion publica disponible es muy limitada: la model card del repositorio cuantizado no incluye detalles sobre arquitectura, datos de entrenamiento ni licencia.

El repositorio ofrece un conjunto amplio de cuantizaciones con imatrix (IQ1 a Q6_K), con tamanos que van desde 8,4 GB en i1-IQ1_S hasta 22,7 GB en i1-Q6_K, lo que permite desplegar el modelo en hardware muy diverso. El dato de parametros reportado en safetensors es de 25.233.142.046 (aproximadamente 25,2 mil millones), aunque la nomenclatura del modelo indica "26B-A4B", lo que sugiere un posible esquema de mezcla de expertos con unos 4 mil millones de parametros activos, si bien este extremo no se confirma en la informacion proporcionada.

La relevancia de esta ficha es practica: permite a desarrolladores e investigadores evaluar rapidamente si este modelo cuantizado encaja en su infraestructura, conocer los formatos disponibles y las advertencias de uso, dado que el contenido y el proposito del modelo base son de naturaleza sensible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura "A4B" sugiere posible MoE, sin confirmar) |
| Parametros totales | 25.233.142.046 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (con imatrix) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base en formato transformers/safetensors |
| Tamano del repositorio | 301,0 GB |
| Modelo base | 26B-Suite/Literotica-Writer-26B-A4B-SOMPOA |
| Cuantizador | mradermacher |
| Descargas | 14.466 |
| Likes | 3 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. La nomenclatura "26B-A4B" empleada por 26B-Suite es consistente con esquemas de mezcla de expertos (MoE) en los que se indica el numero total de parametros y los parametros activos por token, pero este dato no se confirma en la model card. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

La innovacion tecnica documentada en este repositorio es la cuantizacion con imatrix (importance matrix) realizada por mradermacher, que genera cuantizaciones de tipo IQ optimizadas para preservar la calidad en tamanos reducidos. El repositorio incluye tambien el fichero imatrix.gguf (0,2 GB) para que el usuario pueda generar sus propias cuantizaciones. La model card menciona que se trata de un modelo de vision, con ficheros mmproj (si los hay) alojados en el repositorio estatico complementario.

## Capacidades

- Generacion de texto conversacional y narrativo en ingles, segun la orientacion del modelo base.
- Soporte de conversaciones multi-turno (tag "conversational").
- Posible capacidad de vision, segun la nota de la model card que lo describe como vision model; no se detalla el alcance.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas ni codigo.
- Capacidades multilingues: solo ingles declarado; no se confirman otros idiomas.
- No se documenta modo thinking ni otras capacidades especiales.

## Casos de uso

- Generacion de narrativa de ficcion adulta: el modelo esta especificamente orientado a este dominio por su nombre y origen, y las cuantizaciones de 16-19 GB (Q4_K_M, Q5_K_M) permiten ejecutarlo en GPUs de consumo para escritura asistida.
- Escritura creativa conversacional: su naturaleza conversacional y el contexto multi-turno permiten usarlo como asistente de redaccion en sesiones largas, siempre que se verifique la ventana de contexto real.
- Prototipado local en estaciones de trabajo: las cuantizaciones IQ2/IQ3 (9-14 GB) permiten probar el modelo en GPUs de 12-16 GB de VRAM con llama.cpp u Ollama antes de invertir en una cuantizacion mayor.
- Experimentacion con cuantizacion imatrix: el fichero imatrix.gguf incluido permite a investigadores generar sus propias cuantizaciones y comparar la degradacion de calidad entre niveles.
- Despliegue en entornos con restricciones de memoria: la cuantizacion i1-IQ1_S (8,4 GB) posibilita ejecutar el modelo en GPUs de 8-10 GB, aunque con calidad muy reducida segun las propias notas del autor.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de 20 variantes del mismo modelo, lo que facilita estudios de trade-off entre tamano, velocidad y calidad para un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: i1-IQ1_S ~8,4 GB; i1-IQ2_M ~10,5 GB; i1-IQ3_S ~12,3 GB; i1-IQ4_XS ~14,0 GB; i1-Q4_K_M ~16,9 GB; i1-Q5_K_M ~19,2 GB; i1-Q6_K ~22,7 GB (tamanos de fichero, la VRAM real requiere margen adicional para contexto y overhead).
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M a Q6_K; RTX 4080/4070 Ti (16 GB) para Q4_K_S o IQ4_XS; RTX 3060 12 GB para IQ3_S o IQ3_M; A100/H100 para despliegues de mayor contexto o mayor concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones; las variantes IQ1 e IQ2 caben incluso en GPUs de 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers. No se confirma soporte de vLLM o TGI para el formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria y tamano, por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Contenido sensible: el modelo esta orientado a ficcion adulta; su uso en produccion requiere filtros y politicas de contenido adecuadas al contexto.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base antes de cualquier despliegue productivo.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad; en tareas factuales debe tratarse con cautela.
- Calidad de cuantizaciones bajas: el propio autor advierte que IQ1_S es "para desesperados" y que Q2_K_S es de "muy baja calidad"; no se recomienda usar cuantizaciones por debajo de IQ3 para tareas que exijan coherencia.
- Arquitectura y contexto no confirmados: la posible naturaleza MoE y la longitud de contexto no estan documentadas, lo que impide planificar despliegues de contexto largo con garantias.
- Datos de entrenamiento desconocidos: no se puede evaluar la composicion del dataset ni posibles sesgos heredados.
- Repositorio de gran tamano (301 GB): la descarga completa es costosa; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Literotica-Writer-26B-A4B-SOMPOA-i1-GGUF
- Modelo base: https://huggingface.co/26B-Suite/Literotica-Writer-26B-A4B-SOMPOA
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Literotica-Writer-26B-A4B-SOMPOA-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Literotica-Writer-26B-A4B-SOMPOA-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
