# Antajitters/held-out-rules-current-3242-s4-nocot

## Resumen

Held-out Rules Current-3242 S4 No-CoT es un adaptador PEFT/LoRA publicado por el usuario Antajitters que ajusta Llama 3.2 3B Instruct (en la variante cuantizada a 4 bits de Unsloth) para una tarea muy concreta: generar respuestas finales sobre un experimento de filtrado de reglas en un grafo de conocimiento del dominio energetico. No es un modelo independiente ni un asistente generalista, sino un artefacto de investigacion que forma parte de una familia de experimentos denominada held-out-rules, cuyo codigo y resultados completos viven en un repositorio de GitHub.

El adaptador se entrena bajo la condicion S4 (oracle), en la que el prompt incluye la pregunta, la prueba guardada y el contexto de la etapa S3, con un presupuesto total de 60 hechos. La variante No-CoT supervisa al modelo para que emita directamente la respuesta final, sin cadena de razonamiento explicita, y se compara contra una variante CoT en el mismo conjunto de evaluacion. El interes actual reside en su valor metodologico: permite estudiar generalizacion a reglas no vistas, uso del contexto y fidelidad del razonamiento generado en un entorno controlado y reproducible.

El modelo base aporta la arquitectura transformer decoder-only de Llama 3.2 3B, con aproximadamente 3.200 millones de parametros y una ventana de contexto nativa de 128.000 tokens, aunque el entrenamiento del adaptador se limita a secuencias de 8.192 tokens. El repositorio ocupa unos 0,1 GB, coherente con un adaptador LoRA y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA sobre proyecciones q, k, v, o, gate, up y down |
| Parametros totales | Aproximadamente 3.200 millones en el modelo base; el adaptador LoRA es una fraccion adicional (rank 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 8.192 tokens de longitud maxima de secuencia durante el entrenamiento del adaptador |
| Tipos de cuantizacion | Base cargado en 4 bits (bnb-4bit de Unsloth); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Llama 3.2 (hereda las restricciones de la licencia comunitaria de Meta) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.2 3B Instruct, un transformer decoder-only con atencion causal estandar, RoPE y normalizacion RMSNorm, en su version cuantizada a 4 bits de Unsloth. El ajuste se realiza mediante QLoRA en 4 bits con rango 16, alpha 32 y dropout 0,05, atacando las proyecciones de atencion (q, k, v, o) y de la MLP (gate, up, down). Se entrenan 3 epocas con semilla 42 sobre 4.190 filas de entrenamiento, con 500 de validacion y 1.172 de test, y un tiempo de entrenamiento registrado de 2,82 horas. La longitud maxima de secuencia es de 8.192 tokens.

La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: la condicion S4 es una condicion oracle que combina la pregunta con la prueba guardada y el contexto de la etapa S3 dentro de un presupuesto de 60 hechos, y la variante No-CoT supervisa la respuesta directa sin objetivo de cadena de razonamiento. Esto permite medir, con el mismo conjunto de test, la diferencia entre generar CoT y no generarlo. La model card reporta que la variante CoT obtiene resultados ligeramente peores que No-CoT en este setup (Hits@Hard -2,30%, F1 -1,91%, exactitud -2,30%, precision -2,04%). El entrenamiento es supervisado (SFT); no se documenta RLHF ni DPO.

## Capacidades

- Generacion de respuestas finales sobre preguntas de un grafo de conocimiento energetico, bajo el esquema de prompt del experimento held-out-rules.
- Razonamiento de filtrado de reglas en un contexto acotado de 60 hechos, con condicion oracle S4.
- Modo de respuesta directa (No-CoT), sin emision de cadena de razonamiento; la variante CoT del mismo experimento si emite etiquetas think.
- Soporte del chat template de Llama 3.2 Instruct, heredado del modelo base.
- Capacidades generales residuales del modelo base (generacion de texto en ingles, conversacion basica), aunque no son el objetivo del adaptador.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion sobre generalizacion a reglas no vistas: el adaptador sirve para reproducir el experimento held-out-rules y medir Hits@Hard, F1 macro y exactitud de conjunto exacto sobre el split Current-3242, comparando condiciones S1-S4 y variantes CoT/No-CoT.
- Estudio de fidelidad del razonamiento: al disponer de una variante No-CoT y otra CoT con el mismo conjunto de test, permite analizar si la cadena de razonamiento generada es post-hoc y no fiel, usando las puntuaciones de un juez GPT automatizado.
- Evaluacion de uso del contexto en grafos de conocimiento: con un presupuesto fijo de 60 hechos y contexto S3, se puede medir cuanto del contexto recuperado utiliza realmente el modelo al responder.
- Reproduccion de experimentos academicos: el repositorio incluye evaluation_results.json y training_summary.json, lo que facilita replicar el pipeline con semilla 42 y 3 epocas en entornos de investigacion.
- Analisis de coste/beneficio de CoT: dado que No-CoT supera a CoT en este setup, el adaptador sirve como evidencia para decidir si merece la pena generar cadenas de razonamiento en tareas de filtrado de reglas con contexto oracle.
- Pruebas de robustez de adaptadores LoRA pequenos: con 0,1 GB de repositorio y 2,82 horas de entrenamiento, es un banco de pruebas asequible para estudiar como afectan rank, alpha y dropout al rendimiento en tareas de razonamiento acotado.
- Docencia y formacion: util como ejemplo practico de QLoRA con Unsloth y PEFT sobre Llama 3.2 3B, incluyendo carga del adaptador con PeftModel y aplicacion del chat template.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test held-out de 1.172 ejemplos, condicion S4, variante No-CoT:

| Metrica | No-CoT |
|---|---:|
| Hits@Hard | 88,99% |
| F1 macro | 88,83% |
| Exactitud de conjunto exacto | 79,18% |
| Precision macro | 91,70% |

Diferencias medidas CoT menos No-CoT en el mismo setup:

| Metrica | Diferencia CoT - No-CoT |
|---|---:|
| Hits@Hard | -2,30% |
| F1 macro | -1,91% |
| Exactitud | -2,30% |
| Precision macro | -2,04% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y los datos anteriores son especificos del split y del formato de prompt del experimento, por lo que no deben interpretarse como capacidad general de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 2 GB de pesos; con overhead de activaciones y cache KV para 8.192 tokens, se estiman entre 4 y 6 GB en consumer GPU. En FP16 el modelo base requeriria unos 6,4 GB solo en pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para inferencia local; A100 o H100 para entrenamiento o evaluacion a gran escala.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM usando carga en 4 bits, y en configuraciones de 12-16 GB con mayor margen.
- Opciones de despliegue: transformers con PEFT y bitsandbytes (metodo documentado en la model card), vLLM tras fusionar el adaptador con el modelo base, llama.cpp/Ollama tras conversion a GGUF del modelo fusionado, y TGI con soporte de adaptadores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tiempo de entrenamiento registrado es de 2,82 horas para 3 epocas sobre 4.190 filas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Held-out Rules Current-3242 S4 No-CoT (este) | ~3,2 B (base) + LoRA | 8.192 tokens de entrenamiento; 128.000 en el base | Adaptador LoRA para filtrado de reglas en grafo de conocimiento | Llama 3.2 | Hugging Face, 0 descargas, 0 likes |
| Llama 3.2 3B Instruct (modelo base) | ~3,2 B | 128.000 tokens | Asistente generalista multilingue | Llama 3.2 | Ampliamente disponible |
| Variante CoT del mismo experimento | ~3,2 B (base) + LoRA | 8.192 tokens de entrenamiento | Mismo setup con cadena de razonamiento supervisada | Llama 3.2 | Hugging Face (mismo autor) |
| Adaptadores QLoRA genericos sobre Llama 3.2 3B | ~3,2 B (base) + LoRA | Variable | Ajuste de dominio o de tarea | Llama 3.2 | Hugging Face |

La comparativa directa con modelos de proposito general no es significativa: este adaptador esta disenado para un esquema de prompt y un split concretos, y su rendimiento (Hits@Hard 88,99%) no es trasladable a tareas abiertas. Frente al modelo base, la diferencia es de especializacion, no de capacidad bruta.

## Limitaciones y advertencias

- Los resultados son especificos del split Current-3242 y del formato de prompt empaquetado; no establecen capacidad general de razonamiento.
- Las cadenas de razonamiento generadas son salidas post-hoc y no estan garantizadas como fieles, incluso cuando la respuesta final es correcta.
- Las puntuaciones de fidelidad dependen de un juez GPT automatizado y pueden contener error del evaluador.
- La condicion S1 no tiene hechos visibles en el prompt, por lo que la fidelidad al contexto queda indefinida en ese setup.
- El adaptador hereda las limitaciones, la licencia y los requisitos de uso aceptable de Llama 3.2, incluida la licencia comunitaria de Meta para uso comercial.
- Solo soporta ingles segun la model card; no se documenta soporte multilingue.
- No esta pensado como asistente general ni como fuente de consejo factual; su uso fuera del experimento puede producir respuestas sin garantia de correccion.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos de sesgo en la informacion disponible; al ser un ajuste sobre Llama 3.2, hereda los sesgos del modelo base.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni validacion externa.
- La fecha de creacion indicada (2026-12-09) es posterior a la fecha actual de referencia habitual, lo que conviene verificar antes de citar el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Antajitters/held-out-rules-current-3242-s4-nocot
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Codigo y resultados del experimento: https://github.com/jeanpetitY/held-out-rules/tree/tib-rule-filtering-experiments
- Repositorio del proyecto held-out-rules: https://github.com/jeanpetitY/held-out-rules
