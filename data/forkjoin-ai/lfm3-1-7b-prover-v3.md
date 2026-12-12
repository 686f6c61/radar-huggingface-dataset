# forkjoin-ai/lfm3-1.7b-prover-v3

## Resumen

`forkjoin-ai/lfm3-1.7b-prover-v3` es un adaptador LoRA (PEFT) publicado por el usuario forkjoin-ai sobre el modelo base `LiquidAI/LFM3-1.7B`. Por el nombre se infiere una especialización orientada a demostración automática de teoremas (prover), aunque la model card no documenta explícitamente el objetivo, los datos de entrenamiento ni los resultados. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo completo, por lo que su uso requiere descargar por separado el modelo base de LiquidAI.

El modelo base LFM3-1.7B pertenece a la familia LFM3 de Liquid AI, con 1.700 millones de parámetros y una arquitectura híbrida que combina capas convolucionales y atención. El adaptador se distribuye en formato safetensors y es compatible con la librería `transformers` mediante PEFT 0.22.0. La licencia del adaptador no está declarada, lo que impide confirmar si su uso comercial es posible.

La relevancia de esta ficha es limitada por la escasez de información publicada: la model card es una plantilla sin rellenar, no hay descargas ni valoraciones, y no se han divulgado benchmarks. Se trata de un artefacto experimental de un tercero, sin validación pública conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido (LiquidAI/LFM3-1.7B) |
| Parametros totales | 1,7 mil millones (modelo base); tamaño del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones que soporte LFM3-1.7B) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango (rango y alpha no documentados) que se aplica sobre el modelo base LiquidAI/LFM3-1.7B. LFM3 es una arquitectura híbrida de Liquid AI que combina capas convolucionales con mecanismos de atención, diseñada para ofrecer inferencia eficiente en dispositivos con recursos limitados. El adaptador modifica un subconjunto de pesos del modelo base y debe cargarse junto con él mediante `PeftModel`.

No se dispone de información sobre los datos de entrenamiento del adaptador: ni el número de tokens, ni la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o supervisión con trazas de demostración. Tampoco se documentan hiperparámetros, régimen de precisión ni duración del entrenamiento. La única referencia técnica es la versión de PEFT utilizada (0.22.0).

## Capacidades

- Generación de texto condicionada por el adaptador sobre el modelo base LFM3-1.7B.
- Especialización probable en demostración de teoremas o razonamiento formal, inferida únicamente del sufijo "prover" del identificador; no confirmada por la model card.
- Capacidades heredadas del modelo base (generación, razonamiento básico, posible soporte multilingüe) no verificadas para este adaptador.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación en demostración automática de teoremas: cargar el adaptador sobre LFM3-1.7B y evaluar su comportamiento en tareas de prueba formal, dado que el nombre sugiere esa especialización, aunque no hay validación publicada.
- Investigación en ajuste fino eficiente: servir como ejemplo de adaptador LoRA de bajo rango aplicado a un modelo híbrido de 1,7B para estudiar transferencia de conocimiento en dominios matemáticos.
- Reproducción de pipelines PEFT: integrar el adaptador en flujos de `transformers` + PEFT 0.22.0 para validar compatibilidad de versiones y carga de pesos.
- Ajuste adicional (continued fine-tuning): partir del adaptador como inicialización para un entrenamiento posterior en un corpus propio de matemáticas o lógica formal.
- Evaluación comparativa de adaptadores: contrastar su rendimiento frente a otros adaptadores sobre el mismo modelo base en tareas de razonamiento simbólico.
- Prototipado en entornos con recursos limitados: al tratarse de un modelo de 1,7B, puede ejecutarse en GPU de consumo una vez cuantizado, lo que permite pruebas rápidas de conceptos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el modelo base de 1,7B requiere aproximadamente 3,4 GB en FP16, unos 1,7 GB en INT8 y alrededor de 1 GB en cuantización de 4 bits. No se dispone de mediciones específicas para este adaptador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 4060, T4); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, especialmente con cuantización.
- Opciones de despliegue: `transformers` con PEFT para cargar el adaptador; llama.cpp u Ollama requerirían fusionar el adaptador con el modelo base y convertir a GGUF, lo que no está documentado para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| forkjoin-ai/lfm3-1.7b-prover-v3 | 1,7B (base) + adaptador LoRA | no disponible | no disponible | Hugging Face (0 descargas) |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | no disponible | Hugging Face |
| DeepSeek-Prover-V2 | no disponible | no disponible | no disponible | Hugging Face |
| Goedel-Prover | no disponible | no disponible | no disponible | Hugging Face |

La comparación con otros modelos "prover" es orientativa: no se dispone de datos de rendimiento del adaptador que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no hay información sobre objetivos, datos, evaluación ni uso previsto.
- La licencia no está declarada, por lo que no se puede confirmar el uso comercial ni la redistribución.
- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real es desconocido.
- El adaptador depende del modelo base LiquidAI/LFM3-1.7B; cualquier limitación del base (sesgos, alucinaciones, cobertura idiomática) se hereda.
- El repositorio tiene 0 descargas y 0 valoraciones, lo que indica ausencia de validación por parte de la comunidad.
- El identificador sugiere especialización en demostración de teoremas, pero no hay evidencia documentada de que funcione en esa tarea.
- Riesgo de alucinación en generación de pruebas formales: sin evaluación, no se puede descartar la producción de demostraciones inválidas.
- No se documentan restricciones de contexto ni idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/forkjoin-ai/lfm3-1.7b-prover-v3
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Paper de PEFT citado en los tags: https://arxiv.org/abs/1910.09700
