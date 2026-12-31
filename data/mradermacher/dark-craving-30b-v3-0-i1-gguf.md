# mradermacher/Dark-Craving-30B-v3.0-i1-GGUF

## Resumen

Dark-Craving-30B-v3.0-i1-GGUF es la version cuantizada con GGUF del modelo Dark-Craving-30B-v3.0 de ReadyArt, publicada por mradermacher. La ficha corresponde al repositorio de cuantizaciones i1 (imatrix) derivadas del modelo base, no a un modelo entrenado desde cero: el autor original es ReadyArt y mradermacher se limita a generar los ficheros cuantizados. El modelo esta orientado a conversacion de rol y contenido explicito para adultos (tags nsfw, explicit, roleplay, ERP, unaligned), lo que explica su clasificacion como "not-for-all-audiences".

Aunque la nomenclatura indica "30B", los metadatos del Hub registran 27.854.794.240 parametros totales, es decir, aproximadamente 27,9 mil millones. El repositorio ocupa 114,1 GB en total porque incluye todas las variantes de cuantizacion en un unico espacio, desde formatos de 2 bits hasta Q6_K. Los idiomas declarados se limitan al ingles. No hay informacion publica disponible en esta ficha sobre arquitectura interna, longitud de contexto ni composicion del dataset de entrenamiento.

Su relevancia practica es acotada pero clara: permite ejecutar en local un modelo de ~28B afinado para conversacion de rol con calidad razonable usando llama.cpp u Ollama, gracias a las cuantizaciones IQ de 10,8 a 16,2 GB. La propia model card advierte de que los ficheros mmproj, si existen, estarian en el repositorio de cuantizaciones estaticas, no en este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el model card no especifica la arquitectura; por tipo de pesos y cuantizacion, compatible con transformer) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | No es MoE, segun la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | imatrix 0,1 GB; i1-Q2_K 10,8 GB; i1-IQ3_M 12,9 GB; i1-Q4_K_S 16,2 GB; etiquetas adicionales mencionadas en la model card: IQ2_M, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, IQ2_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); libreria declarada: transformers |

## Arquitectura y entrenamiento

No hay informacion disponible en la model card sobre la arquitectura del modelo base (numero de capas, atencion, ventana de contexto, atencion lineal, decodificacion especulativa ni esquema de entrenamiento). Lo unico que consta es que el modelo base ReadyArt/Dark-Craving-30B-v3.0 tiene 27.854.794.240 parametros y que mradermacher ha generado cuantizaciones i1 mediante ficheros imatrix, que miden la importancia de cada tensor para minimizar la perdida de calidad en formatos de baja precision.

Las etiquetas del repositorio indican que el modelo base ha sido afinado para conversation de rol, con alineamiento laxo ("unaligned"), contenido explicito y capacidades de conversacion instruct. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron RLHF o DPO. La model card comenta que "this is a vision model", aunque no se fornecen ficheros mmproj en este repositorio; dichos ficheros, si existen, estaran en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional en ingles, optimizada para dialogos multi-turno con rol y personajes.
- Contenido explicito y para adultos (NSFW/ERP) de forma deliberada.
- Estilo instruct, adecuado para seguir instrucciones de sistema y fuciones de rol.
- Capacidad de vision segun la model card (con mmproj del repositorio estatico), no confirmada por ficheros en este repositorio.
- Soporte de function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Razonamiento matematico y generacion de codigo: no documentados; el encuadre del modelo no los incluye.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Simulacion de rol en local: el modelo se ejecuta desde llama.cpp u Ollama en una estacion con GPU de 16-24 GB, usando i1-Q4_K_S (16,2 GB) para un equilibrio entre calidad y velocidad.
- Creacion literaria y narrativa adulta: sesiones largas de escritura colaborativa donde el modelo mantiene un personaje y un tono consistente en ingles.
- Prototipado de chatbots personalizados: conversaciones con system prompts complejos para definir personalidad y estilo, ejecutables sin enviar datos a la nube.
- Investigacion sobre alineamiento y seguridad: estudio de modelos "unaligned" para medir sesgos, limites de seguridad y comportamiento en prompts adversarios.
- Generacion de dialogos para guiones o juegos de rol de mesa digital: produccion de transcriptos en ingles a partir de consignas de personaje.
- Integracion en pipelines de CI/CD: no recomendada por el encuadre del modelo; si se usa, la cuantizacion i1-IQ3_M (12,9 GB) permite desplegarlo en servidores con GPU de 16 GB para pruebas.
- Analisis comparativo de cuantizaciones: el repositorio incluye imatrix y varia cuantizaciones, util para evaluar perdida de calidad entre Q2 y Q4 con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (carga completa en GPU, con overhead de contexto de ~1-2 GB):
  - i1-Q2_K (10,8 GB): ~12-13 GB.
  - i1-IQ3_M (12,9 GB): ~14-15 GB.
  - i1-Q4_K_S (16,2 GB): ~18-20 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S y RTX 4090 (24 GB). Para Q4_K_S cabe en una RTX 4090 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_S; en GPU de 16 GB con IQ3_M; en GPU de 12 GB solo con Q2_K o IQ2/IQ3 muy bajos.
- Opciones de despliegue: llama.cpp, llama-server, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para vision, el runtime debe cargar el mmproj del repositorio estatico.
- Latencia y throughput estimados: no disponibles. No se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark-Craving-30B-v3.0-i1-GGUF | ~27,9B | No disponible | No disponible | apache-2.0 | Repositorio GGUF |
| ReadyArt/Dark-Craving-30B-v3.0 (base) | ~27,9B | No disponible | No disponible | apache-2.0 | Repositorio original |
| mradermacher/Dark-Craving-30B-v3.0-GGUF (estaticas) | ~27,9B | No disponible | No disponible | apache-2.0 | Cuantizaciones estaticas |
| Otros modelos GGUF de ~30B para rol | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay modelos comparables identificados con datos de rendimiento en la informacion disponible.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como nsfw, explicit y "not-for-all-audiences"; no debe usarse en productos de cara al publico general ni sin controles de filtrado.
- "Unaligned": el alineamiento de seguridad es reducido deliberadamente, por lo que puede producir respuestas que un modelo estandar rechazaria. Requiere moderacion si se expone a usuarios finales.
- Idiomas: solo ingles; no se garantiza el rendimiento en castellano ni en otros idiomas.
- Contexto y arquitectura desconocidos: no se puede planificar un despliegue que dependa de una ventana de contexto concreta.
- Cuantizaciones de baja precision: Q2_K y variantes IQ inferiores a 3 bits sacrifican calidad de forma notable; la propia model card sugiere que IQ3_XXS es preferible a Q2_K.
- Vision: la model card afirma que es un modelo de vision, pero los mmproj no estan en este repositorio; sin esos ficheros, el modelo no procesa imagenes.
- Licencia apache-2.0 sin restricciones declaradas de uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la ficha de ReadyArt/Dark-Craving-30B-v3.0.
- Riesgo de alucinacion: no se han publicado evaluaciones; dependera de la cuantizacion y del prompt.
- Uso previsto: conversacion de rol. No es un modelo recomendable para tareas de codigo, matematicas, tool calling o agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Dark-Craving-30B-v3.0-i1-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.0
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Dark-Craving-30B-v3.0-GGUF
- Pagina de modelo del autor: https://hf.tst.eu/model#Dark-Craving-30B-v3.0-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil del cuantizador: https://huggingface.co/nicoboss
- Empresa del autor: https://www.nethype.de/
