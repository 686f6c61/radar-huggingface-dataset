# mradermacher/Super-Carangas-4B-i1-GGUF

## Resumen
mradermacher/Super-Carangas-4B-i1-GGUF es un repositorio de cuantizaciones GGUF derivadas del modelo base Super-Carangas-4B, publicado por Carangueijo-Labs y convertido al formato GGUF por el usuario mradermacher. Se trata, por tanto, de una distribución de pesos cuantizados en diversas precisiones (imatrix y weighted quants en el esquema i1) pensada para ejecución en local con motores compatibles con GGUF como llama.cpp, Ollama o similares.

El repositorio se creó el 23 de diciembre de 2026 y no presenta descargas ni likes en los metadatos del Hub. La model card no aporta información sobre arquitectura, licencia, idiomas, contexto o datos de entrenamiento del modelo base, por lo que la mayoría de especificaciones quedan como no disponibles.

Su relevancia práctica es limitada a un público muy concreto: quienes quieran probar el modelo Super-Carangas-4B en hardware modesto mediante cuantizaciones. Dado el tamaño de pesos registrado en los metadatos del Hub (1.550.888 parámetros de pesos completos, lo que parece inconsistente con la denominación 4B), conviene tratar con cautela cualquier cifra sobre el tamaño real del modelo.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible (el Hub informa de 1.550.888 parámetros de pesos completos, dato inconsistente con la etiqueta 4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La model card del repositorio únicamente indica comentarios de configuración del proceso de conversión: quantize_version 2, output_tensor_quantised 1, convert_type hf, y una lista de cuantizaciones generadas (algunas marcadas como small o skipped). No se describe la arquitectura del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO.

El proceso de cuantización emplea cuantizaciones ponderadas con matriz de importancia (weighted/imatrix quants) y el esquema i1 de mradermacher, lo que suele mejorar la calidad de las cuantizaciones de baja precisión (Q2, IQ2, IQ3) respecto a cuantizaciones sin importancia. No hay más innovaciones técnicas documentadas.

## Capacidades
- Generación de texto (asunción básica para un modelo de lenguaje; no confirmado en la model card).
- Razonamiento, código, matemáticas, visión: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso
- Pruebas locales en hardware modesto: las cuantizaciones de 2 a 4 bits permiten cargar el modelo en GPUs de consumo o en CPU con RAM limitada mediante llama.cpp, lo que facilita evaluación experimental sin infraestructura dedicada.
- Integración en flujos de trabajo con Ollama: los GGUF son compatibles con Ollama y permiten levantar un servidor local de inferencia con un único comando para prototipos.
- Despliegue en entornos sin conexión: al tratarse de pesos locales, el modelo puede ejecutarse en máquinas aisladas sin acceso a Internet, útil en entornos de laboratorio o pruebas de privacidad.
- Evaluación comparativa de cuantizaciones: la disponibilidad de múltiples niveles (desde IQ1_M hasta Q6_K) permite medir el impacto de la precisión en la calidad de salida dentro de un mismo modelo.
- Aplicaciones educativas: servir como ejemplo práctico de cuantización GGUF con matrices de importancia para quienes aprenden técnicas de optimización de inferencia.
- Generación de texto en aplicaciones de escritorio: modelos GGUF pequeños se integran en herramientas de escritorio que consumen API compatible con OpenAI a través de servidores como llama-server.
- No se dispone de casos de uso específicos del dominio del modelo base, al no estar documentada su naturaleza ni su calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: depende de la cuantización elegida. Con la denominación 4B, las cuantizaciones Q2-Q3 ocuparían aproximadamente 1,5-2,5 GB, Q4 alrededor de 2,5-3 GB, Q5-Q6 entre 3 y 4 GB (estimación basada en la etiqueta; el dato del Hub de 1,5 M parámetros es inconsistente).
- GPU recomendadas: cualquiera con suficiente VRAM para la cuantización elegida. Para Q4/Q5 bastaría una GPU de consumo con 6-8 GB (por ejemplo, RTX 3060, RTX 4060); para Q6 se recomienda 8 GB o más (RTX 4070 o superior). GPUs de datacenter como A100 o H100 son innecesarias salvo que se busque máxima velocidad y contexto.
- GPU de consumo: sí, es probable que quepa en GPUs de gama media con 6 GB o más, según la cuantización.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier servidor compatible con GGUF (llama-server). vLLM y TGI no soportan GGUF de forma estándar; requerirían el modelo en safetensors.
- Latencia y throughput: no disponible (no hay datos de rendimiento publicados).

## Comparativa con modelos similares
No se dispone de información suficiente para realizar una comparativa fiable; se indica no disponible. Las alternativas habituales en el espacio GGUF de modelos de ~4B (como Llama 3.2 3B, Qwen2.5 3B o Gemma 2 2B cuantizados) no pueden contrastarse al desconocerse las capacidades y benchmarks de Super-Carangas-4B y al no constar su licencia.

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos, pero cualquier modelo de lenguaje puede presentarlos; sin datos de entrenamiento no es posible evaluarlos.
- Riesgo de alucinación: esperable en modelos de lenguaje, aunque no cuantificado para este modelo.
- La falta de información sobre el modelo base (idiomas, contexto, dominio) impide garantizar un uso adecuado en producción.
- Licencia no disponible: no puede asumirse permiso para uso comercial. Antes de usar en producción, es imprescindible consultar la licencia del modelo base en https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B.
- Las cuantizaciones de baja precisión (IQ1, Q2) degradan la calidad de forma notable; se recomienda usar Q4_K_M o superior para cualquier uso serio.
- Los metadatos del Hub (1.550.888 parámetros de pesos completos) son inconsistentes con la etiqueta 4B; conviene verificar el tamaño real del modelo antes de planificar hardware.
- Repositorio sin descargas ni validación por parte de la comunidad (0 descargas, 0 likes), lo que añade riesgo para su uso en producción.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Super-Carangas-4B-i1-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
