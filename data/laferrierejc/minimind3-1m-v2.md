# LaferriereJC/minimind3-1m-v2

## Resumen

MiniMind-3 1M v2 es un modelo de lenguaje causal de tamano muy reducido (1.083.988 parametros) publicado por el usuario LaferriereJC en Hugging Face. Se trata de un experimento de investigacion centrado en el entrenamiento de modelos compactos mediante tecnicas de bootstrapping Net2Net: partir de una red menor (d=128, 2 capas) y expandirla hasta la configuracion final (d_model=152, 3 capas) reutilizando pesos, con el objetivo de estudiar la eficiencia del entrenamiento en regimenes de muy bajos recursos.

El modelo emplea una arquitectura transformer causal con innovaciones propias de la familia MiniMind-3 v6: Pre-RMSNorm, atencion con query/key RMSNorm, grouped-query attention (GQA), puerta sigmoide en la salida de atencion, una combinacion 3:1 de atencion local con ventana deslizante (w=128) y atencion global sin codificacion posicional (NoPE), FFN con activacion ReLU al cuadrado escalada a 1.5x, embeddings de paso de bucle con puerta sigmoide y multi-token prediction (MTP) a t+2 con peso 0.3. Dispone de un vocabulario de solo 1.000 tokens.

Su relevancia es fundamentalmente academica y experimental: demuestra un pipeline completo de curriculum de datos (TinyStories, Cosmopedia-simple, wikitext, minipile, entre otros) y de ajuste supervisado con pocas filas, pero sus capacidades linguisticas son muy limitadas, como reflejan las propias generaciones de ejemplo incluidas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Pre-RMSNorm, GQA, Q/K RMSNorm, puerta sigmoide de atencion, atencion local SWA (w=128) + global NoPE en proporcion 3:1, FFN ReLU^2 1.5x, loop_step_emb + loop_gate sigmoide, MTP t+2 |
| Parametros totales | 1.083.988 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana local de 128 tokens; contexto global no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado principalmente con corpus en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MiniMind-3 v6, un diseno de transformer causal compacto con d_model=152, 3 capas y 2 bucles internos (_loops=2). Incorpora atencion con grouped-query attention, normalizacion RMS sobre query y key, una puerta sigmoide sobre la salida de atencion y una mezcla de atencion local con ventana deslizante de 128 tokens (3 de cada 4 capas) y atencion global sin codificacion posicional. La FFN usa activacion ReLU al cuadrado con factor de expansion 1.5x. Ademas, incluye embeddings de paso de bucle con puerta sigmoide y un objetivo de multi-token prediction a t+2 con peso 0.3.

El entrenamiento se realizo en dos fases de bootstrapping: primero se entreno un modelo semilla de 512K parametros (d=128, 2 capas, 50 tokens por parametro, inicializacion PPMI-SVD) y despues se expandio mediante Net2Net (1/k) hasta el modelo final de 1M parametros (d=152, 3 capas), entrenado con 150 tokens por parametro usando el scheduler WSD y annealing de fase 1.5. El curriculum de datos (REQ-254) combina tres clases solapadas mediante KDE: TinyStories y Cosmopedia-simple en la fase temprana (mu=0.15), y ivypanda-essays, wikitext, definiciones y minipile en fases media y tardia, con un token especial de fin de turno (etiqueta im_end). El ajuste supervisado (SFT) se realizo con 2.500 filas de bajo esfuerzo y un peso de frontera de 3.0. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto causal a nivel de caracter/token con vocabulario de 1.000 unidades.
- Razonamiento aritmetico muy basico y simplificacion de expresiones, aunque con resultados incorrectos en los ejemplos publicados.
- Formato conversacional de un solo turno con etiquetas de respuesta y fin de turno (etiqueta im_end).
- Capacidad limitada de seguir instrucciones simples en el dominio de entrenamiento (cuentos infantiles, texto enciclopedico simplificado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el corpus de entrenamiento es predominantemente en ingles.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre bootstrapping Net2Net: el modelo sirve como banco de pruebas reproducible para estudiar la transferencia de pesos entre redes de distinto tamano en regimenes de muy bajos parametros.
- Estudio de curriculums de datos: permite analizar el efecto de mezclas KDE de corpus (TinyStories, Cosmopedia, wikitext) en modelos de menos de 2M de parametros.
- Docencia y divulgacion: util para explicar el funcionamiento interno de un transformer causal completo (atencion, FFN, normalizacion) con un coste computacional minimo.
- Pruebas de pipelines de entrenamiento: su reducido tamano permite validar rapidamente infraestructura de tokenizacion, checkpoints y evaluacion en una sola GPU de consumo.
- Experimentos de decodificacion y sampling: sirve para comparar estrategias de temperatura, top_p y penalizacion de repeticion en un modelo de juguete.
- Generacion de texto creativo de dominio muy restringido (cuentos muy simples), siempre con supervision humana y sin expectativas de calidad.
- No es adecuado para produccion, atencion al cliente, generacion de codigo ni tareas que requieran precision factica.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son metricas de entrenamiento, no benchmarks estandar:

| Metrica | Resultado |
|---|---|
| CPT val_ntp (100%) | 2.2788 (51,5 min en RTX 5000) |
| SFT target_nll | 3.8501 |
| SFT top1 etiqueta answer | 1.0 |
| SFT top1 EOS | 1.0 |
| SFT free-run strict_order | 3/8 (37,5%) |
| SFT free-run EOS | 7/8 (87,5%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (1,08M parametros), por lo que cabe en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); el modelo es trivial para todas ellas.
- Cabe en GPU de consumo: si, en cualquier modelo con al menos 2 GB de VRAM, e incluso en Raspberry Pi o entornos CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere custom_code); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamano, la latencia sera de milisegundos en GPU y decenas de milisegundos en CPU.
- Tiempo de entrenamiento reportado: 51,5 minutos para el CPT completo en una RTX 5000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMind-3 1M v2 | 1,08M | no disponible (SWA 128) | no disponible | Hugging Face |
| TinyStories-1M (Microsoft) | ~1M | 512 tokens aprox. | MIT (segun publicacion) | Hugging Face |
| SmolLM-135M (HuggingFace) | 135M | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparacion con TinyStories-1M es la mas directa por tamano y proposito (generacion de cuentos simples); SmolLM-135M representa un escalon superior en capacidad y contexto. No se dispone de datos de rendimiento comparables para MiniMind-3 1M v2.

## Limitaciones y advertencias

- Calidad linguistica muy baja: las generaciones de ejemplo muestran incoherencia sintactica y semantica incluso en tareas triviales como "15 * 12".
- Vocabulario de solo 1.000 tokens, lo que limita severamente la cobertura lexica y la calidad de la tokenizacion.
- Riesgo elevado de alucinacion y de respuestas incorrectas en matematicas y logica.
- Contexto efectivo muy corto (ventana local de 128 tokens), inadecuado para conversaciones multi-turno o documentos largos.
- Idiomas soportados no documentados; el entrenamiento es predominantemente en ingles, por lo que el rendimiento en castellano sera practicamente nulo.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Requiere `trust_remote_code=True` por el uso de custom_code, lo que implica ejecutar codigo del autor.
- No apto para produccion, atencion al cliente ni aplicaciones con requisitos de precision.
- Sin datos de sesgos publicados; al entrenarse con corpus web (minipile, wikitext) puede heredar sesgos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/LaferriereJC/minimind3-1m-v2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
