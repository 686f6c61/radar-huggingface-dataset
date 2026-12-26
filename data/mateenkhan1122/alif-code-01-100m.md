# Mateenkhan1122/alif-code-01-100m

## Resumen
alif-code-01-100m (identificado en su model card como MSSE-100M-Code-1) es un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) disperso, desarrollado desde cero por Abdul Mateen (usuario de Hugging Face Mateenkhan1122) dentro de la familia MSSE (Multi-scale Sparse Expert). Con 98.550.272 parámetros totales y unos 61 millones activos por token, está especializado en generación de texto de código y se distribuye como modelo base preentrenado, sin etapas de ajuste por instrucciones ni alineamiento de seguridad.

El modelo emplea 12 capas con tamaño oculto de 512, atención con 8 cabezas de consulta y 2 de clave-valor (GQA), ventana deslizante local de 4096 tokens en la mayoría de capas y atención global en las capas 3, 7 y 11. Se entrenó con secuencias de 2048 tokens y un objetivo de 500 millones de tokens sobre el dataset MSSE-Dataset-Code, con una pérdida final aproximada de 2.

Su relevancia es acotada pero clara: es un ejemplo reproducible y ligero de arquitectura MoE con enrutado top-2 más experto compartido, útil para investigar escalado disperso, para docencia y como punto de partida de fine-tuning. No obstante, al ser un modelo base de menos de 100 millones de parámetros y con 0 descargas y 0 likes en el Hub, debe tratarse como un artefacto experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE disperso (12 capas, hidden size 512, GQA 8/2, RMSNorm pre-norm, RoPE theta 500.000, embeddings de entrada y salida compartidos) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens de entrenamiento; 8192 configurado como máximo (no entrenado más allá de 2048); ventana deslizante local de 4096 y atención global en capas 3, 7 y 11 |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16 safetensors; no se documentan cuantizaciones oficiales como GGUF o INT8) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16), con código de modelo propio en `model.py`; no compatible con `AutoModelForCausalLM` |

## Arquitectura y entrenamiento
El modelo es un transformer causal con mezcla de expertos dispersa. Cada capa dispone de un experto compartido que se ejecuta siempre y de 6 expertos enrutados de los que se activan los 2 mejores por token. El bloque de experto usa SwiGLU con tamaño intermedio de 512, y el enrutador se regulariza con una pérdida auxiliar de balanceo de carga con coeficiente 0,01. La atención combina capas con ventana deslizante local de 4096 tokens y tres capas (3, 7 y 11, contando desde 0) con atención global, lo que da al modelo un patrón multi-escala de contexto. El vocabulario es de 48.000 tokens, con tokenizer propio (MSSE-Tokenizer) y embeddings de entrada y salida compartidos.

El desglose de parámetros publicado por el autor es el siguiente: 66.060.288 en expertos (todas las capas), 24.576.000 en el embedding de tokens compartido, 7.864.320 en atención, 36.864 en enrutadores y 12.800 en normalización, sumando 98.550.272. El entrenamiento usó AdamW con betas (0,9; 0,95), tasa de aprendizaje máxima 6e-4, 200 pasos de warmup seguidos de decaimiento coseno hasta el 10 % del máximo, weight decay 0,1, recorte de gradiente 1,0, 131.072 tokens por paso de optimización, unas 3.815 iteraciones planificadas, precisión mixta (bfloat16 o float16) y semilla de inicialización 1234, común a toda la familia. El procesado de datos extrae el texto de cada registro, une los campos de instrucción y respuesta con saltos de línea, tokeniza cada documento terminándolo con `</s>` y empaqueta las secuencias a longitud fija. No se documenta ningún uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades
- Generación de texto de código en inglés: completado de funciones, fragmentos y continuaciones de código a partir de un prefijo.
- Modelado causal de lenguaje a nivel de token con secuencias de hasta 2048 tokens (8192 configurado, pero no entrenado por encima de 2048).
- Patrón de atención multi-escala: ventana deslizante local de 4096 tokens combinada con capas de atención global, lo que permite capturar dependencias de mayor alcance dentro de los 2048 tokens de entrenamiento.
- No incluye soporte de tool calling ni function calling (es un modelo base sin post-entrenamiento).
- No incluye capacidad de agentes, razonamiento multi-paso guiado por instrucciones ni modo de razonamiento explícito.
- No dispone de capacidades de visión, audio ni multimodales.
- Capacidad multilingüe limitada al inglés; el autor advierte de rendimiento débil fuera de la categoría de código.

