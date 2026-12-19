# mradermacher/aphasia-qwen3-1.7b-i1-GGUF

## Resumen

`mradermacher/aphasia-qwen3-1.7b-i1-GGUF` es una recopilacion de cuantizaciones GGUF generadas con metodo imatrix (i1) sobre el adaptador LoRA `hongyue0721/aphasia-qwen3-1.7b`, a su vez derivado del modelo base Qwen3 de 1.700 millones de parametros. El autor de la cuantizacion es mradermacher, especializado en producir versiones GGUF de modelos publicados en Hugging Face para su uso en entornos de inferencia local como llama.cpp.

El modelo esta etiquetado con los descriptores `aphasia` y `analog-horror`, lo que sugiere un ajuste fino orientado a generar texto con un estilo narrativo concreto (horror analogico) y posiblemente con degradacion linguistica deliberada asociada al concepto de afasia. El repositorio declara soporte para chino (zh) e ingles (en) y esta pensado para generacion de texto.

La relevancia de esta ficha es limitada: el repositorio no incluye tarjeta de modelo propia del ajuste, no publica licencia, no reporta benchmarks y el recuento de descargas y "likes" es cero en el momento de la consulta. Se trata, por tanto, de un artefacto de cuantizacion de nicho, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun el modelo base; detalles del ajuste no disponibles) |
| Parametros totales | 1.700 millones (1.7B, segun el identificador del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion imatrix (i1); el autor lista Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | zh, en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion imatrix); el modelo base se distribuye en formato transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de `hongyue0721/aphasia-qwen3-1.7b`, un ajuste mediante LoRA (etiqueta `lora` en la model card) sobre un modelo de la familia Qwen3 de 1.700 millones de parametros. La arquitectura subyacente es, por tanto, un transformer decoder-only de la familia Qwen3, pero no se proporcionan detalles sobre numero de capas, dimension de atencion, mecanismo de atencion (estandar o lineal) ni uso de mezcla de expertos.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica del ajuste. El unico proceso tecnico documentado es el de cuantizacion: mradermacher ha generado cuantizaciones GGUF ponderadas con matriz de importancia (imatrix), lo que permite obtener versiones de baja precision con menor perdida de calidad que las cuantizaciones estaticas equivalentes. El repositorio incluye ademas el fichero `aphasia-qwen3-1.7b.imatrix.gguf` (0,1 GB) para que otros usuarios puedan crear sus propias cuantizaciones.

## Capacidades

- Generacion de texto en chino e ingles, segun los idiomas declarados en la model card.
- Estilo narrativo etiquetado como `analog-horror`, orientado a ficcion de terror analogico.
- Posible simulacion de habla afasica o degradada, coherente con la etiqueta `aphasia`; no se documenta el alcance ni la fidelidad de esta capacidad.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking mode), vision, audio ni otras modalidades.
- No se documentan capacidades de codigo o matematicas mas alla de las inherentes al modelo base Qwen3.

## Casos de uso

- Generacion de ficcion de terror analogico: el ajuste esta etiquetado explicitamente con `analog-horror`, por lo que puede emplearse para producir relatos, guiones o descripciones atmosfericas dentro de ese subgenero, siempre que el usuario valide la calidad, ya que no hay evaluaciones publicadas.
- Prototipado de personajes con habla degradada: la etiqueta `aphasia` sugiere un uso en narrativa interactiva o videojuegos donde un personaje presenta alteraciones del lenguaje; el modelo podria generar dialogos con esas caracteristicas, aunque no hay documentacion sobre el grado de control.
- Experimentacion con cuantizacion imatrix en local: el repositorio es util para investigadores que quieran comparar el efecto de distintas cuantizaciones i1 (desde IQ1_S hasta Q6_K) sobre un modelo de 1.7B en tareas de generacion creativa.
- Inferencia en equipos con recursos muy limitados: al tratarse de un modelo de 1.7B en GGUF, puede ejecutarse en CPU o en GPU de gama baja mediante llama.cpp, lo que permite experimentar con el ajuste sin infraestructura dedicada.
- Generacion de texto bilingue zh/en en entornos sin conexion: el soporte declarado de ambos idiomas permite usarlo en aplicaciones locales que requieran generacion de texto en chino o ingles sin depender de APIs externas.
- Estudio de sesgos y artefactos de ajustes LoRA de nicho: el modelo puede servir como caso de estudio sobre como los ajustes tematicos afectan a la coherencia y la fluidez de un modelo base pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 1.7B en GGUF, las cuantizaciones de 4 bits suelen ocupar del orden de 1 GB de pesos, y las de 6 bits alrededor de 1,4 GB, pero estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tamano del modelo, es plausible su ejecucion en GPU consumer, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 1.7B, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (formato GGUF), y previsiblemente cualquier runtime compatible con GGUF como Ollama o LM Studio; el repositorio tambien declara compatibilidad con `endpoints_compatible` y la libreria `transformers` para el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aphasia-qwen3-1.7b-i1-GGUF (este) | 1.7B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Qwen3-1.7B (modelo base de la familia) | 1.7B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| hongyue0721/aphasia-qwen3-1.7b (adaptador LoRA origen) | 1.7B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria. La unica comparacion posible es estructural: este repositorio es una cuantizacion del adaptador `hongyue0721/aphasia-qwen3-1.7b`, que a su vez se apoya en Qwen3-1.7B.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica licencia en el repositorio, lo que impide determinar si el uso comercial esta permitido. Debe consultarse la licencia del modelo base y del adaptador original antes de cualquier uso en produccion.
- Sin benchmarks ni evaluaciones: no hay datos de rendimiento que permitan estimar la calidad del ajuste en tareas concretas.
- Riesgo de alucinacion: como cualquier modelo de generacion de texto de 1.7B, es propenso a inventar contenido, especialmente en un ajuste creativo de nicho sin alineacion documentada.
- Cobertura linguistica limitada: solo se declaran chino e ingles; no hay soporte documentado de castellano.
- Contexto desconocido: no se indica la longitud de contexto soportada, lo que dificulta planificar usos con conversaciones largas o documentos extensos.
- Modelo de nicho con cero descargas y cero "likes": no hay evidencia de uso comunitario ni de validacion externa.
- El ajuste podria degradar deliberadamente la fluidez (etiqueta `aphasia`), lo que lo hace inadecuado para tareas que requieran texto gramaticalmente correcto.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) pueden degradar notablemente la calidad; se recomienda validar la cuantizacion elegida antes de usarla.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/aphasia-qwen3-1.7b-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#aphasia-qwen3-1.7b-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/aphasia-qwen3-1.7b-GGUF
- Modelo base del adaptador: https://huggingface.co/hongyue0721/aphasia-qwen3-1.7b
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del autor (nethype GmbH): https://www.nethype.de/
