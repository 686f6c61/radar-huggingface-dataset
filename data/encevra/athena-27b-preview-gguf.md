# Encevra/Athena-27B-Preview-GGUF

## Resumen

Athena-27B-Preview-GGUF es la distribucion en formato GGUF del modelo Athena-27B-Preview v0.3, desarrollado por Encevra. Se trata de un ajuste fino (LoRA fusionado) sobre Qwen/Qwen3.8-27B de 26.900 millones de parametros, especializado en razonamiento sobre documentos con respuestas fundamentadas (grounded QA) y abstencion explicita. El modelo responde unicamente a partir del texto proporcionado, cita la linea exacta en la que se apoya y devuelve `ABSTAIN` cuando el documento no contiene la respuesta.

Su relevancia practica radica en el formato de salida fijo y verificable: cada respuesta incluye una cita literal del pasaje, lo que permite a una persona comprobar la respuesta contra la fuente en segundos. Esto lo orienta a herramientas de revision documental, analisis de contratos y evaluacion de sistemas de respuesta fundamentada, no a chat generalista.

El repositorio contiene builds cuantizados Q4_K_M (15,59 GiB) y Q6_K (20,57 GiB) generados con llama.cpp, junto con Modelfiles de Ollama, configuracion de LM Studio y sumas de verificacion SHA256. La licencia es Apache 2.0 y el modelo base es Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, ajuste LoRA fusionado); cabeza de prediccion multi-token (MTP) no exportada |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (ventana evaluada por el autor) |
| Tipos de cuantizacion | Q4_K_M y Q6_K (GGUF) |
| Idiomas soportados | Ingles (evaluado en texto en ingles); no disponible lista oficial de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien LoRA adapter y pesos fusionados en repos separados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y aplica un ajuste fino mediante LoRA que posteriormente se fusiona con los pesos base. Los builds GGUF se generaron con `convert_hf_to_gguf.py --outtype bf16 --no-mtp`, dejando fuera la cabeza de prediccion multi-token y sin exportar proyector multimodal alguno, por lo que la variante es exclusivamente de texto.

El entrenamiento se centro en documentos, mayoritariamente contratos, con el objetivo de que el modelo responda solo desde el pasaje, cite la linea de soporte y se abstenga cuando la informacion no aparece. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo opera con el modo de razonamiento desactivado y produce respuestas cortas en formato fijo `ANSWER:` + `QUOTE:` o `ANSWER: ABSTAIN`.

## Capacidades

- Generacion de texto con respuesta fundamentada en el documento del prompt.
- Cita literal de la linea de soporte (`QUOTE:`) copiada del pasaje.
- Abstencion explicita (`ANSWER: ABSTAIN`) cuando el documento no contiene la respuesta.
- Razonamiento sobre documentos largos con ventana de 16.384 tokens.
- Preguntas de opcion multiple sobre documentos extensos (evaluado en LongBench v2).
- Manejo de contradicciones, preguntas multi-hop y razonamiento entre clausulas (evaluado en LDR-v1).
- Inferencia local mediante llama.cpp, Ollama y LM Studio.
- No soporta vision, audio ni tool calling segun la informacion disponible; no es un modelo de chat generalista.

## Casos de uso

- Revision de contratos: dado un contrato y una pregunta concreta (plazo de preaviso, condiciones de rescision), el modelo devuelve la respuesta junto con la clausula exacta, lo que permite al revisor validarla de inmediato.
- Verificacion de politicas internas: comprobar si una politica cubre un supuesto determinado y obtener la linea que lo respalda, con abstencion cuando no se menciona.
- Auditoria de respuestas automatizadas: usar el formato `ANSWER:`/`QUOTE:` para construir pipelines que validen automaticamente que la cita existe en el texto fuente.
- Investigacion sobre abstencion: evaluar el comportamiento de un modelo entrenado para rechazar responder cuando la evidencia no esta en el documento.
- Extraccion de datos de informes: localizar cifras o condiciones en informes largos y devolver la frase de soporte para trazabilidad.
- Despliegue local en estaciones de trabajo: con los builds Q4_K_M o Q6_K y Ollama o LM Studio, ejecutar el modelo sin conexion para procesar documentos sensibles.
- Evaluacion de sistemas RAG: comparar respuestas fundamentadas frente a generacion libre en tareas de QA documental.

