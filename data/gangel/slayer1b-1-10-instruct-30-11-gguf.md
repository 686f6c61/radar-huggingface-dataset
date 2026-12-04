# gangel/Slayer1B-1.10-Instruct-30.11-GGUF

## Resumen

Slayer1B 1.10 Instruct 30.11 GGUF es una conversión a formato GGUF en precisión BF16 del modelo SlayerLab/Slayer1B-1.10-Instruct-30.11, publicada por el usuario gangel. El modelo original lo desarrolla SlayerLab y se trata de un modelo de lenguaje de aproximadamente 1.073 millones de parámetros (1B) orientado a conversación y a tool calling, con soporte declarado para polaco e inglés. Esta conversión no altera los pesos más allá del casteo de float32 a bfloat16, por lo que todas las capacidades y limitaciones del modelo original se mantienen intactas.

La relevancia de esta ficha radica en dos aspectos. Por un lado, el modelo emplea una arquitectura propia denominada `slayer`, que no está soportada por llama.cpp upstream y requiere una compilación específica con dicha arquitectura. Por otro, la model card advierte explícitamente de que se trata de un modelo de investigación de 1B parámetros que afirma hechos erróneos con seguridad, comete errores aritméticos y puede malinterpretar resultados de herramientas, además de no estar ajustado en seguridad.

El contexto es de 4.096 tokens y la conversión se distribuye únicamente en BF16 por una razón técnica concreta: las activaciones a la salida de `ffn_down` alcanzan valores cercanos a 89.000, por encima del máximo de F16 (65.504), lo que provoca desbordamiento a inf/NaN en las matmuls en GPU. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `slayer` (decoder tipo Llama con value residual estilo ResFormer) |
| Parametros totales | 1.073.912.851 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | BF16 (unica publicada en este repo); no se recomienda F16 |
| Idiomas soportados | pl, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un decoder tipo Llama con 20 capas, dimensión oculta d=2048, 16 cabezas de atención, activación SwiGLU, normalización RMSNorm, QK-norm por cabeza, RoPE intercalado con theta=5e5 y embeddings atados (tied embeddings). Sobre esta base incorpora un mecanismo de value residual al estilo ResFormer: a partir de la capa 1, cada capa suma a sus values los de la capa 0 escalados por un escalar aprendido, según la fórmula V_l ← V_l + λ_l · V_0.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card original remite a la documentación de SlayerLab para esos datos. La conversión GGUF conserva la plantilla de chat Jinja, que reproduce el formateador propio del modelo (`chatfmt.py`): ChatML con token BOS inicial, mensajes de sistema y developer fusionados en un único turno de sistema, bloque `<tools>` estilo Hermes, bloques `<tool_call>` en turnos de asistente y resultados de herramientas consecutivos fusionados en un turno `tool` con bloques `<tool_response>`. No existe modo de razonamiento.

## Capacidades

