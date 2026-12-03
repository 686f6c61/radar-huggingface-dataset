# mradermacher/Qwen2.5-7B-Instruct-ARA-heretic-i1-GGUF

## Resumen

Qwen2.5-7B-Instruct-ARA-heretic-i1-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen2.5-7B-Instruct-ARA-heretic, a su vez derivado de Qwen2.5-7B-Instruct de Alibaba. El autor de esta publicacion es mradermacher, especialista en generar cuantizaciones GGUF (con y sin imatrix) de modelos de terceros para su uso en llama.cpp y herramientas compatibles. La particularidad del modelo base es que ha sido sometido a un proceso de "abliteration" o eliminacion de rechazos (refusal removal), lo que lo convierte en un modelo "uncensored" orientado a investigacion en seguridad de IA, red-teaming y evaluacion.

El modelo resuelve un problema muy concreto: permitir a investigadores estudiar el comportamiento de un LLM sin las capas de rechazo alineadas, en un formato ligero y ejecutable en hardware de consumo. Al estar cuantizado en multiples niveles (desde IQ1_S de 2,0 GB hasta Q6_K de mayor tamano), puede desplegarse en GPUs consumer con poca VRAM o incluso en CPU.

Es relevante ahora porque combina tres factores: la base solida de Qwen2.5-7B-Instruct (contexto largo, buen rendimiento en codigo y matematicas), la modificacion heretic para eliminar rechazos, y una bateria completa de cuantizaciones GGUF con imatrix que maximizan la calidad por bit. El acceso al modelo base esta condicionado a una solicitud manual (gated), lo que anade una capa de control de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5: 32.768 tokens nativos, ampliable) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ1_M, imatrix |
| Idiomas soportados | ingles (declarado en la model card del modelo base); resto no disponible |
| Licencia | apache-2.0 (con gating en el modelo base) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso de 7,6 mil millones de parametros con atencion causal estandar, RoPE y las mejoras introducidas por Alibaba en la familia Qwen2.5 (mayor contexto, mejor tokenizador multilingue y datos de entrenamiento ampliados). Sobre esa base, el autor richardyoung aplico una tecnica de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para producir la variante ARA-heretic, que reduce drasticamente la tendencia del modelo a rechazar peticiones.

El modelo cuantizado por mradermacher no aporta entrenamiento adicional: es una conversion a GGUF con cuantizacion de tipo i1 (importancia basada en imatrix), que calcula una matriz de importancia a partir de datos de calibracion para preservar mejor los pesos criticos en niveles bajos de bits. La model card del autor original menciona que el modelo se publica para investigacion en seguridad de IA, red-teaming y evaluacion, con acceso condicionado a una solicitud manual. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO especifico para la variante heretic.

## Capacidades

- Generacion de texto conversacional multi-turno (chat), heredada de Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas de complejidad media.
- Generacion de codigo y matematicas, con el rendimiento tipico de Qwen2.5-7B-Instruct.
- Comportamiento "uncensored": minima tasa de rechazo ante peticiones que el modelo original declinaria.
- Soporte de tool calling / function calling (heredado de la base Qwen2.5-Instruct).
- Capacidad de seguir instrucciones y mantener contexto largo (ventana heredada de la base).
- Capacidades multilingues limitadas segun la model card (idioma declarado: ingles).
- No se documentan capacidades de vision, audio ni modo "thinking" explicito.

## Casos de uso

