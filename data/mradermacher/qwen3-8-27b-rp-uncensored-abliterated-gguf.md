# mradermacher/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF

## Resumen

Este repositorio contiene cuantizaciones estáticas en formato GGUF del modelo `master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated`, un modelo derivado de la familia Qwen3 y ajustado para role-play (RP) sin censura, con la técnica de "abliteration" aplicada para eliminar los mecanismos de rechazo del modelo base. El autor de las cuantizaciones es mradermacher, un mantenedor habitual de versiones GGUF de modelos de la comunidad en Hugging Face, no el desarrollador del modelo original. El repositorio no incluye pipeline, licencia ni idiomas declarados, y registra cero descargas y cero "likes" en el momento de la consulta.

El dato más relevante es la discrepancia entre el nombre del modelo ("27B") y el recuento real de parámetros en safetensors: 460.730.096 parámetros (aproximadamente 0,46 mil millones). Esto indica que o bien el nombre es heurístico o de marketing, o bien el repositorio contiene únicamente un componente parcial del modelo (por ejemplo, un módulo de proyección multimodal o un adaptador), y no los pesos completos de un modelo de 27 mil millones de parámetros. El tamaño del repositorio (1,6 GB) es coherente con un modelo de menos de mil millones de parámetros cuantizado, no con un 27B.

Por tanto, esta ficha debe leerse con cautela: se documenta lo que consta en la información disponible, señalando explícitamente las incoherencias. No hay datos publicados de benchmarks, arquitectura detallada, composición del dataset ni evaluación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de la familia Qwen3 según el nombre; sin confirmar) |
| Parametros totales | 460.730.096 (según safetensors); el nombre indica "27B", dato no verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo origen en safetensors |
| Tamano del repositorio | 1,6 GB |
| Version de cuantizacion | quantize_version 2 (según metadatos de la model card) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (`master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated`). Por el nombre se infiere una base de la familia Qwen3, pero no se confirma tipo de transformer, número de capas, dimensión oculta ni mecanismo de atención. Tampoco se documenta el proceso de "abliteration" aplicado (típicamente una modificación de direcciones en el espacio de activaciones para reducir rechazos), ni si hubo ajuste fino adicional para role-play, RLHF o DPO.

Las cuantizaciones de este repositorio son estáticas (generadas con el flujo de conversión de mradermacher, `convert_type: hf`, `output_tensor_quantised: 1`), lo que implica que cada archivo GGUF se produce a partir de los pesos en precisión completa del modelo origen, sin cuantización dinámica en tiempo de inferencia. No se especifica la herramienta exacta de conversión ni la versión de llama.cpp utilizada.

## Capacidades

- Generación de texto orientada a role-play y conversación creativa, según la designación "RP" del nombre.
- Modo "uncensored/abliterated": se espera una reducción de rechazos ante peticiones que el modelo base declinaría; no verificado empíricamente.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multimodales, de audio ni de visión.
- Capacidades multilingües: no disponibles.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Role-play conversacional local: el modelo, por su designación RP y su condición de "uncensored", está pensado para sesiones de juego de rol e interacción creativa sin restricciones temáticas, ejecutables en local con llama.cpp u Ollama.
- Generación creativa sin filtros: escritura de ficción con temáticas adultas o controvertidas que los modelos alineados suelen rechazar, siempre que el usuario asuma la responsabilidad legal y ética del contenido.
- Experimentación con técnicas de abliteration: investigadores que estudian el efecto de la eliminación de direcciones de rechazo pueden comparar este modelo con su base alineada.
- Prototipado rápido en hardware modesto: dado el reducido número de parámetros reales (0,46 B) y las cuantizaciones Q4/Q5, puede ejecutarse en CPU o GPU de gama baja para pruebas de concepto.
- Personajes sintéticos y chatbots de entretenimiento: integrable en aplicaciones de chat con personalidad definida mediante prompting de sistema.
- Evaluación de cuantizaciones GGUF: útil para comparar la degradación de calidad entre Q2_K, Q4_K_M y Q8_0 en un modelo pequeño antes de aplicar el mismo flujo a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 0,46 B parámetros reales, las cuantizaciones Q4_K_M ocupan del orden de 300-400 MB; Q8_0 en torno a 500-600 MB; x-f16 cerca de 1 GB. Estas cifras son estimaciones a partir del recuento de parámetros y no están publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, etc.). No requiere A100 ni H100.
- Cabe holgadamente en GPU consumer y también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui; vLLM y TGI no son la vía natural para GGUF de este tamaño.
- Latencia y throughput: no disponibles; en un modelo de este tamaño se espera decodificación de decenas a cientos de tokens por segundo en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repositorio (Qwen3.8-27B-RP-Uncensored-Abliterated GGUF) | 0,46 B reales (nombre indica 27B) | No disponible | No disponible | GGUF | Cuantizaciones estáticas de mradermacher |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30 B totales (3 B activos, MoE) | No disponible | No disponible | GGUF | Misma familia de cuantizador, modelo MoE abliterated |
| Qwen3.8-9B-Distill-uncensored-heretic (cuantizado por mradermacher) | 9 B nominales | No disponible | No disponible | GGUF | Otro derivado "uncensored" del ecosistema Qwen3 |

La comparación es limitada: no hay datos de rendimiento para ninguno de los tres, y el presente modelo destaca por su tamaño anómalamente pequeño frente a lo que sugiere su nombre.

## Limitaciones y advertencias

- Incoherencia crítica entre el nombre ("27B") y los parámetros reales (460 M): verificar el contenido del repositorio antes de usarlo en producción.
- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo origen.
- Modelo "uncensored/abliterated": puede generar contenido ofensivo, ilegal o dañino; el despliegue exige moderación externa y revisión legal según jurisdicción.
- Riesgo elevado de alucinación y baja fiabilidad factual esperable en modelos pequeños y ajustados para role-play.
- Sin datos de benchmarks, idiomas ni contexto: imposible evaluar calidad o idoneidad multilingüe.
- Cero descargas y cero "likes": sin validación comunitaria; tratar como artefacto experimental.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia en un modelo ya de por sí pequeño.
- El contenido de la model card se limita a metadatos de cuantización; no hay guía de uso, prompt template ni advertencias del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF
- Modelo origen: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated
- Perfil del cuantizador en Hugging Face: https://huggingface.co/mradermacher
- GitHub del cuantizador: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Ejemplo de cuantización comparable: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
