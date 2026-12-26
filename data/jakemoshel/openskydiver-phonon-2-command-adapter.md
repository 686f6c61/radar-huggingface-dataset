# jakemoshel/openskydiver-phonon-2-command-adapter

## Resumen

OpenSkyDiver Phonon-2 command speech adapter es un conjunto de pesos de decodificador en formato MLX publicado por el usuario jakemoshel que adapta el modelo de reconocimiento automatico del habla Fermion Research Phonon-2 a comandos de escritorio en ingles y nombres de aplicaciones. No es un modelo completo: se trata de un adaptador residual de rango 8 que se superpone a 196 posiciones del vocabulario en la salida conjunta (joint) de un decodificador de tipo transducer, manteniendo congelado el modelo base para todas las caracteristicas acusticas, el estado de prediccion y las duraciones.

El adaptador se distribuye por separado de los pesos base y se evalua actualmente fuera de la aplicacion OpenSkyDiver. Su relevancia es acotada: es un experimento de personalizacion de bajo coste (un residuo pequeno sobre un ASR ya entrenado) orientado a Apple Silicon mediante MLX, con mejoras preliminares y muy modestas en la transcripcion de comandos sinteticos.

La informacion disponible es escasa en cuanto a especificaciones del modelo base: no se publican numero de parametros, longitud de contexto ni detalles de arquitectura mas alla de que se trata de un sistema transducer con salida conjunta y modelo de prediccion con duraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual de rango 8 sobre la salida conjunta (joint) de un modelo ASR tipo transducer (base Phonon-2) |
| Parametros totales | No disponible (solo se indica un residuo de rango 8 sobre 196 posiciones de vocabulario) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de audio a 16 kHz; no se especifica ventana) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | MLX (libreria mlx; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El adaptador anade un residuo de rango 8 a 196 posiciones del vocabulario en la salida conjunta de un transducer. El modelo base Phonon-2 permanece congelado y se encarga de las caracteristicas acusticas, el estado de prediccion y las duraciones; el adaptador solo modifica la distribucion de decodificacion en esas posiciones concretas. Segun los creditos del autor, la arquitectura del modelo base procede de Fermion Research y del trabajo Parakeet TDT de NVIDIA.

El entrenamiento uso 620 clips sinteticos de cinco voces de KittenTTS con licencia Apache, y una sexta voz aporto 124 clips de validacion. El corpus mezcla nombres de aplicaciones, peticiones de escritorio y habla ordinaria. Se optimizo el residuo con MLX mediante alineamiento forward-backward de transducer durante tres epocas, y la escala de servicio se selecciono sobre la voz de validacion. No se empleo ni subio grabacion de voz de usuarios reales. No se documentan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Reconocimiento automatico del habla en ingles para comandos de escritorio (por ejemplo, nombres de aplicaciones y peticiones de sistema).
- Transcripcion de habla ordinaria con el mismo decodificador base.
- Decodificacion tipo transducer con modelado de duraciones y estado de prediccion heredados de Phonon-2.
- Inferencia local en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento.
- No se documenta multilingue: solo ingles.

## Casos de uso

- Dictado de comandos de escritorio en local: el adaptador mejora de forma marginal la transcripcion de nombres de aplicaciones y peticiones de sistema en ingles, por lo que encaja en asistentes de voz locales en macOS que necesitan reconocer ordenes cortas sin enviar audio a la nube.
- Evaluacion de tecnicas de personalizacion de ASR: sirve como referencia reproducible de adaptacion de bajo coste (residuo de rango 8) sobre un transducer congelado, util para investigar ajuste de vocabulario sin reentrenar el modelo completo.
- Pruebas de pipelines MLX en Apple Silicon: al estar construido sobre MLX, permite validar flujos de descarga, verificacion de hash de pesos base y ejecucion local con `mlx-audio` en equipos con chip de Apple.
- Prototipado de interfaces por voz para control de aplicaciones: puede integrarse como capa de transcripcion previa a un enrutador de acciones, siempre que se valide con microfono real y entornos variados.
- Comparativa de adaptadores y evaluacion de metricas: los scripts de reproduccion incluidos permiten medir exactitud y errores por palabra frente a Phonon-2 sin adaptador sobre clips sinteticos.
- Investigacion en reconocimiento de vocabulario cerrado: el adaptador ajusta solo 196 posiciones de vocabulario, lo que resulta util para estudiar sesgo hacia dominios concretos sin cambiar el modelo acustico.

## Benchmarks y rendimiento

| Conjunto de clips sinteticos retenidos | Phonon-2 base | Adaptador entrenado |
|---|---:|---:|
| Comandos de ordenador, coincidencias exactas | 119 / 128 | 120 / 128 |
| Comandos de ordenador, errores por palabra | 15 / 580 | 14 / 580 |
| Comandos de aplicaciones, coincidencias exactas | 64 / 96 | 64 / 96 |
| Comandos de aplicaciones, errores por palabra | 89 / 264 | 85 / 264 |
| Habla ordinaria, coincidencias exactas en ambos conjuntos | 62 / 72 | 62 / 72 |

Las coincidencias exactas ignoran mayusculas, puntuacion y espaciado; los errores por palabra usan tokens sin distinguir mayusculas y conservan limites de palabra. La comparacion empleo voces de macOS ausentes en el entrenamiento y mide transcripcion, no exito de la accion de escritorio. El propio autor califica las ganancias como preliminares.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon con MLX; el autor lo probo con Python 3.12, `fermion-research 0.2.22`, `mlx 0.33.0` y `mlx-audio 0.6.12`.
- VRAM o memoria unificada estimada: no disponible; el repositorio del adaptador ocupa 0.0 GB y el modelo base debe descargarse aparte.
- GPUs recomendadas: no disponible; no se documenta soporte para A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no disponible; el objetivo declarado es Apple Silicon.
- Opciones de despliegue: ejecucion local con los scripts incluidos (`python app_adapter.py command.wav`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito de integridad: el cargador verifica el hash de los pesos locales del modelo base Phonon-2 (revision `3e6ab3a81d73b4d424ff34cc72535deb606378ef`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en esta tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkyDiver Phonon-2 command adapter | No disponible (residuo rango 8) | No disponible | 120/128 exactas en comandos de ordenador; 64/96 en aplicaciones | CC BY 4.0 | Hugging Face, peso MLX |
| FermionResearch Phonon-2 (base) | No disponible | No disponible | 119/128 exactas en comandos de ordenador; 64/96 en aplicaciones | No disponible en la informacion | Hugging Face |
| Otros adaptadores o ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las mejoras medidas son marginales y el autor las califica de preliminares: una coincidencia exacta mas en comandos de ordenador y cuatro errores por palabra menos en comandos de aplicaciones.
- La evaluacion se hizo con voces sinteticas de macOS (KittenTTS) ausentes en entrenamiento; no se han probado grabaciones de microfono real, entornos ruidosos ni dictado general.
- Solo soporta ingles; no hay datos de otros idiomas.
- No hay informacion sobre sesgos, riesgo de alucinacion acustica ni robustez ante acentos, ruido o solapamiento de habla.
- La metrica mide transcripcion, no si la accion de escritorio se ejecuta correctamente.
- El adaptador es un experimento evaluado fuera de la aplicacion OpenSkyDiver; no esta declarado como listo para produccion.
- Los pesos base deben descargarse por separado y coincidir con la revision verificada por hash; un desajuste impide la carga.
- La licencia del adaptador es CC BY 4.0, que exige atribucion; las condiciones del modelo base deben consultarse en su repositorio.
- No hay informacion de cuantizacion ni de requisitos de memoria, lo que dificulta planificar despliegues fuera de Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakemoshel/openskydiver-phonon-2-command-adapter
- Modelo base Phonon-2: https://huggingface.co/FermionResearch/Phonon-2
- Revision concreta del modelo base: https://huggingface.co/FermionResearch/Phonon-2/tree/3e6ab3a81d73b4d424ff34cc72535deb606378ef
- Voces KittenTTS utilizadas en entrenamiento: https://huggingface.co/mlx-community/kitten-tts-nano-0.8-8bit
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
