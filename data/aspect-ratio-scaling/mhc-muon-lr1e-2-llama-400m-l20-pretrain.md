# aspect-ratio-scaling/mhc-muon-lr1e-2-llama-400M-L20-pretrain

## Resumen

`mhc-muon-lr1e-2-llama-400M-L20-pretrain` es un checkpoint de preentrenamiento de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros y 20 capas, desarrollado por el usuario `aspect-ratio-scaling` en el marco del proyecto OLMo-core. El nombre del repositorio indica que se trata de un experimento de investigación sobre arquitecturas LLaMA combinadas con el optimizador Muon (en lugar de AdamW) y una tasa de aprendizaje de 1e-2, dentro de un estudio más amplio sobre escalado de ratios de aspecto. No es un modelo listo para producción: es un artefacto de investigación que conserva el formato de checkpoint distribuido original tal y como lo generó el entrenamiento.

La relevancia de este repositorio es fundamentalmente metodológica. Publicar checkpoints crudos de experimentos de preentrenamiento permite reproducir resultados, auditar decisiones de entrenamiento y reutilizar pesos intermedios para fine-tuning o investigación comparativa de optimizadores. El modelo se entrenó con OLMo-core, la librería de entrenamiento de AI2, y se subió en el paso 7600 del entrenamiento, lo que sugiere que no se trata de un modelo final convergido sino de una instantánea intermedia.

Al tratarse de un checkpoint de investigación sin model card descriptiva, sin licencia declarada y sin pipeline de inferencia configurado, debe considerarse un recurso para desarrolladores e investigadores familiarizados con el ecosistema OLMo-core, no un modelo de uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo LLaMA (según nomenclatura del repositorio), 20 capas |
| Parametros totales | ~400M (según nombre del repositorio; no verificado en model card) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint crudo, no cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido OLMo-core (no safetensors ni GGUF); requiere `load_model_and_optim_state()` |
| Libreria | olmo-core |
| Tamano del repositorio | 2,5 GB (2,36 GiB de archivos seleccionados, 110 ficheros) |
| Paso de entrenamiento incluido | step7600 |
| Tokenizer incluido | sí, directorio `tokenizer/` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal con 20 capas y aproximadamente 400 millones de parámetros, según la convención de nombres del repositorio (`llama-400M-L20`). La innovación principal del experimento es el uso del optimizador Muon con una tasa de aprendizaje de 1e-2, en lugar del AdamW habitual en el preentrenamiento de modelos LLaMA. El prefijo `mhc` del nombre sugiere alguna variante arquitectónica o de inicialización específica del estudio, aunque la model card no la detalla. El entrenamiento se realizó con OLMo-core, el framework de AI2, y el checkpoint corresponde al paso 7600.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF o DPO, ni sobre innovaciones adicionales como decodificación especulativa o atención lineal. El repositorio conserva el layout original del checkpoint distribuido para garantizar la reproducibilidad y permitir una conversión posterior si fuera necesario. No se incluye el directorio `wandb/` por defecto.

## Capacidades

- Generación de texto causal: es un modelo de lenguaje autoregresivo entrenado para predicción del siguiente token.
- Capacidades de razonamiento, código o matemáticas: no evaluadas ni documentadas en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Al ser un checkpoint crudo de preentrenamiento, no se ha sometido a instrucción ni alineación, por lo que no cabe esperar comportamiento de asistente.

## Casos de uso

- Investigación sobre optimizadores: el checkpoint permite reproducir y comparar el efecto de Muon con lr=1e-2 frente a AdamW en modelos de ~400M, analizando curvas de pérdida y calidad de representaciones en el paso 7600.
- Estudio de escalado de ratios de aspecto: sirve como punto de partida para experimentos del proyecto `aspect-ratio-scaling`, comparando checkpoints de distintos tamaños y configuraciones.
- Fine-tuning desde un checkpoint intermedio: investigadores pueden cargar los pesos con `load_model_and_optim_state()` y continuar el entrenamiento con OLMo-core sobre dominios específicos.
- Conversión a formatos estándar: el layout original permite exportar a safetensors o GGUF mediante herramientas de OLMo-core, habilitando su uso en pipelines de inferencia una vez convertido.
- Baseline en estudios de eficiencia de entrenamiento: útil para medir throughput, uso de memoria y estabilidad del entrenamiento con Muon en GPUs consumer o de datacenter.
- Auditoría de reproducibilidad: al conservar el layout y el tokenizer originales, permite verificar resultados publicados en trabajos derivados del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~400M parámetros en fp16 requiere aproximadamente 0,8 GB de pesos; en fp32, unos 1,6 GB. El checkpoint distribuido incluye estado del optimizador y puede ocupar más al cargarse con OLMo-core.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede alojar el modelo en precisión completa; para entrenamiento o carga del checkpoint completo con estado del optimizador se recomienda A100, H100 o GPUs con 24 GB o más.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, 4060, 4070, 4080 o 4090, especialmente tras convertir a fp16 o cuantizar.
- Opciones de despliegue: OLMo-core para carga del checkpoint crudo; tras conversión, podría usarse con vLLM, llama.cpp, Ollama o TGI, aunque no hay scripts de conversión documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mhc-muon-lr1e-2-llama-400M-L20-pretrain | ~400M | no disponible | no disponible | Checkpoint OLMo-core | Repositorio HF (0 descargas) |
| OLMo 1B (AI2) | ~1B | 2048 | Apache 2.0 | Safetensors | HF, uso abierto |
| TinyLlama 1.1B | ~1.1B | 2048 | Apache 2.0 | Safetensors, GGUF | HF, ampliamente adoptado |
| Pythia 410M (EleutherAI) | ~410M | 2048 | Apache 2.0 | Safetensors | HF, orientado a investigación |

La comparación es aproximada: el checkpoint aquí descrito es un artefacto de investigación sin licencia declarada ni formato estándar, mientras que las alternativas son modelos publicados con licencias permisivas y pesos listos para `from_pretrained()`. No hay datos de rendimiento comparables.

## Limitaciones y advertencias

- No es un modelo utilizable con `from_pretrained()`: requiere OLMo-core y la función `load_model_and_optim_state()` para cargarse.
- Licencia no declarada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin información sobre sesgos, alucinación o comportamiento en producción; al ser un checkpoint de preentrenamiento, no está alineado ni instruido.
- Idiomas soportados no documentados; probablemente entrenado predominantemente en inglés, pero no confirmado.
- Contexto máximo desconocido; no se debe asumir una ventana larga.
- Checkpoint intermedio (step7600): no representa un modelo convergido ni final; su calidad puede ser inferior a la de un modelo completamente entrenado.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- El directorio `wandb/` no está incluido, lo que limita la trazabilidad del entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aspect-ratio-scaling/mhc-muon-lr1e-2-llama-400M-L20-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- No se han encontrado papers, blogs, repos adicionales ni demos en la información proporcionada.
