# mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-i1-GGUF

## Resumen

Llama-3.1-EstLLM-70B-Instruct-1126 es la adaptacion al estonio del modelo Llama 3.1 70B Instruct, desarrollada por tartuNLP (Universidad de Tartu). Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, con cuantizaciones generadas mediante imatrix ponderado para reducir el impacto de la compresion en el rendimiento.

El modelo esta disenado para tareas conversacionales y de generacion de texto en estonio, con soporte adicional de ingles y del idioma vro (voro, variedad del estonio meridional presente en los metadatos). La relevancia de esta publicacion radica en que permite ejecutar un modelo de 70.000 millones de parametros en hardware de consumo o servidores modestos, al ofrecer desde cuantizaciones de 15,4 GB hasta variantes de 58 GB.

Al derivarse de Llama 3.1, hereda el contexto de 128.000 tokens y la licencia Llama 3.1 de Meta, por lo que el uso comercial queda sujeto a los terminos de dicha licencia y no a una licencia completamente abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Llama 3.1) |
| Parametros totales | 70.553.706.496 (aprox. 70B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada para la version cuantizada; el modelo base Llama 3.1 admite 128.000 tokens |
| Tipos de cuantizacion | GGUF i1: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (tambien disponibles quants estaticos en repositorio separado) |
| Idiomas soportados | Estonio (et), voro (vro), ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (cuantizado; el modelo base en safetensors) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer denso de 70.000 millones de parametros basado en Llama 3.1 Instruct, del que hereda el diseno del modelo original de Meta. El proceso de adaptacion al estonio lo llevo a cabo tartuNLP, lo que produce una version instruct ajustada para generar respuestas conversacionales en dicha lengua. No se dispone de detalles sobre el numero de tokens de entrenamiento adicional ni sobre la composicion del dataset de ajuste fino en la informacion proporcionada.

La version aqui presentada es una cuantizacion GGUF realizada por mradermacher etiquetada como i1, esto es, cuantizacion generada usando una matriz de importancia (imatrix) ponderada. Esta tecnica permite distribuir el error de cuantizacion de forma que afecte menos a los pesos mas relevantes para la calidad de la inferencia. El autor incluye ademas el archivo imatrix para que otros usuarios puedan generar sus propias cuantizaciones, y recomienda tipos como Q4_K_M e IQ3_S segun el equilibrio deseado entre tamano y calidad.

## Capacidades

- Generacion de texto en estonio, ingles y voro, con capacidad conversacional (multi-turno).
- Razonamiento general, resolucion de problemas y matematicas (heredadas del modelo base Llama 3.1 Instruct).
- Generacion y asistencia sobre codigo, aunque no es el foco del modelo.
- Soporte de tool calling y function calling propio de Llama 3.1, si el entorno de ejecucion lo implementa (la model card no lo confirma de manera explicita).
- Posible uso como agente en flujos multi-paso por herencia de Llama 3.1, sin garantia especifica en la version cuantizada.
- Capacidad multilingue limitada a los idiomas declarados en los metadatos (et, vro, en).

## Casos de uso

- Atencion al cliente en estonio: el modelo puede gestionar conversaciones multi-turno en estonio con un contexto amplio (heredado de Llama 3.1), adecuado para chatbots que deben mantener el hilo de una incidencia.
- Asistentes internos para administracion publica estonia: ideas de redaccion, resumenes y clasificacion de textos en estonio con coste controlado al ejecutarse sobre hardware propio en una cuantizacion Q4_K_M.
- Procesamiento de documentacion en lenguas baltas: resumenes, extraccion de entidades y generacion de borradores en un idioma de baja sorpresa como el estonio, donde los modelos generalistas suelen rendir peor.
- Despliegue on-premise con GPU limitada: usar la variante IQ3_S o Q4_K_S (31-40 GB) en una RTX 4090 con 24 GB mas memoria del sistema o en un servidor con 48 GB de VRAM para evitar enviar datos a la nube.
- Investigacion sobre lengua estonia: evaluacion de la calidad de cuantizaciones imatrix en un modelo de 70B adaptado, con acceso al archivo imatrix para experimentacion propia.
- Traduccion asistida y post-edicion entre estonio e ingles: generar traducciones o borradores en un flujo de trabajo en el que un traductor humano revisa la salida, aprovechando el buen rendimiento en estonio.
- Generacion de contenido educativo o divulgativo en voro: aunque el soporte es menor por la baja disponibilidad de datos, el modelo puede producir borradores para comunidades que usan esta variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano del archivo GGUF): IQ1_S ~15,4 GB; IQ2_M ~24,2 GB; Q3_K_M ~34,4 GB; IQ3_S ~31,0 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_M ~50,0 GB; Q6_K ~58,0 GB. A la hora de ejecutar hay que sumar espacio para el KV cache, que crece con la longitud de contexto; en contextos largos puede requerir decenas de GB adicionales.
- GPU recomendadas: para Q4_K_M en un contexto moderado se necesita una GPU con al menos ~48 GB (A6000, L40S, A100 80GB, H100). Para IQ2_M o IQ3_S puede encajar en una RTX 4090 de 24 GB si se usa offload parcial a RAM.
- Cabe en consumer GPU: las variantes IQ1/IQ2 de 15 a 24 GB pueden ejecutarse en una RTX 4090 (24 GB) con offload parcial; las cuantizaciones superiores no caben en una GPU consumer habitual.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, vLLM o TGI si el formato lo permite tras conversion. Los quants son compatibles con endpoints habituales de speaks de API compatibles con GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada; dependera de la GPU, longitud de contexto y cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-EstLLM-70B-Instruct-1126 (base, tartuNLP) | 70B | 128k (heredado de Llama 3.1) | et, vro, en | llama3.1 | Hugging Face (safetensors) |
| Llama-3.1-70B-Instruct (Meta) | 70B | 128k | Multilingue (principalmente ingles) | llama3.1 | Hugging Face |
| Llama-3.1-EstLLM-70B-Instruct-1126-GGUF (quants estaticos de mradermacher) | 70B | 128k | et, vro, en | llama3.1 | Hugging Face |
| Esta version i1-GGUF (mradermacher) | 70B | No disponible | et, vro, en | llama3.1 | Hugging Face |