- Investigacion en seguridad de IA: analisis de como un LLM sin capas de rechazo responde a prompts adversarios, comparando con la version alineada para estudiar mecanismos de refusal.
- Red-teaming y evaluacion de robustez: uso del modelo como generador de respuestas "sin filtro" para construir conjuntos de datos de ataques y evaluar clasificadores de seguridad.
- Experimentacion personal en hardware de consumo: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en GPUs con 4-8 GB de VRAM mediante llama.cpp u Ollama.
- Generacion de codigo en local: la base Qwen2.5-7B-Instruct rinde bien en tareas de programacion; las cuantizaciones Q4_K_M o Q5_K_M ofrecen un equilibrio razonable para asistentes de codigo offline.
- Docencia y cursos sobre alineacion: demostraciones practicas de diferencias entre modelos alineados y abliterated en el aula.
- Prototipado de agentes conversacionales: uso de la variante como motor de chat en pipelines de investigacion donde se necesita baja latencia y despliegue local.
- Creacion de datasets sinteticos: generacion de texto diverso sin restricciones tematicas para entrenamiento o evaluacion, con supervision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada segun tamano de cuantizacion):
  - i1-IQ1_S / IQ1_M: ~2,0-2,1 GB en disco, ~2,5-3 GB de VRAM con contexto moderado.
  - i1-IQ2_XXS a IQ2_M: ~2,4-2,9 GB en disco, ~3-4 GB de VRAM.
  - i1-IQ3_XXS a Q3_K_L: ~3,2-4,2 GB en disco, ~4-5,5 GB de VRAM.
  - i1-IQ4_XS / Q4_K_M: ~4,3-4,7 GB en disco, ~5-6,5 GB de VRAM.
  - i1-Q5_K_M: ~5,5 GB en disco, ~6,5-7,5 GB de VRAM.
  - i1-Q6_K: ~6,5 GB en disco, ~7,5-8,5 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones medias y altas; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, desde una GTX 1660 6 GB (IQ2/IQ3) hasta una RTX 4090 (Q6_K con contexto amplio). En CPU es viable con cuantizaciones IQ2-IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp, llama-cpp-python; vLLM y TGI no soportan GGUF de forma nativa (requeririan conversion a safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-ARA-heretic-i1-GGUF (este) | 7,6 B | no disponible (heredado de Qwen2.5) | GGUF i1 | apache-2.0 con gating en base | Variante abliterated, multiples cuantizaciones |
| Qwen2.5-7B-Instruct (original) | 7,6 B | 32.768 tokens (ampliable) | safetensors, GGUF | apache-2.0 | Alineado, con rechazos; referencia de calidad |
| richardyoung/Qwen2.5-7B-Instruct-ARA-heretic | 7,6 B | no disponible | safetensors | apache-2.0 con gating | Modelo base sin cuantizar de este GGUF |
| mradermacher/Qwen2.5-7B-Instruct-ARA-heretic-GGUF (static quants) | 7,6 B | no disponible | GGUF estatico | apache-2.0 con gating | Misma base, cuantizaciones sin imatrix |
| Llama-3.1-8B-Instruct | 8,0 B | 128.000 tokens | safetensors, GGUF | Llama 3.1 Community License | Alternativa alineada de tamano similar |

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: eliminada la capa de rechazo, puede generar contenido danino, ilegal o eticamente problematico sin filtros. Uso responsable obligatorio.
- Riesgo elevado de alucinacion y de afirmaciones falsas presentadas con confianza, agravado por la ausencia de rechazos.
- El acceso al modelo base esta condicionado (gated) y requiere aceptar terminos y describir el uso previsto; el autor revisa manualmente las solicitudes.
- Licencia apache-2.0 en el modelo cuantizado, pero sujeta a los terminos del modelo base y de Qwen2.5-7B-Instruct; verificar compatibilidad para uso comercial.
- Idiomas: solo ingles declarado en la model card; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no confirmada en la informacion disponible; asumir la de Qwen2.5-7B-Instruct con cautela.
- Cuantizaciones IQ1/IQ2 degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- No apto para despliegue en atencion al cliente ni aplicaciones de cara al publico sin moderacion adicional.
- Sin benchmarks publicados para esta variante concreta; el rendimiento real puede diferir del modelo base.
- La fecha de creacion indicada (2026) es anomala respecto a la informacion disponible; verificar metadatos en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-ARA-heretic-i1-GGUF
- Modelo base (heretic): https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-ARA-heretic
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-ARA-heretic-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen2.5-7B-Instruct-ARA-heretic-i1-GGUF
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil del autor del modelo base: https://huggingface.co/richardyoung
- Licencia de Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
