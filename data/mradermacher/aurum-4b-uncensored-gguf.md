# mradermacher/Aurum-4B-Uncensored-GGUF

## Resumen

Aurum-4B-Uncensored-GGUF es una colección de cuantizaciones en formato GGUF del modelo base 2Beyes/Aurum-4B-v1-Uncensored, generada por el usuario mradermacher (usuario conocido por publicar cuantizaciones estáticas y con imatrix de modelos abiertos). El modelo subyacente es un transformer de 4.326.350.848 parámetros (≈4,3B) basado en la familia qwen3.5, según las etiquetas del repositorio, y se comercializa como una variante "uncensored" o "abliterated", es decir, con los mecanismos de rechazo del modelo original parcialmente eliminados.

La relevancia de esta publicación radica en que pone a disposición del usuario final versiones comprimidas (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB) de un modelo de 4B con soporte declarado de tool calling y con etiquetas relacionadas con MTP (multi-token prediction, aunque no se detalla su implementación). Al estar bajo licencia Apache 2.0 y en formato GGUF, puede ejecutarse con llama.cpp, Ollama y otros motores compatibles en hardware de consumo, lo que lo convierte en una opción interesante para despliegues locales con requisitos de filtrado reducidos.

El repositorio acumula unas 2.999 descargas y fue creado el 19 de noviembre de 2026, con última actualización el 24 de diciembre de 2026. No se han publicado resultados de benchmarks ni información detallada sobre el entrenamiento del modelo base en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3.5, según etiquetas); detalles de capas y atención no disponibles |
| Parametros totales | 4.326.350.848 (≈4,3B) |
| Parametros activos | No aplica (no se indica arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw); también disponibles cuantizaciones ponderadas/imatrix en el repositorio i1-GGUF |
| Idiomas soportados | Inglés (etiqueta `en` en la model card); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base 2Beyes/Aurum-4B-v1-Uncensored está etiquetado como perteneciente a la familia qwen3.5 y que el repositorio GGUF deriva de él mediante cuantización estática (convert_type: hf, output_tensor_quantised: 1). No se especifican el número de capas, la dimensionalidad de las cabezas de atención, si emplea atención completa o híbrida, ni la longitud de contexto máxima. La etiqueta `mtp` sugiere soporte o entrenamiento con multi-token prediction, pero no hay documentación que confirme cómo se implementa ni si se aprovecha en inferencia.

