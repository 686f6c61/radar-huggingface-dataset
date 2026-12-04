# jaydeepb/qwen2.5-1.5b-owm-run2

## Resumen

qwen2.5-1.5b-owm-run2 es un ajuste fino (fine-tuning) del modelo base Qwen2.5-1.5B, desarrollado por Jaydeep Borkar en el marco de un trabajo de investigacion sobre memorizacion en modelos de lenguaje. El modelo se ha entrenado durante una epoca sobre una muestra de un millon de secuencias de 128 tokens del dataset OpenWebMath, un corpus de contenido matematico extraido de la web. No es un modelo pensado para uso general, sino un artefacto experimental disenado para validar un clasificador que predice que secuencias memorizara un modelo antes de que se le entrene.

El trabajo asociado, titulado "Predicting Memorization Before Fine-Tuning Language Models" y firmado por Borkar, Mireshghallah y Smith, se presento en EACL 2027. Esta es la "Run 2" del estudio: se entrena sobre una muestra distinta de la usada en la Run 1, y sirve para comprobar si el clasificador entrenado con la Run 1 predice correctamente que secuencias memoriza esta segunda ejecucion. La relevancia es, por tanto, metodologica: aporta evidencia empirica sobre la predictibilidad de la memorizacion en el ajuste fino.

Arquitectonicamente hereda la estructura transformer decoder-only de Qwen2.5-1.5B, con 1.543.714.304 parametros reales segun los pesos en safetensors. El contexto nativo del modelo base es de 32.768 tokens, aunque el entrenamiento de este ajuste se realizo con secuencias de solo 128 tokens. La licencia es Apache 2.0 y los pesos estan en formato safetensors, compatibles con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), heredada de Qwen2.5-1.5B |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento de ajuste con secuencias de 128 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos publicados son safetensors en precision completa; al derivar de Qwen2.5 admite cuantizacion GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y sesgo de atencion QKV (caracteristico de la familia Qwen2). No incorpora mezcla de expertos ni mecanismos de atencion lineal; es un modelo denso convencional de 1.500 millones de parametros.

El ajuste fino se realizo durante una sola epoca sobre una muestra de un millon de secuencias de 128 tokens extraidas de OpenWebMath, con tasa de aprendizaje 5e-5 y schedule coseno. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el objetivo del entrenamiento es puramente de investigacion sobre memorizacion, no de mejora de capacidades. La innovacion tecnica del trabajo no reside en el modelo sino en el clasificador que predice, antes del entrenamiento, que secuencias seran memorizadas; este modelo es el sujeto de validacion de dicha prediccion.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen2.5-1.5B.
- Razonamiento matematico basico y resolucion de problemas aritmeticos, reforzado por el dominio del corpus de ajuste (OpenWebMath).
- Generacion de codigo y comprension de lenguaje tecnico, capacidades presentes en el modelo base.
- Soporte de tool calling y function calling: disponible en el modelo base Qwen2.5, aunque no se garantiza su preservacion tras el ajuste fino sobre un corpus puramente matematico.
- Capacidades conversacionales basicas (tag conversational en el repositorio).
- Capacidades multilingues: no documentadas para este ajuste; el modelo base Qwen2.5 soporta multiples idiomas, pero el ajuste puede haber degradado el rendimiento fuera del dominio matematico en ingles.
- Modo thinking, vision o audio: no disponibles.
- Capacidad de memorizacion de secuencias del corpus de entrenamiento, que es precisamente el objeto de estudio del modelo.

## Casos de uso

- Investigacion sobre memorizacion: el modelo sirve como sujeto experimental para validar clasificadores que predicen que secuencias memorizara un modelo tras el ajuste fino. Es su proposito principal y el unico documentado por los autores.
- Reproduccion de experimentos de EACL 2027: permite replicar los resultados del paper "Predicting Memorization Before Fine-Tuning Language Models" comparando las predicciones del clasificador con la memorizacion real de esta Run 2.
- Auditoria de privacidad en ajuste fino: util para estudiar como secuencias concretas de un corpus publico quedan memorizadas y que implicaciones tiene para la filtracion de datos sensibles en pipelines de entrenamiento.
- Evaluacion de tecnicas de mitigacion de memorizacion: sirve como linea base para probar metodos de deduplicacion, regularizacion o filtrado de datos antes del ajuste fino.
- Analisis de olvido catastrofico: al ajustarse sobre un corpus estrecho (matematicas en ingles), permite medir la degradacion de capacidades generales del modelo base y cuantificar el olvido.
- Docencia y experimentacion academica: modelo pequeno (1.500 millones de parametros) que cabe en hardware modesto y permite a estudiantes reproducir experimentos de memorizacion sin grandes recursos de computo.
- Generacion de texto matematico en ingles: uso secundario, limitado al dominio del corpus de ajuste, para completar pasajes de contenido matematico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de memorizacion cuantificada; el paper asociado es la fuente donde deberian consultarse dichos resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6-2 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): alrededor de 1 GB de pesos, con un consumo total de 2-3 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para fp16; una RTX 4090 o A100/H100 no son necesarias pero ofrecen mayor throughput.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas, y en configuraciones de 4 bits incluso en GPUs con 4-6 GB.
- Opciones de despliegue: transformers (libreria nativa del repositorio), text-generation-inference (tag text-generation-inference), vLLM, llama.cpp y Ollama mediante conversion a GGUF, y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-owm-run2 | 1.543.714.304 | 32.768 (base); ajuste con 128 | Ajuste fino experimental sobre OpenWebMath para estudio de memorizacion | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1.500 millones aprox. | 32.768 | Modelo base generalista, alineado para uso conversacional | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500 millones aprox. | 32.768 | Version instruida del base, con alineacion | Apache 2.0 | Hugging Face |
| Modelos de ~1.5B de la familia Llama o Gemma | ~1.000-2.000 millones | Variable | Modelos generalistas de tamano similar | Licencias propias (Llama, Gemma) | Hugging Face |

La comparacion relevante es con el modelo base Qwen2.5-1.5B: este ajuste no busca superarlo en capacidades, sino servir como objeto de estudio de memorizacion. Frente a modelos generalistas del mismo tamano, pierde rendimiento fuera del dominio matematico en ingles y gana especificidad en el corpus de ajuste, ademas de su valor como artefacto de investigacion reproducible.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion; su proposito es estudiar memorizacion, no ofrecer un asistente general.
- Sesgos conocidos: hereda los sesgos del modelo base Qwen2.5-1.5B y los del corpus OpenWebMath, que esta sesgado hacia contenido matematico en ingles de fuentes web.
- Riesgo de alucinacion: elevado, especialmente fuera del dominio matematico, ya que el ajuste estrecho puede degradar la fidelidad general del modelo base.
- Limitaciones de contexto: aunque el modelo base soporta 32.768 tokens, el ajuste se realizo con secuencias de 128 tokens, por lo que el comportamiento con contextos largos no esta validado y puede ser deficiente.
- Limitaciones de idioma: el entrenamiento se realizo sobre un corpus predominantemente en ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior al del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es adecuado para produccion y su uso comercial carece de sentido practico dada su naturaleza experimental.
- Caveat de produccion: la memorizacion de secuencias del corpus de entrenamiento es un comportamiento esperado y buscado en este modelo; no debe usarse para generar contenido que pueda reproducir datos de entrenamiento de forma literal.
- Sin datos de benchmarks ni evaluaciones de seguridad publicadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/qwen2.5-1.5b-owm-run2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Paper: https://arxiv.org/abs/2611.38437
