# MobiusDevelopment/ACE-Step-1.5-XL-Turbo-Q8_0

## Resumen

ACE-Step 1.5 XL Turbo Q8_0 es un paquete de cuantizacion en formato GGUF del modelo de generacion de musica texto-a-audio ACE-Step 1.5, empaquetado por MobiusDevelopment para su uso con el motor de inferencia `acestep.cpp`. El paquete agrupa cuatro componentes: el modelo musical principal (cuantizado a Q8_0), un planificador basado en un modelo de lenguaje de 4B que genera estructura de cancion y letras, un codificador de texto Qwen3-Embedding-0.6B y un decodificador de audio VAE en BF16. El resultado es audio estereo a 48 kHz de entre 10 segundos y 10 minutos de duracion, con o sin voces.

El modelo base es ACE-Step 1.5, desarrollado por ACE Studio y StepFun, y esta ficha corresponde a un reempaquetado de archivos ya cuantizados por Serveurperso (sin modificaciones en los ficheros, segun la model card). La relevancia de esta variante radica en que unifica en un solo directorio todos los artefactos necesarios para ejecutar la generacion musical completa desde linea de comandos, con un tamano total de aproximadamente 11 GB en disco y licencia MIT, lo que facilita el despliegue local en equipos con GPU de consumo.

Los metadatos del Hub indican 4.189.554.176 parametros en los pesos completos y un tamano de repositorio de 215,0 GB, dato que probablemente refleja el conjunto completo de artefactos del repositorio y no unicamente el paquete Q8_0 descrito en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion musical texto-a-audio; incluye planificador LM, codificador de texto y decodificador VAE) |
| Parametros totales | 4.189.554.176 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo musical, planificador y codificador de texto); BF16 (decodificador VAE) |
| Idiomas soportados | no disponible (la generacion de letras depende del planificador, sin detalle de idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo musical principal ni los datos de entrenamiento (numero de tokens, composicion del dataset o uso de RLHF/DPO). La model card describe el paquete como un conjunto de cuatro artefactos: `acestep-v15-xl-turbo-Q8_0.gguf` (modelo musical, configurado para 8 pasos de inferencia), `acestep-5Hz-lm-4B-Q8_0.gguf` (planificador que escribe la estructura de la cancion y las letras), `Qwen3-Embedding-0.6B-Q8_0.gguf` (codificador de texto) y `vae-BF16.gguf` (decodificador de audio).

El sufijo "Turbo" y la indicacion de "8 steps" en la model card sugieren un esquema de generacion acelerado por destilacion o muestreo reducido, pero no se proporciona detalle tecnico sobre el metodo. Tampoco se especifica si el modelo musical emplea un transformer de difusion, un modelo autorregresivo de audio o una arquitectura hibrida.

## Capacidades

- Generacion de musica texto-a-audio a partir de una descripcion textual ("caption").
- Generacion de audio estereo a 48 kHz.
- Duraciones configurables entre 10 segundos y 10 minutos.
- Generacion con voces o instrumental (mediante `"lyrics": "[Instrumental]"` o letras propias).
- Planificacion automatica de estructura de cancion y letras mediante el planificador LM de 4B.
- Codificacion de texto con Qwen3-Embedding-0.6B para condicionar la generacion.
- Ejecucion local mediante el motor `acestep.cpp` con interfaz de linea de comandos.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Prototipado musical rapido: un compositor puede describir un estilo ("Upbeat pop rock with driving guitars and catchy hooks") y obtener en segundos un borrador de 60 segundos en estereo a 48 kHz, util para explorar ideas antes de producir.
- Generacion de fondos musicales para video: el rango de 10 segundos a 10 minutos y la opcion instrumental permiten crear pistas de fondo ajustadas a la duracion de piezas audiovisuales sin depender de bibliotecas con licencias restrictivas.
- Creacion de jingles y sintonia para podcast: con letras propias y duraciones cortas, el modelo puede generar cabeceras musicales personalizadas de forma local.
- Investigacion en generacion de audio: al ser un paquete GGUF ejecutable con `acestep.cpp`, sirve como banco de pruebas reproducible para estudiar cuantizacion Q8_0 frente a BF16 en modelos de musica.
- Educacion musical y demostraciones: la instalacion autocontenida de ~11 GB permite montar talleres o demos en equipos con GPU de consumo sin servicios en la nube.
- Generacion de variaciones instrumentales: fijando `"lyrics": "[Instrumental]"` y variando el caption se pueden producir multiples versiones de una misma idea musical para seleccion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11 GB en disco segun la model card; la VRAM necesaria para inferencia no se detalla, pero con pesos Q8_0 y un planificador de 4B es razonable esperar un requisito en torno a 10-12 GB, cifra no confirmada por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encaja en GPU de consumo con 12-16 GB de VRAM o superiores (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en GPU de datacenter (A100, H100), aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: `acestep.cpp` (https://github.com/ServeurpersoCom/acestep.cpp) mediante los comandos `ace-lm` y `ace-synth`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que el modelo musical funciona en 8 pasos, pero no publica tiempos de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 XL Turbo Q8_0 (esta ficha) | 4.189.554.176 (pesos completos) | no disponible | no disponible | MIT | GGUF en Hugging Face |
| ACE-Step 1.5 (base, ACE-Music/Ace-Step1.5) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Serveurperso/ACE-Step-1.5-GGUF (origen de los ficheros) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a la relacion de origen entre el paquete y sus modelos fuente.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de calidad musical o de letras.
- Riesgo de alucinacion en las letras generadas por el planificador LM: no hay datos sobre fidelidad al caption ni sobre contenido inapropiado.
- La longitud de contexto y los idiomas soportados no estan disponibles; no se puede garantizar el soporte de letras en castellano u otros idiomas.
- Licencia MIT: permite uso comercial, pero el autor no publica terminos adicionales sobre los modelos base de ACE Studio y StepFun; conviene verificar las condiciones de los modelos originales antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-31, por lo que no existe validacion comunitaria del paquete.
- El tamano del repositorio (215,0 GB) es muy superior a los ~11 GB del paquete descrito, lo que puede indicar artefactos adicionales no documentados en la model card.
- El modelo depende de `acestep.cpp` como unico motor documentado; no hay soporte confirmado en otros runtimes de GGUF.
- La cuantizacion Q8_0 puede introducir perdida de calidad frente a BF16; no se publican comparativas.

## Enlaces

- Hugging Face: https://huggingface.co/MobiusDevelopment/ACE-Step-1.5-XL-Turbo-Q8_0
- Modelo base: https://huggingface.co/ACE-Music/Ace-Step1.5
- Repositorio de los GGUF originales: https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- Motor de inferencia acestep.cpp: https://github.com/ServeurpersoCom/acestep.cpp
