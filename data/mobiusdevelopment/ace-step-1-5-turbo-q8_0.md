# MobiusDevelopment/ACE-Step-1.5-Turbo-Q8_0

## Resumen

ACE-Step 1.5 Turbo Q8_0 es un paquete de cuantizacion en formato GGUF del modelo de generacion de musica ACE-Step 1.5, publicado por MobiusDevelopment. El bundle agrupa cuatro componentes: el modelo de musica principal (`acestep-v15-turbo-Q8_0.gguf`), un planificador de estructura de cancion y letras (`acestep-5Hz-lm-1.7B-Q8_0.gguf`), un codificador de texto (`Qwen3-Embedding-0.6B-Q8_0.gguf`) y un decodificador de audio (`vae-BF16.gguf`).

El modelo resuelve la generacion de musica a partir de texto: se describe una cancion y se obtiene audio estereo a 48 kHz con duracion configurable entre 10 segundos y 10 minutos, con o sin voces. La inferencia se realiza en 8 pasos, lo que reduce el coste computacional frente a modelos de difusion de decenas de pasos.

Su relevancia practica radica en que permite ejecutar text-to-music en local mediante `acestep.cpp` con un requisito de almacenamiento de aproximadamente 6 GB, y bajo licencia MIT, lo que facilita su integracion en productos y pipelines propios. Los pesos completos del modelo base suman 1.854.243.840 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de generacion de musica con decodificador VAE y planificador basado en LM) |
| Parametros totales | 1.854.243.840 (pesos del modelo base, metadatos del Hub) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (modelo de musica, planificador y text encoder); BF16 (decodificador VAE) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (conversion de Serveurperso) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo de musica principal. El paquete se compone de cuatro piezas con roles diferenciados: el modelo de musica turbo de 8 pasos, un planificador de 1.7B (`acestep-5Hz-lm-1.7B`) que genera la estructura de la cancion y las letras, un codificador de texto basado en Qwen3-Embedding-0.6B y un decodificador VAE en BF16 que produce el audio final.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable es el reparto modular del pipeline y la inferencia en 8 pasos del modelo turbo, que permite generar pistas de hasta 10 minutos a 48 kHz en estereo.

## Capacidades

- Generacion de musica a partir de texto (text-to-music) con audio estereo a 48 kHz.
- Duracion configurable entre 10 segundos y 10 minutos.
- Generacion con voces o instrumental (mediante `"lyrics": "[Instrumental]"`).
- Generacion de letras y estructura de cancion por parte del planificador integrado.
- Aceptacion de letras proporcionadas por el usuario.
- Control de la descripcion estilistica mediante el campo `caption` de la peticion.
- Inferencia en 8 pasos con el modelo turbo.
- Ejecucion local mediante `acestep.cpp`.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento o vision: no disponible.

## Casos de uso

- Generacion de musica de fondo para videojuegos: el modelo produce pistas instrumentales de hasta 10 minutos a 48 kHz que pueden integrarse como bandas sonoras adaptables en funcion de la duracion necesaria.
- Produccion musical asistida en local: con un bundle de aproximadamente 6 GB y `acestep.cpp`, un estudio puede generar borradores de canciones con voces o instrumentales sin depender de servicios en la nube.
- Creacion de jingles y cortinillas publicitarias: la duracion configurable desde 10 segundos permite ajustar la pieza exactamente a la longitud del anuncio, con estilos descritos en el campo `caption`.
- Generacion de letras y estructura de cancion: el planificador integrado de 1.7B puede redactar la estructura y las letras a partir de una descripcion, acelerando el proceso creativo.
- Prototipado rapido de ideas musicales: la inferencia en 8 pasos reduce el tiempo por iteracion, lo que permite explorar varias versiones de un tema en pocos minutos.
- Contenido para redes sociales y podcasts: la generacion de audio estereo a 48 kHz cubre los requisitos de calidad de plataformas de audio y video, y la licencia MIT permite su uso comercial.
- Investigacion en generacion de audio: el codigo abierto y los pesos GGUF facilitan experimentos reproducibles con el pipeline completo (planificador, text encoder, modelo y VAE).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 6 GB para el bundle completo de archivos GGUF (el repositorio del Hub ocupa 215.0 GB, pero el uso indicado en la model card es de unos 6 GB).
- VRAM estimada para inferencia: no disponible de forma explicita; con pesos Q8_0 y un total de 1.854.243.840 parametros, el modelo de musica y el planificador caben previsiblemente en GPUs de consumo con 8-12 GB, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: `acestep.cpp` (flujo documentado con `ace-lm` y `ace-synth`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que el modelo turbo funciona en 8 pasos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo ni sobre la composicion de sus datos de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en generacion musical, el riesgo se traduce en letras o estructuras incoherentes con la descripcion.
- Idiomas soportados: no disponibles; no se puede garantizar la calidad de letras en castellano.
- Longitud de contexto: no disponible, lo que impide valorar el limite de descripciones o letras extensas.
- El repositorio del Hub ocupa 215.0 GB, muy por encima de los aproximadamente 6 GB que la model card indica como necesarios en uso; conviene descargar solo los archivos del bundle.
- El modelo base es ACE-Step/Ace-Step1.5 y la conversion GGUF es de Serveurperso; la licencia MIT se atribuye a ACE Studio y StepFun (modelos) y a Serveurperso (conversion).
- El pipeline requiere dos pasos (`ace-lm` y `ace-synth`) y un archivo de peticion JSON; no es un uso directo de un unico comando.
- No se documentan requisitos de VRAM ni rendimiento medido, por lo que el dimensionamiento en produccion debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/MobiusDevelopment/ACE-Step-1.5-Turbo-Q8_0
- Modelo base: https://huggingface.co/ACE-Step/Ace-Step1.5
- Repositorio de la conversion GGUF: https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- Runtime acestep.cpp: https://github.com/ServeurpersoCom/acestep.cpp
