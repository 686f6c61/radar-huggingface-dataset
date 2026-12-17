# longyu1315/king-diverse-preview

## Resumen

`king-diverse-preview` es un checkpoint de generacion de musica texto-a-audio publicado por el usuario `longyu1315` sobre el modelo base ACE-Music-V1-Flash (`ACE-Music/ACE-Music-V1-Flash`). Se trata de un fine-tune de post-entrenamiento cuyo objetivo explicito es preservar la diversidad estilistica y los limites de genero del modelo base, en lugar de colapsar las preferencias del oyente en una unica distribucion unimodal. El autor lo presenta como una prueba de concepto de una hipotesis de investigacion: modelar la distribucion multimodal de preferencias humanas de forma directa durante el post-entrenamiento musical.

El modelo se entrena a una escala de datos reducida (`1.5k`), frente a los `10k` del checkpoint hermano `king-balance-preview`, que prioriza fidelidad de produccion (escena sonora espacial, textura vocal, fidelidad instrumental). El resultado declarado por el autor es una mayor diversidad intra-prompt: en la comparativa con `Suno v6.1` sobre el prompt `WSB #126`, la similitud coseno media entre generaciones baja de `0.9079` a `0.8037` (distancia `0.1963`, 2.13x la de Suno). El repo ocupa 15.3 GB y solo se actualizo el componente `lm/` en modo `no-abc`.

Es relevante ahora porque propone una alternativa al alineamiento clasico por preferencias (RLHF/DPO unimodal) aplicado a generacion musical, un area donde los modelos abiertos compiten directamente con sistemas cerrados como Suno. Al ser un preview con 6 descargas y 0 likes, debe tratarse como material experimental, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ACE-Music-V1-Flash; solo se actualiza el componente `lm/` en modo `no-abc`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (generacion musical; la model card esta en ingles y chino simplificado) |
| Licencia | `ace-music-v1-flash-community-license` (campo `license: other`) |
| Formato de pesos | safetensors (tamano del repo: 15.3 GB) |
| Pipeline | text-to-audio |
| Libreria | ace-music |
| Modelo base | ACE-Music/ACE-Music-V1-Flash |
| Escala de entrenamiento | 1.5k (frente a 10k de `king-balance-preview`) |
| Resolucion de audio de las demos | 48 kHz / 24-bit FLAC sin perdida |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base ACE-Music-V1-Flash ni del fine-tune: no consta el tipo de backbone (transformer, difusion, modelo autorregresivo de tokens de audio u otro), el numero de parametros, ni la composicion del dataset. Lo unico documentado es que el post-entrenamiento se aplica sobre el componente `lm/` y que la inferencia debe ejecutarse en modo `no-abc`, que es la configuracion con la que se actualizaron los pesos.

La innovacion tecnica declarada es metodologica: en lugar de ajustar el modelo hacia la preferencia media de la poblacion, el autor modela la distribucion multimodal de preferencias humanas de forma conjunta. La hipotesis es que las preferencias de los oyentes son intrinsecamente multimodales e irreconciliables, y que promediarlas produce un modelo comprometido y menos variado. No se especifican el algoritmo concreto de post-entrenamiento, los datos de preferencia utilizados, ni si hubo etapas de RLHF, DPO u otro esquema. El autor indica explicitamente que quedan "muchos retos abiertos" y que estos checkpoints son un avance inicial de investigacion.

## Capacidades

- Generacion de musica completa a partir de texto (prompt de estilo y letra), con duraciones de pista de entre aproximadamente 2:29 y 3:20 en las demos publicadas.
- Generacion de canciones con voz (song generation), no solo musica instrumental: las demos incluyen vocoder robotico y textura vocal.
- Control estilistico por prompt: la comparativa usa prompts con genero y BPM explicitos (por ejemplo, Electro House x Techno Pop, Glitchy Robotic Vocoder, 120-125 BPM).
- Diversidad intra-prompt: multiples generaciones del mismo prompt con semillas distintas producen resultados acusticamente mas separados que el modelo de referencia comparado.
- Salida de audio sin perdida en las demos (48 kHz / 24-bit FLAC).
- Cobertura de estilos: la sala de escucha del autor cubre 20 estilos en comparaciones cross-prompt y same-prompt.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni multilingueismo en el sentido de LLM.

## Casos de uso

- Exploracion creativa de variantes: para un mismo prompt y letra, generar varias semillas y quedarse con la que mejor encaje; la distancia coseno intra-prompt de `0.1963` frente a `0.0921` del sistema comparado indica que las alternativas son materialmente distintas y no meras variaciones.
- Generacion de maquetas musicales por genero: el modelo mantiene limites de genero nitidos, lo que resulta util para producir borradores de canciones en estilos concretos (electro house, techno pop y otros 19 estilos cubiertos en la showcase) antes de pasar a produccion humana.
- Investigacion sobre alineamiento multimodal: sirve como caso de estudio reproducible para quien investigue post-entrenamiento con distribuciones de preferencia multimodales, comparando directamente con `king-balance-preview` (escala 10k) y con el base ACE-Music-V1-Flash.
- Evaluacion comparativa de sistemas de generacion musical: los prompts y las metricas publicadas (similitud coseno MuQ-large 1024D sobre 5 generaciones y 10 pares) permiten replicar el protocolo con otros modelos.
- Prototipado de bandas sonoras y musica de fondo: el pipeline text-to-audio y las pistas de 2-3 minutos encajan en la generacion de temas completos para video, juegos o demos, siempre que la licencia lo permita.
- Estudio de arreglos novedosos: el autor reporta arreglos mas audaces, novedosos y de mayor tension, con melodias naturales ocasionales en estilos de nicho, lo que lo hace adecuado para fases de ideacion donde se busca romper la media estilistica.

