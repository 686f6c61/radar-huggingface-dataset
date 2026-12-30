# anerjy/Swift-Qwen4-35B-A3B-Heretic-Dynamic-IQ3_S-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Dynamic-IQ3_S-GGUF es una cuantizacion GGUF de 3 a 4 bits del modelo Swift-Qwen4-35B-A3B, en su variante "Heretic" (una edicion sin censura del Qwen4-35B-A3B). Lo publica el usuario anerjy en Hugging Face y esta pensado para ejecutarse en Mac con Apple Silicon, con un objetivo de 16 GB de memoria unificada o 24 GB en adelante. El modelo base declarado es OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, con referencias adicionales a las cuantizaciones de ukisai y unsloth.

Se trata de un MoE (mixture of experts) con 35B de parametros nominales y 3B activos, lo que explica que el repo ocupe 30,5 GB pese a que los metadatos del Hub informen de 56.376.690.560 parametros de pesos completos. La variante Dynamic emplea los expertos prensados por unsloth ("Dynamic v3.5") byte a byte, y frente a la primera edicion del mismo autor reduce la distancia media KL respecto al modelo con expertos en 8 bits de 0,117 a 0,080.

Su relevancia practica es concreta: permite ejecutar un MoE multimodal (pipeline image-text-to-text) en un Mac de 16 GB mediante un motor llama.cpp modificado (Splash) con decodificacion especulativa usando un modelo borrador Dflash2, y expone una API compatible con OpenAI en `/v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4; tag `qwen4_moe` |
| Parametros totales | 35B nominales (56.376.690.560 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | 3B (segun la denominacion A3B del modelo) |
| Longitud de contexto | Hasta ~128.000 tokens para PDFs; configurable a 32.768 con `SWIFTDYN_CONTEXT` |
| Tipos de cuantizacion | IQ3_S dinamica (3 a 4 bits por peso; 3,85 bits/peso en expertos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF en dos partes (00001-of-00002 de 19,0 GB y 00002-of-00002 de 11,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos: 35B parametros totales con 3B activos por token. La cuantizacion aplica IQ3_S dinamica, con expertos a 3,85 bits por peso, y reutiliza los tensores de expertos prensados por unsloth ("Dynamic v3.5") sin modificarlos. La edicion "Heretic" procede de la version sin censura del modelo base, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La innovacion destacable de esta ficha no esta en el entrenamiento sino en el empaquetado: un motor llama.cpp modificado (Splash 1.9.2 con cambios del autor) que descarga los expertos que no caben en memoria bajo demanda desde disco, con cifras medidas de 76 MB por token leidos de disco con el motor limitado a 10.400 MiB y de 16 MB con 17.100 MiB. Ademas se usa un modelo borrador (RadixArk/Qwen4-35B-A3B-Dflash2) para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento activable o desactivable ("thinking on or off").
- Procesamiento multimodal de imagenes y PDFs (pipeline image-text-to-text): con PDFs de 4 paginas o menos, cada pagina entra como texto y como imagen; en documentos mas largos, las paginas con texto entran como texto y las escaneadas como imagen.
- Razonamiento sobre formulas y figuras cuando se fuerza el modo imagen (`SWIFTDYN_PDF=pictures`).
- Ventana de contexto amplia: hasta unos 128.000 tokens en PDFs, y ajustable a 32.768 tokens.
- Servidor compatible con la API de OpenAI bajo `/v1`, con interfaz web en `http://127.0.0.1:18192`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de PDFs tecnicos en local: el modelo acepta hasta ~128.000 tokens por documento y decide automaticamente si cada pagina va como texto o como imagen, lo que permite extraer informacion de informes mixtos (texto y escaneos) sin salir del Mac.
- Revision de documentos con formulas y figuras: arrancando con `SWIFTDYN_PDF=pictures`, todas las paginas entran como imagen, algo util para papers, manuales de ingenieria y documentacion con expresiones matematicas.
- Asistente conversacional privado en escritorio: el script de arranque ejecuta el motor en un entorno aislado sin conexiones salientes, sin acceso a carpetas personales y con escritura limitada a su propia carpeta y a una cache de macOS, lo que encaja en escenarios con requisitos de confidencialidad.
- Prototipado de aplicaciones con API OpenAI-compatible: el servidor expone `/v1` en `localhost`, de modo que se puede apuntar un cliente existente al endpoint local para sustituir llamadas a la nube en desarrollo.
- Integracion en oMLX: el modelo se instala en oMLX 0.8.9 o superior mediante `for_omlx.sh` y aparece en su lista de modelos, util para quien ya gestiona sus modelos locales desde esa interfaz.
- Evaluacion de cuantizaciones agresivas: la ficha documenta metricas de fidelidad frente al modelo con expertos en 8 bits (KL media 0,080, 89,5% de coincidencia en el primer token), lo que sirve como referencia metodologica para comparar cuantizaciones de 3 a 4 bits.
- Experimentacion con modelos sin censura en investigacion: la variante Heretic elimina las restricciones de rechazo del modelo original, interesante para estudios de seguridad y alineamiento, siempre con las cautelas legales correspondientes.
- Monitorizacion de rendimiento de inferencia local: `report.sh` lanza dos preguntas fijas y devuelve numeros, util para medir el impacto de la memoria disponible y del trafico de disco por token.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparativa entre la primera edicion y esta edicion Dynamic):

