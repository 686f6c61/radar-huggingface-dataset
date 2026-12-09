# CompVis/latent-motion-alignment

## Resumen

MoTA (Motion Token Alignment) es una técnica de entrenamiento publicada por el grupo CompVis de la LMU de Múnich (con Björn Ommer como autor sénior) en NeurIPS 2026. No es un modelo generativo en sí, sino un conjunto de pesos auxiliares: un codificador de movimiento entrenado sobre espacios latentes de modelos de difusión de vídeo, junto con un decodificador de transiciones, que se utilizan para calcular una función de pérdida durante el entrenamiento de modelos de vídeo. La idea central es comparar el vídeo predicho y el vídeo real no en píxeles ni en el espacio latente del VAE, sino en un espacio de movimiento aprendido, lo que penaliza directamente las inconsistencias temporales y la falta de coherencia física en las generaciones.

El repositorio incluye dos variantes del codificador de movimiento: una condicionada por nivel de ruido para los latentes de LTX-2 y otra sin condicionamiento para los latentes de CogVideoX. Además, se publica un LoRA de rango 128 entrenado con la pérdida MoTA sobre CogVideoX-5B-I2V, que sirve como ejemplo de aplicación y como artefacto directamente utilizable para text-to-video y text+image-to-video.

La relevancia de esta publicación radica en que aborda uno de los problemas más persistentes de la difusión de vídeo: la deriva de movimiento y las transiciones físicamente implausibles. Al ofrecer la pérdida como pesos independientes y un LoRA de referencia, CompVis permite a otros equipos integrar MoTA en sus propios pipelines de entrenamiento sin reentrenar un codificador desde cero. El tamaño del repositorio (8,4 GB) corresponde principalmente a los pesos del codificador y del LoRA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de movimiento sobre latentes de vídeo (LTX-2 y CogVideoX) más decodificador de transiciones; LoRA sobre CogVideoX-5B-I2V |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors sin variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Mixta: codificadores y tokenizadores bajo MIT; LoRA de CogVideoX bajo licencia CogVideoX |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MoTA define una pérdida de alineamiento en el espacio de movimiento. Para ello entrena un codificador que proyecta secuencias de latentes de vídeo (procedentes de un VAE de difusión, en este caso LTX-2 o CogVideoX) a un espacio latente de movimiento compacto. La variante para LTX-2 está condicionada por el nivel de ruido, de modo que el codificador puede aplicarse a latentes ruidosos en distintos pasos del proceso de difusión; la variante para CogVideoX no incorpora ese condicionamiento. Sobre el codificador se añade un decodificador de transiciones que reconstruye el movimiento a partir del token latente, lo que da lugar al "motion tokenizer".

