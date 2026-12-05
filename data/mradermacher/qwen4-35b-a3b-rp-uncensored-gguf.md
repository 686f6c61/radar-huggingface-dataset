# mradermacher/Qwen4-35B-A3B-RP-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-GGUF es una cuantización estática en formato GGUF del modelo Qwen4-35B-A3B-RP-Uncensored, publicada por el usuario mradermacher. El modelo base es un ajuste fino con orientación a role-play y contenido sin censura sobre una arquitectura Qwen de cuarta generación con mezcla de expertos (MoE), según indica la nomenclatura A3B (3 mil millones de parámetros activos). El repositorio contiene únicamente los pesos cuantizados generados con la herramienta de cuantización de llama.cpp, en varias precisiones que van de Q2_K a F16.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no incluye model card sustantiva, no declara licencia, no especifica idiomas y no registra descargas ni interacciones en el momento de la consulta. Además, el número de parámetros totales reportado por los safetensors del repositorio (55.518.065.792, es decir, unos 55,5 mil millones) no coincide con el tamaño que sugiere el nombre del modelo (35B), lo que apunta a una discrepancia entre la nomenclatura del autor y los metadatos reales.

Se trata, por tanto, de un artefacto de cuantización de un modelo de terceros, no de un modelo entrenado por el publicador. Cualquier evaluación de calidad, alineación o seguridad debe remitirse al modelo base original, cuyos datos no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, inferida de la nomenclatura A3B; no confirmada en la model card |
| Parametros totales | 55.518.065.792 (según metadatos de safetensors); el nombre indica 35B, discrepancia no resuelta |
| Parametros activos | 3B según la nomenclatura A3B; no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas con llama.cpp, convert_type hf, quantize_version 2) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación del modelo base. La única información técnica fiable es la derivada del proceso de cuantización: el repositorio se ha generado con la versión 2 del pipeline de cuantización de llama.cpp, con tensores de salida cuantizados (output_tensor_quantised: 1) y conversión desde formato Hugging Face (convert_type: hf). No se incluye tensor mmproj, lo que sugiere que no hay componente multimodal en esta publicación.

La nomenclatura del modelo base (Qwen4-35B-A3B) apunta a una arquitectura MoE con aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token, pero los metadatos de safetensors del repositorio indican 55,5 mil millones de parámetros totales. Esta contradicción no puede resolverse con la información disponible y debe tratarse como una incertidumbre relevante antes de cualquier despliegue. Tampoco hay datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional: el tag "conversational" y el sufijo RP del nombre indican orientación a diálogo y role-play.
- Contenido sin censura: el sufijo Uncensored sugiere un ajuste fino para reducir rechazos, aunque no se documenta el método ni el alcance.
- Razonamiento multi-turno: presumible por la naturaleza conversacional del ajuste, sin datos verificables.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible; la ausencia de mmproj descarta visión en esta publicación.

## Casos de uso

- Role-play y narrativa interactiva: el ajuste RP del modelo base está orientado a mantener personajes y tramas en conversaciones largas; la cuantización Q4_K_M o Q5_K_M permite ejecutarlo en hardware de consumo con pérdida de calidad moderada.
- Prototipado de chatbots sin restricciones de contenido: útil en entornos de investigación donde se necesita estudiar el comportamiento de modelos con filtros reducidos, siempre con revisión humana de las salidas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce precisiones distintas del mismo modelo, lo que permite medir el impacto de la cuantización en perplejidad y coherencia conversacional sobre una misma base.
- Despliegue local con llama.cpp u Ollama: el formato GGUF y la disponibilidad de Q2_K a Q8_0 facilitan ejecución en CPU, GPU o configuraciones híbridas sin infraestructura dedicada.
- Generación de diálogo creativo en pipelines de escritura asistida: con contexto suficiente y temperatura controlada, puede emplearse para borradores de guion o ficción, sujeto a revisión editorial.
- Investigación sobre alineación y seguridad: al tratarse de un ajuste sin censura, sirve como caso de estudio de los riesgos de modelos con filtros reducidos, no como componente de producción orientado al usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización elegida. Con 55,5 mil millones de parámetros totales, F16 requiere del orden de 110 GB, Q8_0 unos 59 GB, Q4_K_M unos 34 GB y Q2_K unos 20 GB; estas cifras son estimaciones basadas en el recuento de parámetros y no en mediciones del repositorio.
- GPU recomendadas: A100 80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) o A6000 (48 GB) para Q4_K_M y Q5_K_M; configuraciones multi-GPU para precisión alta.
- Cabe en GPU de consumo: sí en cuantizaciones bajas (Q2_K, Q3_K_S, IQ4_XS) dentro de 24 GB, con degradación esperable de calidad; Q4_K_M puede requerir reparto entre VRAM y RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión previa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-GGUF (este) | 55,5B totales (metadatos); 35B según nombre | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| Modelo base Qwen4-35B-A3B-RP-Uncensored | no disponible | no disponible | no disponible | safetensors | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Discrepancia de tamaño: el nombre indica 35B pero los safetensors declaran 55,5 mil millones de parámetros; verificar antes de planificar recursos.
- Licencia no declarada: no puede asumirse uso comercial; contactar con el autor del modelo base antes de cualquier despliegue productivo.
- Sin model card sustantiva: no hay información sobre entrenamiento, alineación ni evaluación de seguridad.
- Modelo sin censura: el ajuste Uncensored implica mayor probabilidad de generar contenido dañino, ilegal o sesgado; requiere moderación externa obligatoria en cualquier aplicación expuesta a usuarios.
- Riesgo de alucinación: no cuantificado; los ajustes de role-play tienden a priorizar coherencia narrativa sobre veracidad factual.
- Idiomas no declarados: no puede garantizarse calidad en castellano ni en otros idiomas distintos del inglés sin evaluación previa.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la validación comunitaria disponible.
- Cuantizaciones bajas (Q2_K, Q3_K_S): pérdida de calidad esperable; no recomendadas para tareas que exijan precisión.
- Ausencia de mmproj: no hay soporte multimodal en esta publicación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Perfil del publicador: https://huggingface.co/mradermacher