## Benchmarks y rendimiento

Los resultados corresponden al adaptador v0.3, no a los ficheros cuantizados de este repositorio; el autor advierte que la cuantizacion puede alterar las respuestas. Las comparaciones se realizaron con los mismos prompts, decodificacion y puntuacion frente al modelo base Qwen3.8-27B.

| Benchmark | Metrica | n | Qwen3.8-27B (base) | Athena-27B-Preview v0.3 |
|---|---|---:|---|---|
| LongBench v2 (preguntas cortas y medias, harness interno) | Opcion multiple sobre documentos de hasta 120k tokens | 395 | 23,0% (91/395) [19,2; 27,4] | 53,9% (213/395) [49,0; 58,8] |
| LDR-v1 (interno) | Contradicciones, abstencion, multi-hop y entre clausulas | 365 | 97,5% (356/365) [95,4; 98,7] | 98,4% (359/365) [96,5; 99,2] |

En LongBench v2 el autor senala que la brecha se explica en gran medida por el formato de respuesta: 231 de 395 respuestas del modelo base no se completaron dentro del limite de 128 tokens y se contaron como incorrectas; sobre las 164 que si completo, el base obtuvo 55,5%, similar al resultado global de Athena. En LDR-v1 la diferencia no es distinguible de cero segun el intervalo de confianza pareado indicado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB para Q4_K_M (15,59 GiB) y unos 21 GB para Q6_K (20,57 GiB), mas overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q6_K; A100 o H100 para despliegues con mayor concurrencia o contexto completo de 16.384 tokens.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas para Q4_K_M; Q6_K requiere margen adicional.
- Opciones de despliegue: llama.cpp, Ollama (Modelfiles incluidos), LM Studio (model.yaml incluido); el repositorio indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athena-27B-Preview-GGUF | ~26,9 mil millones | 16.384 tokens (evaluado) | QA documental con cita y abstencion | Apache 2.0 | GGUF, LoRA y pesos fusionados en Hugging Face |
| Qwen3.8-27B (base) | ~26,9 mil millones | no disponible | Modelo generalista | no disponible | Hugging Face |
| Alternativas especializadas en grounded QA | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor no aporta comparaciones con modelos de terceros bajo el mismo protocolo, por lo que no se dispone de datos de rendimiento frente a otras alternativas especializadas.

## Limitaciones y advertencias

- No es un modelo de chat generalista: responde sobre el pasaje del prompt y no aporta conocimiento externo al documento.
- Puede alucinar si se le pide informacion fuera del texto; el propio diseno mitiga esto con la abstencion, pero no lo elimina.
- Los benchmarks se midieron sobre el adaptador v0.3 y no se repitieron sobre los ficheros cuantizados; la cuantizacion puede cambiar las respuestas.
- Evaluado en ingles y con ventana de 16.384 tokens; no hay datos sobre otros idiomas ni sobre contextos mas largos.
- No se han probado capacidades de imagen; no se exporto proyector multimodal.
- No es asesoramiento legal y no debe emplearse para tomar decisiones medicas, legales o financieras sobre personas sin revision humana.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Encevra/Athena-27B-Preview-GGUF
- Repositorio del adaptador LoRA: https://huggingface.co/Encevra/Athena-27B-Preview
- Repositorio de pesos fusionados: https://huggingface.co/Encevra/Athena-27B-Preview-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Web del autor: https://encevra.com
- Cuenta del autor en X: https://x.com/Encevra
- Referencia citada en los tags (arXiv:2110.01799): https://arxiv.org/abs/2110.01799
