# kkt94/Llama-V-JEPA-LM-Llama3.1-8B

## Resumen

Llama-V-JEPA-LM-Llama3.1-8B es un modelo video-lenguaje desarrollado por kkt94 que acopla un codificador de video con modelo del mundo V-JEPA 2.1 (ViT-g congelado) a Llama-3.1-8B-Instruct mediante un "puente espectral" que convierte cada clip de 32 fotogramas en 1.024 tokens visuales. Resuelve el problema de que el modelo de lenguaje razonablemente sepa leer la dinámica temporal de un video (dirección, velocidad, orden, cambio de estado) y no solo su apariencia estatica.

Su relevancia actual radica en el enfoque de entrenamiento: supervisión contrafactual. Se generan variantes balanceadas en respuestas a partir de transformaciones de pixeles de videos publicos, de modo que la respuesta queda fijada por construccion y solo cambia la forma en que la escena evoluciona, lo que obliga al modelo a apoyarse en las representaciones dinamicas del codificador de mundo. Se entrenó con 4,53 millones de muestras publicas y se publica con soporte de inferencia rapida (FlashAttention 2) y servicio con vLLM, SGLang y TokenSpeed.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo multimodal video-lenguaje: codificador de video V-JEPA 2.1 (ViT-g, congelado) + puente espectral + LLM Llama-3.1-8B-Instruct |
| Parámetros totales | 9.068.286.976 (metadatos del Hub, incluye pesos del repositorio) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (solo se publican pesos safetensors; el modelo base Llama 3.1 admite las cuantizaciones habituales de su ecosistema) |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (librería transformers, código personalizado `jepa_llm`) |

## Arquitectura y entrenamiento

El modelo combina un codificador de video V-JEPA 2.1 con arquitectura ViT-g (variante grande de Vision Transformer) con Llama-3.1-8B-Instruct, conectados por un puente espectral que proyecta cada clip de 32 fotogramas a 1.024 tokens visuales. El codificador funciona como modelo del mundo: extrae representaciones de la dinamica espacio-temporal de la escena y no de los fotogramas individuales. Los pesos del codificador de video se mantienen congelados durante el ajuste del LLM.

El entrenamiento emplea supervisión contrafactual: se aplican transformaciones a nivel de pixel sobre videos publicos para generar variantes con respuestas balanceadas, cuyo valor queda determinado por construccion y difiere solo en cómo cambia la escena. El conjunto de entrenamiento suma 4,53 millones de muestras publicas e incluye la partición FGQA de PLM-Video-Human, un dataset generado con Llama 3.2. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Respuesta a preguntas sobre video (video question answering) en modo texto-video a texto: razonamiento temporal sobre clips de 32 fotogramas.
- Comprensión de dinámicas de escena: dirección de movimiento, velocidad, orden de eventos y cambios de estado, apoyada en el codificador de modelo del mundo V-JEPA.
- Percepción de movimiento y comparación entre videos o pares de clips (la model card reporta evaluaciones en MotionBench, MVP, Vinoground video y texto).
- Comprensión de acciones en video (evaluación en SSv2 en formato de elección múltiple).
- Hereda del modelo base Llama-3.1-8B-Instruct las capacidades de instrucción en inglés; no se documentan en la información disponible capacidades específicas de tool calling, agentes o modo de razonamiento.
- Solo inglés.

## Casos de uso

- Control de calidad en líneas de producción: el modelo puede recibir clips de 32 fotogramas de cámaras industriales y responder si una pieza sigue la secuencia de montaje correcta o si un brazo robótico realiza el movimiento esperado, gracias a la sensibilidad a dirección y orden del codificador de mundo.
- Análisis de seguridad vial con cámaras: pregunta sobre la velocidad relativa y la dirección de vehículos en clips cortos para detectar maniobras peligrosas; el codificador V-JEPA 2.1 aporta representaciones de movimiento que el LLM convierte en respuestas textuales auditables.
- Búsqueda y revisión de archivo audiovisual: indexar videos en clips de 32 fotogramas y formular preguntas en lenguaje natural sobre la secuencia de eventos, útil para archivistas que necesitan reconstruir qué ocurrió y en qué orden.
- Vigilancia de procesos de fabricación o logística: comparación de clips (pares de video) para detectar desviaciones frente a una referencia, aprovechando que el modelo se evalúa en tareas de comparación de pares (MVP, Vinoground).
- Generación de descripciones automáticas para accesibilidad: producir descripciones textuales de la manera y el orden en que ocurren las acciones en un video para transcripciones o subtitulado descriptivo.
- Evaluación de precisión temporal en pipelines de vision: como componente de razonamiento sobre salidas de detectores, p. ej. responder en qué momento cambia un estado o qué objeto se mueve primero, con una única ficha de 1.024 tokens visuales por clip que simplifica el presupuesto de contexto.
- Investigación en modelos del mundo y video-lenguaje: reproducción del paradigma de supervisión contrafactual con el código publicado en github.com/kkt94/Llama-V-JEPA-LM y el informe tecnico arXiv:2611.17831.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (ninguno verificado):

