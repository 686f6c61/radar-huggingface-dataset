# Databeeg/Beegy-Bilge-9B-Instruct-GGUF-Q8_0

## Resumen

Beegy-Bilge-9B-Instruct-GGUF-Q8_0 es la version cuantizada en 8 bits (formato Q8_0) del modelo instructivo Beegy-Bilge-9B-Instruct-BF16, desarrollado por Databeeg sobre el modelo base turco Bilge-9B-base de TUBITAK BILGEM. Se trata de un modelo de generacion de texto orientado a conversacion, seguimiento de instrucciones, tool calling y salida estructurada, con foco en turco (tr) e ingles (en).

El modelo resuelve el problema de disponer de un LLM de aproximadamente 9.000 millones de parametros con buen rendimiento en turco, un idioma con menor cobertura en modelos generalistas. El ajuste se realizo mediante QLoRA y SFT sobre el modelo base, lo que produce una mejora notable en tareas de conocimiento y razonamiento respecto al base: 71,84 % de media macro frente al 59,29 % del Bilge-9B-base en los cuatro benchmarks turcos publicados.

La relevancia de esta variante concreta radica en que GGUF Q8_0 permite ejecutar el modelo con llama.cpp y entornos compatibles (Ollama, LM Studio, etc.) con una perdida de precision minima frente a BF16 (71,84 % frente a 71,91 % de media macro) y un tamaño de repositorio de 9,6 GB, facilitando el despliegue local sin GPU de datacenter. La longitud de contexto y la arquitectura detallada no se indican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Bilge-9B-base; tipo de transformer no especificado) |
| Parametros totales | No disponible (el recuento aparece sin verificar; el autor no infiere tamaño desde el conteo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits); existe version BF16 del modelo base |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (etiqueta "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible. El modelo deriva de Bilge-9B-base, de TUBITAK BILGEM, y la variante instructiva se obtuvo mediante QLoRA y SFT (ajuste supervisado) segun las etiquetas de la model card. Se mencionan datos sinteticos (tag "synthetic-data") y un proceso de instruccion orientado a chat, function calling y salida estructurada en JSON.

La cuantizacion Q8_0 se genero a partir de los pesos BF16 del modelo Beegy-Bilge-9B-Instruct-BF16. En la evaluacion publicada, los pesos GGUF se cargaron y midieron en el mismo servidor que el modelo BF16; el autor advierte de que con llama.cpp los resultados pueden variar ligeramente. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en turco e ingles (pipeline text-generation, caracter conversational).
- Seguimiento de instrucciones (instruction-following) y chat multi-turno.
- Tool calling y function calling.
- Salida estructurada en JSON (structured-output).
- Capacidades orientadas a agentes (tag "agent") y razonamiento multi-paso.
- Conocimiento y razonamiento en ciencias (ARC-Challenge-TR), matematicas de primaria (GSM8K-TR), continuacion de texto (HellaSwag-TR) y conocimiento practico cotidiano (PIQA-TR).
- No se indican capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada en turco: el modelo puede gestionar conversaciones multi-turno en turco con salida controlada; la longitud de contexto no esta disponible, por lo que habria que validar el tamaño de ventana antes de desplegarlo en produccion.
- Asistentes con tool calling: integracion en pipelines donde el modelo invoque funciones (consultas a bases de datos, APIs internas) gracias a su soporte de function calling y salida JSON.
- Generacion de salida estructurada para extraccion de datos: uso del modo JSON para convertir texto libre en objetos validables por esquema en flujos ETL o formularios.
- Educacion y tutoria en turco: resolucion de problemas de matematicas y ciencias con un 66,79 % en GSM8K-TR y 72,61 % en ARC-Challenge-TR, adecuado para asistencia de estudio con revision humana.
- Agentes automatizados de varios pasos: el tag "agent" y el soporte de tool calling permiten construir flujos encadenados (buscar, calcular, responder) en entornos turco-parlantes.
- Despliegue local en estaciones de trabajo: al estar en GGUF Q8_0, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU de datacenter, util para prototipos y entornos con requisitos de privacidad.
- Traduccion y generacion bilingue turco-ingles: el soporte de ambos idiomas permite tareas de redaccion y adaptacion entre lenguas.

## Benchmarks y rendimiento

Resultados publicados en la model card (media macro sobre cuatro pruebas turcas, 5.883 preguntas en total; temperatura 0, sin ejemplos, cada pregunta como mensaje de usuario independiente):

| Test | Preguntas | GGUF Q8_0 | BF16 | Bilge-9B-base |
|---|---|---|---|---|
| ARC-Challenge-TR (ciencias) | 1.172 | 72,61 % | 72,87 % | 54,35 % |
| GSM8K-TR (matematicas) | 1.319 | 66,79 % | 67,10 % | 51,48 % |
| HellaSwag-TR (continuacion) | 1.554 | 72,78 % | 72,27 % | 58,40 % |
| PIQA-TR (conocimiento practico) | 1.838 | 75,19 % | 75,41 % | 72,91 % |
| Media macro | 5.883 | 71,84 % | 71,91 % | 59,29 % |

Notas del autor: en las cuatro pruebas se contaron como incorrectas 11 respuestas que no seguian el formato; la media macro es el promedio ponderado equitativo de las cuatro pruebas. Los resultados del base proceden de la model card de Bilge-9B-base y pueden usar metodologias distintas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el autor indica explicitamente que no se debe inferir el tamaño de pesos ni la VRAM a partir del recuento de parametros sin verificar. Como referencia del propio repo, el tamaño total es de 9,6 GB en Q8_0.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- ¿Cabe en GPU de consumo?: no confirmado; el formato GGUF y el tamaño de 9,6 GB sugieren viabilidad en GPUs de consumo de gama alta, pero no hay dato oficial.
- Opciones de despliegue: llama.cpp (etiqueta "llama-cpp") y entornos compatibles con GGUF; la model card menciona "endpoints_compatible". No se listan vLLM, TGI ni Ollama de forma explicita, aunque Ollama y LM Studio suelen soportar GGUF.
- Latencia y throughput: no disponibles. El autor indica que los resultados pueden variar ligeramente con llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento turco (media macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beegy-Bilge-9B-Instruct GGUF Q8_0 | No disponible (aprox. 9B por nombre) | No disponible | 71,84 % | bilge-community-1.0 | HF (repo 9,6 GB) |
| Beegy-Bilge-9B-Instruct BF16 | No disponible (aprox. 9B) | No disponible | 71,91 % | bilge-community-1.0 | HF |
| Bilge-9B-base | No disponible (aprox. 9B) | No disponible | 59,29 % | No disponible | HF (BILGEM-AI) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no hay evaluacion de factibilidad ni de tasas de alucinacion; como todo LLM de 9B, debe validarse en dominio.
- Cobertura idiomatica limitada a turco e ingles; el rendimiento en castellano no esta evaluado ni soportado oficialmente.
- Longitud de contexto desconocida: no se indica la ventana maxima, lo que limita el diseño de aplicaciones que requieran contexto largo.
- Licencia: bilge-community-1.0 (etiqueta "other"); es necesario revisar el archivo LICENSE para conocer las restricciones de uso comercial, que no se detallan en la informacion disponible.
- El recuento de parametros aparece sin verificar y el autor advierte de no inferir tamaño de pesos ni VRAM a partir de el.
- Los benchmarks se midieron en condiciones concretas (temperatura 0, sin ejemplos, preguntas independientes) y 11 respuestas fuera de formato se contaron como incorrectas; el rendimiento real puede diferir con llama.cpp.
- Los resultados del modelo base comparado provienen de otra model card y su metodologia puede no ser equivalente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente (creado el 25 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/Databeeg/Beegy-Bilge-9B-Instruct-GGUF-Q8_0
- Modelo base BF16: Databeeg/Beegy-Bilge-9B-Instruct-BF16 (referenciado en la model card)
- Bilge-9B-base (TUBITAK BILGEM): https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/HellaSwag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
