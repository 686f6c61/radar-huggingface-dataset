# hadeis/customer-support-qwen25-3b-sft-v2

## Resumen

hadeis/customer-support-qwen25-3b-sft-v2 es un ajuste fino (SFT) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario hadeis y publicado en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit) y se ha entrenado con Unsloth y la librería TRL de Hugging Face, según indica la model card. Su nombre sugiere una especialización en atención al cliente, aunque la model card no documenta el conjunto de datos ni el procedimiento de entrenamiento.

Se trata de un transformer decoder-only de la familia Qwen2 con 3.085.938.688 parámetros totales (aproximadamente 3,09 mil millones), pesos en safetensors y licencia Apache 2.0. El repositorio ocupa 8,4 GB y acumula 63 descargas y 0 likes en el momento de la consulta. Es relevante como ejemplo de ajuste fino ligero sobre un modelo pequeño e instructivo, pero la documentación publicada es mínima y no permite verificar su calidad ni su comportamiento real.

La información disponible es escasa: no hay datos sobre el dataset de entrenamiento, hiperparámetros, evaluación ni idiomas soportados más allá de la etiqueta "en" de la model card. Por tanto, esta ficha distingue explícitamente entre lo que se conoce del modelo base Qwen2.5-3B-Instruct y lo que el autor documenta del ajuste fino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, según la documentación oficial de Qwen) |
| Tipos de cuantización | no disponible en la model card; el modelo base de partida está en bnb-4bit |
| Idiomas soportados | inglés (etiqueta "en" de la model card); el modelo base Qwen2.5 soporta multilingüismo, pero el ajuste fino no lo documenta |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE), características de la familia Qwen2. El autor parte de la variante cuantizada en 4 bits de Unsloth y entrena con Unsloth y TRL, lo que según la model card permite un entrenamiento "2x más rápido". No se especifican el número de tokens de entrenamiento, la composición del dataset, la longitud de secuencia ni si hubo etapas de RLHF o DPO posteriores.

La model card no documenta innovaciones técnicas propias del ajuste fino ni detalles sobre el dataset de atención al cliente que sugiere el nombre del modelo. Tampoco se indica si se aplicaron técnicas como LoRA, QLoRA o entrenamiento completo; únicamente se menciona el uso de Unsloth y TRL. Cualquier afirmación sobre el proceso de entrenamiento más allá de esto sería especulativa.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y respuesta a instrucciones, presumiblemente reforzados por el ajuste fino SFT, aunque no hay evaluación publicada.
- Generación de código y matemáticas: capacidad presente en el modelo base Qwen2.5, no verificada tras el ajuste fino.
- Soporte de tool calling y function calling: el modelo base Qwen2.5 lo soporta; el ajuste fino no lo documenta.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste fino.
- Capacidades multilingües: la model card solo declara inglés; el modelo base soporta varios idiomas, pero el ajuste fino no lo confirma.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Prototipado de asistentes de atención al cliente en inglés: el modelo, por su nombre y tamaño, está pensado para conversaciones de soporte; su ventana de contexto heredada del base (hasta 32.768 tokens según Qwen) permitiría hilos multi-turno, aunque no está verificado tras el ajuste.
- Experimentación académica con SFT ligero: sirve como ejemplo reproducible de ajuste fino con Unsloth y TRL sobre un modelo de 3B, útil para comparar metodologías de entrenamiento.
- Despliegue en entornos con recursos limitados: con ~3,09 mil millones de parámetros, puede ejecutarse en GPU de consumo si se cuantiza, lo que facilita pruebas locales de chatbots.
- Generación de respuestas de borrador en inglés para agentes humanos: el modelo puede proponer respuestas que un operador revise, reduciendo el tiempo de redacción en flujos de soporte.
- Clasificación y enrutamiento de consultas: un modelo instructivo de 3B puede etiquetar tickets por tema o urgencia en inglés, aunque requeriría evaluación previa.
- Base para nuevos ajustes finos: al estar bajo Apache 2.0, puede servir como punto de partida para especializaciones adicionales en dominios concretos.
- Evaluación comparativa de modelos pequeños: útil en pipelines de benchmarking interno para contrastar calidad frente a otros modelos de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación, y la búsqueda web no aporta datos sobre el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 6,2 GB solo para pesos (3,09B × 2 bytes); en cuantización de 8 bits, unos 3,1 GB; en 4 bits, unos 1,6 GB, más overhead de activaciones y caché KV.
- GPU recomendadas: para fp16, una GPU con al menos 8-10 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para cuantización 4 bits, cabe en GPU de consumo con 4-6 GB (RTX 3050, GTX 1660 con 6 GB, aunque con margen ajustado).
- Cabe en GPU de consumo: sí, especialmente cuantizado; en fp16 requiere al menos 8 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama si se generan pesos GGUF; el repositorio solo incluye safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hadeis/customer-support-qwen25-3b-sft-v2 | 3,09B | no disponible (base: 32.768) | Apache 2.0 | Hugging Face, 63 descargas | Ajuste fino SFT sin evaluación publicada |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Meta-Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, muy usado | Requiere aceptar licencia; contexto mayor |
| google/gemma-2-2b-it | 2,61B | 8.192 tokens | Gemma Terms of Use | Hugging Face, muy usado | Menor tamaño, contexto más corto, licencia con restricciones |

## Limitaciones y advertencias

- Documentación insuficiente: la model card no describe el dataset, los hiperparámetros ni la evaluación, por lo que no se puede verificar la calidad del ajuste fino.
- Riesgo de alucinación: como todo modelo generativo de 3B, puede producir respuestas plausibles pero incorrectas, especialmente en dominios especializados.
- Sesgos: no se han documentado análisis de sesgo; el modelo base Qwen2.5 puede heredar sesgos de sus datos de entrenamiento.
- Limitaciones de idioma: la model card solo declara inglés; el uso en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento, no documentados.
- Contexto: no se confirma la longitud de contexto efectiva tras el ajuste fino; el valor de 32.768 tokens corresponde al modelo base.
- Producción: sin benchmarks ni pruebas de robustez, no se recomienda su despliegue en producción sin una evaluación propia exhaustiva.
- Fecha de creación: el repositorio figura creado en 2026-11-26, lo que puede indicar metadatos inconsistentes o un modelo muy reciente; conviene verificar la procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/hadeis/customer-support-qwen25-3b-sft-v2
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentación de TRL: https://huggingface.co/docs/trl
- Modelo oficial Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
