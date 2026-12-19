# eppingt/Valrico-2B-v1-GGUF

## Resumen

Valrico-2B-v1-GGUF es el paquete de cuantizaciones GGUF curadas por Timothy Epping (usuario `eppingt` en Hugging Face) del modelo Valrico-2B-v1, un modelo multimodal derivado de `google/gemma-4-E2B-it` y publicado bajo licencia Apache 2.0. El modelo base combina una arquitectura de tipo Gemma 4 con aproximadamente 5,10 mil millones de parametros totales y unos 2,3 mil millones de parametros activos efectivos para texto, lo que lo situa en la categoria de modelos ligeros con capacidad multimodal (texto e imagen).

Este repositorio no contiene pesos en precision completa, sino un conjunto de ficheros GGUF optimizados para `llama.cpp` y sus derivados (LM Studio, Ollama), con cuantizaciones de 4, 5, 6 y 8 bits calibradas mediante una matriz de importancia (imatrix) multidominio que cubre texto, matematicas, codigo y turnos de decision estructurada. Ademas se distribuye un proyector multimodal `mmproj` en F16 que habilita las entradas de vision.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de unos 5B parametros totales en hardware de consumo (desde 3,29 GB en la cuantizacion IQ4_XS), con soporte de contexto de hasta 16.384 tokens segun los ejemplos de despliegue de la model card. El autor indica que existe una version posterior, Valrico-2B-v2-GGUF, con mejor calibracion de probabilidades, prediccion selectiva y capacidad de abstencion, que sustituye a esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Gemma 4 (familia `gemma4`), multimodal texto + vision |
| Parametros totales | 4.628.569.635 segun metadatos del Hub; la model card indica 5,10B totales |
| Parametros activos | Aproximadamente 2,3B activos efectivos para texto (segun model card) |
| Longitud de contexto | Hasta 16.384 tokens en los ejemplos de despliegue (`-c 16384`); no se especifica el maximo nativo |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K (con imatrix) y Q8_0 (sin imatrix); proyector multimodal en F16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el repositorio base `eppingt/Valrico-2B-v1`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4, segun las etiquetas del repositorio (`gemma4`, `multimodal`) y la referencia explicita a `google/gemma-4-E2B-it` en la seccion de licencia. La nomenclatura "E2B" y la relacion entre parametros totales (en torno a 5,10B) y parametros activos efectivos (unos 2,3B) sugieren un diseno de tipo mezcla de expertos o de parametros condicionalmente activados, aunque la model card no detalla el mecanismo exacto de activacion ni el numero de expertos.