La diferencia principal entre esta version y los quants estaticos (repositorio -GGUF) es el uso de imatrix ponderada, con lo que se espera mejor calidad en tamanos reducidos (IQ3_S, Q4_K_M, etc.). Frente al modelo base de Meta, la adaptacion de tartuNLP esta especializada en estonio y es la opcion natural para tareas en ese idioma.

## Limitaciones y advertencias

- El modelo es una adaptacion de Llama 3.1, por lo que puede arrastrar sesgos del modelo original, sesgos de genero, culturales o de idioma.
- Riesgo de alucinacion: como cualquier LLM, puede producir informacion incorrecta, especialmente en idiomas de bajos recursos como el voro o en contextos muy tecnicos.
- Soporte limitado de idiomas: solo estonio, voro e ingles. Un uso en castellano u otros idiomas degradara la calidad.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos de Meta (aceptacion, atribucion y restricciones de usuarios), no es una licencia abierta tipo Apache o MIT.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan de forma notable la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La ficha de la version cuantizada no documenta benchmarks propios, por lo que el rendimiento real en tareas concretas debe validarse antes de llevar a produccion.
- El repositorio ocupa 753,2 GB en total; descargar evidentemente solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-i1-GGUF
- Modelo base (tartuNLP): https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-Instruct-1126
- Quants estaticos de mradermacher: https://huggingface.co/mradermacher/Llama-3.1-EstLLM-70B-Instruct-1126-GGUF
- Pagina de conveniencia de mradermacher: https://hf.tst.eu/model#Llama-3.1-EstLLM-70B-Instruct-1126-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