La pérdida MoTA compara los tokens de movimiento del vídeo predicho con los del vídeo de referencia y penaliza su divergencia, con un peso λ_align configurable. El LoRA publicado se entrenó con rango 128 y λ_align = 4 sobre CogVideoX-5B-I2V, en tareas de text-to-video y text+image-to-video sobre vídeo general. Los detalles sobre el volumen de datos de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Codificación de movimiento: extrae representaciones latentes de movimiento a partir de latentes de vídeo de LTX-2 y CogVideoX.
- Tokenización de movimiento: el motion tokenizer reconstruye transiciones a partir del token de movimiento, lo que permite auditar y comparar trayectorias.
- Pérdida de alineamiento para entrenamiento: proporciona una señal de supervisión utilizable en pipelines de difusión de vídeo para mejorar la coherencia temporal.
- LoRA listo para usar: el adaptador sobre CogVideoX-5B-I2V habilita text-to-video y text+image-to-video con la alineación de movimiento incorporada.
- Integración en PyTorch: carga mediante `torch.hub.load` con el parámetro `backbone` para seleccionar LTX-2 o CogVideoX.
- No incluye tool calling, function calling, agentes ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Mejora de la coherencia temporal en modelos de vídeo propios: integrar la pérdida MoTA en el bucle de entrenamiento de un modelo de difusión de vídeo para penalizar deriva de movimiento entre fotogramas consecutivos.
- Fine-tuning de CogVideoX con movimiento alineado: aplicar el LoRA publicado (rango 128, λ_align = 4) sobre CogVideoX-5B-I2V para obtener generaciones con transiciones más estables sin reentrenar el modelo base completo.
- Evaluación objetiva de generación de vídeo: usar el codificador de movimiento como métrica auxiliar que compare el movimiento del vídeo generado con el de una referencia, complementando métricas de píxeles o FVD.
- Investigación en representaciones de movimiento: emplear el motion tokenizer para estudiar cómo se codifica el movimiento en el espacio latente de distintos VAEs de vídeo (LTX-2 frente a CogVideoX).
- Adaptación a nuevos backbones: reentrenar el codificador de movimiento sobre los latentes de otro modelo de difusión de vídeo y reutilizar la pérdida MoTA en su entrenamiento.
- Control de calidad en pipelines de producción de vídeo: filtrar o puntuar clips generados según su coherencia de movimiento antes de publicarlos, usando el codificador como discriminador de transiciones.
- Reproducción de experimentos académicos: replicar los resultados del paper de NeurIPS 2026 con los pesos publicados y el código del repositorio de GitHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 8,4 GB, por lo que cargar todos los pesos en FP32 requeriría al menos ese orden de magnitud de memoria, aunque el uso típico carga solo el codificador o el LoRA necesarios.
- El LoRA de CogVideoX-5B-I2V se aplica sobre un modelo base de 5B parámetros; la inferencia de ese modelo base requiere GPU de gama alta.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del modelo base CogVideoX-5B, se requiere una GPU con suficiente VRAM para un modelo de 5B (A100, H100 o equivalentes).
- ¿Cabe en GPU de consumo? No disponible; depende del modelo base sobre el que se aplique el LoRA.
- Opciones de despliegue: carga vía `torch.hub` y uso con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoTA (este repo) | Pérdida y codificador de movimiento para difusión de vídeo | No disponible | No aplica | Mixta (MIT + CogVideoX) | Hugging Face + GitHub |
| CogVideoX-5B-I2V | Modelo de difusión de vídeo image-to-video | 5B | No aplica | CogVideoX License | Hugging Face |
| LTX-2 | Modelo de difusión de vídeo (backbone de latentes) | No disponible | No aplica | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre MoTA y alternativas de alineamiento de movimiento en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: es una pérdida y unos pesos auxiliares que deben integrarse en un pipeline de entrenamiento o aplicarse sobre un modelo base (CogVideoX-5B-I2V en el caso del LoRA).
- Licencia mixta: los codificadores y tokenizadores son MIT, pero el LoRA hereda la licencia de CogVideoX, con posibles restricciones para uso comercial que deben revisarse antes de desplegarlo.
- Dependencia del backbone: el codificador de LTX-2 está condicionado por nivel de ruido y el de CogVideoX no; no son intercambiables sin reentrenamiento.
- Sin datos publicados de benchmarks, sesgos, tasas de alucinación ni cobertura idiomática en la información disponible.
- El repositorio no incluye variantes cuantizadas ni documentación de latencia, lo que dificulta estimar costes de producción.
- Al ser un trabajo de NeurIPS 2026, el ecosistema de herramientas y ejemplos de terceros puede ser todavía reducido.

## Enlaces

- Hugging Face: https://huggingface.co/CompVis/latent-motion-alignment
- Repositorio GitHub: https://github.com/CompVis/latent-motion-alignment
- Licencia de CogVideoX-5B-I2V: https://huggingface.co/zai-org/CogVideoX-5b-I2V/blob/main/LICENSE
- Paper: Latent Motion Alignment for Video Diffusion (Stracke, Bauer, Ommer; NeurIPS 2026)
