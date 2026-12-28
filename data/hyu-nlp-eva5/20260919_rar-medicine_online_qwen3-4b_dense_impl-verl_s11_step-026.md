# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-026

## Resumen
Este repositorio aloja un checkpoint de investigacion derivado de Qwen/Qwen3-4B-Instruct-2507, afinado dentro de una campana de RL con veRL (mecanismo de "online rubrics") sobre datos del dominio de medicina. Se corresponde con el paso 26 de 11 semillas del experimento `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, con el autor `hyu-nlp-eva5`. El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4.022.468.096 parametros (4B) y 40 capas aproximadas, con capacidad de generacion de texto conversacional, tool calling y modo razonamiento.

Aunque el autor lo publica con licencia Apache 2.0 y estructura estándar de transformers, la model card restringe explicitamente el uso a investigacion ("Research use only"). Al tratarse de un checkpoint intermedio de un pipeline de RL, no esta pensado como modelo de produccion, sino como material reproducible para investigacion sobre entrenamiento con rubricas en linea aplicado a tareas medicas.

Es relevante como muestra del ecosistema de modelos de razonamiento medico de pequeno tamano que surgen de metodos de refuerzo tipo GRPO/online-rubrics sobre modelos base compactos. Su utilidad practica depende de la evaluacion que realice el usuario en tareas medicas; no hay benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; admite cuantizacion posterior con herramientas como llama.cpp/GGUF o AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (en metadatos); la model card indica "Research use only" |
| Formato de pesos | safetensors (BF16); carpeta `original_checkpoint/` con ficheros veRL |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer causal denso con atencion por secuencias y la arquitectura estandar de la familia Qwen3, adaptada para tareas de instruccion y conversacion. El afinado se ha realizado mediante veRL, un framework de reinforcement learning para modelos de lenguaje, con una variante de entrenamiento con "rubricas en linea" (online rubrics) aplicada a datos del dominio de medicina. Se trata del paso 26 de una campana de 11 semillas, lo que indica un entrenamiento de refuerzo intermedio y controlado experimentalmente.

No hay informacion en la model card sobre volumen de tokens, composicion del dataset, esquemas RLHF/DPO, o innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). Por lo tanto, estos datos deben considerarse no disponibles y no conviene asumir valores concretos.

## Capacidades
- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.
- Razonamiento en modo "thinking" con etiquetas think, activo en Qwen3 cuando se solicita.
- Tool calling y function calling (capacidad del base Qwen3-4B-Instruct-2507).
- Generacion de codigo y matematicas a nivel propio de un 4B denso de Qwen3.
- Respuestas multilingues (no detalladas en esta ficha; los idiomas no estan explicitamente listados).
- Afinado especifico en datos medicos via refuerzo con rubricas online (datos del experimento del autor).
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso
- Investigacion en RL con rubricas para dominio medico: evaluar el efecto de la variante online rubrics en el paso 26 frente a checkpoints previos o semillas distintas, replicando el pipeline veRL.
- Estudio de dinamica de entrenamiento: comparar el paso 26 con otros pasos y semillas para analizar convergencia, derivas y calidad de las respuestas en q&a clinica.
- Generacion asistida de resumenes de notas clinicas: el modelo puede redactar resumenes de texto medico, siempre bajo supervision humana y con evaluacion experimental.
- Prototipado de asistentes medicos para triaje informativo: util en entornos de investigacion donde no se requiere produccion, usando cuantizacion int4/int8 para hardware de laboratorio.
- Evaluacion comparativa de checkpoints: usar el checkpoint como referencia en estudios de ablacion de metodos de RL aplicados a sanidad.
- Fine-tuning posterior: partir de este checkpoint para experimentos de RLHF/DPO con datos medicos propios, dado que se publica en safetensors BF16.
- Benchmark interno de robustez ante preguntas fuera de dominio: caracterizar tendencias de alucinacion en pares pregunta-respuesta medicos.

(Nota: los casos anteriores son propuestas de investigacion. La model card indica "Research use only"; cualquier uso sanitario asistencial requeriria validacion regulatoria y medica.)

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia en BF16: aproximadamente 8 a 10 GB de VRAM considerando pesos (4.022M * 2 bytes = ~8,0 GB) mas overhead de cache KV y activaciones; utilizable en una RTX 4090 (24 GB) o A100/H100.
- Inferencia en cuantizacion int8: ~4 a 5 GB de VRAM; cabe en RTX 4070/4080 y GPUs consumer de 8 GB con contexto moderado.
- Inferencia en cuantizacion int4 (GGUF Q4_K_M): ~2,5 a 3,5 GB de VRAM; cabe en RTX 3060 12 GB, RTX 4060 8 GB y equipos consumer de gama media.
- Despliegue: transformers (nativo), vLLM (recomendado para servidores), llama.cpp / Ollama (cuantizacion GGUF), TGI.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o inferencia con lotes grandes; RTX 4090/3090 para inferencia BF16; RTX 4060/3060 para cuantizacion int4.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible; por tamano, para un 4B denso con decodificacion en GPU consumer de gama alta se pueden esperar ordenes de decenas de tokens por segundo en BF16 e int4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-026 (este) | 4B denso | no disponible | sin benchmarks | Apache 2.0 / "Research use only" | checkpoint de investigacion |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B denso | no disponible en la informacion | benchmarks publicados por el autor del base | Apache 2.0 | publico |
| Llama 3.2 3B Instruct | 3B denso | 128k tokens (segun ficha del autor) | benchmarks publicados | Llama Community License | publico |
| Gemma 2 2B Instruct | 2B denso | 8k tokens aprox. | benchmarks publicados | Gemma Terms | publico |

Nota: los datos de contexto y rendimiento de los modelos comparables no provienen de esta busqueda; consulte sus respectivas fichas antes de usarlos operativamente.

## Limitaciones y advertencias
- Checkpoint intermedio de un pipeline de RL (paso 26 de 11 semillas): no es un modelo final estable ni validado para produccion.
- "Research use only" indicado por el autor en la model card, pese a la licencia Apache 2.0 en metadatos; conviene tratar la restriccion como limite para uso sanitario o comercial.
- Afinado con datos medicos: riesgo elevado de alucinacion en dosis, diagnosticos y tratamientos; no debe usarse para decisiones clinicas sin revision por profesionales.
- Idiomas soportados no explicitados en la informacion: no garantizar calidad multilingue fuera del idioma base.
- Longitud de contexto no explicitada: no asumir ventanas largas sin verificar la herencia del base Qwen3-4B-Instruct-2507.
- Sesgos propios de datos medicos de origen no especificado: no hay informacion sobre la composicion del dataset, lo que impide auditar fuentes potenciales de sesgo.
- El directorio `original_checkpoint/` contiene solo pesos, sin optimizador ni estado de entrenamiento completo, lo que limita la reproducibilidad bit-a-bit del proceso.
- Sin resultados de benchmarks publicados: no hay evidencia objetiva de mejora frente al base Qwen3-4B-Instruct-2507.

## Enlaces
- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-026
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- veRL (framework de RL): no disponible en la busqueda proporcionada.
