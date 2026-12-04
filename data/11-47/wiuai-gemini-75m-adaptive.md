# 11-47/WIUAI-Gemini-75M-Adaptive

## Resumen

WIUAI-Gemini-75M-Adaptive (v0.7.1) es un modelo de lenguaje causal decoder-only publicado por el usuario 11-47 bajo el paraguas "Within Us AI". A pesar del nombre comercial, se trata de un modelo de pequeno tamano con 132.274.054 parametros reales (segun los pesos en safetensors), construido sobre una columna vertebral transformer pre-norm con Grouped-Query Attention y SwiGLU, y sincronizado con el tokenizador de `google/gemma-4-31b-it` (vocabulario de 262.144 entradas).

El modelo no es un modelo entrenado y listo para produccion: la propia model card lo describe como una base "(AAMC) Autonomous Adaptive Meta Core" preparada para preentrenamiento de conocimiento, cuyo siguiente paso previsto es la destilacion con datasets alineados con Gemini. Es decir, se publica como punto de partida para que terceros realicen el preentrenamiento y el entrenamiento posterior.

Su interes tecnico esta en el diseno arquitectonico: ventana de contexto de 131.072 tokens mediante YaRN NTK-by-parts RoPE (factor de escala 32,0 sobre un contexto original de 4.096), un bucle de autorrefinamiento multi-paso siempre activo con parada por confianza, una cabeza de evaluacion interna, un meta-controlador autonomo, una memoria rapida persistente con recuperacion por similitud coseno y un buffer de replay verificado. Es un diseno experimental orientado a la investigacion mas que a un uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, pre-norm, GQA + SwiGLU, con bucle de autorrefinamiento, meta-controlador, memoria rapida persistente y replay verificado |
| Parametros totales | 132.274.054 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) mediante YaRN NTK-by-parts RoPE |
| Tipos de cuantizacion | no disponible (no se documentan pesos GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, pytorch_model.bin (libreria pytorch) |

## Arquitectura y entrenamiento

La columna vertebral (`WIUAIGemini75M_Adaptive`) mapea los `input_ids` mediante `token_embedding(262144, 256)` y una `input_projection(256 -> 512)` hasta un `HIDDEN_SIZE = 512`. Los logits de salida se generan con `output_projection(512 -> 256)` y una proyeccion final con pesos atados al embedding. El cuerpo consta de 24 capas decoder pre-norm, cada una con `RMSNorm(eps=1e-6)` antes de `GQAttention` (8 cabezas de consulta, 2 cabezas KV, `head_dim = 64`, mascara causal) y antes de `SwiGLU` (`intermediate_size = 1280`). El contexto largo se obtiene con YaRN NTK-by-parts (`rope_theta = 150000.0`, `rope_scaling_factor = 32.0`, `original_max_context = 4096`, `yarn_beta_fast = 32.0`, `yarn_beta_slow = 1.0`) y escalado de magnitud YaRN (`mscale = 0.1 * log(factor) + 1.0`).

Sobre el nucleo se anaden varios modulos: un bucle de autorrefinamiento multi-paso siempre activo (`max_refinement_steps = 4`) que inyecta un embedding del paso y una proyeccion del estado previo, con parada temprana por muestra cuando la confianza supera `meta_threshold` o `stop_probability > 0.55`; una cabeza de evaluacion interna (MLP SiLU 512 -> 256 -> 64 -> 1) entrenada con `BCEWithLogitsLoss` (`conf_loss_weight = 0.1`); un controlador adaptativo (512 -> 128 -> 2) con `controller_loss_weight = 0.05` y penalizacion por pasos; un meta-controlador que emite `lr_scale` en [0,25, 2,0], `meta_threshold` en [0,35, 0,90] y `replay_ratio` en [0,0, 1,0]; una memoria rapida persistente de 256 entradas de 512 dimensiones con recuperacion top-k (k=4) por similitud coseno; y un buffer de replay verificado de hasta 512 pares `(input_ids, labels)` en CPU con actualizacion de optimizador escalada (`max_grad_norm = 1.0`).

No se documentan en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se aplicaron RLHF o DPO. La model card indica explicitamente que el preentrenamiento y el entrenamiento posterior corren a cargo de quien use el modelo.

## Capacidades

- Generacion de texto causal en ingles (pipeline `text-generation`).
- Autorrefinamiento multi-paso con hasta 4 pasadas y parada adaptativa por confianza.
- Estimacion interna de confianza por muestra mediante cabeza de evaluacion dedicada.
- Control meta-adaptativo de tasa de aprendizaje, umbral de confianza y ratio de replay.
- Memoria rapida persistente con recuperacion por similitud coseno (top-k = 4).
- Buffer de replay verificado con actualizaciones de optimizador escaladas.
- Contexto largo de hasta 131.072 tokens mediante YaRN.
- Tokenizador compatible con `google/gemma-4-31b-it` (262.144 entradas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Investigacion en autorrefinamiento iterativo: el bucle de refinamiento con parada por confianza permite estudiar tecnicas de self-refinement y halting adaptativo sobre una base pequena y controlable.
- Experimentos de meta-aprendizaje: el meta-controlador que emite `lr_scale`, `meta_threshold` y `replay_ratio` sirve para investigar politicas de entrenamiento adaptativas en linea.
- Estudio de memoria externa en LLM: la memoria rapida persistente de 256 x 512 con recuperacion coseno es un banco de pruebas para tecnicas de retrieval interno.
- Preentrenamiento de conocimiento como base: la model card lo presenta como punto de partida para preentrenamiento y posterior destilacion con datasets alineados con Gemini.
- Destilacion desde modelos frontera: al compartir tokenizador con `gemma-4-31b-it`, facilita la alineacion de vocabulario en pipelines de destilacion.
- Investigacion sobre replay verificado: el buffer de replay con actualizacion de optimizador escalada permite estudiar tecnicas de continual learning y evitacion de olvido catastrofico.
- Prototipado de contextos largos: con 131K tokens y YaRN, sirve para validar estrategias de extension de contexto en modelos pequenos antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 132,3 M de parametros; en fp32 ocupa aproximadamente 0,53 GB de pesos, en fp16/bf16 unos 0,26 GB, y en cuantizaciones de 8 bits o 4 bits quedaria por debajo de 0,15 GB. A esto hay que sumar los buffers de memoria rapida (256 x 512 x 2 en float, del orden de 1 MB) y el buffer de replay (hasta 512 pares en CPU).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior cubre el modelo con holgura. Para entrenamiento o preentrenamiento se recomienda A100 o H100 por throughput, aunque no es imprescindible por tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para inferencia.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura personalizada (modulos de refinamiento, memoria y controlador), no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin adaptacion del codigo. El despliegue requiere cargar la clase `WIUAIGemini75M_Adaptive` desde el repositorio y ejecutar `forward()` en PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WIUAI-Gemini-75M-Adaptive | 132,3 M | 131.072 | apache-2.0 | Hugging Face | Base sin preentrenar, arquitectura experimental |
| SmolLM2-135M | 135 M | 8.192 | apache-2.0 | Hugging Face | Modelo entrenado y listo para uso |
| Qwen2.5-0.5B | 494 M | 32.768 | apache-2.0 | Hugging Face | Mayor tamano, entrenado y con soporte amplio de herramientas |
| Gemma-2-2B | 2.600 M | 8.192 | Gemma license | Hugging Face | Mayor escala, requiere aceptacion de licencia |

La comparativa es orientativa: WIUAI-Gemini-75M-Adaptive no es un modelo entrenado, por lo que la comparacion en rendimiento no es posible con los datos disponibles.

## Limitaciones y advertencias

- No es un modelo entrenado: la model card indica que el preentrenamiento y el entrenamiento posterior deben realizarlos los usuarios; no produce salidas de calidad sin entrenamiento previo.
- Solo soporta ingles segun la model card.
- No hay datos publicados de benchmarks, por lo que no se puede evaluar su calidad.
- Riesgo de alucinacion: no evaluable sin entrenamiento; en un modelo sin preentrenar la generacion es esencialmente aleatoria.
- Sesgos conocidos: no disponibles; al no estar entrenado no se han documentado sesgos, pero el tokenizador heredado de Gemma puede introducir sesgos de vocabulario.
- La arquitectura personalizada (refinamiento, memoria, meta-controlador) dificulta el uso con herramientas estandar de inferencia y requiere codigo propio.
- El buffer de replay y la memoria rapida anaden estado persistente que debe gestionarse con cuidado en produccion (posibles fugas de datos entre sesiones si se comparte instancia).
- Licencia apache-2.0 permite uso comercial, pero al no ser un modelo entrenado el uso comercial directo no es realista sin un pipeline de entrenamiento propio.
- El nombre "Gemini" y la referencia a "Google Gemini 4 31B" en la model card pueden inducir a confusion: no es un modelo de Google ni esta afiliado a Google.

## Enlaces

- Hugging Face: https://huggingface.co/11-47/WIUAI-Gemini-75M-Adaptive
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios o demos adicionales.