Respecto al entrenamiento, no se proporcionan datos sobre el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o similares. La etiqueta `abliterated` indica que el modelo ha sido sometido a una técnica de "abliteration", un procedimiento que identifica y suprime direcciones en el espacio de activaciones asociadas a los mecanismos de rechazo del modelo original. Las etiquetas `uncensored` y `tool-calling` complementan el perfil: se pretende un modelo con menor tasa de rechazos y con capacidad declarada de invocar herramientas, aunque no se aportan evidencias cuantitativas de ninguna de las dos propiedades.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `en` y `conversational`).
- Razonamiento y respuesta a instrucciones generales, con un perfil de filtrado reducido respecto al modelo original (uncensored/abliterated).
- Soporte declarado de tool calling / function calling (etiqueta `tool-calling`), sin detalles sobre el formato exacto de las llamadas.
- Posible soporte de multi-token prediction (etiqueta `mtp`), no confirmado en inferencia.
- Compatibilidad con endpoints estándar (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponibles; la única lengua declarada es el inglés.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente local sin conexión: con cuantizaciones Q4_K_M (2,9 GB) o Q5_K_M (3,3 GB), el modelo puede ejecutarse en un portátil con GPU de consumo o incluso en CPU, sirviendo como asistente conversacional privado en inglés sin depender de APIs externas.
- Generación de personajes y narrativa creativa sin filtros: la naturaleza abliterated reduce los rechazos en contenido sensible, lo que resulta útil en prototipos de ficción interactiva o juegos de rol, siempre que el usuario asuma la responsabilidad del contenido generado.
- Agentes con tool calling en entornos controlados: la etiqueta `tool-calling` permite integrar el modelo en pipelines que invoquen funciones (consultas a bases de datos, llamadas HTTP) mediante llama.cpp o servidores compatibles con la API de OpenAI; su tamaño reducido facilita despliegues en edge.
- Evaluación de técnicas de abliteration: investigadores que estudien el efecto de la supresión de direcciones de rechazo pueden comparar este modelo con su base original en tareas de seguridad, utilidad y coherencia.
- Clasificación y extracción de información en inglés: tareas de etiquetado, resumen o extracción estructurada en lotes, donde un modelo de 4B cuantizado a Q4/Q5 ofrece un buen equilibrio entre coste y calidad para volúmenes moderados.
- Prototipado rápido en CI/CD: gracias a su tamaño (2-3 GB en cuantizaciones bajas), puede incluirse en imágenes de contenedor para pruebas de integración de aplicaciones LLM sin necesidad de GPU dedicada.
- Educación y experimentación: un modelo Apache 2.0 de 4B con versiones desde 2,1 GB permite a estudiantes ejecutar inferencia local en equipos modestos para aprender sobre cuantización, GGUF y despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K (2,1 GB): ~2,5 GB de VRAM.
  - Q3_K_M (2,4 GB): ~2,8 GB.
  - Q4_K_M (2,9 GB): ~3,3 GB.
  - Q5_K_M (3,3 GB): ~3,7 GB.
  - Q6_K (3,7 GB): ~4,2 GB.
  - Q8_0 (4,7 GB): ~5,2 GB.
  - f16 (8,8 GB): ~9,5 GB.
- GPU recomendadas: cualquier GPU con ≥6 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) puede ejecutar Q4_K_M o Q5_K_M con contexto moderado; Q8_0 y f16 requieren ≥8-10 GB (RTX 4070, RTX 3080, RTX 4090). En GPUs de datacenter (A100, H100) el modelo queda sobredimensionado en VRAM pero puede servir para alto throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más; las cuantizaciones Q2_K y Q3_K pueden caber incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (nativo para GGUF), Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), TGI (soporte GGUF limitado). Los repositorios i1-GGUF ofrecen variantes con imatrix para mejor calidad a igual tamaño.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantización elegida. Como referencia cualitativa, Q4_K_S y Q4_K_M están marcados como "fast, recommended" y Q8_0 como "fast, best quality" en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aurum-4B-Uncensored-GGUF | 4,3B | No disponible | Apache 2.0 | GGUF | Derivado abliterated de qwen3.5; tool calling declarado |
| Qwen2.5-3B-Instruct (GGUF) | 3,1B | 32K (según documentación pública de Qwen) | Apache 2.0 | GGUF | Modelo oficial con filtrado estándar; sin abliteration |
| Llama-3.2-3B-Instruct (GGUF) | 3,2B | 128K (según documentación pública de Meta) | Llama 3.2 Community License | GGUF | Licencia con restricciones para >700M usuarios mensuales |
| Gemma-2-2B (GGUF) | 2,6B | 8K (según documentación pública de Google) | Gemma Terms of Use | GGUF | Uso comercial permitido con condiciones; filtrado estándar |

La comparativa se basa en datos públicos de cada familia; no se dispone de benchmarks comparativos del modelo Aurum frente a estas alternativas. La principal diferencia frente a los modelos oficiales es la ausencia de filtrado (abliteration) y la licencia Apache 2.0 sin restricciones de escala.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo puede generar contenido sensible (violencia, contenido sexual, instrucciones peligrosas) con mayor facilidad que su base; es responsabilidad del usuario aplicar sus propios filtros si lo despliega en producción.
- La abliteration puede degradar capacidades generales respecto al modelo original; no hay benchmarks que cuantifiquen esta pérdida.
- Riesgo de alucinación propio de un modelo de ~4B; no se han publicado evaluaciones de fiabilidad factual.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otras lenguas no está documentado y probablemente sea inferior.
- Longitud de contexto desconocida: no se debe asumir una ventana superior a la que soporte el modelo base sin verificación empírica.
- Aunque la licencia Apache 2.0 permite uso comercial, el contenido generado por una variante sin filtrado puede incurrir en responsabilidades legales según la jurisdicción; conviene revisar políticas internas antes de su uso público.
- La etiqueta `mtp` no está respaldada por documentación sobre su implementación; no asumir aceleración por decodificación especulativa.
- El repositorio tiene 0 likes y 2.999 descargas; se trata de una publicación reciente (noviembre-diciembre de 2026) sin validación comunitaria extensa.
- No se dispone de pipeline declarado en el Hub, lo que dificulta la integración automática con `transformers` sin configuración manual.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Aurum-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/2Beyes/Aurum-4B-v1-Uncensored
- Cuantizaciones con imatrix (i1-GGUF): https://huggingface.co/mradermacher/Aurum-4B-Uncensored-i1-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Aurum-4B-Uncensored-GGUF
- Repositorio de solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de nethype GmbH (agradecimiento del autor): https://www.nethype.de/
