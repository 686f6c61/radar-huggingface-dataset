# lackonendes/PAW-90B-X3.2-GGUF

## Resumen

PAW-90B-X3.2-GGUF es una cuantizacion de 3,12 bits por peso del modelo mixto de expertos NemoChonk-Nano-95B-A7B-Preview de Mistral, publicada por el usuario lackonendes. El objetivo declarado es ejecutar un modelo MoE de 512 expertos por capa y 262.144 tokens de contexto en una unica RTX 3090 de 24 GB, delegando en RAM del sistema los expertos que no caben en la tarjeta. El repo ocupa 39,6 GB e incluye tanto los pesos cuantizados como el drafter MTP usado para decodificacion especulativa.

La ficha tecnica del autor reporta 63 tokens/s en decodificacion y entre 1.050 y 1.980 tokens/s en prefill con contextos de 7K a 90K, medidos en un agente de codigo con la ventana completa abierta. La relevancia practica es que demuestra un esquema de cuantizacion no estandar (trellis-codec, etiquetas PAW) con una perdida de calidad medida frente a los pesos originales: KL de 0,0178 y perplejidad de 6,291 en WikiText-2, frente a 6,222 del original.

No obstante, el modelo exige un motor de inferencia alternativo, TRUSS (rama `nano`), porque llama.cpp estandar no puede leer estos tensores. Es un artefacto experimental, de un solo autor, sin benchmarks de tarea publicados y con soporte exclusivamente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 512 expertos por capa, capas recurrentes y drafter MTP |
| Parametros totales | 20.096.665.955 (20,1 B segun metadatos del Hub); el modelo base se anuncia como 95B-A7B |
| Parametros activos | 7 B (según la nomenclatura A7B del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF a 3,12 bits por peso: expertos 3 bits, cabeza de salida 4, expertos compartidos y feed-forward denso 5, atencion y capas recurrentes 7, embedding Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (`PAW-90B-X3.2-3.12bpw.gguf`, 39,59 GB) mas `expert-usage.f32` (82 KB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 512 expertos por capa, capas recurrentes y un drafter MTP (multi-token prediction) integrado en el mismo archivo GGUF. La cuantizacion se hizo con ExLlamaV3 1.7.5, calibrando cada experto con los tokens que el router le envia, y se codifico con un esquema propio denominado trellis-codec (etiquetas PAW). El reparto de bits es heterogeneo por tipo de tensor, reservando 7 bits para atencion, capas recurrentes y las proyecciones alrededor de los expertos, y solo 3 bits para los expertos.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO. Tampoco se detalla la innovacion del drafter MTP mas alla de que permite hasta 3 borradores por paso y de que, en la prueba codiciosa del autor, la salida con MTP fue identica a la decodificacion simple. El autor aclara que no ha aislado cuanto de la mejora frente a EXL3 se debe a la calibracion por experto.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de 262.144 tokens.
- Razonamiento y modo de razonamiento expuesto en la API compatible con OpenAI (segun la seccion de servido del autor).
- Llamada a herramientas (tool calling) con streaming, aunque el autor advierte de que a veces emite JSON invalido.
- Decodificacion especulativa mediante el drafter MTP incluido en el mismo GGUF.
- Uso como agente de codigo: las demos muestran paginas web generadas en un agente de codigo sobre TRUSS.
- Capacidades multilingues: no disponible.
- Vision: no. El codificador visual no esta incluido en este archivo y TRUSS no lo ejecuta todavia.
- Audio: no disponible.

## Casos de uso

- Agente de codigo con contexto muy largo: con 262.144 tokens de ventana y 60-65 tokens/s de decodificacion sostenida por encima de 32K de prompt, es adecuado para sesiones de refactorizacion sobre repositorios completos en una sola GPU de consumo.
- Asistente de programacion en local para una sola persona: el montaje requiere 23 GB de VRAM y unos 26 GB de RAM libre, de modo que encaja en una estacion de trabajo con RTX 3090 sin coste por token.
- Generacion de graficos y escenas 3D por codigo: las tres demos del autor (jardin con pagoda de 200.000 voxeles, Torre Eiffel con 607.040 voxeles y lanzamiento de cohete) muestran el modelo escribiendo paginas web completas dentro de un agente.
- Procesamiento de documentos largos con prefill rapido: entre 1.050 y 1.980 tokens/s de prefill en lecturas de 7K a 90K tokens permiten analizar manuales o expedientes extensos en una pasada.
- Servicio interno compatible con OpenAI: el servidor expone `/v1/chat/completions` y `/v1/models`, por lo que puede sustituir a una API externa en prototipos con una sola conversacion activa.
- Evaluacion de tecnicas de cuantizacion: el pack sirve como referencia reproducible para comparar trellis-codec frente a EXL3 a igualdad de bits por peso, con metricas de KL y perplejidad ya publicadas.

## Benchmarks y rendimiento

Calidad frente a los pesos originales, medido en el split de test de WikiText-2 (32 ventanas de 1.024 tokens, se puntua la segunda mitad, 16.352 tokens; menor es mejor):

| Pack | KL | Top-1 | PPL |
|---|---:|---:|---:|
| Original | no disponible | no disponible | 6,222 |
| PAW-90B-X3.2, 3,12 bpw | 0,0178 | 94,17 % | 6,291 |
| EXL3 3,12 bpw de turboderp | 0,0235 | 93,13 % | 6,341 |

Velocidad en una RTX 3090 con limite de 275 W, agente de codigo, contexto de 262.144 tokens, temperatura 1,0 y MTP con hasta 3 borradores (99 respuestas de 200 tokens o mas):

| Longitud de prompt | Decodificacion (tok/s) |
|---|---:|
| Menos de 32K | 64,0 |
| 32K-64K | 60,8 |
| 64K-100K | 61,9 |
| Mas de 100K (hasta 126K) | 65,0 |

El 56 % de los tokens borrador fueron aceptados. Prueba codiciosa del motor, 160 tokens por prompt y contexto de 4.096 tokens:

| Modo | Prosa (WikiText) | Peticion de chat |
|---|---:|---:|
| Simple | 52 | 53 |
| MTP, hasta 3 borradores | 59 | 75 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: unos 23 GB al contexto completo; el resto de expertos reside en RAM del sistema.
- RAM del sistema: aproximadamente 26 GB libres.
- GPU recomendada: RTX 3090 (24 GB). TRUSS esta compilado y probado para arquitectura sm_86 (RTX 30); el ejemplo de compilacion usa `-DCMAKE_CUDA_ARCHITECTURES=86`.
- Otras GPU de consumo: no hay datos; el autor no reporta pruebas en RTX 4090, 4080 ni series posteriores.
- Despliegue: exclusivamente TRUSS (rama `nano`) desde https://github.com/irawanw/truss. llama.cpp estandar no puede leer estos tensores. Se requiere `fastapi`, `uvicorn`, `anyio`, `numpy`, `transformers` y `torch`.
- Latencia y throughput: 63 tok/s de decodificacion de media con MTP y 1.050-1.980 tok/s de prefill en lecturas de 7K a 90K tokens, medidos a 275 W.
- Concurrencia: una conversacion a la vez; al cambiar entre dos, el servidor vuelve a leer todo el prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PAW-90B-X3.2-GGUF | 20,1 B en metadatos (base 95B-A7B) | 262.144 | GGUF 3,12 bpw | mistral-5-ecosystem-open-weight-license | Requiere TRUSS; KL 0,0178 en WikiText-2 |
| NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | pesos originales | mistral-5-ecosystem-open-weight-license | Modelo base de Mistral; PPL 6,222 en WikiText-2 |
| NemoChonk-Nano-95B-A7B-Preview-exl3 (turboderp) | 95B totales / 7B activos | no disponible | EXL3 3,12 bpw | no disponible | KL 0,0235, top-1 93,13 %, PPL 6,341 |

## Limitaciones y advertencias

- Solo texto: el codificador visual no esta en el archivo y TRUSS no lo ejecuta.
- Dependencia de un motor no estandar: sin TRUSS (rama `nano`) los tensores no son legibles por llama.cpp ni por las herramientas habituales.
- Hardware restringido: probado solo en sm_86 (RTX 30); no hay datos de rendimiento en otras arquitecturas.
- Una sola conversacion simultanea; el cambio de conversacion fuerza a releer el prompt completo.
- El modelo emite ocasionalmente llamadas a herramientas con JSON invalido; el servidor lo reenvia tal cual, por lo que el cliente debe validar antes de escribir archivos.
- No hay benchmarks de tarea publicados: la unica evidencia de calidad es KL y perplejidad en WikiText-2.
- Licencia: es un derivado cuantizado no hecho ni avalado por Mistral. El aviso de atribucion es "2026 - Mistral". La seccion 2 exige licencia separada de Mistral para ofrecer el modelo como servicio o con ingresos superiores a 1.000 millones de dolares.
- Idiomas soportados no documentados en la ficha; el autor no publica evaluaciones multilingues.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/lackonendes/PAW-90B-X3.2-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizacion EXL3 comparable: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Motor TRUSS: https://github.com/irawanw/truss
- Demos en video: https://huggingface.co/lackonendes/PAW-90B-X3.2-GGUF/resolve/main/assets/pagoda_nemochonk.mp4, https://huggingface.co/lackonendes/PAW-90B-X3.2-GGUF/resolve/main/assets/eiffel_nemochonk.mp4, https://huggingface.co/lackonendes/PAW-90B-X3.2-GGUF/resolve/main/assets/rocket_nemochonk.mp4
- Guia de servido: https://huggingface.co/lackonendes/PAW-90B-X3.2-GGUF/blob/main/SERVING.md
- Licencia: https://huggingface.co/lackonendes/PAW-90B-X3.2-GGUF/blob/main/LICENSE.md
- Perfil del autor en X: https://x.com/nawariokra
- Apoyo al autor: https://ko-fi.com/lackonendes