- Generación de texto conversacional en polaco e inglés, con plantilla ChatML.
- Tool calling / function calling mediante el endpoint compatible con OpenAI `/v1/chat/completions` con parámetro `tools`.
- Soporte de llamadas a herramientas en paralelo dentro de un mismo turno de asistente.
- Procesamiento de resultados de herramientas (`<tool_response>`) para continuar la conversación.
- Gestión de mensajes de sistema y developer con fusión en un único turno de sistema.
- No dispone de modo de razonamiento explícito (sin etiquetas think).
- No dispone de capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional ligero en polaco: el modelo puede mantener diálogos multi-turno dentro de su ventana de 4.096 tokens, adecuado para interfaces de chat sencillas donde el coste computacional y la huella de memoria son prioritarios.
- Enrutamiento de llamadas a herramientas en aplicaciones pequeñas: gracias al soporte de tool calling vía API compatible con OpenAI, puede decidir qué función invocar en flujos acotados, siempre validando la llamada en la aplicación anfitriona antes de ejecutarla.
- Prototipado rápido de agentes de un solo paso: su capacidad de emitir `<tool_call>` y consumir `<tool_response>` permite montar demos de agentes con llama-server sin infraestructura pesada.
- Experimentación académica con arquitecturas alternativas: al implementar value residual estilo ResFormer, sirve como banco de pruebas para investigar el efecto de este mecanismo en modelos de 1B parámetros.
- Pruebas de integración de llama.cpp con arquitecturas no soportadas upstream: útil para desarrolladores que necesiten validar builds personalizados con la arquitectura `slayer`.
- Generación de texto de baja latencia en entornos con recursos limitados: su tamaño de 1B parámetros en BF16 (2,15 GB) permite ejecución en GPU de consumo, adecuado para tareas de generación simple donde la precisión factual no sea crítica.
- Evaluación comparativa de tokenizadores y plantillas de chat: la verificación incluida (tokenización idéntica en 12 textos, plantilla idéntica en 18 conversaciones) lo convierte en un caso de referencia para validar pipelines de conversión GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente documenta verificaciones de fidelidad de la conversión: plantilla de chat token a token idéntica a `chatfmt.py` en 18 conversaciones, tokenización idéntica al `tokenizer.json` original en 12 textos, y coincidencia de logits con la referencia PyTorch de SlayerLab en 4 prompts (146 tokens greedy), con una diferencia máxima de 0,0099 en las probabilidades top-10.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,15 GB solo para pesos, más overhead de contexto y activaciones; en la práctica, entre 3 y 4 GB para una ventana de 4.096 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM y soporte BF16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas. La verificación de logits se realizó en ROCm con BF16.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp con una build que incluya la arquitectura `slayer` (no soportada upstream), usando `llama-server -m ... --jinja -ngl 99 --ctx-size 4096`. No se indica compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Advertencia de precisión: no convertir a F16 ni mantener `ffn_down` en F16 durante la cuantización, ya que las activaciones superan el máximo de F16 y provocan inf/NaN.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento que permitan una comparativa cuantitativa fiable con modelos de la misma categoría. A continuación se ofrece una comparación estructural limitada a los datos disponibles del propio modelo.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Slayer1B 1.10 Instruct 30.11 (GGUF) | 1,07B | 4.096 | Apache 2.0 | GGUF BF16 | Arquitectura `slayer` propia; requiere build específica de llama.cpp |
| Modelos Llama-like de ~1B (genéricos) | ~1B | variable | variable | safetensors, GGUF | Compatibles con llama.cpp upstream; sin value residual ResFormer |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | Sin datos de benchmarks en la información disponible |

## Limitaciones y advertencias

- Modelo de investigación de 1B parámetros: según la model card original, afirma hechos erróneos con seguridad, comete errores aritméticos y puede malinterpretar resultados de herramientas.
- No está ajustado en seguridad (not safety-tuned); no debe desplegarse en producción sin capas de moderación y validación.
- Toda llamada a herramientas debe validarse en la aplicación anfitriona antes de ejecutarse, dado el riesgo de tool calls incorrectas.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Soporte lingüístico restringido a polaco e inglés; no se declaran otros idiomas.
- Requiere una build de llama.cpp con la arquitectura `slayer`; no funciona con llama.cpp upstream ni, presumiblemente, con herramientas que dependan de él sin parchear.
- No convertir a F16 ni cuantizar `ffn_down` en F16: riesgo de inf/NaN por desbordamiento de activaciones.
- Sin modo de razonamiento explícito, lo que limita su uso en tareas de razonamiento multi-paso complejo.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas y de fiabilidad desaconsejan su uso en producción sin evaluación previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/gangel/Slayer1B-1.10-Instruct-30.11-GGUF
- Modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.10-Instruct-30.11
- Revisión del modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.10-Instruct-30.11/tree/53d5fc64c7ef304c458d45a697c5287c939d22b6
- Modelo base de la familia: https://huggingface.co/SlayerLab/Slayer1B-1.10
