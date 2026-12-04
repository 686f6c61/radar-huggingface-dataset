# miles76/Inkling-2-Mini-Cyber-Coder-Lora

## Resumen

Inkling-2-Mini-Cyber-Coder-Lora es un adaptador LoRA fusionado publicado por el usuario miles76 sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo completo entrenado desde cero, sino el resultado de combinar cuatro adaptadores especializados (Pi, Hermes, Antiloop y Cyber) mediante una fusión ponderada de pesos LoRA. El objetivo declarado es reunir capacidades de uso de herramientas y razonamiento agéntico con un ajuste fino en ciberseguridad y una reducción de rechazos.

El artefacto pesa aproximadamente 0,1 GB y contiene 17.498.112 parámetros en formato safetensors, lo que corresponde al conjunto de pesos del adaptador, no al modelo base. La model card indica que solo se modifican las proyecciones de atención (q/k/v/o_proj) y, en el componente Cyber, las capas 4 a 23; los expertos MoE y el proyector de visión del modelo base permanecen intactos, lo que sugiere que Inkling-2-Mini es un modelo multimodal con arquitectura MoE.

Su relevancia es limitada y experimental: no tiene descargas ni likes, se publicó en diciembre de 2026 y la información disponible es escasa. Resulta útil como ejemplo de composición de adaptadores LoRA para tareas de agente y seguridad, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base transformer MoE multimodal |
| Parametros totales | 17.498.112 (pesos del adaptador) |
| Parametros activos | no disponible (depende del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF f16 (via convert_lora_to_gguf.py); el base admite Q4_K_M segun la model card |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El adaptador se construye mediante una fusión ponderada de LoRA (`merge_loras_weighted`) con pesos `[0.5, 0.5, 1.0, 1.0]` para los componentes Pi, Hermes, Antiloop y Cyber respectivamente. El rango se calcula automáticamente como el máximo de los rangos de origen y puede incrementarse en módulos solapados. Los módulos objetivo son las proyecciones de atención: q/k/v/o_proj en Pi, Hermes y Antiloop, y o_proj en las capas 4 a 23 para el componente Cyber. Los expertos MoE y el proyector de visión del modelo base no se modifican.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en los adaptadores de origen. La model card señala que el componente Cyber alcanza su mejor comportamiento con un factor de escala de aproximadamente 1,55 (valor de empalme oficial), mientras que la escala estándar de PEFT (alpha/r = 2,0) produce un efecto más suave. El componente Antiloop está orientado a estabilidad y prevención de bucles.

## Capacidades

- Uso de herramientas y razonamiento agéntico, heredado de los adaptadores Pi y Hermes.
- Estabilidad en generación multi-turno gracias al componente Antiloop.
- Ajuste en ciberseguridad con reducción de rechazos, aportado por el componente Cyber.
- Modificación limitada a proyecciones de atención, por lo que las capacidades multimodales del base (proyector de visión) se conservan teóricamente intactas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos de razonamiento explícitos ni etiquetas think en la model card.

## Casos de uso

- Automatización de tareas de agente: el adaptador incorpora los componentes Pi y Hermes, pensados para tool calling y razonamiento multi-paso, por lo que puede integrarse en harnesses de agentes sobre el modelo base.
- Análisis de seguridad ofensiva y defensiva en entornos controlados: el componente Cyber reduce rechazos en consultas de ciberseguridad, útil para laboratorios de pentesting con supervisión humana.
- Generación de scripts de auditoría: combinado con el base multimodal, permite procesar capturas o diagramas junto a texto para redactar scripts de reconocimiento.
- Estabilización de conversaciones largas: el componente Antiloop mitiga bucles repetitivos en pipelines de atención automatizada.
- Experimentación en investigación sobre composición de LoRA: sirve como caso de estudio de fusión ponderada de adaptadores con distintos rangos y módulos objetivo.
- Despliegue ligero en local: al ser un adaptador de 0,1 GB, puede cargarse junto a una cuantización GGUF del base en llama.cpp u Ollama para pruebas en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa aproximadamente 0,1 GB en safetensors; el requisito real depende del modelo base Inkling-2-Mini.
- VRAM estimada para inferencia: no disponible, al no conocerse el tamaño del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin los datos del base; la model card menciona cuantizaciones Q4_K_M del base, lo que sugiere que puede caber en GPUs de consumo con suficiente VRAM.
- Opciones de despliegue: PEFT con transformers y PyTorch (bfloat16), llama.cpp, Ollama y LM Studio mediante conversión a GGUF con `convert_lora_to_gguf.py` y carga con `--lora`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Cyber-Coder-Lora | 17,5 M (adaptador) | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| sergiogmn/Inkling-2-Mini-Cyber-LoRA | no disponible | no disponible | no disponible | Hugging Face (origen del componente Cyber) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base thinkingmachines/Inkling-2-Mini.
- Solo se modifican proyecciones de atención; el resto de pesos del base determina el comportamiento final.
- La reducción de rechazos del componente Cyber puede producir respuestas inapropiadas en dominios sensibles; requiere supervisión y filtros adicionales en producción.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones publicadas.
- Idiomas soportados y contexto no documentados.
- La licencia apache-2.0 se hereda del base y de los adaptadores de origen; conviene verificar las licencias de cada componente antes de uso comercial.
- El repositorio no tiene descargas ni validación comunitaria; se trata de un artefacto experimental.
- La model card menciona un modelo GGUF denominado Unbound-v3.1-Q4_K_M como base compatible, sin más detalles sobre su procedencia.

## Enlaces

- [Hugging Face: miles76/Inkling-2-Mini-Cyber-Coder-Lora](https://huggingface.co/miles76/Inkling-2-Mini-Cyber-Coder-Lora)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Adaptador de origen Cyber: sergiogmn/Inkling-2-Mini-Cyber-LoRA](https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-LoRA)
