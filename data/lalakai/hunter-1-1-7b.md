# Lalakai/Hunter-1-1.7B

## Resumen

Hunter 1.7B es un modelo de lenguaje causal de 1.707.657.216 parametros desarrollado por Lalakai Labs, obtenido mediante un ajuste fino (fine-tuning) del modelo base XHToken/Spark-X2.5-1.7B. Esta especializado en trabajo de seguridad defensiva: triaje de incidentes, respuesta a preguntas de respuesta a incidentes (IR) y razonamiento causal sobre rutas de ataque. Es el modelo mas pequeno de la serie Hunter 1 y esta disenado para ejecutarse en portatiles convencionales.

El modelo se distribuye con los pesos en BF16 safetensors y el adaptador LoRA ya fusionado en los pesos, por lo que no requiere cargar un adaptador por separado. Emplea una arquitectura propietaria (`Spark2_5ForCausalLM`) que exige `trust_remote_code=True` para su carga con transformers. Su ventana de entrenamiento es de solo 1.024 tokens y esta entrenado exclusivamente en ingles.

Su relevancia actual radica en que ofrece capacidades de asistencia en ciberseguridad defensiva en un formato muy compacto (3,4 GB de repositorio), lo que permite experimentacion local en hardware de consumo. La licencia Apache-2.0 facilita su integracion en entornos comerciales y de investigacion sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`Spark2_5ForCausalLM`, codigo personalizado) |
| Parametros totales | 1.707.657.216 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de secuencia de entrenamiento; no se ha probado mas alla) |
| Tipos de cuantizacion | BF16 en safetensors; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 1,7B parametros construido sobre la arquitectura `Spark2_5ForCausalLM` de XHToken, que utiliza modulos fusionados `q_k_v_proj` y `out_proj` en lugar de las proyecciones separadas `q_proj`, `v_proj` y `o_proj` habituales en transformers estandar. Esta particularidad arquitectonica resulta relevante porque condiciona el proceso de ajuste fino.

El entrenamiento consistio en un fine-tuning con LoRA (r=16, alpha=16, dropout=0,05) aplicado unicamente a las proyecciones `gate_proj` y `up_proj` del bloque MLP, con 7,8M parametros entrenables (0,45% del total). Se usaron 2.500 ejemplos de ciberseguridad curados, filtrados por tipos de tarea de razonamiento causal, seguridad ofensiva y QA de incidentes, en formato ChatML y truncados a 1.024 tokens. La optimizacion se realizo durante 150 pasos con batch global de 16 secuencias, learning rate 3e-4 con decaimiento coseno y 15 pasos de warmup, en BF16 con gradient checkpointing. La perdida final de entrenamiento fue de aproximadamente 1,0 (media de la ejecucion 1,21). El adaptador resultante se fusiono en los pesos base en BF16.

Una limitacion tecnica destacable es que las capas de atencion no fueron adaptadas: las proyecciones objetivo del diseno LoRA original no existen en esta arquitectura, por lo que solo se ajustaron las proyecciones del MLP.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML.
- Triaje y resumen de alertas de seguridad para analistas.
- Razonamiento causal sobre cadenas de eventos de seguridad y rutas de ataque.
- Respuesta a preguntas de respuesta a incidentes (IR QA).
- Redaccion y estructuracion de notas de respuesta a incidentes.
- Razonamiento multi-paso orientado a la reconstruccion de cadenas causales en incidentes.
- Ejecucion local en hardware de consumo gracias a su tamano reducido.

No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Triaje de alertas de seguridad: el modelo resume y prioriza alertas de un SIEM, generando una hipotesis inicial sobre la ruta de ataque mas probable a partir de los eventos, gracias a su ajuste especifico en razonamiento causal.
- Redaccion de notas de respuesta a incidentes: un analista puede volcar observaciones en bruto y obtener un borrador estructurado de la cronologia y las acciones tomadas, que luego revisa manualmente.
- Asistencia en mesa de ayuda de seguridad (SOC): responde preguntas de procedimiento de IR en ingles, sirviendo como base de conocimiento interactiva para analistas junior.
- Analisis de causa raiz en laboratorio: en entornos de formacion o CTF defensivos, ayuda a reconstruir la cadena de un incidente simulado a partir de registros, siempre con supervision humana.
- Experimentacion local en portatiles: investigadores pueden ejecutar el modelo en un equipo sin GPU dedicada de gama alta para prototipar asistentes de seguridad, dado su reducido tamano de 1,7B y pesos BF16 de 3,4 GB.
- Generacion de documentacion de playbooks: a partir de un conjunto de ejemplos de incidentes, el modelo puede proponer borradores de procedimientos de respuesta para su revision por el equipo de seguridad.
- Clasificacion y etiquetado asistido de eventos: puede ayudar a categorizar tipos de incidente y sugerir etiquetas causales en ingles para pipelines de enriquecimiento, con validacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la informacion disponible. La model card indica explicitamente que aun no existen resultados de evaluacion estandarizados para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,4 GB solo para los pesos, mas el overhead de activaciones y KV cache; en la practica se recomienda disponer de 6-8 GB de VRAM para secuencias de hasta 1.024 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores. Para mayor comodidad, RTX 4090, A100 o H100 permiten ejecucion con margen amplio y posibilidad de batching.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas, y potencialmente en CPU para inferencia lenta.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI, y la arquitectura personalizada puede requerir adaptaciones para esos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de benchmarks de este modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas genericas de la misma categoria (modelos pequenos de proposito general). No se identifican en la informacion modelos directamente comparables en el nicho de ciberseguridad defensiva de 1,7B.

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hunter 1.7B (Lalakai) | 1,7B | 1.024 tokens (entrenamiento) | Ciberseguridad defensiva, IR, razonamiento causal | Apache-2.0 | Hugging Face |
| Spark-X2.5-1.7B (XHToken) | 1,7B | no disponible | Proposito general (modelo base) | Apache-2.0 | Hugging Face |
| Alternativas de proposito general de ~1,7B | ~1,7B | variable | Proposito general | variable | variable |

## Limitaciones y advertencias

- Las capas de atencion no fueron adaptadas durante el fine-tuning; solo se ajustaron las proyecciones del MLP, lo que puede limitar la calidad del ajuste en tareas que dependen de la atencion.
- Desajuste de plantilla de chat: el entrenamiento uso etiquetas ChatML, pero la plantilla incluida con el tokenizer es la del modelo base y puede no coincidir. Es necesario construir los prompts manualmente.
- Contexto limitado: el modelo se entreno con secuencias de 1.024 tokens y su comportamiento en contextos mas largos no ha sido probado.
- Solo ingles: no se documenta soporte multilingue.
- Riesgo de alucinacion: al ser un modelo pequeno y especializado, puede generar salidas incorrectas o incompletas; la model card advierte que deben ser revisadas por un analista cualificado antes de tomar cualquier accion.
- No es asesoramiento de seguridad: las salidas no deben tratarse como recomendaciones operativas sin validacion humana.
- Uso fuera de alcance: no debe emplearse para uso ofensivo operativo, pruebas no autorizadas de sistemas ni acciones de respuesta autonomadas sin supervision humana.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar dicho codigo antes de su uso en produccion.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe cumplir las obligaciones de atribucion y aviso correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lalakai/Hunter-1-1.7B
- Modelo base Spark-X2.5-1.7B: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
