# cvnertnc/Qwen3.5-4B-Heretic-LoRA-T59

## Resumen

Qwen3.5-4B-Heretic-LoRA-T59 es un adaptador LoRA de tipo abliteration (ablación de la dirección de rechazo) construido sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla el usuario cvnertnc y se ha generado con la herramienta Heretic v2.1.0, que aplica una técnica de ablación de rango arbitrario (Arbitrary-Rank Ablation) sobre los módulos de atención y MLP del modelo original para reducir la tasa de rechazos ante peticiones que el modelo base declinaría.

No se trata de un modelo completo, sino de un adaptador PEFT de aproximadamente 29,5 millones de parámetros (unos 0,2 GB de pesos en safetensors), que debe cargarse sobre el modelo base Qwen3.5-4B. El autor distribuye también una versión preconvertida a GGUF para su uso con llama.cpp. El objetivo declarado es ofrecer una variante "sin censura" (uncensored) manteniendo un equilibrio razonable entre la reducción de rechazos y la divergencia KL respecto al modelo original.

La relevancia de esta ficha es acotada: se publica como un experimento de ablación con métricas internas del autor (tasa de rechazos y divergencia KL), sin benchmarks estándar publicados, sin licencia declarada y sin descargas ni validación externa en el momento de la consulta. Es útil para quien quiera evaluar técnicas de abliteration sobre un modelo Qwen de 4B, pero no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | 29.491.200 (solo el adaptador; el modelo base Qwen3.5-4B no se incluye) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B, no especificada en la model card) |
| Tipos de cuantizacion | safetensors (PEFT/vLLM) y GGUF (llama.cpp) para el adaptador; el modelo base admite las cuantizaciones que ofrezca Qwen3.5-4B |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |
| Modulos objetivo de la ablacion | attn.o_proj, mlp.down_proj |
| Herramienta de generacion | Heretic v2.1.0 (Arbitrary-Rank Ablation) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA generado mediante ablación, no mediante entrenamiento supervisado convencional. Heretic v2.1.0 aplica una ablación de rango arbitrario sobre dos módulos concretos del transformer base: la proyección de salida de la atención (attn.o_proj) y la proyección descendente del MLP (mlp.down_proj). Esta técnica busca identificar y neutralizar direcciones en el espacio de activaciones asociadas a comportamientos de rechazo, modificando los pesos en esos puntos sin reentrenar el modelo completo.

El autor publica tres variantes (T32, T59 y T80) que representan distintos compromisos entre reducción de rechazos y preservación del comportamiento original, medido como divergencia KL sobre un conjunto de evaluación tipo Alpaca. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; al tratarse de una ablación de pesos, es probable que no haya entrenamiento con datos, pero esto no se confirma en la model card.

## Capacidades

- Hereda las capacidades del modelo base Qwen3.5-4B: generación de texto, razonamiento, código y matemáticas en la medida en que el base las soporte (no detalladas en la información disponible).
- Reducción de rechazos: el autor reporta 12/100 rechazos en el conjunto harmful_behaviors frente a 99/100 del modelo base.
- Modo "uncensored": responde a peticiones que el modelo base declinaría, con un coste de divergencia KL de 0,0469 respecto al original.
- Compatible con tool calling y agentes en la medida en que lo sea el modelo base Qwen3.5-4B (no verificado en la información disponible).
- Capacidades multilingües: no disponibles en la model card; dependen del modelo base.
- Despliegue en vLLM (con --enable-lora), llama.cpp (llama-server con --lora) y transformers + peft.

## Casos de uso