## Benchmarks y rendimiento

Unica metrica publicada: similitud coseno media entre 5 generaciones del mismo prompt (`WSB #126`) usando embeddings acusticos MuQ-large 1024D normalizados en L2, sobre los 10 pares posibles.

| Modelo (5 generaciones / 10 pares) | MuQ cosine sim (IntraCos, menor es mejor) | MuQ cosine dist (1 - Cos, mayor es mejor) |
|---|---|---|
| Suno v6.1 | 0.9079 | 0.0921 |
| king-diverse-preview (1.5k) | 0.8037 | 0.1963 (2.13x) |
| king-balance-preview (10k) | 0.8133 | 0.1867 (2.03x) |

No se han publicado resultados de benchmarks adicionales (calidad musical subjetiva, MOS, fidelidad vocal, ni comparativas con modelos abiertos) en la informacion disponible. La comparativa se limita a un unico prompt y a una metrica de diversidad, no de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 15.3 GB en safetensors, lo que da una cota inferior aproximada de 15-16 GB de VRAM en precision de almacenamiento; no consta el tipo de precision ni si el componente `lm/` es de menor tamano que el total del repo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, un despliegue en precision nativa requeriria GPUs de 24 GB o superiores (por ejemplo, RTX 4090, A6000, A100); no hay confirmacion del autor.
- Cabe en GPU de consumo: no confirmado. Con 15.3 GB de pesos, solo cabria en tarjetas de 24 GB si el pico de memoria de inferencia se mantiene por debajo de ese limite, algo no verificado.
- Opciones de despliegue: libreria `ace-music` (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline de audio). El autor recomienda descargar los pesos y ejecutar inferencia en modo `no-abc`, que es la configuracion con la que se actualizo `lm/`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| king-diverse-preview | Fine-tune de ACE-Music-V1-Flash (text-to-music) | no disponible | no disponible | IntraCos 0.8037 / IntraDist 0.1963 (MuQ, WSB #126) | ace-music-v1-flash-community-license | Hugging Face, 6 descargas |
| king-balance-preview | Fine-tune de ACE-Music-V1-Flash, escala 10k | no disponible | no disponible | IntraCos 0.8133 / IntraDist 0.1867 | ace-music-v1-flash-community-license | Hugging Face (mismo autor) |
| ACE-Music-V1-Flash | Modelo base text-to-music | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Suno v6.1 | Sistema cerrado de generacion musical | no disponible | no disponible | IntraCos 0.9079 / IntraDist 0.0921 | propietaria | servicio comercial |

La comparativa con Suno v6.1 procede del propio autor y mide unicamente diversidad intra-prompt, no calidad musical ni fidelidad de produccion. El autor reconoce que, por su menor escala de entrenamiento, la fidelidad de audio y vocal de `king-diverse-preview` sigue cerca del modelo base.

## Limitaciones y advertencias

- Checkpoint preview experimental: el propio autor lo describe como avance inicial de investigacion y solicita feedback; no hay garantia de estabilidad ni de calidad en produccion.
- Escala de entrenamiento reducida (1.5k): la fidelidad de audio y vocal es cercana a la del modelo base, sin las mejoras objetivas de produccion que el autor atribuye a `king-balance-preview` (10k).
- Evaluacion muy limitada: una sola metrica (similitud coseno MuQ) sobre un unico prompt (`WSB #126`) y 5 generaciones; no hay MOS, pruebas ciegas ni evaluacion con modelos abiertos comparables.
- Licencia `ace-music-v1-flash-community-license` con campo `license: other`: no es una licencia estandar y las condiciones de uso comercial deben verificarse en el archivo `LICENSE` del repo antes de cualquier despliegue.
- Solo se actualiza el componente `lm/` y unicamente en modo `no-abc`; ejecutar en otro modo puede producir resultados no validados.
- Riesgo de sobreajuste al modo de generacion o a los estilos del conjunto de post-entrenamiento: el autor reporta arreglos mas audaces y de mayor tension, lo que puede no ser deseable en todos los contextos.
- Sesgos estilisticos y de genero musical: no hay informacion sobre la composicion del dataset ni sobre sesgos culturales o linguisticos de las voces generadas.
- Idiomas soportados no documentados: no consta que idiomas puede cantar el modelo ni la calidad por idioma.
- Repositorio con muy poca traccion (6 descargas, 0 likes) y creado en diciembre de 2026: sin comunidad que haya validado los resultados de forma independiente.
- Riesgo de alucinacion en el sentido de letras o estructura: no documentado; el modelo recibe letra y prompt, pero no se especifica fidelidad a la letra ni a la estructura solicitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/longyu1315/king-diverse-preview
- Modelo hermano: https://huggingface.co/longyu1315/king-balance-preview
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sala de escucha interactiva (1.200 pistas, 20 estilos): https://huggingface.co/spaces/longyu1315/king-preview-showcase
- README en chino simplificado: https://huggingface.co/longyu1315/king-diverse-preview/blob/main/README_zh.md
- Licencia: https://huggingface.co/longyu1315/king-diverse-preview/blob/main/LICENSE
