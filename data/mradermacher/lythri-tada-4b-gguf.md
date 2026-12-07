# mradermacher/Lythri-Tada-4B-GGUF

## Resumen

Lythri-Tada-4B es un modelo de lenguaje de aproximadamente 4.630 millones de parametros (4,628.569.635 segun los pesos en safetensors) orientado a conversacion afectiva, acompanamiento emocional, escritura creativa y despliegue en dispositivo. El modelo original lo desarrolla el usuario Lythri y esta publicado bajo licencia Apache 2.0; la version aqui descrita es una cuantizacion estatica en formato GGUF producida por mradermacher, un conocido publicador de cuantizaciones de la comunidad.

La ficha corresponde al repositorio mradermacher/Lythri-Tada-4B-GGUF, que ofrece el modelo base convertido a GGUF en una bateria de cuantizaciones que van desde Q2_K (3,1 GB) hasta f16 (9,4 GB), pasando por Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K y Q8_0. Esto permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, sin necesidad de GPU de datacenter.

El modelo esta etiquetado para ingles (language: en) y se presenta como orientado a soporte emocional, companion y conversacion on-device. No se dispone de informacion publica sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks en la documentacion proporcionada, por lo que varios apartados tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo causal, inferido del pipeline de transformers; no confirmado en la model card) |
| Parametros totales | 4.628.569.635 (~4,63 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estaticas); versiones con imatrix en mradermacher/Lythri-Tada-4B-i1-GGUF |
| Idiomas soportados | ingles (segun el campo language de la model card); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Lythri/Lythri-Tada-4B) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Lythri/Lythri-Tada-4B en la documentacion proporcionada. El repositorio se publica con library_name transformers y la cuantizacion se ha generado mediante un pipeline de conversion a GGUF (convert_type: hf, output_tensor_quantised: 1, quantize_version: 2), lo que confirma que el modelo original esta en formato Hugging Face y es compatible con la pila de transformers.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o fine-tuning supervisado. Las etiquetas de la model card (emotional-support, companion, on-device, conversational, emotion, creative-writing) sugieren un ajuste orientado a conversacion empatica y escritura creativa, pero no se aportan detalles tecnicos sobre ese proceso. Cualquier afirmacion adicional sobre innovaciones arquitectonicas (atencion lineal, decodificacion especulativa, mezcla de expertos) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis declarado en soporte emocional y acompanamiento.
- Escritura creativa: la etiqueta creative-writing indica ajuste para narrativa, poesia o generacion literaria.
- Conversacion multi-turno orientada a empatia y tono afectivo (tags emotion, emotional-support).
- Despliegue on-device: las cuantizaciones Q4_K (3,5 GB) y Q5_K (3,7 GB) permiten ejecucion en equipos con 8 GB de RAM o VRAM.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en APIs compatibles con OpenAI.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Vision, audio o modos thinking: no disponibles.
- Capacidades multilingues: la model card solo declara ingles.

## Casos de uso

