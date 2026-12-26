# Convergent-ch/Endas-2.5-Small-Think

## Resumen

Endas 2.5 Small Think es un sistema multiagente ("Army of Models") desarrollado por Convergent, un laboratorio independiente con sede en Suiza. No es un modelo con pesos propios: se trata de un orquestador (`endas.py`) que ejecuta un equipo de modelos existentes a traves de Ollama, donde un "divisor de entrada" en modo thinking —Qwen3.5-4B sin ajuste— descompone cada peticion en tareas etiquetadas (`CALC`, `SOLVE`, `CODE`, `TEXT`) y las reparte entre especialistas de codigo, matematicas y redaccion de respuestas.

El sistema suma aproximadamente 6,3B de parametros contando cada peso una sola vez: Qwen3.5-4B (4B) como planificador, Quasar 3.0 2B (2B) para programacion y problemas verbales, Quasar 3.2-Math-8.1M (8,1M) con verificacion mediante calculadora y Endas 2.5 Mini Writer (246M) para verbalizar resultados calculados. Su relevancia radica en la tesis de que una orquestacion barata con modelos pequenos y verificadores deterministas (calculadora, runner de Python, runner de tests) mejora la fiabilidad aritmetica sin entrenar un modelo grande nuevo.

El punto diferenciador frente a Endas 2.5 Mini es que el divisor piensa primero y, para peticiones de conocimiento y charla, sus propias notas constituyen la respuesta final, reservando el escritor pequeno solo para transformar resultados computados y codigo en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer unico: sistema multiagente orquestado (orquestador `endas.py` sobre Ollama con planificacion en modo thinking) |
| Parametros totales | Aproximadamente 6,3B (cada peso contado una vez: 4B + 2B + 8,1M + 246M) |
| Parametros activos | No aplica (no es MoE; se ejecutan modelos separados por tarea) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende de los modelos miembros servidos por Ollama; el repositorio no incluye pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (todos los componentes: Qwen3.5-4B tambien es Apache-2.0) |
| Formato de pesos | No aplica: el repositorio contiene `endas.py`, no pesos; los miembros se cargan via Ollama (Modelfile / formatos nativos de Ollama) |

## Arquitectura y entrenamiento

El sistema no entrena un modelo nuevo. El divisor es Qwen3.5-4B original, guiado unicamente por un prompt de planificacion, sin fine-tuning. Su flujo replica el de Endas 2.5 Mini con dos cambios: el divisor opera en modo thinking antes de emitir las lineas de plan, y para peticiones de conocimiento o charla se usa directamente el texto generado por el divisor en lugar de pasar siempre por el escritor.

Los especialistas son modelos publicados por el propio laboratorio: Quasar 3.0 2B para programacion y problemas verbales, Quasar 3.2-Math-8.1M para aritmetica (comprobada con una calculadora) y Endas 2.5 Mini Writer (246M) para redaccion de resultados. Ademas, el pipeline incorpora un ejecutor de Python y un ejecutor de tests como verificadores deterministas. La ejecucion de codigo usa `python -I -S` en una carpeta temporal con limite de 10 segundos, lista blanca de modulos matematicos y bloqueo de acceso a ficheros, procesos y red; el autor aclara explicitamente que es una precaucion y no un sandbox.

## Capacidades

- Planificacion descompuesta en tareas etiquetadas (`CALC`, `SOLVE`, `CODE`, `TEXT`) con modo thinking activado en el divisor.
- Razonamiento aritmetico con verificacion por calculadora: productos grandes, sumas, porcentajes y parentesis.
- Problemas matematicos verbales (estilo GSM8K).
- Generacion de codigo con ejecucion real contra tests (estilo HumanEval).
- Respuestas de conocimiento y conversacion generadas directamente por las notas del divisor.
- Redaccion de resultados calculados y de codigo mediante un escritor dedicado de 246M.
- Orquestacion multi-paso de agentes mediante el script `endas.py` y perfiles (`ENDAS_PROFILE=small`).
- Trazas de ejecucion (`--trace`) para inspeccionar el reparto de tareas.
- No dispone de capacidades de vision, audio ni tool calling generico fuera de las herramientas internas (calculadora, runner de Python, runner de tests).
- Soporte multilingue limitado: ingles primero.

## Casos de uso

- Asistencia matematica verificable: el divisor planifica, Quasar Math resuelve y una calculadora comprueba el resultado, lo que reduce errores aritmeticos en porcentajes, sumas y productos grandes (96/100 en la suite de aritmetica del autor).
- Resolucion de problemas verbales de matematicas: adecuado para tutoria o generacion de ejercicios en ingles, con 78/100 en los problemas 100-199 de GSM8K.
- Generacion y comprobacion de codigo: el planificador delega en Quasar 3.0 2B y el runner de tests valida la salida, con 68/100 en las 100 primeras tareas de HumanEval.
- Despliegue local con Ollama en equipos modestos: el sistema completo cabe en una RTX 3060 Ti (4-23 s por respuesta corta), por lo que sirve para entornos sin GPU de centro de datos.
- Experimentacion en investigacion sobre orquestacion multiagente: el script y las trazas permiten evaluar como un divisor de 4B en modo thinking reparte tareas entre especialistas pequenos.
- Automatizacion de calculos en flujos controlados: combinacion de peticiones de texto y computo (por ejemplo "que es el 15% de 840 y por que el cielo es azul"), aunque las peticiones mixtas no siempre se resuelven por completo.
- Base para demos educativas de verificacion determinista: uso de calculadora y tests como capa de comprobacion sobremodelos pequenos.