Las cuantizaciones IQ4_XS, Q4_K_M, Q5_K_M y Q6_K se han generado con una matriz de importancia multidominio que cubre texto, matematicas, codigo y turnos de decision estructurada; Q8_0 se ofrece sin compresion imatrix como referencia de alta fidelidad. El repositorio incluye un proyector multimodal `mmproj-Valrico-2B-v1-F16.gguf` de 0,99 GB que se empareja con cualquiera de las cuantizaciones para habilitar entradas de imagen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo base publica benchmarks propios de "Decision Index", pero no se incluyen resultados numericos en el repositorio GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de turnos multi-turno.
- Procesamiento de entradas multimodales (texto e imagen) mediante el proyector `mmproj` en F16, compatible con `llama.cpp` y LM Studio.
- Modo de razonamiento conmutable (thinking toggle) heredado de Gemma 4, segun la model card.
- Razonamiento y resolucion de problemas en dominios cubiertos por la imatrix: matematicas, codigo y decisiones estructuradas.
- Capacidad de decision estructurada y turnos de decision, segun la descripcion de la matriz de importancia.
- Compatibilidad con endpoints estandar de `llama.cpp` (`llama-server`, `llama-cli`) y con LM Studio y Ollama.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso ni de audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en un portatil con GPU de consumo usando Q4_K_M (3,42 GB) y gestionar conversaciones multi-turno con hasta 16.384 tokens de contexto, lo que permite mantener historiales largos sin salir del equipo.
- Analisis de imagenes en local: combinando Q4_K_M con el proyector `mmproj` F16 (0,99 GB) se pueden describir capturas, extraer texto de imagenes o responder preguntas sobre documentos escaneados en un flujo completamente offline mediante `llama-server`.
- Clasificacion y decision estructurada: las cuantizaciones con imatrix cubren turnos de decision estructurada, por lo que el modelo es adecuado para tareas de enrutamiento, etiquetado o seleccion entre opciones predefinidas en pipelines internos.
- Asistencia de codigo en entornos con recursos limitados: con Q5_K_M (3,62 GB) se obtiene una cuantizacion de alta precision para autocompletado, explicacion de fragmentos y generacion de scripts en estaciones de trabajo sin GPU dedicada de gama alta.
- Prototipado rapido con LM Studio: la model card indica que LM Studio empareja automaticamente el proyector multimodal y expone el toggle de razonamiento, lo que facilita evaluar el modelo antes de integrarlo en produccion.
- Despliegue en servidor ligero: `llama-server` con `-fa on -ngl 99 -ctk q8_0 -ctv q8_0 -c 16384` permite exponer una API compatible con OpenAI en una unica GPU de consumo para aplicaciones internas de bajo trafico.
- Evaluacion de calibracion y abstencion: al ser la version v1 con benchmarks publicos de Decision Index en el repositorio base, sirve como linea base para comparar con la version v2, que anade prediccion selectiva y abstencion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el repositorio base `eppingt/Valrico-2B-v1` publica benchmarks de Decision Index, pero no se incluyen cifras en este repositorio GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,3 GB con IQ4_XS, 3,4 GB con Q4_K_M, 3,6 GB con Q5_K_M, 3,8 GB con Q6_K y 5,0 GB con Q8_0, a los que hay que sumar 1,0 GB del proyector `mmproj` F16 si se usan entradas de imagen y el espacio de la cache KV (los ejemplos usan cuantizacion q8_0 para K y V con contexto de 16.384 tokens).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para texto, y 8-10 GB para multimodal con contexto largo; encajan GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, asi como A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de GPU con 6 GB o mas de VRAM usando cuantizaciones de 4 bits; con Q8_0 y multimodal conviene disponer de 8 GB o mas.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), LM Studio, Ollama mediante `hf.co/eppingt/Valrico-2B-v1-GGUF:Q4_K_M`, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de despliegue: la model card advierte que el cargador GGUF de Ollama tiene soporte limitado para ficheros `mmproj` separados de Gemma 4; para vision recomienda LM Studio o `llama.cpp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valrico-2B-v1-GGUF | 4,63B totales / ~2,3B activos | Hasta 16.384 tokens en ejemplos | Si (texto + imagen via mmproj) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E2B-it | No disponible en la informacion | No disponible | Si (modelo de origen) | Terminos de Gemma (no verificados en esta ficha) | Pesos en Hugging Face |
| Valrico-2B-v2-GGUF | No disponible | No disponible | No disponible | Apache 2.0 (segun referencia del autor) | GGUF en Hugging Face |

La comparativa con alternativas de la misma categoria (modelos ligeros multimodales de 2-5B) no esta disponible en la informacion proporcionada, salvo la referencia al modelo de origen Gemma 4 y a la version v2 del propio Valrico.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Gemma 4 y entrenarse principalmente en ingles, es previsible un sesgo hacia contenido angloparlante.
- Riesgo de alucinacion: no se aportan metricas de calibracion en esta release; la propia model card indica que la version v2 mejora la calibracion de probabilidades y la abstencion, lo que sugiere que v1 tiene margen de mejora en este aspecto.
- Limitaciones de idioma: el modelo solo declara soporte de ingles (`en`); no se garantiza un rendimiento fiable en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de `google/gemma-4-E2B-it` conviene revisar los terminos del modelo de origen antes de un despliegue comercial.
- Caveat de cuantizacion: las cuantizaciones de 4 bits (IQ4_XS, Q4_K_M) introducen perdida de precision; para tareas sensibles se recomienda Q6_K o Q8_0.
- Caveat de despliegue: Ollama presenta soporte limitado para el proyector multimodal separado de Gemma 4; en ese caso la vision puede fallar y es necesario usar LM Studio o `llama.cpp`.
- Version obsoleta: el autor marca explicitamente esta release como sustituida por Valrico-2B-v2-GGUF.
- Contexto: los 16.384 tokens aparecen en los ejemplos de despliegue, no como maximo nativo confirmado; contextos mayores podrian degradar la calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF
- Modelo base en precision completa: https://huggingface.co/eppingt/Valrico-2B-v1
- Version posterior recomendada: https://huggingface.co/eppingt/Valrico-2B-v2-GGUF
- Modelo de origen: https://huggingface.co/google/gemma-4-E2B-it
- Fichero IQ4_XS: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF/resolve/main/Valrico-2B-v1-IQ4_XS.gguf
- Fichero Q4_K_M: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF/resolve/main/Valrico-2B-v1-Q4_K_M.gguf
- Fichero Q5_K_M: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF/resolve/main/Valrico-2B-v1-Q5_K_M.gguf
- Fichero Q6_K: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF/resolve/main/Valrico-2B-v1-Q6_K.gguf
- Fichero Q8_0: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF/resolve/main/Valrico-2B-v1-Q8_0.gguf
- Proyector multimodal F16: https://huggingface.co/eppingt/Valrico-2B-v1-GGUF/resolve/main/mmproj-Valrico-2B-v1-F16.gguf
