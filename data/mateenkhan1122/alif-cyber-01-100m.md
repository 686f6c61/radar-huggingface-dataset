# Mateenkhan1122/alif-cyber-01-100m

## Resumen

MSSE-100M-Cybersecurity-1 es un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) disperso, desarrollado desde cero por Abdul Mateen y publicado bajo el identificador `Mateenkhan1122/alif-cyber-01-100m`. Con 98.550.272 parámetros totales (unos 61 millones activos por token), pertenece a la familia MSSE (Multi-scale Sparse Expert) y está especializado en texto del ámbito de la ciberseguridad, en inglés. Es un modelo base preentrenado, sin etapa de ajuste por instrucciones ni alineamiento de seguridad.

La relevancia del modelo es fundamentalmente experimental: se trata de un MoE pequeño (12 capas, dimensión oculta 512, vocabulario de 48.000 tokens) entrenado con un objetivo de 100 millones de tokens, lo que lo convierte en una plataforma de bajo coste para estudiar enrutamiento de expertos, atención multi-escala y entrenamiento desde cero. No está pensado como modelo de producción ni como asistente conversacional.

El modelo se distribuye en safetensors FP16 (tamaño del repositorio: 0,2 GB), emplea su propio código (`model.py`) y queda fuera del ecosistema `AutoModelForCausalLM` de Transformers. La licencia es CC-BY-4.0, por lo que permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE disperso; atención multi-escala (ventana deslizante local + capas globales), GQA |
| Parámetros totales | 98.550.272 |
| Parámetros activos | ~61 millones por token |
| Longitud de contexto | 2.048 tokens entrenados; máximo configurado 8.192 (ventana local de 4.096, capas globales en 3, 7 y 11) |
| Tipos de cuantización | No se publican versiones cuantizadas; los pesos se liberan en FP16 safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo tiene 12 capas con dimensión oculta 512 y atención con 8 cabezas de consulta y 2 de clave-valor (grouped-query attention). La atención es multi-escala: las capas locales usan una ventana deslizante de 4.096 tokens y las capas 3, 7 y 11 (contando desde 0) aplican atención global. Cada capa contiene un experto compartido que se ejecuta siempre y 6 expertos enrutados de los que se activan los 2 mejores por token; los bloques de experto usan SwiGLU con tamaño intermedio 512. El router se regulariza con una pérdida auxiliar de balanceo de carga con coeficiente 0,01. Otras decisiones de diseño: RMSNorm en pre-norm, embeddings rotatorios con theta 500.000, embeddings de entrada y salida atados y ausencia de sesgos en las capas lineales.

El desglose de parámetros es: expertos 66.060.288, embeddings atados 24.576.000, atención 7.864.320, routers 36.864 y normalización 12.800. El entrenamiento se realizó con AdamW (betas 0,9 y 0,95), tasa de aprendizaje máxima 6e-4, 200 pasos de calentamiento y decaimiento coseno hasta el 10 % del pico, weight decay 0,1, clipping de gradiente 1,0, precisión mixta (bfloat16 o float16), 131.072 tokens por paso y unas 763 iteraciones planificadas, con semilla de inicialización 1234 compartida en la familia. Los datos provienen del dataset `mateenkhan1122/MSSE-Dataset-Cybersecurity`, con campos como instrucción y respuesta unidos por saltos de línea, tokenizados y empaquetados en secuencias fijas terminadas en el token de fin de secuencia. No hay etapa de RLHF, DPO ni supervisión por instrucciones.

## Capacidades

- Generación de texto causal en inglés, orientada a contenido de ciberseguridad.
- Modelo base preentrenado: no está ajustado para seguir instrucciones.
- Arquitectura MoE con enrutamiento top-2 sobre 6 expertos por capa y experto compartido, útil para estudiar eficiencia computacional.
- Atención multi-escala con capas locales de ventana deslizante y capas globales.
- Tokenizador propio de 48.000 tokens (`MSSE-Tokenizer`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe muy limitada: solo inglés declarado.

## Casos de uso

- Investigación sobre MoE pequeños: sirve como referencia reproducible (semilla 1234, configuración documentada) para comparar estrategias de enrutamiento y balanceo de carga en modelos de ~100M parámetros.
- Experimentos de atención multi-escala: permite evaluar el efecto de capas locales frente a globales en un modelo con ventana configurada de 8.192 pero entrenada solo con 2.048.
- Punto de partida para fine-tuning: al ser un base model con licencia CC-BY-4.0, puede reentrenarse o ajustarse sobre corpus de seguridad autorizados.
- Docencia en arquitecturas Transformer y MoE: el código propio (`model.py`) y el desglose explícito de parámetros por componente facilitan explicar el cómputo de un MoE con expertos compartidos.
- Generación de borradores de documentación técnica de seguridad: con prompts de continuación (por ejemplo, «To secure a Linux server,»), produce texto de relleno para revisión humana, nunca como fuente fiable.
- Benchmarking de infraestructura de inferencia: por su tamaño reducido y su enrutamiento top-2, es adecuado para medir coste de tokens activos frente a parámetros totales en frameworks personalizados.

## Benchmarks y rendimientos

No se han publicado resultados de benchmarks en la información disponible. El autor indica una pérdida de entrenamiento aproximada de 2 a 3, sin evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada en FP16: unos 0,2 GB de pesos más el estado de la caché KV; cabe íntegramente en cualquier GPU moderna y en CPU.
- GPU recomendadas: ninguna específica; el modelo cabe en tarjetas consumer (RTX 3060, RTX 4090) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: no es compatible con `AutoModelForCausalLM` de Transformers; la carga se hace con `safetensors` y el código `model.py` propio. No hay conversión documentada a GGUF ni soporte en vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de ~100M parámetros especializados en ciberseguridad.

En el propio repositorio se listan otros miembros de la familia MSSE (MSSE-100M-Urdu-1 a MSSE-100M-Urdu-6), pero están orientados al urdu y con objetivos de entrenamiento de 625 millones de tokens, por lo que no son directamente comparables en dominio.

## Limitaciones y advertencias

- Modelo base pequeño: puede producir texto falso, repetitivo o incoherente.
- No está ajustado para seguir instrucciones; las respuestas a prompts directivos serán poco fiables.
- Riesgo de alucinación alto: cualquier salida sobre configuraciones de seguridad, puertos o comandos debe revisarse con fuentes autorizadas.
- Sesgos: puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Rendimiento débil fuera del dominio de ciberseguridad; entrenado para una sola categoría.
- Se entrenó con 2.048 tokens por secuencia aunque la ventana máxima configurada sea 8.192, por lo que la extensión real de contexto está limitada.
- Licencia CC-BY-4.0: uso comercial permitido con atribución, obligación de indicar cambios y sin cláusula de patentes explícita.
- El modelo no incluye filtros de seguridad; el autor pide uso exclusivamente defensivo, educativo y autorizado, pero estas peticiones no añaden condiciones a la licencia.
- El formato de pesos y la arquitectura personalizada complican la integración en servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-cyber-01-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Cybersecurity
- Miembro de la familia (ejemplo): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