| Metrica | Primera edicion | Esta edicion |
|---|---:|---:|
| Distancia al modelo con expertos en 8 bits (KL media) | 0,117 | 0,080 |
| Un token de cada cien se desvia mas de | 1,32 | 0,89 |
| Misma primera eleccion de siguiente token que el modelo de 8 bits | 87,4% | 89,5% |
| Respuestas correctas a 300 preguntas | 292 | 291 |
| Lectura de disco por token, motor limitado a 10.400 MiB | 76 MB | 90 MB |
| Lectura de disco por token, motor limitado a 17.100 MiB | 16 MB | 22 MB |
| Bits por peso en los expertos | 3,44 | 3,85 |
| Primer archivo del modelo | 17,3 GB | 19,0 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor senala que las 300 preguntas no distinguen ambas ediciones y que no conoce ninguna tarea en la que esta responda mejor.

## Requisitos de hardware

- VRAM/memoria unificada: pensado para Apple Silicon con 16 GB o 24 GB en adelante. El script de arranque reserva al motor 10.400 MiB con 16 GB (11.000 a 11.500 si hay poco abierto) y, con mas memoria, lo disponible menos 2.300 MiB, con un maximo de 22.500 MiB, punto en el que todos los expertos caben en memoria. En un Mac de 24 GB, macOS 26 recomienda 18.186 MiB para la parte grafica, lo que deja como maximo 17.162 MiB al motor.
- GPU recomendadas: Apple silicon con macOS 26.4 o posterior. No se mencionan GPUs NVIDIA o AMD para esta ficha; el autor remite a otros programas para el GGUF, sin detallarlos.
- Espacio en disco: 45 GB libres (32 GB si la primera edicion ya esta instalada en el mismo disco, porque los archivos comunes se clonan).
- Impacto en rendimiento segun memoria: con 16 GB, esta edicion lee entre un 18% y un 26% mas de disco por palabra generada que la primera edicion, por lo que escribe mas despacio (magnitud sin medir); con 24 GB o mas, la mayoria de los expertos permanece en memoria y la diferencia con el modelo original es menor.
- Opciones de despliegue: script `setup.sh` con motor Splash 1.9.2 modificado (M1 y M2) y API OpenAI en `/v1`; soporte en oMLX 0.8.9 o superior; GGUF en dos partes compatible con otras aplicaciones (no detalladas).
- Latencia y throughput: no disponibles; el autor indica que no ha medido la ralentizacion con 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Dynamic-IQ3_S-GGUF | 35B totales / 3B activos | IQ3_S dinamica, GGUF en 2 partes | Hasta ~128k | apache-2.0 | Expertos de unsloth Dynamic v3.5; KL 0,080 |
| Swift-Qwen4-35B-A3B-Heretic-IQ3_S-GGUF (primera edicion) | 35B / 3B activos | IQ3_S, GGUF | Hasta ~128k | apache-2.0 | 3,44 bits/peso; KL 0,117; menos lectura de disco con 16 GB |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B activos | no disponible (modelo base sin cuantizar) | no disponible | no disponible | Referencia de fidelidad del autor |
| Qwen4-35B-A3B-GGUF de unsloth | 35B / 3B activos | GGUF, cuantizacion "Dynamic v3.5" | no disponible | no disponible | Origen de los tensores de expertos usados aqui |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B / 3B activos | GGUF | no disponible | no disponible | Cuantizacion alternativa del mismo modelo base |

## Limitaciones y advertencias

- Sesgos y alucinacion: al ser una edicion "Heretic" sin censura, el modelo puede producir contenido que los modelos alineados rechazan; no hay evaluaciones publicadas de seguridad ni de sesgo. Riesgo de alucinacion no cuantificado.
- Idioma: la model card no declara idiomas soportados; no se puede asumir un rendimiento fiable en castellano sin evaluarlo.
- Rendimiento en 16 GB: esta edicion lee 18% a 26% mas datos de disco por token que la primera edicion, y el autor no ha medido cuanto mas lento escribe. Con 16 GB recomienda la primera edicion si la velocidad importa.
- Acoplamiento al ecosistema de despliegue: el flujo documentado depende de Apple silicon, macOS 26.4 o posterior, el motor Splash modificado y el modelo borrador Dflash2. El uso en otros motores GGUF se menciona pero no se detalla.
- Memoria: en Macs de 24 GB el motor queda limitado a 17.162 MiB como maximo por la recomendacion de macOS 26. Si se ejecuta oMLX a la vez, este consume unos 0,5 GB adicionales y no debe lanzarse `start.sh` en paralelo.
- Licencia: apache-2.0 declarada para la cuantizacion, pero no se especifica la licencia del modelo base sin censura ni de la cuantizacion original de unsloth, lo que debe verificarse antes de un uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, y fecha de creacion 2026-12-29; no hay comunidad ni soporte contrastado.
- Longitud de contexto: la cifra de 128.000 tokens se refiere al tratamiento de PDFs, no a un limite de contexto del modelo cuantizado, que no se documenta de forma independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/anerjy/Swift-Qwen4-35B-A3B-Heretic-Dynamic-IQ3_S-GGUF
- Primera edicion citada: https://huggingface.co/anerjy/Swift-Qwen4-35B-A3B-Heretic-IQ3_S-GGUF
- Cuantizaciones de unsloth (origen de los expertos): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo borrador Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Splash (M1 y M2): https://github.com/paperniuk/splash
- oMLX: https://github.com/jundot/omlx/releases
- Script de instalacion: https://huggingface.co/anerjy/Swift-Qwen4-35B-A3B-Heretic-Dynamic-IQ3_S-GGUF/resolve/main/setup.sh
- Script de instalacion para oMLX: https://huggingface.co/anerjy/Swift-Qwen4-35B-A3B-Heretic-Dynamic-IQ3_S-GGUF/resolve/main/for_omlx.sh
