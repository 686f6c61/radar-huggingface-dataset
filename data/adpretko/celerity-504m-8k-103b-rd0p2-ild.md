# adpretko/celerity-504m-8k-103b-rd0p2-ild

## Resumen

Celerity 504M 8K es un modelo de lenguaje de 504 millones de parámetros del autor adpretko, publicado en Hugging Face bajo arquitectura propietaria "celerity" con código personalizado (requiere `trust_remote_code=True`). Según la model card, corresponde al experimento `cp_504_msl8k_103b/rd_0.2_ild_cbcore2.6.0`, entrenado con un dataset de 103B de tokens ("corrected 103B dataset") y una longitud máxima de secuencia de 8K (indicada en el nombre del experimento como "8K").

El modelo se distribuye en bfloat16 para inferencia y proviene del checkpoint final `checkpoint_18608.mdl` convertido con la revisión `0e3d5d375695293479df9d2a3717f05f71a345b4`, con detalles de procedencia en `training_provenance.json`. Las siglas "RD 0.2" e "ILD" aluden a tasas máximas de dropout según la model card, no a técnicas de alineación como RLHF o DPO.

Es relevante principalmente como artefacto de investigación sobre el entrenamiento y escalado de la familia Celerity en contexto de 8K, no como modelo listo para producción: no hay pipeline declarado, licencia, idiomas soportados ni benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Celerity (familia propietaria; requiere código personalizado `trust_remote_code=True`); detalles internos no disponibles |
| Parametros totales | 504M (según el identificador del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 8K (indicado en el nombre del modelo y del experimento `msl8k`) |
| Tipos de cuantizacion | No disponible (se distribuye en bfloat16; no se publican variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch (`.mdl`) convertidos a bfloat16 para inferencia; el repositorio ocupa 1.0 GB |

## Arquitectura y entrenamiento

La model card indica que la arquitectura pertenece a la familia "celerity", cargada mediante código personalizado (`trust_remote_code=True`), con 504M de parámetros y una longitud máxima de secuencia de 8K. No se documenta en la información disponible si es un transformer denso, MoE, híbrido o SSM, ni se detallan mecanismos como atención lineal o decodificación especulativa.

El experimento, identificado como `cp_504_msl8k_103b/rd_0.2_ild_cbcore2.6.0`, se entrenó sobre un dataset "corregido" de 103B de tokens. Los valores "RD 0.2" e "ILD" se describen como probabilidades máximas de dropout. El checkpoint final es `checkpoint_18608.mdl`, convertido con la revisión `0e3d5d375695293479df9d2a3717f05f71a345b4` y exportado a bfloat16 para inferencia. No se informa de fases de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto autoregresiva en bfloat16 (según la model card, se debe usar `model.eval()` en inferencia).
- Ventana de contexto de hasta 8K tokens, adecuada para documentos o conversaciones de tamaño medio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre escalado de la familia Celerity: el modelo sirve como referencia reproducible del experimento `cp_504_msl8k_103b/rd_0.2_ild_cbcore2.6.0` para estudiar el efecto del tamaño del dataset (103B tokens) y de los parámetros de dropout en modelos de 504M.
- Evaluación de código personalizado en Hugging Face: útil para validar la carga con `trust_remote_code=True` y auditar el paquete de código incluido en el repositorio antes de adoptarlo en un pipeline.
- Experimentos de ajuste fino (fine-tuning) en una sola GPU: con 504M de parámetros y pesos en bfloat16 (1.0 GB en disco), cabe holgadamente en GPU de consumo para pruebas de LoRA o full fine-tuning acotado.
- Generación de texto asistida en prototipos internos: con 8K de contexto puede procesar prompts moderadamente largos, siempre que se valide previamente la calidad de salida y los sesgos del modelo.
- Estudio de reproducibilidad de entrenamiento: el archivo `training_provenance.json` permite verificar la cadena de entrenamiento y conversión del checkpoint `checkpoint_18608.mdl`.
- Servido local de bajo coste en entornos de laboratorio: al ser un modelo de 504M, puede desplegarse en CPU o GPU pequeñas para generar texto de prueba sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 1 GB solo para pesos, más el estado de inferencia (KV cache para 8K de contexto añade un coste adicional no cuantificado en la información disponible).
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos 2-3 GB de VRAM debería ser suficiente en bfloat16, y GPUs como RTX 3060, RTX 4090, A100 o H100 lo soportan con amplio margen.
- GPU de consumo: sí, cabe en GPU de consumo modestas por su tamaño de 504M de parámetros.
- Opciones de despliegue: carga mediante PyTorch con `trust_remote_code=True` y `model.eval()`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible (depende del código personalizado y del formato `.mdl`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este modelo) | 504M | 8K | No disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de ~500M | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada para esta ficha.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial está permitido; no debe usarse en producción sin aclarar este punto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código arbitrario del repositorio; conviene auditar el código antes de cargarlo.
- No hay benchmarks, evaluación de sesgos ni datos de idioma; el riesgo de alucinación y la calidad real de las salidas no están medidos.
- El nombre del experimento incluye parámetros de dropout (RD 0.2 / ILD), lo que sugiere que es un artefacto de investigación más que un modelo optimizado para producción.
- Sin datos sobre idiomas soportados: no se puede asumir un buen rendimiento en castellano u otros idiomas.
- Repositorio recién creado (0 descargas, 0 likes), sin pipeline declarado ni documentación adicional fuera de la model card y `training_provenance.json`.
- Los pesos se encuentran en formato `.mdl` convertido a bfloat16; la singularidad del formato puede dificultar la integración con herramientas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-rd0p2-ild
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
