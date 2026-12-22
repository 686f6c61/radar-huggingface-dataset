# MikCil/Minerva-350M-base-v1.0-GGUF

## Resumen

Minerva-350M-base-v1.0-GGUF es una conversión a formato GGUF del modelo base Minerva-350M-base-v1.0, desarrollado originalmente por Sapienza NLP (Universidad de Roma La Sapienza) y convertido por el usuario MikCil. Se trata de un modelo de lenguaje de tipo base con 351.573.120 parámetros, orientado a la generación de texto en italiano e inglés, que no ha sido ajustado para seguir instrucciones ni para mantener conversaciones.

El modelo original emplea una arquitectura transformer de pequeño tamaño (350M), pensada para tareas de continuación de texto y como base para ajuste fino posterior. La conversión a GGUF permite su ejecución eficiente en CPU y GPU mediante llama.cpp, lo que reduce la barrera de entrada para experimentación local con modelos en italiano.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) para el ecosistema italiano, con una cuantización Q8_0 que preserva prácticamente intacta la calidad del modelo original (ratio de perplejidad de 1.0013 en italiano y 1.0008 en inglés frente a F16). El repositorio ocupa 0,4 GB y contiene un único archivo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 351.573.120 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | Italiano (it), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde safetensors bf16 del modelo original) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original mas alla de tratarse de un transformer de 350M de parametros. La model card indica que el modelo fue desarrollado por Sapienza NLP y que se distribuye como modelo base, es decir, entrenado para continuacion de texto sin ajuste posterior para instrucciones o chat. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp (commit `5e6424e`), directamente a Q8_0 desde los safetensors bf16 originales. El autor de la conversion verifico la equivalencia del tokenizador con el de Hugging Face en un conjunto de prueba que incluye acentos, espacios repetidos, codigo y emojis, y comprobo que la conversion F16 reproduce token a token la salida de transformers en fp32 con decodificacion greedy. La calidad de la cuantizacion Q8_0 se midio con `llama-perplexity` sobre fragmentos de 1024 tokens de Wikipedia: ratio de perplejidad de 1.0013 en italiano y 1.0008 en ingles, con KLD medio de 0.0010 y 0.0009 respectivamente, y coincidencia del token top en el 97.8% (italiano) y 98.2% (ingles) de los casos.

## Capacidades

- Generacion y continuacion de texto en italiano e ingles.
- Modelo base: no esta ajustado para seguir instrucciones ni para mantener conversaciones de chat.
- Capacidad de procesar codigo y texto con acentos, espacios repetidos y emojis (verificado en el tokenizador).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues limitadas a italiano e ingles segun los metadatos del modelo.

## Casos de uso

- Continuacion de texto en italiano: el modelo puede completar frases y parrafos en italiano de forma coherente, util para generar borradores o aumentar datos textuales en ese idioma.
- Ajuste fino para tareas especificas en italiano: al ser un modelo base de 350M con licencia Apache 2.0, es adecuado como punto de partida para fine-tuning en clasificacion, resumen o generacion de dominio en italiano.
- Experimentacion local en CPU: gracias a la cuantizacion Q8_0 (357 MiB) y a llama.cpp, puede ejecutarse en equipos sin GPU para pruebas de concepto y prototipado.
- Generacion de texto en ingles como tarea secundaria: el modelo soporta ingles y puede usarse para continuacion de texto en ese idioma con calidad razonable para su tamano.
- Investigacion academica sobre modelos pequenos en lenguas romances: el modelo y su conversion GGUF sirven como referencia reproducible para estudiar el impacto de la cuantizacion en modelos de 350M.
- Integracion en pipelines de generacion aumentada con modelos ligeros: puede emplearse como componente de continuacion de texto en aplicaciones donde el presupuesto de computo es muy reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la evaluacion de la cuantizacion Q8_0 frente a F16 mediante `llama-perplexity`:

| Texto | Ratio PPL Q8_0 | KLD medio | Mismo token top |
|---|---|---|---|
| Italiano | 1.0013 | 0.0010 | 97.8% |
| Ingles | 1.0008 | 0.0009 | 98.2% |

El autor de la conversion indica que Q4_K_M pierde entre un 1.5% y un 1.7% de perplejidad y Q4_0 entre un 8.5% y un 9%, por lo que Q8_0 es la opcion recomendada para este tamano de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.36 GB para Q8_0 (357 MiB de pesos), mas el overhead de contexto y el runtime de llama.cpp.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) puede ejecutar el modelo con holgura; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: llama.cpp (via `llama-completion` o `llama-cli`), y cualquier runtime compatible con GGUF (Ollama, entre otros). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Minerva-350M-base-v1.0-GGUF (este) | 351.573.120 | No disponible | it, en | Apache 2.0 | GGUF |
| sapienzanlp/Minerva-350M-base-v1.0 (original) | 351.573.120 | No disponible | it, en | Apache 2.0 | safetensors |
| Alternativas de ~350M en italiano | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa disponible es con el modelo original en safetensors, del que esta conversion deriva y del que conserva parametros, idiomas y licencia. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; su uso en chat requeriria ajuste fino o tecnicas de prompting especificas de continuacion.
- Tamano reducido (350M): la calidad de generacion y la coherencia en textos largos seran limitadas en comparacion con modelos de mayor escala.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido factualmente incorrecto; el riesgo es mayor por su tamano y por no estar alineado.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero el entrenamiento en datos web implica sesgos potenciales no evaluados.
- Cobertura idiomatica limitada a italiano e ingles; no se garantiza un rendimiento adecuado en otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base no esta ajustado para tareas de produccion sin fine-tuning previo.
- La cuantizacion Q8_0 es la unica publicada; no hay variantes mas agresivas en este repositorio, aunque el autor advierte que Q4 degrada notablemente la calidad en un modelo de este tamano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MikCil/Minerva-350M-base-v1.0-GGUF
- Modelo original: https://huggingface.co/sapienzanlp/Minerva-350M-base-v1.0
- Sapienza NLP: https://nlp.uniroma1.it
- llama.cpp: https://github.com/ggml-org/llama.cpp
