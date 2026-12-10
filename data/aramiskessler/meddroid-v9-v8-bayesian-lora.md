# aramiskessler/meddroid-v9-v8-bayesian-lora

## Resumen

MedDroid v9 es un adaptador LoRA publicado por el usuario aramiskessler sobre el modelo base `unsloth/medgemma-4b-it-unsloth-bnb-4bit`, una versión cuantizada en 4 bits de MedGemma 4B instruct, el modelo multimodal médico de Google derivado de la familia Gemma. El adaptador se distribuye como un repositorio PEFT de aproximadamente 0,1 GB, lo que confirma que no contiene los pesos completos del modelo base sino únicamente las matrices de bajo rango entrenadas.

La model card es una plantilla estándar de Hugging Face sin cumplimentar: todos los apartados de descripción, datos de entrenamiento, evaluación y uso previsto aparecen como "More Information Needed". Los únicos datos técnicos verificables provienen de los metadatos del repositorio: las etiquetas indican que el adaptador se entrenó combinando SFT (supervised fine-tuning) y GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, y que se utilizaron las librerías TRL y Unsloth sobre PEFT 0.22.0.

El nombre del repositorio incluye el término "bayesian", pero no hay documentación que explique a qué se refiere (posiblemente a un enfoque de inferencia bayesiana, calibración de incertidumbre o simplemente una etiqueta del autor). El modelo tiene cero descargas y cero likes en el momento de la consulta, y no se ha publicado información sobre licencia, idiomas soportados ni resultados de evaluación. Se trata, por tanto, de un artefacto experimental de investigación sin validación pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only multimodal (MedGemma 4B instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base MedGemma 4B tiene aproximadamente 4 000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base MedGemma 4B soporta contextos de varios miles de tokens (consultar la model card de MedGemma) |
| Tipos de cuantizacion | El modelo base referenciado está cuantizado en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MedGemma 4B instruct, un transformer decoder-only de la familia Gemma adaptado al dominio médico por Google, que combina capacidades de texto e imagen. El repositorio base utilizado (`unsloth/medgemma-4b-it-unsloth-bnb-4bit`) es una versión optimizada por Unsloth con cuantización de 4 bits para reducir requisitos de memoria durante el entrenamiento y la inferencia.

Según las etiquetas del repositorio, el entrenamiento combinó dos fases: SFT (supervised fine-tuning) sobre pares instrucción-respuesta y GRPO (Group Relative Policy Optimization), un algoritmo de RL que optimiza recompensas relativas dentro de grupos de respuestas generadas, popularizado por DeepSeek. No se especifican el número de tokens de entrenamiento, la composición del dataset, los hiperparámetros (rango LoRA, alpha, learning rate) ni si se aplicaron técnicas de DPO o RLHF adicionales. La referencia al enfoque "bayesian" del nombre no está documentada en la model card.

## Capacidades

- Generación de texto conversacional en dominio médico, heredada del modelo base MedGemma 4B instruct.
- Procesamiento de imágenes médicas (radiografías, dermatología, histopatología) si el adaptador preserva las capacidades multimodales del base, aunque no está confirmado en la documentación.
- Razonamiento clínico y respuesta a preguntas médicas, presumiblemente reforzado mediante SFT y GRPO.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el modelo base Gemma soporta múltiples idiomas, pero no se confirma para este adaptador).
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en ajuste fino médico: el adaptador sirve como ejemplo reproducible de pipeline SFT + GRPO con Unsloth y TRL sobre MedGemma 4B, útil para investigadores que quieran replicar la receta.
- Experimentación académica con LoRA sobre modelos médicos cuantizados: permite estudiar el efecto del RL (GRPO) frente a SFT puro en tareas clínicas de dominio restringido.
- Prototipado de asistentes clínicos en entornos controlados: podría emplearse para generar borradores de respuestas a preguntas médicas, siempre con supervisión humana y sin uso clínico directo.
- Evaluación comparativa de adaptadores: como punto de comparación frente a otros LoRA médicos publicados sobre MedGemma o Gemma.
- Docencia y formación: ilustra cómo se publica un adaptador PEFT en Hugging Face y cómo se documenta (o no) un experimento de ajuste fino.
- Base para futuros ajustes: el adaptador puede servir como punto de partida para fusiones o entrenamientos adicionales, dado su reducido tamaño (0,1 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base MedGemma 4B. En cuantización 4 bits (bnb-4bit) se estiman entre 3 y 4 GB de VRAM para los pesos, más overhead de activaciones y KV cache (típicamente 1-3 GB adicionales según longitud de contexto).
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4 o superiores para inferencia cómoda en 4 bits; A100 o H100 para entrenamiento o inferencia en precisión completa.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 con cuantización 4 bits.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM (si se fusiona el adaptador), llama.cpp/Ollama (requiere conversión a GGUF tras fusionar), TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aramiskessler/meddroid-v9-v8-bayesian-lora | Adaptador sobre 4B | No disponible | No disponible | Hugging Face, 0 descargas |
| unsloth/medgemma-4b-it-unsloth-bnb-4bit (base) | ~4B | No disponible en esta ficha | Sujeta a la licencia de MedGemma | Hugging Face, ampliamente utilizado |
| MedGemma 4B instruct (original de Google) | ~4B | No disponible en esta ficha | Términos de uso de Health AI Developer Foundations | Hugging Face / Vertex AI |
| Otros LoRA médicos sobre Gemma | Variable | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativos para este adaptador concreto.

## Limitaciones y advertencias

- La model card está sin cumplimentar: no hay información sobre datos de entrenamiento, evaluación, sesgos ni uso previsto, lo que impide auditar el modelo.
- Riesgo elevado de alucinación en dominio médico, agravado por la falta de evaluación publicada.
- No apto para uso clínico ni diagnóstico: no hay validación regulatoria ni evidencia de seguridad.
- Licencia no especificada: no se puede confirmar el uso comercial; además, la licencia del modelo base MedGemma impone sus propias restricciones (términos de Health AI Developer Foundations de Google).
- El término "bayesian" del nombre no está documentado; no debe asumirse calibración de incertidumbre sin evidencia.
- Idiomas soportados no confirmados; el rendimiento en castellano es desconocido.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- El adaptador debe combinarse con el modelo base exacto (`unsloth/medgemma-4b-it-unsloth-bnb-4bit`) para funcionar; no es un modelo autónomo.
- Posible dependencia de la versión de PEFT (0.22.0) y de Unsloth para la carga correcta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aramiskessler/meddroid-v9-v8-bayesian-lora
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- MedGemma (Google): https://huggingface.co/google/medgemma-4b-it
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de TRL (GRPO): https://huggingface.co/docs/trl
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Referencia Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
