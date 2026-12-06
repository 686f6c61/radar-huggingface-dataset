# mradermacher/LightNav-0.5-GGUF

## Resumen

LightNav-0.5 es un modelo de visión-lenguaje-acción (VLA) orientado a navegación encarnada (embodied navigation) en entornos robóticos. Lo desarrolla LightOriginsHQ y esta cuantizado en formato GGUF por mradermacher. El modelo parte de una base Qwen3.5 (según los tags de la model card) y está especializado en tareas como navegación hacia objetos, seguimiento visual y navegación guiada por instrucciones en lenguaje natural. Con 4.216.339.456 parámetros totales (aproximadamente 4,2 mil millones), se posiciona en el rango de modelos compactos aptos para despliegue en hardware de gama media.

La relevancia de este modelo radica en su enfoque específico: no es un modelo de propósito general, sino un VLA entrenado para interpretar observaciones visuales y producir acciones de navegación en robótica. Esto lo hace útil para investigadores y desarrolladores que trabajan en agentes físicos que deben desplazarse por entornos reales siguiendo instrucciones. La versión GGUF facilita su ejecución en infraestructura local mediante llama.cpp y herramientas compatibles, sin necesidad de GPUs de datacenter.

Esta ficha documenta la cuantización GGUF publicada por mradermacher, que incluye múltiples niveles de cuantización (desde Q2_K hasta f16) junto con el proyector multimodal (mmproj) necesario para el procesamiento de imágenes. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada, por lo que varios apartados se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5 según tags; vision-language-action) |
| Parametros totales | 4.216.339.456 (aprox. 4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | light-license (other) |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |
| Tamano del repo | 40,3 GB |
| Pipeline | robotics |
| Modelo base | LightOriginsHQ/LightNav-0.5 |
| Cuantizado por | mradermacher |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Los tags indican que el modelo se basa en Qwen3.5 y que pertenece a la categoría vision-language-action (VLA), lo que implica un componente de lenguaje (transformer) combinado con un codificador visual y una cabeza de salida orientada a acciones de navegación. El pipeline declarado es "robotics", y las tareas cubiertas son embodied-navigation, vision-language-navigation, object-navigation y visual-tracking.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La cuantización GGUF realizada por mradermacher es estática (quantize_version 2, output_tensor_quantised 1, convert_type hf), e incluye el fichero mmproj separado para el procesamiento multimodal.

## Capacidades

- Navegación encarnada: interpretación de instrucciones de navegación en entornos físicos.
- Navegación guiada por visión y lenguaje: combinación de observaciones visuales con comandos en lenguaje natural.
- Navegación hacia objetos (object-navigation): localización y desplazamiento hacia objetos identificados.
- Seguimiento visual (visual-tracking): seguimiento de objetivos a lo largo del tiempo.
- Vision-language-action: generación de acciones a partir de entradas multimodales.
- Procesamiento multimodal mediante el proyector mmproj incluido en la distribución GGUF.
- Soporte de conversación (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible explícitamente (la navegación implica secuencias, pero no se documenta un framework de agentes).
- Capacidades multilingües: limitadas al inglés según el campo language.

## Casos de uso

- Navegación de robots móviles en interiores: el modelo recibe observaciones visuales e instrucciones en lenguaje natural para guiar un robot hacia una ubicación u objeto concreto, aprovechando su naturaleza VLA.
- Investigación en embodied AI: sirve como componente de percepción-acción en simuladores o plataformas robóticas para experimentar con políticas de navegación.
- Seguimiento de personas u objetos: el soporte de visual-tracking permite mantener un objetivo en el campo de visión mientras el agente se desplaza.
- Prototipado en robótica de bajo coste: las cuantizaciones Q4_K_S y Q4_K_M (2,7-2,9 GB) permiten ejecutar el modelo en GPUs de consumo, facilitando pruebas en laboratorios con hardware limitado.
- Integración en pipelines de llama.cpp: al estar en GGUF, puede desplegarse con llama.cpp u Ollama para experimentación local sin infraestructura de datacenter.
- Evaluación comparativa de políticas de navegación: útil para investigadores que necesitan un baseline VLA compacto frente a modelos de mayor tamaño.
- Demostraciones educativas: el tamaño reducido y los múltiples niveles de cuantización permiten usarlo en cursos o talleres sobre robótica y modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K), 2,7-2,9 GB (Q4_K_S / Q4_K_M), 3,6 GB (Q6_K), 4,6 GB (Q8_0) y 8,5 GB (f16), a los que hay que sumar el proyector multimodal mmproj (0,5 GB en Q8_0 o 0,8 GB en f16).
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090; en cuantizaciones Q4 también en GPUs con 8 GB de VRAM.
- Cabe en consumer GPU: sí, en la mayoría de cuantizaciones (Q2 a Q8).
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, entre otras). El tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No se han publicado datos de benchmarks ni comparativas con otras alternativas VLA de la misma categoría en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| LightNav-0.5 (GGUF) | 4,2 B | no disponible | light-license | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado; al ser un modelo VLA orientado a acciones, los errores pueden manifestarse como decisiones de navegación incorrectas en entornos físicos.
- Limitaciones de contexto e idioma: el modelo está declarado únicamente para inglés; no se documenta la longitud de contexto.
- Restricciones de licencia: la licencia "light-license" (other) no está detallada en la información proporcionada; es imprescindible revisar el fichero LICENSE del modelo base antes de cualquier uso comercial.
- Es una cuantización de terceros: la calidad puede diferir del modelo original en safetensors; el autor indica que las cuantizaciones ponderadas/imatrix no están disponibles por el momento.
- Uso en robótica real: requiere validación exhaustiva en entornos controlados antes de desplegarse en sistemas físicos, dado el riesgo de acciones erróneas.
- No se documentan capacidades de tool calling ni de agentes multi-paso, lo que limita su uso fuera del dominio de navegación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LightNav-0.5-GGUF
- Modelo base: https://huggingface.co/LightOriginsHQ/LightNav-0.5
- Página de resumen del cuantizador: https://hf.tst.eu/model#LightNav-0.5-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
