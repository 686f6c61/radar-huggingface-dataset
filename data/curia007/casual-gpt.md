# curia007/casual-gpt

## Resumen

`casual-gpt` es un modelo de lenguaje decoder-only de aproximadamente 13,9 millones de parametros, entrenado desde cero por el usuario curia007 y publicado en Hugging Face bajo el identificador `curia007/casual-gpt`. Se trata de un experimento de tipo "from-scratch" con arquitectura estilo GPT-2 implementada en PyTorch, empaquetada para ser compatible con la API de `transformers` (config, modelo, `GenerationMixin` y tokenizer). No es un modelo de proposito general, sino una pieza didactica orientada a conversacion casual y a la investigacion sobre entrenamiento de modelos pequenos.

La relevancia del modelo es fundamentalmente educativa: sirve como referencia minima y reproducible para entender el ciclo completo de entrenamiento (tokenizador BPE byte-level, dataset, bucle de entrenamiento, plantilla de chat y publicacion en el Hub). Con 6 capas, tamano oculto 384, 6 cabezas de atencion y una ventana de contexto de solo 256 tokens, sus capacidades practicas son muy limitadas y el propio autor lo desaconseja para uso en produccion.

El modelo se publica en float32, con pesos en safetensors y codigo personalizado (`trust_remote_code=True`). La licencia no esta especificada y el dataset de entrenamiento de los pesos liberados no esta documentado, lo que anade incertidumbre sobre su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (estilo GPT-2), clase `CasualGPTForCausalLM` |
| Parametros totales | 13.870.848 (~13,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (asumido; el dataset de entrenamiento no esta registrado) |
| Licencia | no disponible (no especificada) |
| Formato de pesos | safetensors, float32, con codigo personalizado (`casual_gpt.py`) |

Otros detalles tecnicos: tamano oculto 384, 6 capas, 6 cabezas de atencion, MLP intermedio de 1536 con activacion GELU, LayerNorm con eps 1e-5 en bloques pre-norm, embeddings posicionales absolutos aprendidos, cabeza de salida atada a los embeddings de entrada, dropout 0,1 y vocabulario de 8192 tokens con BPE byte-level.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only causal clasico, sin mecanismos de atencion lineal, SSM ni mezcla de expertos. Usa atencion multi-cabeza estandar, normalizacion pre-norm con LayerNorm, embeddings posicionales absolutos aprendidos y una unica cabeza de lenguaje atada a la matriz de embeddings de entrada. El tokenizador es un BPE byte-level de 8192 tokens entrenado sobre los propios datos de entrenamiento, con tokens especiales para roles de chat (`<|system|>`, `<|user|>`, `<|assistant|>`) y para `<pad>`, `<bos>` y `<eos>`.

El entrenamiento se realiza mediante el script `src/casual_gpt.py`, que admite texto plano (un documento por linea), conversaciones en JSONL y datasets de Hugging Face (por defecto `roneneldan/TinyStories`). En el modo chat, solo las respuestas del asistente contribuyen a la perdida; los tokens de usuario y sistema se enmascaran. Los valores por defecto del script son: batch 32, 5000 pasos, optimizador AdamW (betas 0,9 y 0,95, weight decay 0,1), learning rate 6e-4 con warmup lineal de 100 pasos y decaimiento coseno hasta el 10 %, clipping de gradiente 1,0 y autocast bfloat16 en CUDA (float32 en CPU y MPS). El autor indica explicitamente que el dataset exacto y los hiperparametros usados para los pesos liberados no estan registrados en el repositorio; los valores citados son los del script. No se documenta RLHF, DPO ni ninguna fase de alineacion.

## Capacidades

- Generacion de texto conversacional de estilo casual y small-talk, con respuestas cortas.
- Plantilla de chat integrada en el tokenizador (`apply_chat_template`) con roles system, user y assistant.
- Generacion autoregresiva con muestreo (temperature 0,8, top-k 50) y decodificacion por defecto.
- Entrenamiento e inferencia en CPU, CUDA y MPS (Apple Silicon) segun el script.
- Capacidad de servir como base para fine-tuning con el propio pipeline `casual_gpt.py`.
- No dispone de tool calling ni function calling.
- No dispone de razonamiento multi-paso ni modo "thinking".
- No tiene vision, audio ni capacidades multimodales.
- Capacidad multilingue practicamente inexistente: solo ingles asumido.
- No soporta contexto largo: la ventana es de 256 tokens.

## Casos de uso

- Docencia y aprendizaje sobre LLM: el modelo permite recorrer de principio a fin el pipeline de entrenamiento (tokenizador, dataset, bucle, publicacion) con un coste computacional minimo, lo que lo hace idoneo para cursos y talleres.
- Experimentacion con tokenizadores: al incluir el tokenizador BPE byte-level y su script de entrenamiento, sirve para estudiar el efecto del tamano de vocabulario y de la tokenizacion en modelos pequenos.
- Baseline para fine-tuning: investigadores pueden partir de estos pesos y aplicar el script con un dataset de chat propio para comparar tecnicas de entrenamiento o de enmascarado de perdida.
- Pruebas de infraestructura de despliegue: por su tamano (0,1 GB de repositorio), es util para validar pipelines de `transformers`, servidores de inferencia o entornos de CI sin consumir GPU.
- Generacion de respuestas de relleno en demos y prototipos de interfaz: permite probar la integracion de una plantilla de chat y de un modelo causal en una UI sin depender de APIs externas.
- Estudio de sesgos y alucinacion en modelos pequenos: al ser reproducible desde cero, facilita analisis controlados sobre como el tamano y los datos afectan a la coherencia.
- Reproduccion de experimentos de investigacion sobre eficiencia: comparar arquitecturas minimas en CPU o MPS con un coste de entrenamiento bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente en la model card que no se incluyen resultados de evaluacion formal y que la calidad no se ha medido en benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (13,9 M de parametros ocupan unos 55 MB en pesos, mas activaciones y cache); el repo completo pesa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas o en CPU.
- Cabe en GPU consumer: si, en practicamente todas; tambien se ejecuta en CPU y en Apple Silicon (MPS) segun el script.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (metodo documentado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera latencia muy baja en GPU, pero no hay mediciones publicadas. El autor recomienda `use_cache=False`, lo que reduce el rendimiento en generacion larga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| casual-gpt (curia007) | ~13,9 M | 256 | no disponible | Hugging Face, codigo custom | Entrenado desde cero, solo ingles, sin benchmarks |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Hugging Face, ampliamente soportado | Referencia historica; ~9x mas parametros y 4x mas contexto |
| TinyLlama 1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face, ecosistema amplio | Mucho mayor capacidad; requiere mas recursos |
| SmolLM-135M (Hugging Face) | 135 M | 2048 | Apache 2.0 | Hugging Face, integrado en transformers | Alternativa moderna pequena con soporte de tooling |

La comparacion es orientativa: `casual-gpt` es aproximadamente un orden de magnitud menor que GPT-2 small y dos ordenes menor que TinyLlama, con una ventana de contexto mucho mas reducida y sin licencia clara, lo que limita su uso frente a alternativas con licencias permisivas.

## Limitaciones y advertencias

- Modelo muy pequeno: con ~13,9 M de parametros y 256 tokens de contexto, las respuestas son cortas y a menudo incoherentes; no puede mantener conversaciones largas.
- Alucinacion: no tiene grounding ni recuperacion, por lo que genera informacion inventada con facilidad; el autor lo desaconseja para preguntas factuales.
- Sesgos desconocidos: el dataset de entrenamiento de los pesos liberados no esta documentado, por lo que no se pueden evaluar sesgos ni contenido ofensivo.
- Sin evaluacion de seguridad: no se ha medido el riesgo de salidas daninas, sesgadas u ofensivas.
- Licencia no especificada: no hay autorizacion explicita para uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Fuera de alcance: consejo medico, legal, financiero o de seguridad; contenido sobre personas reales; cualquier uso enganoso.
- No apto para produccion ni para aplicaciones de cara al usuario sin evaluacion adicional, filtrado de seguridad y moderacion.
- Solo ingles asumido; no hay soporte multilingue verificado.
- Muestreo estocastico por defecto (temperature 0,8, top-k 50): la misma entrada puede producir salidas distintas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisar `casual_gpt.py` antes de cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/curia007/casual-gpt
- Script de entrenamiento referenciado en la model card: `src/casual_gpt.py` (incluido en el repositorio del modelo como `casual_gpt.py`)
- Dataset por defecto del script: https://huggingface.co/datasets/roneneldan/TinyStories
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos asociados al modelo.
