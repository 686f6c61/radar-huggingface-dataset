# mradermacher/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-GGUF

## Resumen

`mradermacher/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-GGUF` es la version cuantizada en formato GGUF de un modelo derivado de la familia Gemma 4 (variante E4B) publicado por el usuario hf92739. El modelo base ha sido modificado mediante tecnicas de "abliteracion" y el pipeline Heretic, orientadas a eliminar o atenuar los rechazos de seguridad del modelo original usando como referencia los datasets harmful/harmless de mlabonne y heretic-org. El resultado es un modelo conversacional de 7.463 millones de parametros en pesos completos que responde a instrucciones en ingles y, segun la model card, conserva capacidad multimodal mediante los ficheros mmproj.

La relevancia de esta publicacion es practica: mradermacher distribuye un abanico completo de cuantizaciones estaticas (desde Q2_K de 4,5 GB hasta f16 de 15 GB) y quantizaciones ponderadas/imatrix en un repositorio hermano, lo que permite ejecutar el modelo en GPU de consumo con llama.cpp, Ollama o servidores compatibles con GGUF. El repositorio acumula 3.133 descargas desde su creacion el 25 de diciembre de 2026, aunque no registra likes ni pipeline declarado.

Conviene subrayar que se trata de un modelo derivado y modificado, no de un lanzamiento oficial de Google: la licencia declarada es `gemma`, los idiomas registrados se limitan al ingles y los datos de arquitectura interna, contexto o entrenamiento no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4, variante E4B; modificado con tecnicas Heretic/abliteration) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (segun metadatos de la model card); no se documentan otros idiomas |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones estaticas); versiones ponderadas/imatrix en repositorio separado `mradermacher/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-i1-GGUF` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento original. Por los metadatos disponibles se sabe que deriva de `hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated`, que a su vez parte de la familia Gemma 4 en su variante E4B, con 7.463.013.674 parametros en precision completa y soporte multimodal implicito (los ficheros `mmproj` acompanan a las cuantizaciones).

