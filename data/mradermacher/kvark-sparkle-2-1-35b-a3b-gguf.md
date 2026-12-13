# mradermacher/Kvark-Sparkle-2.1-35B-A3B-GGUF

## Resumen

Kvark-Sparkle-2.1-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Egzakta, publicado originalmente en Hugging Face y cuantizado a formato GGUF por mradermacher. El modelo se presenta con etiquetas que lo orientan a razonamiento eficiente, agentes de programación y conversación, y declara estar construido sobre una base arquitectónica que el autor etiqueta como "qwen4" junto con innovaciones denominadas "mtp" y "kvark". Su licencia es Apache 2.0 y su idioma declarado es únicamente el inglés.

El dato de parámetros totales reportado en los safetensors del repositorio es de 56.376.690.560 (unos 56,4 mil millones), mientras que el nombre comercial indica "35B-A3B", lo que sugiere 35 mil millones de parámetros totales y 3 mil millones activos por token. Esta discrepancia entre el nombre y el recuento real de safetensors debe tenerse en cuenta al planificar el despliegue, ya que afecta directamente a los requisitos de memoria y a la elección de cuantización.

La relevancia de esta ficha radica en que el repositorio que nos ocupa no es el modelo original, sino una colección de cuantizaciones estáticas GGUF generadas por mradermacher, que incluye desde Q2_K hasta Q8_0, además de suplementos multimodales (mmproj) en Q8_0 y f16. Esto permite ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama, aunque con las limitaciones de calidad asociadas a cuantizaciones bajas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), etiquetada por el autor como "qwen4" con "mtp" y "kvark" |
| Parametros totales | 56.376.690.560 (según safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (según el sufijo A3B del nombre); no confirmado en la información disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo MoE con atención transformer estándar, etiquetado por el autor con los términos "qwen4", "moe", "mtp" y "kvark". No se dispone de detalles sobre el número de expertos, el mecanismo de enrutamiento, la dimensión de las cabezas de atención ni la composición exacta del dataset de entrenamiento. La etiqueta "mtp" podría referirse a Multi-Token Prediction, y "kvark" a alguna variante propietaria de atención o caché KV, pero no hay documentación técnica en la información proporcionada que lo confirme.

Tampoco se especifican el número de tokens de entrenamiento, la presencia de fases de RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal. El repositorio cuantizado no incluye model card técnica del modelo original, solo la ficha de cuantización de mradermacher. Cualquier afirmación sobre el proceso de entrenamiento sería especulativa y no se incluye aquí.

## Capacidades

- Generación de texto conversacional en inglés, con etiqueta "conversational" en los metadatos.
- Razonamiento explícito, según las etiquetas "reasoning" y "efficient-reasoning"; la model card menciona etiquetas think, aunque no se detalla su formato exacto.
- Orientación a agentes de programación ("coding-agents"), lo que sugiere soporte para tareas de código y flujos multi-paso.
- Soporte multimodal: el repositorio incluye suplementos mmproj (Q8_0 y f16), lo que indica capacidad de procesamiento de imágenes, aunque no se detalla la resolución ni el tipo de visión.
- Compatibilidad con endpoints ("endpoints_compatible" en los tags), lo que facilita su integración en servicios de inferencia.
- No se confirma soporte de tool calling ni function calling en la información disponible.
- Idiomas: únicamente inglés declarado; no hay evidencia de capacidades multilingües.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en entornos como VS Code mediante llama.cpp u Ollama, aprovechando su orientación a "coding-agents" y su tamaño activo reducido (3B) para mantener latencia baja en estaciones de trabajo con GPU de consumo.
- Razonamiento eficiente en el borde: gracias a su arquitectura MoE con pocos parámetros activos, es adecuado para despliegues en servidores modestos donde se requiere razonamiento multi-paso sin el coste de un modelo denso de 35B.
- Procesamiento de documentos con imágenes: los suplementos mmproj permiten alimentar capturas, diagramas o páginas escaneadas junto con texto, útil para extracción de información en pipelines de digitalización.
- Chatbot de atención al cliente en inglés: con una ventana de contexto no especificada pero presumiblemente amplia por su naturaleza MoE, puede gestionar conversaciones multi-turno; sin embargo, la falta de multilingüismo limita su uso a mercados anglófonos.
- Generación de código en CI/CD: su compatibilidad con endpoints y formato GGUF permite desplegarlo con vLLM o TGI (si se convierte) para tareas de revisión automática de parches y generación de tests.
- Experimentación académica con cuantizaciones: el repositorio ofrece 11 variantes GGUF, lo que facilita estudios comparativos de degradación por cuantización en tareas de razonamiento y código.
- Prototipado rápido en portátiles: la variante Q4_K_M (36,7 GB) puede ejecutarse en equipos con 64 GB de RAM unificada o GPU con 48 GB, permitiendo iterar sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño del archivo GGUF): Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB. Añadir 0,7-1,0 GB si se usa mmproj.
- GPU recomendadas: para Q4_K_M se necesita al menos 48 GB de VRAM (A6000, A100 40GB no es suficiente, A100 80GB, H100 80GB). Para Q8_0 se requiere una H100 80GB o dos A100 40GB.
- GPU de consumo: ninguna GPU consumer actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB) puede alojar el modelo completo en VRAM; es posible ejecutarlo con offloading parcial a RAM del sistema, con penalización de latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI si se dispone de hardware adecuado.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del grado de offloading y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kvark-Sparkle-2.1-35B-A3B | 56,4B (según safetensors) | 3B (según nombre) | no disponible | Apache 2.0 | GGUF, safetensors | MoE orientado a razonamiento y código |
| Qwen2.5-32B | 32,5B | denso | 128K | Apache 2.0 | safetensors, GGUF | Denso, multilingüe, benchmarks públicos |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | safetensors, GGUF | MoE con benchmarks publicados |
| DeepSeek-Coder-V2-Lite | 15,7B | 2,4B | 128K | DeepSeek License | safetensors, GGUF | MoE orientado a código |

La comparativa es orientativa: no se dispone de benchmarks del modelo Kvark-Sparkle que permitan una comparación cuantitativa con las alternativas. Los datos de los modelos comparados provienen de sus fichas públicas respectivas.

## Limitaciones y advertencias

- Discrepancia entre el nombre (35B) y los parámetros reales en safetensors (56,4B): planificar el hardware según el dato real, no según el nombre comercial.
- Idioma limitado al inglés: no apto para producción en castellano u otros idiomas sin evaluación adicional.
- No hay benchmarks publicados: el rendimiento real en MMLU, HumanEval o GSM8K es desconocido; no se debe asumir calidad por las etiquetas.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la ausencia de documentación sobre el entrenamiento y los datos utilizados.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; mradermacher recomienda Q4_K_S o Q4_K_M como equilibrio velocidad/calidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base podría incorporar componentes con otras restricciones no documentadas en la ficha de cuantización; verificar el repositorio original de Egzakta antes de desplegar en producción.
- El repositorio tiene 0 likes y 2200 descargas, lo que sugiere poca validación comunitaria; tratar como modelo experimental.
- La etiqueta "qwen4" no corresponde a ninguna familia pública conocida de Qwen en la información disponible; podría ser una denominación interna del autor y no debe interpretarse como compatibilidad oficial con Qwen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kvark-Sparkle-2.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Kvark-Sparkle-2.1-35B-A3B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Kvark-Sparkle-2.1-35B-A3B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
