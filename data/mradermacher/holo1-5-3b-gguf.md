# mradermacher/Holo1.5-3B-GGUF

## Resumen

Holo1.5-3B-GGUF es la versión cuantizada en formato GGUF del modelo Holo1.5-3B, desarrollado originalmente por Hcompany. Se trata de un modelo multimodal de 3.397 millones de parámetros (3,4B) orientado a tareas de agente y acción, es decir, diseñado para interpretar entradas visuales y de texto y producir acciones estructuradas dentro de flujos de automatización. La cuantización la firma mradermacher, un actor habitual en la comunidad que publica versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo base combina capacidades multimodales (procesamiento de imágenes junto a texto) con un enfoque explícito hacia el comportamiento de agente: interpretación de pantallas, toma de decisiones multi-paso y emisión de acciones. Esta versión GGUF facilita su despliegue en entornos locales y en hardware de consumo, algo relevante para quien necesite ejecutar un agente visual sin depender de infraestructura en la nube.

La relevancia actual del modelo radica en su tamaño contenido (3,4B) y su orientación a agentes multimodales, un nicho donde la mayoría de alternativas superan los 7B o requieren GPU de datacenter. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, y la licencia figura como "other", lo que exige revisar los términos del modelo base antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con capacidades de agente; detalles internos no publicados en la información disponible) |
| Parámetros totales | 3.397.103.616 (3,4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj-f16 y mmproj-Q8_0 para el componente multimodal |
| Idiomas soportados | en (inglés) |
| Licencia | other (ver términos del modelo base Hcompany/Holo1.5-3B) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en safetensors/pytorch |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Los tags indican que es un modelo multimodal ("multimodal") orientado a acción ("action") y agente ("agent"), construido sobre PyTorch y compatible con transformers. El hecho de que exista un componente mmproj separado (multi-modal supplement) confirma que incorpora un proyector visual para procesar imágenes junto al texto, patrón habitual en modelos visión-lenguaje.

Tampoco se detallan los datos de entrenamiento: no se indica el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras. La model card del repositorio GGUF es la de una cuantización estática generada por mradermacher y remite al modelo original para cualquier detalle técnico. No se han publicado innovaciones técnicas destacables en la información disponible.

## Capacidades

- Procesamiento multimodal: acepta entradas de imagen y texto, gracias al componente mmproj incluido en el repositorio.
- Comportamiento de agente: el modelo está etiquetado como "agent" y "action", lo que sugiere capacidad para emitir acciones estructuradas en flujos de automatización.
- Razonamiento multi-paso: orientado a tareas que requieren varios pasos de decisión, típico de agentes que operan sobre interfaces.
- Conversación: el repositorio está marcado como "conversational", por lo que soporta diálogo multi-turno.
- Idiomas: únicamente inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Audio: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas sobre interfaz gráfica: el modelo puede interpretar capturas de pantalla y decidir la siguiente acción (clic, escritura, navegación), lo que lo hace adecuado para agentes de automatización de escritorio o web.
- Agentes de navegación web: con entrada visual y de texto, puede analizar el estado de una página y emitir acciones estructuradas para completar formularios o extraer información.
- Asistentes de accesibilidad: interpretación de contenido visual en pantalla para generar descripciones o guiar a usuarios con dificultades visuales, aprovechando su componente multimodal.
- Pruebas automatizadas de UI: generación de secuencias de interacción sobre aplicaciones para validar flujos, usando el modelo como planificador de acciones.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (2,2 GB) o Q5_K_M (2,5 GB) permiten ejecutar el modelo en equipos con GPU modesta o incluso CPU, útil para prototipos de agentes sin infraestructura cloud.
- Documentación y soporte técnico: conversaciones multi-turno en inglés sobre contenido visual (diagramas, capturas) para responder consultas de usuarios.
- Investigación en agentes multimodales: al ser un modelo pequeño (3,4B) y con cuantizaciones ligeras, sirve como banco de pruebas para experimentos de planificación y acción sin grandes presupuestos de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~1,5 GB; Q4_K_M ~2,2 GB; Q5_K_M ~2,5 GB; Q6_K ~2,9 GB; Q8_0 ~3,7 GB; f16 ~6,9 GB. Añadir aproximadamente 0,9-1,4 GB si se usa el componente mmproj multimodal.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para las cuantizaciones Q4-Q8. Para f16 se recomienda al menos 8 GB. En datacenter, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más usando cuantizaciones Q4_K_M o superiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El repositorio también es compatible con transformers para el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Orientación |
|---|---|---|---|---|---|
| Holo1.5-3B-GGUF | 3,4B | no disponible | other | GGUF | Agente multimodal |
| Qwen2.5-VL-3B | ~3,7B | 32K (aprox., según versión) | Apache 2.0 (según versión) | safetensors, GGUF | Visión-lenguaje general |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Texto general |
| Phi-3.5-vision | ~4,2B | 128K | MIT | safetensors | Visión-lenguaje |

Nota: los datos de los modelos comparativos provienen de conocimiento general y pueden variar según la versión concreta; no se han verificado contra la información proporcionada en esta ficha. La comparación de rendimiento no es posible porque no hay benchmarks publicados para Holo1.5-3B en la información disponible.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia "other": es imprescindible revisar los términos del modelo base Hcompany/Holo1.5-3B antes de cualquier uso comercial, ya que la etiqueta no aclara las restricciones.
- Riesgo de alucinación: no hay información sobre mitigaciones; en tareas de agente, una acción incorrecta puede tener consecuencias reales, por lo que se recomienda supervisión humana.
- Contexto: se desconoce la longitud de contexto, lo que limita la planificación de conversaciones o documentos largos.
- Benchmarks ausentes: no hay métricas publicadas que permitan evaluar su calidad frente a alternativas; la adopción en producción debería basarse en pruebas propias.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior para uso real.
- Componente multimodal separado: es necesario descargar y configurar el archivo mmproj junto al modelo principal para aprovechar las capacidades visuales.
- Fecha de actualización del repositorio (2026-12-06) posterior a la de creación; conviene verificar que las cuantizaciones correspondan a la versión actual del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Holo1.5-3B-GGUF
- Modelo base: https://huggingface.co/Hcompany/Holo1.5-3B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Holo1.5-3B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Holo1.5-3B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