## Benchmarks y rendimiento

| Test | Endas 2.5 Small Think | Endas 2.5 Mini | Quasar 3.0 2B solo | 2B en modo thinking |
|---|---:|---:|---:|---:|
| Aritmetica: 100 problemas generados (productos grandes, sumas, porcentajes, parentesis) | 96/100 | 96/100 | 53/100 | - |
| GSM8K, problemas de test 100-199 | 78/100 | 77/100 | 73/100 | 68/100 |
| HumanEval, primeras 100 tareas (codigo ejecutado contra tests) | 68/100 | 66/100 | 64/100 | - |
| Planes: 206 peticiones retenidas, mismos tipos de tarea en el mismo orden | 190/206 | 195/206 | - | - |

Notas del autor: solo la diferencia en aritmetica es claramente significativa; con 100 problemas, diferencias de 2-5 puntos entran en ruido. Qwen3.5-4B solo no se midio en estas suites. La comprobacion de planes usa las etiquetas de los datos de entrenamiento de Mini, formato con el que el divisor de Small Think nunca fue entrenado, lo que explica su puntuacion ligeramente inferior. El cambio que permite al divisor responder preguntas de conocimiento directamente se introdujo despues del test de chat y no esta medido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El autor ejecuta el sistema en una RTX 3060 Ti (8 GB de VRAM) con Ollama, lo que implica que los cuatro miembros caben en 8 GB con cuantizacion por defecto de Ollama.
- GPU recomendadas: la unica referencia del autor es una RTX 3060 Ti; no se publican datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun la referencia del autor (RTX 3060 Ti).
- Opciones de despliegue: Ollama obligatorio para los miembros (`ollama pull qwen3.5:4b`, `ollama create` con Modelfile para Quasar-3.0-2B, Quasar-3.2-Math-8.1M y Endas-2.5-Mini-Writer) y `endas.py` como orquestador. No se mencionan vLLM, llama.cpp, TGI ni Ollama en modo servidor.
- Latencia: 4-23 segundos por respuesta corta en una RTX 3060 Ti, penalizada por el modo thinking del divisor. Throughput no disponible.
- Nota de acceso: Endas 2.5 Mini Writer requiere solicitud de acceso ("access on request"), lo que condiciona el despliegue completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Endas 2.5 Small Think | ~6,3B agregados (4B + 2B + 8,1M + 246M) | No disponible | Orquestacion multiagente con divisor thinking y verificadores | Apache-2.0 | Repositorio publico con `endas.py`; writer bajo solicitud |
| Endas 2.5 Mini (mismo laboratorio) | ~3,06B agregados | No disponible | Orquestacion con divisor Quasar 3.2 Max ajustado | Apache-2.0 | Publico; 195/206 en planes frente a 190/206 de Small Think |
| Endas 2.5 Medium Coder (mismo laboratorio) | ~15B agregados | No disponible | Orquestacion orientada a codigo con divisor Qwen3.5-9B | Apache-2.0 | Publico |
| Quasar 3.0 2B | 2B | No disponible | Modelo unico para programacion y problemas verbales | Apache-2.0 | Publico; 53/100 en aritmetica frente a 96/100 de Small Think |

No se dispone de comparaciones con familias generalistas de tamano similar (por ejemplo modelos densos de 4B a 7B) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Apache-2.0 cubre el repositorio y los pesos de Qwen3.5-4B, pero Endas 2.5 Mini Writer se distribuye bajo solicitud de acceso; el sistema completo depende de ese componente externo.
- El repositorio no contiene pesos propios: cualquier uso requiere descargar y reconstruir cuatro modelos con Ollama mediante Modelfiles, lo que complica la reproducibilidad y el versionado.
- Latencia alta para respuestas cortas (4-23 s en RTX 3060 Ti) debida al modo thinking del divisor.
- Las peticiones mixtas (computo mas conocimiento) no siempre se resuelven completas.
- Idioma: ingles primero; no hay datos de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion en conocimiento y charla: las respuestas de esas categorias provienen directamente de las notas del divisor de 4B sin verificador, a diferencia de los resultados numericos.
- El runner de Python es una precaucion, no un sandbox: el autor advierte de que solo se ejecuten peticiones de confianza.
- Las metricas publicadas se basan en muestras pequenas (100 problemas, 206 peticiones) y el propio autor reconoce que las diferencias de 2-5 puntos estan dentro del ruido.
- No hay mediciones de Qwen3.5-4B solo en las suites, por lo que no se puede aislar la contribucion de la orquestacion.
- El test de chat tras el cambio de respuesta directa del divisor no esta medido.
- Sin datos publicados de longitud de contexto, cuantizaciones, sesgos, throughput ni uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Endas-2.5-Small-Think
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/endas-2-5-small-think
- Catalogo de modelos de Convergent: https://convergent-web.vercel.app/models
- Sobre el laboratorio: https://convergent-web.vercel.app/about
- Quasar 3.0 2B: https://huggingface.co/Convergent-ch/Quasar-3.0-2B
- Quasar 3.2-Math-8.1M: https://huggingface.co/Convergent-ch/Quasar-3.2-Math-8.1M
- Endas 2.5 Mini Writer: https://huggingface.co/Convergent-ch/Endas-2.5-Mini-Writer
- Endas 2.5 Mini: https://huggingface.co/Convergent-ch/Endas-2.5-Mini
- Endas 2.5 Medium Coder: https://huggingface.co/Convergent-ch/Endas-2.5-Medium-Coder
