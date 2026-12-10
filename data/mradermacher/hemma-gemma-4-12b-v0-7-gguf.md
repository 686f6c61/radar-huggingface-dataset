# mradermacher/hemma-gemma-4-12b-v0.7-GGUF

## Resumen

HEMMA Gemma 4 12B v0.7 es un modelo de lenguaje especializado en sueco, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y publicado originalmente como `naiss-se/hemma-gemma-4-12b-v0.7`. Se construye sobre la arquitectura Gemma y se ha afinado mediante técnicas de aprendizaje por refuerzo (GRPO y RLVR) para mejorar su rendimiento en tareas de razonamiento y generación en sueco, con especial énfasis en el uso de datos abiertos suecos (sv-open-data, Kolada, SCB) y su evaluación mediante EuroEval. El modelo tiene 11.907.350.576 parámetros totales y está disponible en dos idiomas: sueco (sv) e inglés (en).

La versión aquí descrita es una cuantización GGUF estática realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio incluye múltiples niveles de cuantización (desde Q2_K hasta Q8_0) y un suplemento multimodal (mmproj) que sugiere capacidades de visión, aunque la model card original no detalla la arquitectura interna ni la longitud de contexto.

Este lanzamiento es relevante para desarrolladores e investigadores que necesiten un modelo competente en sueco con requisitos de hardware moderados, gracias a las cuantizaciones de 4 a 8 bits que caben en GPUs de consumo. La licencia Gemma impone restricciones de uso que deben revisarse antes de un despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (basada en Gemma, según el nombre del modelo) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (mencionada en metadatos), mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la model card proporcionada. El nombre del modelo indica que se basa en Gemma 4 con 12B de parámetros, y los tags confirman el uso de GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards) en el proceso de ajuste. Estos métodos de aprendizaje por refuerzo se emplean habitualmente para mejorar el razonamiento y la fidelidad de las respuestas en dominios verificables.

El entrenamiento parece haberse orientado a datos abiertos suecos, con menciones explícitas a sv-open-data, Kolada (base de datos de indicadores municipales suecos) y SCB (Statistiska centralbyrån, la oficina de estadística de Suecia). La evaluación se realizó con EuroEval, el marco de evaluación multilingüe para lenguas europeas. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF/DPO más allá de GRPO/RLVR. La presencia de archivos mmproj sugiere que el modelo base incorpora un codificador multimodal, aunque no se detalla su funcionamiento.

## Capacidades

- Generación de texto en sueco e inglés, con especialización en contenido relacionado con datos abiertos suecos.
- Razonamiento mejorado mediante GRPO y RLVR, orientado a tareas con verificación objetiva.
- Posible soporte multimodal (visión) según la presencia de archivos mmproj, aunque no se detalla en la model card.
- Evaluación mediante EuroEval, lo que indica competencia en benchmarks de lenguas europeas.
- Capacidad conversacional (tag `conversational`).
- No se documenta soporte explícito de tool calling, function calling, agentes o modo thinking.
- Capacidades multilingües limitadas a sueco e inglés.

## Casos de uso

- Atención al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco gracias a su ajuste específico para este idioma, adecuado para empresas que operan en el mercado sueco.
- Generación de informes sobre datos públicos suecos: integración con fuentes como SCB o Kolada para redactar resúmenes y análisis de indicadores estadísticos, aprovechando el entrenamiento con sv-open-data.
- Asistentes para administraciones públicas suecas: redacción de comunicaciones y respuestas a ciudadanos en sueco, con la ventaja de un modelo afinado en el dominio público sueco.
- Investigación académica en PLN sueco: uso como modelo base para experimentos de generación y razonamiento en sueco, con cuantizaciones ligeras para iteración rápida.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (7,5 GB) y Q5_K_M (8,6 GB) permiten ejecutar el modelo en GPUs consumer como RTX 4090 o RTX 3090 para prototipos y demos.
- Educación y formación: generación de material didáctico en sueco sobre datos abiertos y estadísticas oficiales, con la posibilidad de ejecución local gracias a los formatos GGUF.
- Procesamiento de documentos con componente visual: si se confirma la capacidad multimodal mediante mmproj, podría emplearse para extraer información de imágenes o documentos escaneados en sueco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~4,9 GB
  - Q3_K_M: ~6,2 GB
  - Q4_K_S: ~7,1 GB
  - Q4_K_M: ~7,5 GB
  - Q5_K_M: ~8,6 GB
  - Q6_K: ~9,9 GB
  - Q8_0: ~12,8 GB
  - mmproj-f16: ~0,2 GB adicionales; mmproj-Q8_0: ~0,3 GB adicionales
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones Q6_K y Q8_0; RTX 4070 Ti (12 GB) o similar para Q4_K_M; GPUs con 8 GB para Q3_K_M.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q5_K_M en GPUs de 8-12 GB; Q6_K y Q8_0 requieren 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, text-generation-webui, etc.). Para el modelo base en safetensors, transformers con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que, por tamaño (12B) y especialización lingüística (sueco), sería comparable a otros modelos afinados para lenguas nórdicas, pero no se han encontrado datos concretos en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HEMMA Gemma 4 12B v0.7 | 11,9B | no disponible | gemma | GGUF y safetensors |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse con datos abiertos suecos podría reflejar sesgos de esas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; el ajuste con RLVR puede reducirlo en dominios verificables, pero no lo elimina.
- Limitaciones de contexto o idioma: solo se declaran sueco e inglés; el rendimiento en otros idiomas no está garantizado. La longitud de contexto no se especifica, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso, incluyendo restricciones para uso comercial y obligaciones de atribución; debe revisarse antes de producción.
- Caveats para producción: las cuantizaciones Q2_K y Q3_K_S pueden degradar la calidad; se recomienda Q4_K_M o superior para uso real. La ausencia de datos de benchmarks impide comparar objetivamente con alternativas. La fecha de creación (2026) sugiere que el modelo es reciente y puede tener poca validación comunitaria (0 descargas, 0 likes en el momento de la ficha).

## Enlaces

- [Hugging Face: mradermacher/hemma-gemma-4-12b-v0.7-GGUF](https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.7-GGUF)
- [Modelo base: naiss-se/hemma-gemma-4-12b-v0.7](https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7)
- [Página de descargas de mradermacher para este modelo](https://hf.tst.eu/model#hemma-gemma-4-12b-v0.7-GGUF)
- [README de ejemplo de TheBloke para uso de GGUF](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Solicitudes de modelos de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [Gráfico de comparación de cuantizaciones de ikawrakow](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Notas de Artefact2 sobre cuantizaciones](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
