# mradermacher/Tiamat_70B-GGUF

## Resumen

Tiamat_70B-GGUF es la version cuantizada en formato GGUF del modelo Tiamat_70B, desarrollado originalmente por SicariusSicariiStuff y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje conversacional de 70.553 millones de parametros, afinado especificamente para roleplay, personajes y narrativa de aventuras, segun indican las etiquetas de la model card (adventure, character, persona, roleplay).

El modelo esta construido sobre una arquitectura transformer de tipo Llama 3.3, como indica su licencia llama3.3, y esta orientado a un publico nicho: creadores de personajes, entusiastas del roleplay y desarrolladores de experiencias conversacionales inmersivas. No es un modelo de proposito general; su entrenamiento esta enfocado en mantener coherencia de personaje y estilo narrativo.

La relevancia de este repositorio radica en que ofrece el modelo original en multiples niveles de cuantizacion (desde Q2_K de 26,5 GB hasta Q8_0 de 75,1 GB), lo que permite desplegarlo en hardware muy diverso, desde estaciones de trabajo con GPUs consumer de gama alta hasta servidores con multiples GPUs. La fecha de creacion del repositorio (diciembre de 2025) y sus 4.391 descargas indican un uso activo dentro de la comunidad de roleplay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3.3, segun licencia y modelo base) |
| Parametros totales | 70.553.706.560 (70,55 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo base es SicariusSicariiStuff/Tiamat_70B y que la licencia corresponde a Llama 3.3, lo que sugiere una arquitectura transformer densa de 70.000 millones de parametros compatible con el ecosistema Llama. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion realizado por mradermacher emplea la version 2 del pipeline de cuantizacion, con conversion desde formato Hugging Face (convert_type: hf) y cuantizacion de tensores de salida. Se ofrecen tanto cuantizaciones estaticas (este repositorio) como cuantizaciones ponderadas con imatrix en el repositorio Tiamat_70B-i1-GGUF, que suelen ofrecer mejor calidad por tamano. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y mantencion de personajes (persona).
- Narrativa de aventuras y ficcion interactiva, segun las etiquetas adventure y character.
- Coherencia de personaje a lo largo de conversaciones multi-turno.
- Generacion de dialogos y respuestas en estilo inmersivo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado (en).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Roleplay conversacional: el modelo esta afinado para interpretar personajes de forma consistente, por lo que se puede usar en plataformas de chat con personajes donde el usuario interactua con una persona ficticia que mantiene su voz y motivaciones a lo largo de la conversacion.
- Escritura asistida de ficcion: util para generar dialogos y escenas de aventura, manteniendo el tono narrativo y el estilo del personaje definido en el prompt de sistema.
- Motores de videojuegos narrativos: integrable como backend de dialogo para NPCs en juegos de rol, gracias a su tamano de 70B que permite respuestas ricas y contextualizadas.
- Creacion de contenido para comunidades de rol: generacion de tramas, descripciones de escenarios y respuestas de personajes para partidas de rol de mesa o foros.
- Prototipado de asistentes con personalidad: desarrolladores que necesitan un modelo con "caracter" definido pueden usarlo como base para asistentes tematicos.
- Investigacion sobre coherencia de personaje: util para estudiar como los modelos grandes mantienen la consistencia de persona en conversaciones largas, dado su enfoque especifico en este dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo como referencia minima, mas overhead de contexto):
  - Q2_K: ~26,5 GB
  - Q3_K_S: ~31,0 GB
  - Q3_K_M: ~34,4 GB
  - Q3_K_L: ~37,2 GB
  - IQ4_XS: ~38,4 GB
  - Q4_K_S: ~40,4 GB
  - Q4_K_M: ~42,6 GB
  - Q5_K_S: ~48,8 GB
  - Q5_K_M: ~50,0 GB
  - Q6_K: ~58,0 GB
  - Q8_0: ~75,1 GB
- GPU recomendadas: para Q4_K_M (~42,6 GB) se requiere una GPU con al menos 48 GB de VRAM (A6000, A100 80GB, H100) o repartir entre varias GPUs. Para Q8_0 (~75,1 GB) se necesita una A100 80GB o H100 80GB, o configuracion multi-GPU.
- En GPU consumer: no cabe en una RTX 4090 (24 GB) en ninguna cuantizacion; las versiones Q2_K y Q3_K_S podrian caber en configuraciones multi-GPU consumer (por ejemplo, 2x RTX 4090 con 48 GB combinados) usando offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (endpoints_compatible segun las etiquetas). vLLM y TGI no soportan GGUF de forma nativa para este tamano sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Se puede senalar que, por tamano y enfoque, Tiamat_70B se situa en la categoria de modelos densos de ~70B afinados para roleplay, pero no se dispone de datos objetivos para comparar rendimiento, contexto o calidad frente a alternativas como otros modelos Llama 3.3 de 70B o modelos especializados en roleplay de menor tamano.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Tiamat_70B-GGUF | 70,55 B | no disponible | llama3.3 | Roleplay / personajes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo afinado para roleplay, puede reproducir estereotipos presentes en los datos de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Limitaciones de contexto o idioma: solo se declara ingles (en); no se especifica la longitud de contexto, lo que impide garantizar conversaciones largas.
- Restricciones de licencia: licencia llama3.3, que impone condiciones de uso (politica de uso aceptable de Llama 3.3); es necesario revisar los terminos antes de uso comercial.
- Caveat para produccion: el modelo esta orientado a roleplay y narrativa, no a tareas de precision como codigo, matematicas o atencion al cliente factual; su uso en produccion para esos fines no esta respaldado por la documentacion.
- El repositorio contiene unicamente cuantizaciones GGUF; para fine-tuning o uso con transformers se debe acudir al modelo base SicariusSicariiStuff/Tiamat_70B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tiamat_70B-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Tiamat_70B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tiamat_70B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Tiamat_70B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
