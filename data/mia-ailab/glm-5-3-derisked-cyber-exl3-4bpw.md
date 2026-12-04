# Mia-AiLab/GLM-5.3-DERISKED-Cyber-EXL3-4bpw

## Resumen

GLM-5.3-DERISKED-Cyber-EXL3-4bpw es una cuantizacion de 4 bits en formato EXL3 (ExLlamaV3) del modelo GLM-5.3-DERISKED-BF16, un ajuste del GLM-5.3 de Zhipu AI realizado por Blackfrost-Research y redistribuido por Mia-AiLab. Se trata de un transformer de tipo mixture-of-experts (MoE) con arquitectura glm_moe_dsa y 210.220.001.280 parametros totales, orientado a generacion de texto y conversacion en ingles y chino. El sufijo "Cyber" y "DERISKED" sugiere un ajuste orientado a casos de uso de ciberseguridad y a la eliminacion de restricciones de rechazo del modelo original, aunque la model card no documenta el proceso de ajuste.

El interes practico de esta publicacion es la cuantizacion: reduce el peso del BF16 original a aproximadamente 4 bits por peso (repo de 420,5 GB), lo que hace viable el despliegue en hardware con memoria limitada, incluido el DGX Spark de NVIDIA que aparece en las etiquetas. El formato EXL3 esta pensado para ExLlamaV3, por lo que no es compatible con llama.cpp, Ollama o vLLM sin conversion previa.

El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar. La licencia es "glm-5.3" (license:other), lo que implica revisar los terminos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (mixture-of-experts, GLM) |
| Parametros totales | 210.220.001.280 (~210,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4 bits por peso (4bpw); el modelo base esta en BF16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | glm-5.3 (license:other), acceso restringido |
| Formato de pesos | safetensors (EXL3, para ExLlamaV3) |

## Arquitectura y entrenamiento

La arquitectura declarada es glm_moe_dsa, una variante de mixture-of-experts de la familia GLM. Con 210,2 mil millones de parametros totales, el modelo reparte el computo entre expertos enrutados por token, de modo que solo una fraccion de los parametros se activa por paso de inferencia; el numero exacto de parametros activos y de expertos por capa no esta documentado en la informacion disponible. El modelo es un ajuste (DERISKED-BF16) del GLM-5.3 base de Zhipu AI, sobre el que Blackfrost-Research aplico un proceso de fine-tuning no detallado en la model card.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones de atencion mas alla del identificador de arquitectura. La cuantizacion EXL3 a 4 bits por peso la realiza Mia-AiLab sobre el checkpoint BF16; EXL3 es el formato de cuantizacion de ExLlamaV3, que emplea escalas y optimizacion de pesos para minimizar la perdida de calidad a 4 bits. El tag "tensorfold" sugiere el uso de esa herramienta en el pipeline de cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento y respuesta a instrucciones, heredado del modelo GLM-5.3 base.
- Capacidades de ciberseguridad: el sufijo "Cyber" indica un ajuste orientado a tareas de seguridad ofensiva o defensiva, aunque no se detalla el alcance.
- Comportamiento "derisked": segun la nomenclatura del autor, el ajuste busca reducir rechazos y respuestas evasivas del modelo original; no hay documentacion tecnica que lo confirme.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.

## Casos de uso

- Analisis de codigo y revision de seguridad: el modelo puede procesar fragmentos de codigo y conversar sobre vulnerabilidades potenciales, aprovechando el ajuste orientado a ciberseguridad y su ventana de contexto (longitud no documentada, a validar antes de produccion).
- Asistencia en tareas de pentesting documental: generacion de explicaciones de tecnicas, interpretacion de salidas de herramientas y redaccion de informes, en un entorno controlado y con supervision humana.
- Despliegue en estaciones de trabajo con GPU unica: la cuantizacion EXL3 4bpw reduce el peso a unos 420 GB de repo, pero sigue requiriendo un servidor multi-GPU o un DGX Spark; es adecuado para laboratorios que quieran ejecutar un MoE grande sin infraestructura de BF16.
- Chat tecnico bilingue ingles-chino: atencion a desarrolladores en equipos con documentacion en ambos idiomas.
- Generacion de contenido tecnico y resumenes de documentos largos, siempre que se valide la longitud de contexto real del modelo.
- Investigacion sobre cuantizacion: comparar la calidad de EXL3 4bpw frente al BF16 original en tareas de razonamiento y codigo, usando el modelo como objeto de estudio.
- Evaluacion de riesgos de modelos "derisked": analisis de comportamiento en dominios sensibles para equipos de seguridad y alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 420,5 GB en EXL3 4bpw; se necesita al menos esa cantidad de memoria agregada, mas overhead de cache KV, por lo que un solo acelerador consumer es insuficiente.
- GPU recomendadas: configuraciones multi-GPU de centro de datos (A100 80 GB, H100 80 GB) o el DGX Spark de NVIDIA que figura en las etiquetas; el tag "dgx-spark" indica que el autor valido el despliegue en esa plataforma.
- Cabe en GPU consumer: no para el modelo completo; solo mediante offloading parcial o en configuraciones con mucha memoria unificada.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3); no es compatible directamente con llama.cpp, Ollama, vLLM o TGI sin conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| GLM-5.3-DERISKED-Cyber-EXL3-4bpw | ~210,2 B (MoE) | no disponible | EXL3 safetensors | glm-5.3 (other) | Restringido |
| GLM-5.3-DERISKED-BF16 (base) | ~210,2 B (MoE) | no disponible | safetensors BF16 | glm-5.3 (other) | no disponible |
| GLM-5.3 (original, Zhipu AI) | no disponible | no disponible | no disponible | glm-5.3 | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descarga libre.
- Licencia "glm-5.3" con license:other: es imprescindible revisar los terminos del modelo base antes de uso comercial; la cuantizacion no cambia la licencia.
- El ajuste "DERISKED" puede haber reducido salvaguardas del modelo original; no se documenta el metodo ni se evalua el impacto en seguridad, lo que supone un riesgo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas para esta cuantizacion.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta validado.
- La cuantizacion a 4 bits puede degradar tareas sensibles a precision (matematicas, codigo) respecto al BF16; no se aportan metricas de la perdida.
- Formato EXL3 exclusivo de ExLlamaV3: limita las opciones de serving y el ecosistema de herramientas.
- Longitud de contexto y numero de parametros activos no documentados: impide planificar cargas de trabajo con contexto largo sin pruebas previas.
- Requiere infraestructura de memoria muy elevada (mas de 420 GB agregados), lo que excluye el despliegue en GPU consumer individual.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/GLM-5.3-DERISKED-Cyber-EXL3-4bpw
- Modelo base: https://huggingface.co/Blackfrost-Research/GLM-5.3-DERISKED-BF16
- ExLlamaV3 (formato EXL3): no disponible en la informacion proporcionada
- Paper, blog o demo del modelo: no disponible en la informacion proporcionada
