# mradermacher/Mzansi-Qwen3.5-2B-GGUF

## Resumen

Mzansi-Qwen3.5-2B-GGUF es la version cuantizada en formato GGUF del modelo Mzansi-Qwen3.5-2B, un ajuste fino de la familia Qwen3.5 con 1.942.653.248 parametros (aproximadamente 2B) orientado a las lenguas oficiales de Sudafrica. El modelo base fue desarrollado por mrDayz y esta construido sobre la arquitectura Qwen3.5, empleando tecnicas de entrenamiento con Unsloth y quantisation-aware training (QAT). Esta version GGUF la publica mradermacher, conocido por generar cuantizaciones estaticas de modelos populares para su uso en llama.cpp y entornos de inferencia local.

El modelo aborda un problema concreto: la escasez de modelos de lenguaje que cubran adecuadamente las once lenguas oficiales de Sudafrica (ingles, afrikaans, zulu, xhosa, swati, ndebele del sur, sotho del norte, tswana, sotho del sur, tsonga y venda) y que ademas manejen de forma natural el code-switching y el registro coloquial propios de la conversacion cotidiana en la region. Con cerca de 2B parametros, esta pensado para despliegue en el edge y en hardware modesto.

La relevancia actual del modelo reside en su enfoque multilingue de bajos recursos combinado con un tamano compacto: permite ejecutar un asistente conversacional multilingue en dispositivos consumer, sin depender de APIs en la nube, manteniendo licencia Apache 2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5) |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, af, zu, xh, ss, nr, nso, tn, st, ts, ve |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Mzansi-Qwen3.5-2B se construye sobre la arquitectura Qwen3.5, un transformer denso de aproximadamente 2B parametros. El ajuste fino se realizo con Unsloth, una libreria optimizada para entrenamiento eficiente en memoria, y emplea quantisation-aware training (QAT), lo que permite que el modelo conserve buena parte de su calidad tras la cuantizacion a baja precision. Los tags de la model card indican un enfasis explicito en datos coloquiales y code-switching, es decir, texto que alterna entre lenguas dentro de una misma conversacion, un fenomeno muy comun en el contexto sudafricano.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla la longitud de contexto nativa. La version GGUF distribuida por mradermacher es una conversion estatica (convert_type hf) de los pesos del modelo base, con cuantizaciones generadas mediante llama.cpp; se indica ademas la existencia de cuantizaciones ponderadas/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en once lenguas sudafricanas, con especial atencion al registro coloquial.
- Manejo de code-switching: alternancia natural entre ingles, afrikaans y lenguas bantu dentro de un mismo intercambio.
- Conversacion multi-turno orientada a asistencia y dialogo.
- Inferencia local en entornos edge gracias a su tamano compacto y a las cuantizaciones disponibles.
- Compatibilidad con endpoints (tag endpoints_compatible) para integracion en servicios.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible (el modelo es de texto).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multilingue en Sudafrica: el modelo puede gestionar conversaciones en zulu, xhosa, afrikaans o ingles dentro del mismo hilo, adaptandose al registro coloquial del usuario, lo que reduce la friccion en mercados con alta diversidad linguistica.
- Asistentes de mensajeria para dispositivos moviles: con cuantizaciones Q4_K_M de 1,4 GB, puede embeberse en aplicaciones Android o en estaciones de trabajo modestas para ofrecer respuestas sin conexion.
- Traduccion informal y normalizacion de texto: util para preprocesar contenido generado por usuarios en redes sociales que mezcla lenguas, facilitando tareas posteriores de moderacion o analisis.
- Educacion y alfabetizacion: generacion de material de practica y respuestas en lenguas de bajos recursos donde los modelos grandes suelen tener cobertura deficiente.
- Prototipado rapido de chatbots regionales: al ser Apache 2.0 y ejecutable con llama.cpp u Ollama, permite validar productos conversacionales sin coste de API.
- Investigacion en NLP de bajos recursos: sirve como linea base reproducible para experimentos de code-switching y evaluacion multilingue en lenguas sudafricanas.
- Despliegue en entornos con conectividad limitada: su tamano permite servirlo en una sola GPU consumer o incluso en CPU con cuantizaciones Q2_K/Q3_K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q2_K/Q3_K_S), 1,4 GB (Q4_K_M), 2,2 GB (Q8_0) y 4,0 GB (f16), mas el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas; tambien en CPU con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base (safetensors) puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por tamano, se espera inferencia interactiva en GPU consumer, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mzansi-Qwen3.5-2B-GGUF | ~2B | no disponible | 11 lenguas sudafricanas + ingles | Apache 2.0 | GGUF |
| Qwen3.5-2B (base) | ~2B | no disponible | principalmente ingles/chino | Apache 2.0 (segun familia) | safetensors/GGUF |
| Gemma 2 2B | ~2,6B | 8K | multilingue amplio | Gemma license | safetensors/GGUF |
| Llama 3.2 1B | ~1,2B | 128K | multilingue amplio | Llama license | safetensors/GGUF |

La comparativa con modelos genericos de tamano similar es orientativa: la ventaja diferencial de Mzansi-Qwen3.5-2B es la cobertura especifica de lenguas sudafricanas y el registro coloquial, mientras que los modelos genericos suelen tener mejor rendimiento en benchmarks estandar pero cobertura muy limitada en esas lenguas. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de ~2B, el riesgo de generar contenido factualmente incorrecto es elevado, especialmente en tareas de conocimiento.
- Sesgos: el modelo se entrena con datos de una region concreta; pueden aparecer sesgos culturales, de genero o linguisticos derivados del corpus, no documentados en la informacion disponible.
- Cobertura desigual entre lenguas: es probable que el ingles y el afrikaans tengan mejor calidad que las lenguas bantu de menor representacion; no se aportan metricas por idioma.
- Contexto: se desconoce la longitud de contexto nativa, lo que limita la planificacion de casos de uso con documentos largos.
- Cuantizacion: las versiones Q2_K y Q3_K degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base mrDayz/Mzansi-Qwen3.5-2B y de la familia Qwen3.5.
- Produccion: sin benchmarks publicados ni evaluacion de robustez, no se recomienda su uso en dominios criticos sin validacion previa.
- El repositorio tiene 0 likes y fue creado recientemente; la madurez y el mantenimiento del modelo no estan garantizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mzansi-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-2B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Mzansi-Qwen3.5-2B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mzansi-Qwen3.5-2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
