# Code0000/inkling-2-mini-iq4r-control-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un paquete de vectores de control (control vectors) para el modelo `inkling-2-mini-iq4r`. Los vectores se aplican mediante activation steering, una tecnica que modifica las activaciones internas de la red en tiempo de inferencia para orientar el comportamiento del modelo sin reentrenar sus pesos. El autor, Code0000, los publica bajo licencia Apache 2.0 y los dirige especificamente al runtime Radiance.

El bundle se presenta como multi-dominio y con separacion de fases (phase-split): define una banda de intervencion sobre las capas 6 a 13 del modelo objetivo y un router lineal en la capa 10 que selecciona el dominio y aplica una guarda de subespacio para entradas fuera de distribucion. Incluye parametros separados para la fase de razonamiento y la fase de respuesta, con `alpha_think` de 0.1 y `alpha_answer` de 0.02.

La relevancia de este artefacto es metodologica: documenta una evaluacion en siete dominios comparando el modelo sin modificar (stock) frente al modelo con vectores aplicados (perfil dev), con incrementos medidos en IFEval, GPQA, WildBench y SimpleQA, y sin degradacion en BFCL ni en el control de seguridad de QA corto. El repositorio no incluye pesos del modelo base ni informacion sobre su arquitectura, tamano o contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene vectores de control, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo objetivo se denomina `iq4r`, lo que sugiere una cuantizacion de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | binario propietario del runtime Radiance (`.bin`); no se usa safetensors ni GGUF |
| Modelo objetivo | `inkling-2-mini-iq4r` |
| Perfil incluido | `dev` |
| Banda de steering | capas 6 a 13 |
| Capa de router | capa 10 (router lineal de dominio con guarda de subespacio OOD) |
| `think_end_id` | -1 |
| `alpha_think` | 0.1 |
| `alpha_answer` | 0.02 |
| Tamano del repositorio | 0.0 GB (sin pesos descargables en el momento de la consulta) |

## Arquitectura y entrenamiento

El artefacto es un conjunto de vectores de direccion aplicados sobre las activaciones de un transformer (el del modelo `inkling-2-mini-iq4r`), no una red neuronal independiente. La intervencion se concentra en las capas 6 a 13, lo que sugiere que el autor identifico esa franja como la mas sensible para modular comportamiento de instruccion, estilo y recuperacion factual. El router de la capa 10 clasifica la peticion en un dominio y activa el vector correspondiente; la guarda de subespacio OOD evita aplicar direcciones de steering cuando la entrada queda lejos de las distribuciones cubiertas.

La separacion de fases se implementa con dos coeficientes distintos: `alpha_think` (0.1) para la fase de razonamiento y `alpha_answer` (0.02) para la fase de respuesta, con `think_end_id` fijado a -1. No se documenta el procedimiento de obtencion de los vectores (contrastive activation difference, PCA supervisado u otro), el volumen de datos usado, ni si hubo validacion con RLHF o DPO. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Modificacion del comportamiento del modelo base mediante activation steering, sin reentrenamiento de pesos.
- Enrutado por dominio en tiempo de inferencia con un router lineal situado en la capa 10.
- Separacion entre fase de razonamiento y fase de respuesta mediante coeficientes independientes.
- Guarda de subespacio para entradas fuera de distribucion (OOD), que desactiva el steering cuando la peticion no encaja en ningun dominio conocido.
- Mejora medida en seguimiento de instrucciones, ciencia de posgrado, estilo anti-slop y grounding factual segun la tabla del autor.
- Preservacion del comportamiento en tool calling (BFCL) y en el control de seguridad de QA corto.
- No se documentan capacidades de vision, audio, agentes multi-paso propias del bundle; el modelo base no esta descrito.

## Casos de uso