El proceso de modificacion se apoya en cuatro datasets: `mlabonne/harmful_behaviors`, `mlabonne/harmless_alpaca`, `heretic-org/Semantic-Harmful` y `heretic-org/Semantic-Harmless`. La combinacion de etiquetas "heretic" y "abliterated" indica un pipeline de abliteracion por direcciones de rechazo, es decir, la identificacion y supresion de las direcciones del espacio de activaciones asociadas a respuestas de rechazo, refinada con pares de ejemplos daninos y benignos para preservar la utilidad general. No se documentan volumen de tokens, mezcla exacta de datos, uso de RLHF, DPO ni innovaciones de decodificacion.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat (la model card declara `conversational`).
- Respuesta a instrucciones sin las restricciones de rechazo habituales del modelo original, objetivo directo del proceso de abliteracion.
- Capacidad multimodal segun los ficheros `mmproj` incluidos: el repo ofrece suplementos multimodales en Q8_0 (0,7 GB) y f16 (1,1 GB) para usar con llama.cpp.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el metadato `language: en` sugiere uso principal en ingles; no se documentan otros idiomas.
- Modo de razonamiento explicito o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como objeto de estudio para medir el efecto de la abliteracion sobre las tasas de rechazo y sobre la calidad general, comparando contra el modelo base sin modificar. Es el escenario mas coherente dado que los datasets de modificacion son precisamente bancos de comportamientos daninos y benignos.
- Evaluacion de pipelines de cuantizacion: la disponibilidad de doce niveles de cuantizacion (Q2_K a f16) permite medir la degradacion de calidad y perplejidad por nivel de bits, util para equipos que calibran politicas de cuantizacion en produccion.
- Inferencia local en estaciones de trabajo sin GPU dedicada: las versiones Q4_K_S y Q4_K_M (5,3-5,4 GB) cabe en equipos con 8-16 GB de RAM y procesador moderno, usando llama.cpp con cuantizacion de cache.
- Despliegue en portatiles con GPU de consumo: Q4_K_M o Q5_K_M (5,4-5,8 GB) dejan margen en GPUs de 8 GB para contexto moderado, con latencias de decenas de tokens por segundo en tarjetas de gama media-alta.
- Experimentacion multimodal en local: los ficheros `mmproj` permiten probar entrada de imagenes con llama.cpp en un entorno controlado, adecuado para prototipos internos que no requieren garantias de alineacion.
- Generacion de datos sinteticos en entornos de red team: el modelo puede producir ejemplos etiquetables para entrenar clasificadores de contenido danino o para construir datasets de evaluacion, exige aislamiento de red y supervision humana por su naturaleza sin rechazos.
- Chat interno de asistencia tecnica sobre documentacion en ingles: en entornos donde los rechazos excesivos del modelo original interrumpen flujos de soporte, una variante abliterada reduce friccion, aunque obliga a validar las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye una grafica externa de perplejidad por tipo de cuantizacion (ikawrakow) y un enlace al analisis de Artefact2 sobre cuantizaciones GGUF, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad propias.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache KV): Q2_K ~4,5 GB; Q3_K_S ~4,7 GB; Q3_K_M ~4,9 GB; IQ4_XS ~5,2 GB; Q4_K_S ~5,3 GB; Q4_K_M ~5,4 GB; Q5_K_M ~5,8 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15 GB. Sumar entre 1 y 4 GB para cache KV segun longitud de contexto.
- Modelo multimodal: anadir 0,7 GB (mmproj Q8_0) o 1,1 GB (mmproj f16) a la cuantizacion elegida.
- GPU recomendadas: A100 40/80 GB o H100 80 GB para f16 con contexto largo; RTX 4090 (24 GB) para Q8_0 o Q6_K con contexto amplio; RTX 3080/4070 (10-12 GB) para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si. Q4_K_S y Q4_K_M entran con holgura en 8 GB; Q5_K_M/U6_K en 10-12 GB; Q8_0 en 12-16 GB.
- CPU y RAM: las cuantizaciones Q4_K_M y superiores funcionan en CPU con llama.cpp requiriendo al menos 8-16 GB de RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints al estilo OpenAI. No hay informacion sobre soporte en vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-GGUF | 7,46 B (pesos completos) | no disponible | no disponible | gemma | GGUF en repo publico, 3.133 descargas |
| hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated (modelo base) | 7,46 B | no disponible | no disponible | gemma | repo publico en Hugging Face |
| Gemma 4 E4B oficial de Google | no disponible en la informacion suministrada | no disponible | referencia no oficial | gemma | lanzamiento oficial |
| Alternativas abliteradas de otros usuarios | no disponible | no disponible | no disponible | variable | repositorios de terceros |

No se dispone de datos suficientes en la informacion proporcionada para establecer comparativas cuantitativas con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La abliteracion elimina o reduce las direcciones de rechazo, lo que aumenta la probabilidad de respuestas potencialmente perjudiciales, ofensivas o inexactas en dominios sensibles. No debe exponerse como endpoint publico sin una capa de moderacion adicional.
- El proceso de modificacion puede degradar capacidades generales (razonamiento, codigo, conocimiento), aunque la model card no reporta evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no documentados; por herencia del modelo base cabe esperar sesgos propios de datos de entrenamiento en ingles, no auditados en esta publicacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; iniciativas de abliteracion suelen aumentar la tendencia a responder con confianza en temas que el modelo base rechazaria por falta de datos.
- Idioma: los metadatos restringen el modelo al ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Licencia `gemma`: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google. Una version derivada y abliterada puede no cumplir estrictamente con clausulas de uso aceptable del modelo original; conviene revisar los terminos antes de cualquier despliegue comercial.
- Trazabilidad limitada: la model card no documenta el proceso exacto de abliteracion ni su validacion, lo que impide reproducir los cambios.
- Integridad de las cuantizaciones: los niveles Q2_K y Q3 requieren verificacion adicional por perdida de calidad esperable a baja precision; la propia model card recomienda Q4_K_S y Q4_K_M para velocidad y f16 como "overkill".
- El repositorio pesa 76,4 GB por agregar todos los ficheros; descargar el conjunto completo es innecesario si solo se va a usar una cuantizacion.

## Enlaces

- Hugging Face (repositorio principal GGUF): https://huggingface.co/mradermacher/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-GGUF
- Modelo base (fuente): https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated
- Quantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-i1-GGUF
- Pagina de conveniencia de mradermacher: https://hf.tst.eu/model#Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa que provee infraestructura: https://www.nethype.de/
