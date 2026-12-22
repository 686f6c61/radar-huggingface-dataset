# Carangueijo-Labs/Carangas-2B-GGUF

## Resumen

Carangas-2B-GGUF es la distribucion cuantizada en formato GGUF del modelo base Carangas-2B, desarrollado por Carangueijo-Labs. Se trata de un modelo de lenguaje de aproximadamente 1.880 millones de parametros (1.881.825.088 segun los metadatos del Hub) orientado a generacion conversacional en portugues de Brasil (pt-BR) e ingles, con licencia Apache-2.0.

El modelo base se entrena mediante una tecnica que el autor denomina "Dual-Teacher + surgical 4-layer Weight-Space Programming", un enfoque de destilacion o programacion en el espacio de pesos sobre cuatro capas concretas. Esta version GGUF esta pensada para ejecucion local con llama.cpp y ecosistemas compatibles, e incluye una cuantizacion Q4_K_M generada con una matriz de importancia (imatrix) especifica para portugues de Brasil sobre 80 fragmentos de texto.

Su relevancia radica en ofrecer un modelo pequeno, de licencia permisiva y con foco explicito en portugues brasileiro, ejecutable en hardware de consumo. No obstante, el repositorio no presenta descargas ni likes en el momento de la consulta y la informacion publica disponible es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, sin detalle confirmado) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (1285,2 MB) y Q8_0 (2012,0 MB) |
| Idiomas soportados | portugues (pt, pt-BR) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card indica que el modelo base Carangas-2B emplea un esquema de "Dual-Teacher + surgical 4-layer Weight-Space Programming". Se trata, por la descripcion, de un procedimiento de destilacion desde dos modelos profesores combinado con una modificacion quirurgica del espacio de pesos limitada a cuatro capas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

La version GGUF no introduce cambios arquitectonicos: es una conversion y cuantizacion del modelo base. La cuantizacion Q4_K_M se genero con una imatrix calibrada sobre 80 fragmentos en portugues de Brasil, lo que busca preservar mejor el rendimiento en ese idioma tras la perdida de precision de 4 bits. La variante Q8_0 es una cuantizacion de 8 bits sin imatrix especifica. El autor advierte explicitamente que las puntuaciones en BF16 del modelo base no representan el rendimiento del modelo cuantizado a 4 bits.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles (etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones en el marco de un asistente de chat.
- Ejecucion local mediante llama.cpp y herramientas compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portugues de Brasil: el modelo puede ejecutarse con `llama-cli -cnv` en un equipo de escritorio y mantener conversaciones en pt-BR, aprovechando la cuantizacion Q4_K_M calibrada con imatrix en ese idioma.
- Prototipado de chatbots en entornos sin GPU dedicada: con 1,28 GB en Q4_K_M, cabe en memoria RAM de un portatil y permite iterar sobre prompts y flujos conversacionales sin infraestructura en la nube.
- Aplicaciones de privacidad en el borde: al ejecutarse integramente en local, es adecuado para procesar texto en portugues que no debe salir del dispositivo del usuario.
- Generacion de texto en pipelines de bajo coste: su tamano reducido permite desplegarlo en contenedores pequenos o en CPU para tareas de redaccion y resumen en pt-BR.
- Base para ajuste fino o evaluacion academica: la licencia Apache-2.0 y el formato GGUF facilitan experimentar con tecnicas de cuantizacion y comparar Q4_K_M frente a Q8_0 en tareas en portugues.
- Integracion en herramientas de linea de comandos y agentes simples: mediante llama.cpp puede envolverse en scripts para tareas de generacion de texto por lotes en portugues e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del modelo base para ver los benchmarks en BF16 y advierte de que esos resultados no reflejan el rendimiento de la version cuantizada a 4 bits.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,3 GB para Q4_K_M y 2,0 GB para Q8_0, mas el overhead de la ventana de contexto y del runtime.
- GPU recomendadas: no hay recomendaciones publicadas; por tamano, cualquier GPU consumer con 2-4 GB de VRAM libre es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (por ejemplo, series RTX 30/40 de gama de entrada) y tambien en CPU.
- Opciones de despliegue: llama.cpp (soporte nativo, con ejemplo `llama-cli -hf`), y por el formato GGUF, potencialmente Ollama y otros runtimes compatibles con llama.cpp; no se documentan instrucciones para vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Carangas-2B-GGUF | ~1,88 B | no disponible | pt, en | Apache-2.0 | GGUF |
| Gemma 2 2B | ~2,6 B | no disponible en esta ficha | multilingue | Gemma Terms | safetensors, GGUF |
| Qwen2.5 1.5B | ~1,5 B | no disponible en esta ficha | multilingue | Apache-2.0 | safetensors, GGUF |
| Llama 3.2 1B | ~1,2 B | no disponible en esta ficha | multilingue | Llama Community License | safetensors, GGUF |

La comparativa se limita a parametros, licencia y formato porque no hay datos de benchmarks ni de contexto para Carangas-2B-GGUF. Su diferenciador declarado es el enfoque en portugues de Brasil con imatrix especifica; el resto de modelos citados son alternativas de tamano similar ampliamente distribuidas, con datos de rendimiento publicos que no se incluyen aqui por no formar parte de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar orientado a pt-BR, cabe esperar un sesgo hacia ese idioma y variante.
- Riesgo de alucinacion: no cuantificado; como modelo de 1,88 B, la fiabilidad factua es limitada.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada; el soporte multilingue se limita a portugues e ingles.
- Licencia: Apache-2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de cambios.
- Caveat importante: el autor advierte que los benchmarks en BF16 del modelo base no representan el rendimiento de la cuantizacion a 4 bits; la calidad en Q4_K_M puede degradarse respecto al modelo original.
- Madurez del proyecto: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la documentacion publica es escasa, lo que limita la validacion independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Carangueijo-Labs/Carangas-2B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