| Dataset | Métrica | Valor |
|---|---|---|
| MVBench | accuracy | 71,9 |
| PerceptionTest | accuracy | 75,0 |
| TVBench | accuracy | 71,8 |
| TempCompass | accuracy | 77,6 |
| TOMATO | accuracy | 55,5 |
| MotionBench | accuracy | 55,9 |
| NExT-QA | accuracy | 79,0 |
| MVP | pair accuracy | 57,6 |
| TemporalBench (binario) | accuracy | 72,3 |
| SSv2 (elección múltiple) | accuracy | 92,3 |
| Vinoground texto | text pair accuracy | 74,2 |
| Vinoground video | video pair accuracy | 63,0 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia de orden de magnitud, un LLM de 8B en bf16 necesita en torno a 16 GB solo para los pesos, a los que hay que sumar el codificador de video ViT-g y las activaciones de los 1.024 tokens visuales por clip; con cuantización de 4 bits la parte del LLM puede bajar a unos 5-6 GB, pero el codificador y el puente no se distribuyen en formato cuantizado.
- GPU recomendadas: no disponibles en la información proporcionada. El repositorio publica un espacio ZeroGPU, lo que indica que la inferencia cabe en GPUs de espacio compartido de Hugging Face Spaces.
- GPU de consumo: no confirmado; con cuantización del LLM podría intentarse en tarjetas de 24 GB (p. ej. RTX 4090), pendiente de validacion y sujeto al codificador de video.
- Despliegue: transformers con código personalizado `jepa_llm` y FlashAttention 2 (inferencia por lotes); servicio con vLLM, SGLang y TokenSpeed, según las instrucciones en `inference/` del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Llama3.1-8B | 9.068.286.976 | No disponible | MVBench 71,9; NExT-QA 79,0 (autor, no verificado) | Llama 3.1 Community License | Hugging Face, código en GitHub y demo ZeroGPU |
| Llama-V-JEPA-LM-Qwen3-4B (misma familia) | No disponible | No disponible | No disponible en la información | No disponible en la información | Demo en Hugging Face Spaces |
| Llama-V-JEPA-LM-Qwen3-30B-A3B (misma familia) | No disponible (MoE) | No disponible | No disponible en la información | No disponible en la información | Demo en Hugging Face Spaces |
| Llama-3.1-8B-Instruct (modelo base) | 8 mil millones | No aplica (texto) | No disponible en la información | Llama 3.1 Community License | Hugging Face |

No se dispone de datos de modelos video-lenguaje de otras familias en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- Solo inglés: la model card declara el idioma `en`; las consultas o videos con contenido en otros idiomas no están soportados de forma declarada.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); deben tomarse como indicativos.
- Riesgo de alucinación: no se documenta en la información disponible; al ser un modelo generativo basado en LLM, las respuestas sobre contenido no visible del video pueden ser inventadas.
- Sesgos: no documentados en la información disponible; el entrenamiento con 4,53 millones de muestras publicas de video puede heredar sesgos de esos datasets y del modelo base.
- Licencia: sujeta a la Llama 3.1 Community License y a la Llama 3.1 Acceptable Use Policy; requiere aceptar y respetar ambas, con las restricciones de uso de Meta.
- La inclusión de la partición FGQA de PLM-Video-Human (salida de Llama 3.2) hace que parte de los datos de entrenamiento esté sujeta a la Llama 3.2 Community License, que exige que los modelos entrenados con ella lleven el prefijo "Llama".
- El modelo requiere `trust_remote_code` en transformers por el código personalizado `jepa_llm`; es necesario auditar dicho código antes de ejecutarlo en entornos de producción.
- Cada clip se restringe a 32 fotogramas y 1.024 tokens visuales; videos largos deben segmentarse y no se detalla cómo se agrega la información entre segmentos.
- La longitud de contexto no consta en la información disponible, lo que impide planificar con precisión conversaciones de varios turnos.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.1-8B
- Paper: https://arxiv.org/abs/2611.17831
- Código e informe tecnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo ZeroGPU: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo Qwen3-4B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Demo Qwen3-30B-A3B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Política de uso Llama 3.1: https://www.llama.com/llama3_1/use-policy/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
