# aegean-ai/minivla-clawgrab-bc

## Resumen

MiniVLA-clawgrab-bc es un modelo de visión-lenguaje-acción (VLA) de escala muy reducida, desarrollado por aegean-ai y publicado bajo licencia Apache 2.0. Se trata de un checkpoint entrenado mediante clonación de comportamiento (behavioral cloning) sobre demostraciones de un operador denominado ClawGrab, con el objetivo de traducir observaciones visuales y consignas en acciones de control para un entorno de manipulación robótica.

El modelo es deliberadamente minúsculo: apenas 915.853 parámetros según los pesos en safetensors, lo que lo sitúa en la categoría de prototipos educativos o de investigación ligera más que en la de sistemas de producción. Incorpora FiLM (Feature-wise Linear Modulation), una técnica que condiciona las activaciones intermedias de la red en función de la tarea o el contexto, lo que resulta habitual en arquitecturas VLA pequeñas para inyectar información de instrucción sin disparar el número de parámetros.

Su relevancia es acotada y principalmente didáctica: forma parte de una lección pública sobre VLA alojada en el sitio de aegean.ai, y sirve como ejemplo reproducible de un pipeline completo de entrenamiento por imitación (dataset de demostraciones, 8.000 pasos de entrenamiento, pérdida final de 1,26). No está pensado como modelo generalista ni multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) de escala reducida con FiLM activado; detalles internos no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un modelo MiniVLA con FiLM activado (`use_film: True`). No se detalla la columna vertebral visual, el codificador de lenguaje ni el decodificador de acciones, ni el número de capas, dimensión oculta o mecanismo de atención. El uso de FiLM sugiere que las características visuales o intermedias se modulan linealmente a partir de una representación de la instrucción o del estado, un patrón común en VLA compactos.

El entrenamiento se realizó por clonación de comportamiento sobre el dataset `aegean-ai/clawgrab-operator-demos@v1`, durante 8.000 pasos, con un tiempo de cómputo reportado de 106 segundos y una pérdida final de 1,26. No se especifica el número de tokens, la composición del dataset, el tamaño de las demostraciones ni si hubo etapas de RLHF o DPO; en un modelo de imitación de este tipo lo habitual es que no las haya.

## Capacidades

- Generación de acciones de control a partir de observaciones visuales y consignas, en el dominio específico de las demostraciones ClawGrab.
- Condicionamiento por instrucción mediante FiLM.
- Aprendizaje por imitación (behavioral cloning) de una política de manipulación.
- No hay evidencia de soporte de tool calling ni de function calling.
- No hay evidencia de razonamiento multi-paso ni de comportamiento agéntico general.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión general, audio) más allá del uso previsto como VLA.

## Casos de uso

- Docencia y reproducción de pipelines VLA: sirve como ejemplo mínimo para explicar cómo se entrena una política viso-motora por imitación, dado su tamaño inferior al millón de parámetros y su tiempo de entrenamiento de 106 segundos.
- Prototipado rápido en robótica de laboratorio: permite validar la cadena observación-acción sobre el entorno ClawGrab antes de escalar a modelos mayores.
- Pruebas de integración de FiLM: útil para comparar el efecto del condicionamiento por instrucción frente a variantes sin FiLM en un mismo dataset.
- Benchmark interno de infraestructura: su reducido tamaño permite medir latencias de inferencia y throughput en hardware modesto sin cuellos de botella de memoria.
- Generación de datos sintéticos de política: puede emplearse como política base para explorar variaciones del dataset `clawgrab-operator-demos`.
- Experimentos de ablation: al ser un checkpoint pequeño y de licencia permisiva, es adecuado para estudiar sensibilidad a hiperparámetros de clonación de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida de 1,26 tras 8.000 pasos y 106 segundos de cómputo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32, dado el tamaño de 915.853 parámetros (unos 3,7 MB en FP32, 1,8 MB en FP16).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; cabe en iGPU y en GPUs de gama de entrada.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4060, etc.) y probablemente en CPU para inferencia interactiva.
- Opciones de despliegue: al no documentarse pipeline ni arquitectura concreta, no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI; lo más realista es cargar los safetensors con la implementación de referencia del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-bc | 915.853 | no disponible | VLA (imitacion) | apache-2.0 | Hugging Face |
| Alternativas VLA de referencia (p. ej. OpenVLA, RT-2) | orden de miles de millones | no disponible | VLA generalista | variable | parcialmente publicas |
| Politicas de imitacion tipo ACT / Diffusion Policy | millones a decenas de millones | no disponible | manipulacion | variable | repos publicos |

No se dispone de datos de rendimiento comparables en la informacion proporcionada; la comparación anterior es cualitativa y se basa en categorías de modelos, no en mediciones de este checkpoint.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: entrenado exclusivamente sobre demostraciones ClawGrab; no generaliza fuera de ese entorno.
- Tamaño extremadamente reducido (menos de un millón de parámetros), lo que limita su capacidad de representación y su robustez ante variaciones visuales.
- Riesgo alto de sobreajuste a las demostraciones y de fallo ante condiciones no vistas.
- No hay información sobre sesgos; al ser un modelo viso-motor específico, los sesgos relevantes serían los del dataset de demostraciones, no documentados.
- Riesgo de alucinación en el sentido de acciones plausibles pero incorrectas: la clonación de comportamiento no garantiza seguridad física.
- No se documentan idiomas soportados ni comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset subyacente impide verificar restricciones adicionales.
- No apto para producción sin evaluación específica en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-bc
- Página de la lección: https://aegean.ai/aiml-common/lectures/vla/minivla
- Dataset de demostraciones: aegean-ai/clawgrab-operator-demos@v1 (referenciado en la model card; no se proporciona URL directa)
