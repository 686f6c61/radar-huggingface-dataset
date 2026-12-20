# mradermacher/cloudmini-3.3-GGUF

## Resumen

cloudmini-3.3-GGUF es la version cuantizada en formato GGUF del modelo cloudmini-3.3, publicada por el usuario mradermacher a partir del modelo base waddie/cloudmini-3.3. Se trata de un modelo multimodal (etiqueta gemma4) orientado a conversacion y soporte de tool calling, con 7.463.013.674 parametros en los pesos completos segun los metadatos del Hub y licencia Gemma.

La ficha corresponde a una reedicion de cuantizacion: mradermacher ofrece los pesos estaticos en multiples niveles de precision (desde Q2_K hasta f16) junto con los ficheros mmproj necesarios para el componente multimodal. Esto permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados, algo inviable con los pesos originales en precision completa (15,0 GB en f16).

Su relevancia practica radica en que combina un tamano manejable (unos 7,5 mil millones de parametros), capacidades multimodales y tool calling en un unico paquete GGUF, con cuantizaciones recomendadas de 5,3-5,4 GB (Q4_K_S y Q4_K_M) que caben en GPUs de consumo de gama media-alta. La informacion disponible del modelo base es escasa: la model card de esta reedicion no documenta contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta gemma4; transformer multimodal segun tags) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | GGUF (repo de 76,4 GB con todos los ficheros); modelo base en transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base waddie/cloudmini-3.3. Las etiquetas del Hub y de la model card indican que pertenece a la familia gemma4, que es multimodal y conversacional, y que soporta tool calling. El numero de parametros de los pesos completos es 7.463.013.674, lo que situa al modelo en la categoria de aproximadamente 7,5B.

Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card de esta reedicion se limita a describir el proceso de cuantizacion: cuantizacion estatica con convert_type hf, version de cuantizacion 2, y la generacion de los ficheros GGUF y del suplemento multimodal mmproj. Se menciona ademas una variante con cuantizaciones ponderadas/imatrix publicada en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles, segun los tags conversational y language: en.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 de 0,7 GB y f16 de 1,1 GB) que aportan el soporte de entrada multimodal en llama.cpp.
- Soporte de tool calling / function calling, segun la etiqueta tool-calling de la model card.
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita; el tool calling sugiere uso en flujos con herramientas.
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).
- Modo de razonamiento o etiquetas think: no disponible.
- Vision, audio u otras modalidades: la etiqueta multimodal sugiere al menos vision, pero no se detalla en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en local en ingles: con cuantizaciones Q4_K_M (5,4 GB) el modelo puede ejecutarse en una GPU de consumo y atender conversaciones multi-turno sin depender de APIs externas, gracias a su orientacion conversational.
- Agentes con acceso a herramientas: la etiqueta tool-calling permite integrar el modelo en flujos donde debe invocar funciones (consultas a bases de datos, APIs REST, calculadoras) y encadenar varias llamadas dentro de una conversacion.
- Procesamiento de documentos con componente visual: los ficheros mmproj habilitan el uso del modelo con entradas de imagen en llama.cpp, util para extraer informacion de capturas, formularios o diagramas en pipelines locales.
- Prototipado rapido de aplicaciones de IA: el formato GGUF y el amplio rango de cuantizaciones (de 4,5 GB a 15,0 GB) permiten ajustar el equilibrio calidad/memoria segun la maquina del desarrollador, desde portatiles con Q2_K o Q3 hasta estaciones con Q8_0.
- Despliegue en entornos con requisitos de privacidad: al ser ejecutable en local con llama.cpp u Ollama, el modelo es adecuado para casos donde los datos no pueden salir de la organizacion, siempre que se respete la licencia Gemma.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion mas dos mmproj, lo que permite medir el impacto en perplejidad y calidad entre Q2_K, IQ4_XS, Q4_K_M y Q8_0 en un mismo modelo.
- Integracion en servidores compatibles con OpenAI: la etiqueta endpoints_compatible indica compatibilidad con endpoints estilo OpenAI, lo que facilita sustituir llamadas a APIs comerciales por una instancia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar cache KV ni overhead): Q2_K 4,5 GB; Q3_K_S 4,7 GB; Q3_K_M 4,9 GB; Q3_K_L 5,1 GB; IQ4_XS 5,2 GB; Q4_K_S 5,3 GB; Q4_K_M 5,4 GB; Q5_K_S 5,7 GB; Q5_K_M 5,8 GB; Q6_K 6,3 GB; Q8_0 8,1 GB; f16 15,0 GB. El componente multimodal mmproj anade 0,7 GB (Q8_0) o 1,1 GB (f16).
- GPU recomendadas: no hay datos especificos del autor; por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070), Q6_K y Q8_0 requieren 10-12 GB (RTX 3080, RTX 4070 Ti, RTX 4080), y f16 requiere 16 GB o mas (RTX 4090, A100, H100). Las cuantizaciones Q2_K y Q3 pueden ejecutarse en GPUs de 6 GB o en CPU con RAM suficiente.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en funcion de la VRAM disponible; f16 queda fuera de la mayoria de GPUs de consumo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de mmproj para multimodal), Ollama, servidores compatibles con endpoints OpenAI (segun la etiqueta endpoints_compatible), y cualquier runtime que consuma GGUF. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. La siguiente tabla recoge unicamente los datos verificables de esta ficha frente a la ausencia de informacion de los modelos comparables:

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| cloudmini-3.3-GGUF | 7.463.013.674 | no disponible | gemma | GGUF | no disponible |
| Modelo comparable 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelo comparable 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos suficientes para establecer una comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado principalmente en ingles, es previsible un sesgo linguistico hacia el ingles.
- Riesgo de alucinacion: no cuantificado; como cualquier modelo generativo de ~7,5B, puede producir contenido incorrecto, especialmente en tareas de razonamiento o datos factuales.
- Limitaciones de contexto o idioma: el unico idioma declarado es el ingles (en); no se documenta la longitud de contexto, por lo que no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Restricciones de licencia: la licencia es gemma, que impone condiciones de uso (politica de uso aceptable y obligaciones de atribucion) que deben revisarse antes de un uso comercial.
- Caveats para produccion: la model card de esta reedicion no documenta el entrenamiento, la arquitectura ni evaluaciones del modelo base; las cuantizaciones Q2_K y Q3_K_M se marcan como de menor calidad, y f16 se describe como "overkill" (15,0 GB). El repo completo ocupa 76,4 GB, por lo que conviene descargar solo los ficheros necesarios.
- El componente multimodal requiere descargar y cargar el fichero mmproj correspondiente; sin el, el modelo funciona solo como modelo de texto.
- No se han publicado resultados de benchmarks que permitan validar la calidad del modelo antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/cloudmini-3.3-GGUF
- Modelo base: https://huggingface.co/waddie/cloudmini-3.3
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/cloudmini-3.3-i1-GGUF
- Pagina de descarga con vista general: https://hf.tst.eu/model#cloudmini-3.3-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