## Casos de uso
- Investigación sobre escalado disperso en MoE: el modelo sirve como referencia reproducible con 98,5 M de parámetros totales y ~61 M activos, con un desglose paramétrico detallado por componente que permite estudiar el impacto del ratio de activación (top-2 sobre 6 enrutados más 1 compartido).
- Docencia y experimentación en arquitecturas transformer: la implementación propia en `model.py` con GQA, RMSNorm pre-norm, RoPE y atención multi-escala ofrece un ejemplo didáctico de fácil lectura y carga en GPU de consumo.
- Punto de partida para fine-tuning: al ser un modelo base preentrenado en código con 0,2 GB de pesos en FP16, es razonable como inicialización para experimentos de ajuste supervisado sobre tareas concretas de generación de código, siempre con autorización del autor (licencia CC-BY-4.0).
- Pruebas de infraestructura de inferencia MoE: sus 12 capas y 6 expertos enrutados permiten validar implementaciones de enrutado top-2, pérdidas de balanceo de carga y decodificación autoregresiva en entornos de recursos reducidos.
- Completado de fragmentos de código en pipelines de evaluación interna: la API de ejemplo permite continuar prefijos como `def fibonacci(n):` con temperatura 0,8 y parada en `</s>`; es útil para comparar configuraciones de muestreo, no para producción.
- Generación sintética de continuaciones de código para datasets de investigación: el modelo puede producir continuaciones a partir de prefijos extraídos de repositorios, siempre que se filtre y revise manualmente el resultado.
- Evaluación de degradación con contexto largo: permite comparar el comportamiento de las capas de atención global (3, 7 y 11) frente a las locales dentro de los 2048 tokens entrenados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación reportado por el autor es una pérdida aproximada de 2, que él mismo describe como una cifra aproximada y que no permite medir la utilidad o exactitud del modelo.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB para los pesos, más KV cache y activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más de VRAM en FP16.
- VRAM estimada cuantizando a INT8 o INT4: aproximadamente 0,12 GB y 0,07 GB respectivamente; al tener solo ~61 M de parámetros activos por token, el ahorro en cómputo respecto a un modelo denso equivalente es notable.
- GPU recomendadas: cualquier GPU NVIDIA con soporte de bfloat16/float16 como A100, H100, RTX 4090, RTX 3090 o incluso GPUs de portátil como RTX 3060; también es viable en CPU para pruebas puntuales.
- Cabe en GPUs de consumo sin ninguna restricción, incluidas GPUs integradas de 4-8 GB si se ejecuta en FP32.
- Opciones de despliegue: no disponibles de forma estándar, ya que el modelo requiere el código propio `model.py` (clase `ALIF` y `Cfg`) y no es compatible con `AutoModelForCausalLM`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI. La vía documentada es cargar `model.safetensors` con `safetensors.torch.load_file` y `huggingface_hub`, y el tokenizer con la librería `tokenizers`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alif-code-01-100m (MSSE-100M-Code-1) | 98.550.272 (~61 M activos) | 2048 entrenado, 8192 configurado | Pérdida ~2; sin benchmarks | CC-BY-4.0 | Hugging Face, requiere `model.py` propio |
| MSSE-100M-Urdu-1 a 8 | ~100 M (misma familia) | 2048 entrenado | No disponible en la información | CC-BY-4.0 (según familia) | Hugging Face |
| Modelos densos de ~100 M parámetros | ~100 M | Variable | No disponible en la información | Variable | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos directamente comparables en la información proporcionada. La única comparación documentada es dentro de la propia familia MSSE, donde los modelos Urdu-1 a Urdu-8 comparten arquitectura y semilla de inicialización (1234) pero se entrenaron con un objetivo de 625 M de tokens frente a los 500 M del modelo de código.

## Limitaciones y advertencias
- Es un modelo base preentrenado sin ajuste por instrucciones ni alineamiento de seguridad: puede no seguir instrucciones y no responde con formato conversacional esperado.
- Riesgo alto de alucinación, texto repetitivo o incoherente: el propio autor lo advierte explícitamente para un modelo base de este tamaño.
- Sesgos potenciales: puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento (MSSE-Dataset-Code).
- Entrenado solo para la categoría de código y solo en inglés; se esperan resultados débiles en otros dominios e idiomas.
- Cobertura de contexto: la longitud de entrenamiento es de 2048 tokens; aunque se configura un máximo de 8192, el autor advierte que no se entrenó más allá de 2048, por lo que el comportamiento con secuencias más largas no está garantizado.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero no se documentan condiciones adicionales. Las solicitudes de uso responsable del autor no añaden condiciones a la licencia.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en HumanEval, MBPP u otras tareas de código, por lo que no es adecuado para producción sin evaluación propia.
- Fuera de alcance declarado: decisiones médicas, legales, financieras o de seguridad, y cualquier uso donde una respuesta errónea pueda causar daño.
- Sin soporte estándar de ecosistema (no funciona con `AutoModelForCausalLM`), lo que complica la integración en herramientas habituales de despliegue.
- El repositorio no muestra descargas ni likes, lo que indica ausencia de validación por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-code-01-100m
- Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset de código: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Code
- Modelos de la familia MSSE: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1 (y variantes Urdu-2 a Urdu-8 en el mismo perfil)