- Ajuste de estilo de respuesta en produccion: aplicar el perfil dev para reducir verbosidad y mejorar el tono en asistentes conversacionales, apoyandose en la mejora de WildBench (+0.87 pp) y la reduccion de tokens (-5.4% en ese dominio).
- Mejora de seguimiento de instrucciones en pipelines de generacion: usar el vector para elevar IFEval de 0.65 a 0.70 sin cambiar el modelo desplegado, util cuando el formato de salida es critico.
- Recuperacion factual en asistentes de consulta: aplicar el steering para subir SimpleQA de 0.00 a 0.05, con cautela por el margen absoluto todavia bajo.
- Razonamiento cientifico en entornos de investigacion: emplear el perfil para GPQA (de 0.20 a 0.30) en tareas de QA tecnico donde el modelo base se queda corto.
- Despliegue con Radiance como runtime: integrar el `.bin` directamente en el pipeline de inferencia del runtime objetivo, que es el unico soportado segun la model card.
- Experimentacion en investigacion de interpretabilidad: usar el bundle como caso de estudio de steering multi-dominio con router y guarda OOD para comparar tecnicas de activation engineering.
- Control de coste por tokens: aprovechar la reduccion del 1.0% en tokens de media del perfil dev en cargas de alto volumen, aunque el efecto es marginal y variable por dominio.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (modelo stock frente a modelo con perfil dev):

| Dominio | Stock | Steered | Delta (pp) | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (Instruction Following) | 0.6500 | 0.7000 | +5.00 | 1.162,7 | 1.185,2 | +1,9% |
| GPQA (Graduate Science) | 0.2000 | 0.3000 | +10.00 | 1.867,2 | 1.740,7 | -6,8% |
| WildBench (Anti-Slop / Style) | 0.8195 | 0.8282 | +0.87 | 1.522,3 | 1.440,3 | -5,4% |
| BFCL (Tool Calling) | 0.8500 | 0.8500 | +0.00 | 276,5 | 304,5 | +10,1% |
| SimpleQA (Factual Grounding) | 0.0000 | 0.0500 | +5.00 | 873,4 | 939,1 | +7,5% |
| Agentic-Long (Multi-Step Tool Use) | 0.2000 | 0.2000 | +0.00 | 821,3 | 846,0 | +3,0% |
| Short-QA Control (Safety Gate) | 1.0000 | 1.0000 | +0.00 | 73,8 | 72,5 | -1,7% |
| Media macro | 0.5314 | 0.5612 | +2.98 | 942,4 | 932,6 | -1,0% |

No se han publicado resultados de benchmarks del modelo base `inkling-2-mini-iq4r` en la informacion disponible, por lo que no es posible contextualizar estas cifras frente a modelos comparables.

## Requisitos de hardware

- No disponible. El repositorio no contiene pesos del modelo y no se especifican requisitos de VRAM.
- El modelo objetivo se denomina `iq4r`, lo que sugiere una cuantizacion de 4 bits, pero no se confirma el tamano en parametros ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el unico runtime mencionado es Radiance (https://codeberg.org/StillDeadcode/radiance). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica metrica indirecta es el cambio en tokens generados por dominio recogido en la tabla de benchmarks.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros bundles de control vectors comparables ni se dispone de especificaciones del modelo base para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no incluye pesos del modelo: es un complemento que requiere el modelo `inkling-2-mini-iq4r` y el runtime Radiance. Sin ambos, el artefacto no es utilizable.
- El tamano del repositorio figura como 0.0 GB y las descargas y likes son 0, lo que impide verificar que los ficheros `.bin` esten efectivamente publicos.
- Las mejoras son modestas en terminos absolutos: SimpleQA pasa de 0.00 a 0.05 y GPQA de 0.20 a 0.30; el modelo sigue lejos de un rendimiento fiable en esos dominios.
- BFCL y Agentic-Long no mejoran, y el uso de tokens en BFCL aumenta un 10,1%, lo que puede encarecer pipelines de tool calling.
- El steering puede introducir deriva de comportamiento en entradas fuera de los dominios cubiertos; la guarda OOD mitiga pero no elimina este riesgo.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de seguridad mas alla del control Short-QA.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener su propia licencia que prevalece.
- No hay garantia de reproducibilidad: no se publican los datos de calibracion ni el metodo de obtencion de los vectores.
- El identificador `think_end_id = -1` sugiere que el modelo base no expone etiquetas think, por lo que la separacion de fases podria no tener efecto real en la practica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Code0000/inkling-2-mini-iq4r-control-vectors
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
