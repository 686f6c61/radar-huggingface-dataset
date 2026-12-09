# mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Dial-i1-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Dial-i1-GGUF es la cuantizacion en formato GGUF, generada por mradermacher, del modelo abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial. Se trata de un modelo de lenguaje de gran tamano con arquitectura de mezcla de expertos (MoE), derivado de la familia Qwen4, que combina una variante afinada por Abacus.AI orientada a uso agentico y a conversacion sin filtros de alineamiento (uncensored), con el objetivo de ofrecer respuestas mas directas en tareas de dialogo y automatizacion.

El modelo base cuenta con 56.376.690.560 parametros totales en safetensors y, segun la nomenclatura del nombre (35B-A3B), aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token en la variante MoE. Esta version i1 incorpora cuantizaciones ponderadas mediante fichero imatrix, lo que mejora la calidad de los cuantizados de baja precision respecto a los cuantizados estaticos. El repositorio ocupa 697,8 GB e incluye un amplio abanico de niveles de cuantizacion, desde IQ1_S hasta Q6_K.

La relevancia de esta ficha radica en que permite desplegar un modelo de gran tamano en hardware de consumo mediante llama.cpp y formatos GGUF, manteniendo el caracter agentico y conversacional del modelo original. La licencia Apache 2.0 facilita su uso comercial, aunque el caracter "uncensored" exige controles adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun nomenclatura A3B del nombre; detalles no disponibles |
| Parametros totales | 56.376.690.560 (safetensors); el nombre indica 35B totales |
| Parametros activos | Aproximadamente 3B (segun sufijo A3B del nombre); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (cuantizados ponderados con imatrix) |
| Idiomas soportados | Ingles (segun campo language de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer con mezcla de expertos, tal como refleja el sufijo A3B del nombre (aproximadamente 3.000 millones de parametros activos sobre un total de 35.000 millones). El modelo base es abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial, un afinamiento de la familia Qwen4 realizado por Abacus.AI, orientado a uso agentico y conversacional y sin el alineamiento restrictivo habitual (uncensored). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La aportacion de esta ficha es la cuantizacion: mradermacher ha generado cuantizados ponderados mediante un fichero imatrix (importancia matrix), lo que permite crear versiones de baja precision con mejor relacion calidad/tamano que los cuantizados estaticos. El repositorio incluye el propio fichero imatrix para que el usuario pueda generar sus propios cuantizados. Se indica que es un modelo de vision, por lo que los ficheros mmproj, si existen, se encuentran en el repositorio estatico enlazado.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno.
- Razonamiento agentico y ejecucion de tareas de varios pasos (tag agentic en la model card).
- Capacidad multimodal de vision, segun la nota de la model card sobre modelo de vision y ficheros mmproj.
- Uso sin filtros de alineamiento restrictivo (uncensored), con respuestas mas directas.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a los cuantizados Q4_K_M (37,0 GB) o Q4_K_S (35,3 GB) puede ejecutarse con llama.cpp u Ollama en equipos con 48 GB de VRAM o mediante offloading parcial a RAM.
- Asistentes conversacionales sin filtros editoriales: el caracter uncensored permite respuestas directas en dominios donde los modelos alineados suelen rechazar peticiones, util para investigacion en seguridad y evaluacion de sesgos.
- Automatizacion agentica: el tag agentic sugiere su uso en pipelines de agentes que requieren planificacion y ejecucion de pasos encadenados.
- Procesamiento de documentos con imagenes: al ser un modelo de vision, puede emplearse para extraccion de informacion de capturas, formularios o diagramas, combinando texto e imagen.
- Generacion de codigo y asistencia tecnica: util como copiloto local en entornos con requisitos de privacidad, sin depender de APIs externas.
- Investigacion academica sobre alineamiento: permite comparar el comportamiento de un modelo uncensored frente a variantes alineadas en tareas de evaluacion de seguridad.
- Prototipado rapido con GGUF: la disponibilidad de cuantizados desde IQ1_S (20,8 GB) hasta Q6_K permite ajustar el equilibrio entre calidad y recursos en funcion del hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_S 20,8 GB; IQ2_M 25,0 GB; IQ3_M 28,2 GB; IQ4_XS 32,0 GB; Q4_K_S 35,3 GB; Q4_K_M 37,0 GB; Q5_K_M 41,9 GB; Q6_K no disponible en el fragmento, pero superior a 41,9 GB.
- GPU recomendadas: para Q4_K_M completo, GPUs con 48 GB (A6000, L40S, RTX 6000 Ada) o A100/H100 de 80 GB para mayor margen de contexto; con offloading parcial, RTX 4090 de 24 GB puede ejecutar cuantizados IQ1-IQ2 con rendimiento limitado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizados IQ1_S a IQ2_M mediante offloading a RAM; en RTX 3090/4090 con mayor comodidad usando IQ3-IQ4 y offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere integracion con servidores de inferencia tipo API.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Dial-i1-GGUF (este) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizado con imatrix, uncensored, vision |
| Smaug-Qwen4-35B-A3B-Uncensored-Dial (base) | 56,4B totales | no disponible | Apache 2.0 | safetensors | Modelo original de Abacus.AI, uncensored |
| Qwen4-35B-A3B (familia base) | ~35B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo de referencia de la familia Qwen4 |
| Modelos MoE de ~30-40B activos (generico) | variable | variable | variable | variable | Comparativa no disponible con datos concretos |

## Limitaciones y advertencias

- Modelo uncensored: carece de las salvaguardas de alineamiento habituales, por lo que puede generar contenido inapropiado, ofensivo o danino; requiere moderacion externa en produccion.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar datos, especialmente en cuantizados de baja precision (IQ1, IQ2) donde la calidad se degrada notablemente.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea limitado.
- Cuantizados extremos (IQ1_S, IQ1_M, IQ2_XXS): la propia model card los etiqueta como "for the desperate" o "mostly desperate", lo que indica perdida significativa de calidad.
- Licencia Apache 2.0: permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad legal y etica del contenido generado.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- El repositorio ocupa 697,8 GB: la descarga completa es costosa en almacenamiento y ancho de banda; conviene descargar solo el cuantizado necesario.
- Ficheros mmproj de vision en repositorio separado: para uso multimodal hay que acudir al repositorio estatico enlazado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Dial-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- Cuantizados estaticos: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Smaug-Qwen4-35B-A3B-Uncensored-Dial-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
