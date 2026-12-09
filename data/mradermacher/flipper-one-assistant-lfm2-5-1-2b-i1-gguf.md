# mradermacher/flipper-one-assistant-lfm2.5-1.2b-i1-GGUF

## Resumen

flipper-one-assistant-lfm2.5-1.2b-i1-GGUF es una recopilación de cuantizaciones GGUF con calibración imatrix generada por mradermacher a partir del modelo espressocheese/flipper-one-assistant-lfm2.5-1.2b. El modelo subyacente es un ajuste fino de LFM2.5 de 1.2B parámetros (1.170.340.608 parámetros reales según safetensors) orientado a tareas de asistente y tool calling, con etiquetas que mencionan flipper-one, tool-calling y debian. Este repositorio no contiene los pesos originales en precisión completa, sino una batería de variantes cuantizadas en formato GGUF pensadas para inferencia local.

La relevancia de esta ficha radica en que permite ejecutar un modelo conversacional de 1.2B parámetros en hardware muy modesto: las cuantizaciones de 4 bits ocupan alrededor de 0,8 GB, lo que lo hace viable en CPU, en GPUs integradas y en dispositivos de borde. El autor marca el modelo base como work-in-progress y publica los pesos en crudo (raw-weights), lo que indica que se trata de un artefacto en desarrollo más que de un modelo listo para producción.

La licencia es CC BY-NC 4.0, es decir, no permite uso comercial. El idioma declarado es únicamente inglés. El repositorio tiene 2.362 descargas y ningún like, y fue creado y actualizado en diciembre de 2026. Toda la información técnica específica del modelo base (arquitectura interna, contexto, dataset de entrenamiento) no está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de LFM2.5; detalles internos no publicados en la información disponible) |
| Parametros totales | 1.170.340.608 (dato real, safetensors) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ4_NL small, más fichero imatrix |
| Idiomas soportados | inglés (único idioma declarado en la model card) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base está en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base espressocheese/flipper-one-assistant-lfm2.5-1.2b en la documentación proporcionada. Por el nombre se deduce que deriva de la familia LFM2.5, pero no se confirma si emplea un transformer convencional, una arquitectura híbrida o mecanismos de atención lineal. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste supervisado.

Lo que sí documenta esta ficha es el proceso de cuantización: mradermacher ha generado las variantes i1 usando un fichero imatrix (importance matrix) que se incluye en el repositorio (0,1 GB) para que el usuario pueda crear sus propias cuantizaciones. Las etiquetas raw-weights y work-in-progress indican que el modelo base se publicó con pesos sin procesar y que el ajuste aún está en evolución. Existe además un repositorio hermano con cuantizaciones estáticas (mradermacher/flipper-one-assistant-lfm2.5-1.2b-GGUF) para quien prefiera el método clásico.

## Capacidades

- Generación de texto conversacional en inglés, orientada a tareas de asistente.
- Tool calling / function calling: es una de las etiquetas principales del modelo y del repositorio.
- Integración con entornos tipo Debian: la etiqueta debian sugiere un ajuste orientado a tareas de administración o asistencia en sistemas Linux.
- Conversación multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su exposición mediante APIs compatibles con OpenAI.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento extendido (thinking) en la información disponible.
- Capacidades multilingües: no disponibles; solo se declara inglés.

## Casos de uso

- Asistente de terminal en Linux: el modelo puede gestionar consultas de administración de sistemas Debian y traducirlas a comandos, aprovechando su ajuste específico y su tamaño reducido para ejecutarse en la propia máquina sin GPU dedicada.
- Tool calling en agentes ligeros: al estar entrenado para function calling, encaja en pipelines donde el modelo decide qué herramienta invocar (shell, ficheros, APIs) y devuelve la llamada estructurada, con la ventaja de que un modelo de 1.2B cuantizado a 4 bits ocupa menos de 1 GB en memoria.
- Chatbot de soporte técnico en inglés: puede mantener conversaciones multi-turno con contexto moderado en entornos con recursos limitados, desplegado con llama.cpp u Ollama en una CPU de un servidor pequeño.
- Prototipado rápido de asistentes: su reducido tamaño permite iterar sobre prompts y flujos de agente en portátiles sin GPU, usando las variantes i1-Q4_K_M (0,8 GB) como configuración de equilibrio entre calidad y velocidad.
- Inferencia en dispositivos de borde: las variantes IQ2 e IQ3 (0,5-0,7 GB) permiten ejecutar el modelo en Raspberry Pi o mini-PC con poca RAM, para tareas de asistencia offline.
- Pruebas de integración continua: al ser un GGUF pequeño, puede incluirse en tests automatizados de pipelines de agentes sin incurrir en costes de GPU, verificando que las llamadas a herramientas se generan con el formato esperado.
- Generación de documentación técnica en inglés: con la variante Q5_K_M (0,9 GB) se obtiene una calidad superior manteniendo la huella de memoria por debajo de 1 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (i1-IQ2_XXS) y 1,2 GB (i1-Q6_K) aproximadamente, incluyendo overhead de contexto; las variantes de 4 bits rondan los 0,8-0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo de los últimos diez años, e incluso en GPUs integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; para el modelo base en safetensors, transformers con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (1.2B) se espera decodificación en tiempo real en CPU moderna y muy rápida en GPU, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| flipper-one-assistant-lfm2.5-1.2b-i1-GGUF | 1,17B | no disponible | CC BY-NC 4.0 | GGUF (i1) | Ajuste para tool calling y asistencia Debian; solo inglés |
| mradermacher/flipper-one-assistant-lfm2.5-1.2b-GGUF | 1,17B | no disponible | CC BY-NC 4.0 | GGUF (estático) | Mismo modelo base, cuantizaciones sin imatrix |
| espressocheese/flipper-one-assistant-lfm2.5-1.2b | 1,17B | no disponible | CC BY-NC 4.0 | safetensors | Modelo base en precisión completa, marcado como work-in-progress |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento con alternativas.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial; cualquier despliegue en producción con fines lucrativos requiere una licencia adicional del autor.
- Modelo marcado como work-in-progress y con pesos en crudo (raw-weights): no debe considerarse estable ni validado para producción.
- Solo inglés declarado: no hay soporte multilingüe documentado, por lo que el uso en castellano no está garantizado.
- Riesgo de alucinación: como todo modelo de 1.2B, la precisión factual es limitada y las llamadas a herramientas pueden generarse con argumentos incorrectos; se recomienda validación externa.
- Sesgos conocidos: no documentados en la información disponible, pero al ser un ajuste sin información sobre el dataset de alineamiento, no pueden descartarse.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones largas sin verificar experimentalmente el límite real.
- Las cuantizaciones de 1 y 2 bits (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- El repositorio tiene 0 likes y solo 2.362 descargas, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/flipper-one-assistant-lfm2.5-1.2b-i1-GGUF
- Modelo base: https://huggingface.co/espressocheese/flipper-one-assistant-lfm2.5-1.2b
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/flipper-one-assistant-lfm2.5-1.2b-GGUF
- Página de overview del autor: https://hf.tst.eu/model#flipper-one-assistant-lfm2.5-1.2b-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