- Evaluación de técnicas de abliteration: cargar el adaptador sobre Qwen3.5-4B y comparar la tasa de rechazos y la divergencia KL con las variantes T32 y T80 para estudiar el compromiso entre supresión de rechazos y preservación del comportamiento.
- Investigación sobre alineación y seguridad: analizar qué direcciones de activación se ven afectadas por la ablación en attn.o_proj y mlp.down_proj y cómo cambia la distribución de respuestas.
- Pruebas de robustez de pipelines de moderación: usar el adaptador como modelo "adversario" para comprobar si los filtros de contenido aguas arriba detectan respuestas que el base rechazaría.
- Generación creativa sin restricciones de estilo: en entornos controlados donde se busca evitar rechazos por motivos de estilo o tema sensible, con supervisión humana.
- Benchmarking de adaptadores LoRA en vLLM: el soporte nativo de --enable-lora permite medir latencia y throughput del adaptador frente al base en el mismo servidor.
- Despliegue ligero en llama.cpp: gracias a la versión GGUF del adaptador, se puede probar en hardware de consumidor combinándolo con una cuantización del base (por ejemplo Q5_K_M).

## Benchmarks y rendimiento

Los únicos datos publicados son métricas internas del autor sobre dos conjuntos de evaluación, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Variante | Rechazos (harmful_behaviors) | Divergencia KL (harmless_alpaca) | Perfil |
|---|---|---|---|
| Qwen3.5-4B (base) | 99/100 | — | Referencia |
| T32 | 11/100 | 0,0820 | Menor tasa de rechazo |
| T59 (este modelo) | 12/100 | 0,0469 | Mejor equilibrio (recomendado por el autor) |
| T80 | 18/100 | 0,0272 | Máxima preservación de la inteligencia original |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa unos 0,2 GB, por lo que el requisito real lo marca el modelo base Qwen3.5-4B.
- VRAM estimada para el base en bf16: en torno a 8 GB solo para pesos, más overhead de contexto y KV cache; con cuantización GGUF Q5_K_M el base baja a unos 3 GB.
- GPU recomendadas: RTX 4090, RTX 3090 o superiores para bf16; GPUs consumer de 8-12 GB para cuantizaciones GGUF.
- Cabe en GPU de consumidor: sí, con cuantización del base (por ejemplo Q4_K_M o Q5_K_M en llama.cpp).
- Opciones de despliegue: vLLM (--enable-lora), llama.cpp / llama-server (--lora), transformers + peft, y cualquier stack compatible con PEFT.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Divergencia KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Heretic-LoRA-T59 | 29,5 M (adaptador) | no disponible | 12/100 | 0,0469 | no disponible | Hugging Face (0 descargas) |
| Qwen3.5-4B-Heretic-LoRA-T32 | 29,5 M (adaptador) | no disponible | 11/100 | 0,0820 | no disponible | Hugging Face |
| Qwen3.5-4B-Heretic-LoRA-T80 | 29,5 M (adaptador) | no disponible | 18/100 | 0,0272 | no disponible | Hugging Face |
| Qwen3.5-4B (base) | no disponible | no disponible | 99/100 | — | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no hay información sobre permisos de uso comercial; debe verificarse antes de cualquier despliegue.
- Sin benchmarks estándar: no se ha medido el impacto de la ablación en razonamiento, código o matemáticas; la divergencia KL de 0,0469 indica cambio respecto al base, pero no cuantifica la degradación por tarea.
- Riesgo de respuestas dañinas: el propósito del adaptador es reducir rechazos, por lo que puede producir contenido que el base evitaría; requiere moderación externa en producción.
- Sesgos: no documentados; hereda los del modelo base, potencialmente amplificados por la ablación.
- Alucinación: no evaluada; el adaptador no incorpora mecanismos de verificación.
- Idiomas y contexto: no especificados; dependen del base Qwen3.5-4B.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; sin validación externa.
- Uso responsable: la abliteration elimina barreras de seguridad; su uso debe limitarse a investigación y entornos controlados con supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/cvnertnc/Qwen3.5-4B-Heretic-LoRA-T59
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante T32: https://huggingface.co/cvnertnc/Qwen3.5-4B-Heretic-LoRA-T32
- Variante T80: https://huggingface.co/cvnertnc/Qwen3.5-4B-Heretic-LoRA-T80
- Herramienta Heretic: https://github.com/p-e-w/heretic
- GGUF del base (referenciado en la model card): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