- Chatbot de acompanamiento emocional en aplicaciones moviles o de escritorio: el modelo esta etiquetado como emotional-support y companion, y sus cuantizaciones Q4_K (3,5 GB) caben en telefonos de gama alta y portatiles modestos, lo que permite conversacion privada sin enviar datos a la nube.
- Asistente conversacional offline para entornos con conectividad limitada: al ejecutarse con llama.cpp sobre GGUF, puede integrarse en dispositivos sin acceso permanente a internet.
- Generacion creativa de relatos y guiones: la etiqueta creative-writing sugiere uso para escritura asistida, borradores narrativos y ejercicios de estilo en ingles.
- Prototipado rapido de interfaces conversacionales: el tag endpoints_compatible permite levantarlo detras de una API compatible con OpenAI y sustituir modelos en pruebas de UX sin reescribir el cliente.
- Diario reflexivo o journaling asistido: un modelo afinado para tono empatico puede ayudar a estructurar pensamientos y redactar entradas personales, con la ventaja de ejecucion local.
- Educacion y practica de conversacion en ingles: como modelo pequeno y rapido, sirve para simulaciones de dialogo en entornos de aprendizaje de idiomas, siempre con supervision humana.
- Base para fine-tuning ligero: con 4,63 B de parametros y licencia Apache 2.0, es un punto de partida viable para ajustes especificos (LoRA/QLoRA) en dominios de acompanamiento o creatividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (aproximada, segun tamano del archivo GGUF y overhead de contexto):
  - Q2_K: ~3,1 GB de pesos, ~4-5 GB en total con contexto moderado.
  - Q3_K_M: ~3,3 GB de pesos, ~4-5 GB en total.
  - IQ4_XS: ~3,4 GB de pesos, ~4,5-5,5 GB en total.
  - Q4_K_M: ~3,5 GB de pesos, ~5-6 GB en total (recomendado para uso general).
  - Q5_K_M: ~3,7 GB de pesos, ~5,5-6,5 GB en total.
  - Q6_K: ~3,9 GB de pesos, ~6-7 GB en total.
  - Q8_0: ~5,0 GB de pesos, ~7-8 GB en total.
  - f16: ~9,4 GB de pesos, ~11-12 GB en total.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 2060 Super); 8-12 GB para Q8_0 o f16 (RTX 3070, RTX 4070, RTX 4080). En datacenter, A100/H100 no son necesarias para este tamano, aunque pueden usarse para servir multiples instancias.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas, y en CPU con 8 GB de RAM usando Q4_K.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI (por el tag endpoints_compatible). Tambien puede servirse con vLLM o TGI si se usa el modelo base en safetensors en lugar del GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; en un modelo de 4,6 B con Q4_K en GPU de consumo es razonable esperar decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lythri-Tada-4B (este) | ~4,63 B | no disponible | Apache 2.0 | safetensors, GGUF | Enfocado a soporte emocional y creatividad; solo ingles declarado |
| Modelos de ~4 B de la familia Qwen (Qwen3-4B) | ~4 B | no disponible en esta ficha | Apache 2.0 (segun version) | safetensors, GGUF | Uso general, multilingue; no especializado en empatia |
| Modelos de ~3-4 B de la familia Llama (Llama 3.2 3B) | ~3,2 B | no disponible en esta ficha | Llama Community License | safetensors, GGUF | Uso general; licencia con restricciones de uso comercial |
| Modelos de ~4 B de la familia Gemma (Gemma 3 4B) | ~4 B | no disponible en esta ficha | Gemma Terms of Use | safetensors, GGUF | Uso general; requiere aceptar terminos |

Los datos de contexto y rendimiento de los modelos comparables no se han verificado en la informacion proporcionada; se indican como no disponibles para no inventar cifras. La comparativa se limita a tamano, licencia y disponibilidad de formatos.

## Limitaciones y advertencias

- Modelo especializado en soporte emocional: no debe presentarse como sustituto de ayuda psicologica o medica profesional; conviene incluir avisos y mecanismos de derivacion en produccion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de 4,6 B, puede generar informacion incorrecta, especialmente en temas factuales o de salud.
- Idioma: la model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Contexto: no se ha publicado la longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones largas ni de documentos extensos.
- Sesgos: no se han publicado evaluaciones de sesgo; los modelos afinados para conversacion empatica pueden reforzar estereotipos o respuestas excesivamente complacientes.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las cuantizaciones no incluyen garantias; conviene revisar la model card original de Lythri/Lythri-Tada-4B por si anade condiciones.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S pueden degradar notablemente la coherencia; para produccion se recomienda Q4_K_M o superior.
- Repositorio de cuantizacion: el mantenimiento depende de mradermacher; para cambios futuros, la fuente de verdad es el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lythri-Tada-4B-GGUF
- Modelo base: https://huggingface.co/Lythri/Lythri-Tada-4B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Lythri-Tada-4B-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Lythri-Tada-4B-GGUF
- DOI asociado: https://doi.org/10.5281/zenodo.23179311
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
