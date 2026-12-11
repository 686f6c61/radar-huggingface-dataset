# darkstar-11e/sillok-350m

## Resumen

Sillok-LM 350M es un modelo de lenguaje causal decoder-only entrenado desde inicialización aleatoria sobre el corpus completo de los Anales de la Dinastía Joseon (Joseon Wangjo Sillok, 1392-1863), la crónica oficial de los 30 monarcas de la dinastía coreana. Lo desarrolla Gyungmin Jo (Academia de Estudios Coreanos, AKS-DHLAB) y se publica bajo licencia Apache 2.0. Su propósito es servir como herramienta de humanidades digitales para imputación de texto histórico, generación estilística de historiografía en chino clásico y análisis filológico asistido.

Técnicamente es un transformer de 347,1 millones de parámetros con arquitectura estilo Llama-3 (RoPE, GQA con ratio 4:1, SwiGLU, RMSNorm) y un tokenizador BPE a nivel de byte de 32.768 entradas que cubre hanja y hangul. La ventana de contexto es de 1.024 tokens, suficiente para artículos individuales de los Anales pero no para documentos extensos.

Es relevante ahora porque existen pocos modelos abiertos especializados en chino clásico coreano (wenyan/hanja) y prácticamente ninguno entrenado desde cero sobre una fuente primaria tan delimitada. No obstante, conviene subrayar que se trata de un checkpoint de investigación de 5.000 pasos (unos 40,96 millones de posiciones de token nominales, aproximadamente 0,65 épocas del split de entrenamiento), no de un modelo finalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama-3 (`LlamaForCausalLM`), RoPE, GQA, SwiGLU, RMSNorm |
| Parametros totales | 347.132.928 (~347,1 M, con embeddings atados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (`rope_theta`: 500.000,0; `rms_norm_eps`: 1e-5) |
| Tipos de cuantizacion | No disponible (el repo solo publica pesos FP16 safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Coreano (ko), chino clásico/literario (lzh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors FP16 (`model.safetensors`) |

Otros datos técnicos: 26 capas, dimensión oculta 1.024, dimensión intermedia 3.072, 16 cabezas de consulta y 4 de clave-valor. Tokenizador BPE a nivel de byte de 32.768 entradas (`PreTrainedTokenizerFast`), compartido con Sillok-LM 100M. Tamaño del repo: 0,8 GB. El recuento de safetensors (380.687.360) difiere del declarado en la model card (347.132.928); la model card atribuye la diferencia a embeddings atados.

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only con las innovaciones habituales de la familia Llama-3: embeddings rotatorios (RoPE) con theta elevado, atención con consultas agrupadas (16 cabezas Q frente a 4 KV), activación SwiGLU y normalización RMSNorm. El tokenizador es propio, entrenado con un vocabulario de 32.768 tokens que cubre tanto hanja como hangul, lo que permite representar texto histórico sin fragmentación excesiva.

El entrenamiento se realizó desde inicialización aleatoria sobre el corpus digital del National Institute of Korean History (NIKH, 국사편찬위원회): 673 volúmenes XML, 30 monarcas, 381.701 artículos y 67.707.578 caracteres de chino clásico, con licencia KOGL Tipo 1 compatible con entrenamiento de IA. La configuración fue AdamW (lr 3e-4, min_lr 3e-5, warmup 300 pasos, weight decay 0,1, semilla 42), batch size 1 con acumulación de gradiente de 8 y secuencia de 1.024 tokens, ejecutado en un Apple M5 Pro con PyTorch 2.15.0 (backend MPS) y autocast bfloat16. El total asciende a 5.000 pasos, es decir, 40.960.000 posiciones de token nominales, aproximadamente 0,65 épocas del split de entrenamiento de 62,87 millones de tokens. La mejor pérdida de validación registrada es 3,2509 (perplejidad 25,81) en el paso 5.000. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto causal en chino clásico y coreano histórico, con formato de artículo de los Anales (rey, fecha, tema, título, cuerpo en hanja).
- Modelado de lenguaje y cálculo de perplejidad sobre textos históricos, útil para filtrar o puntuar documentos.
- Imputación y completado de pasajes a partir de una cabecera estructurada (monarca, fecha, tema y título).
- Generación estilística de historiografía clásica: imita el registro de las crónicas oficiales.
- Manejo de etiquetas especiales de estructura documental (rey, fecha, tema, título, hanja).
- Capacidad multilingüe limitada a coreano, chino clásico e inglés, con dominio real concentrado en los dos primeros.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, modo thinking, visión ni audio.
- No es un modelo ajustado por instrucciones: no se espera que siga órdenes conversacionales de forma fiable.

## Casos de uso

- Investigación en humanidades digitales: calcular perplejidad sobre subconjuntos de los Anales para detectar anomalías estilísticas o secciones interpoladas, aprovechando que el modelo se entrenó exclusivamente sobre ese corpus.
- Restauración de lagunas documentales: dado un artículo con texto perdido, completar el cuerpo en hanja a partir de la cabecera estructurada; el formato de etiquetas del tokenizador facilita esta tarea.
- Generación de ejemplos sintéticos de historiografía clásica para aumentar datasets de entrenamiento de modelos mayores, siempre con revisión filológica humana.
- Herramientas de enseñanza de chino clásico coreano: generar variantes estilísticas de un mismo suceso para que estudiantes comparen registros y vocabulario.
- Punto de partida para preentrenamiento continuado: al ser un checkpoint intermedio con licencia Apache 2.0, sirve como inicialización para modelos especializados en coreano histórico con más datos o más contexto.
- Análisis de vocabulario y colocaciones: usar las probabilidades del modelo para estudiar asociaciones léxicas en hanja dentro del corpus Sillok.
- Prototipado rápido en el estudio web oficial (sillok.tsar.kr) para validar ideas antes de invertir en modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pérdida de validación (paso 5.000) | 3,2509 |
| Perplejidad de validación | 25,81 |
| Pasos de entrenamiento | 5.000 |
| Posiciones de token nominales | 40.960.000 (~0,65 épocas) |
| Pérdida de validación de Sillok-LM 100M (referencia) | 2,9128 (PPL 18,41) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, KLUE, etc.) en la información disponible. La model card solo reporta pérdida y perplejidad de validación.

## Requisitos de hardware

- VRAM para inferencia en FP16: aproximadamente 0,7-0,8 GB para los pesos, más overhead de activaciones y caché KV; en la práctica cabe en cualquier GPU con 2 GB o más.
- En cuantización de 8 bits o 4 bits (si se generan pesos GGUF, no publicados) cabría en CPU y en GPUs integradas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también A100/H100 para despliegues por lotes.
- Cabe holgadamente en GPU consumer y en Apple Silicon (el propio autor entrenó en un M5 Pro).
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y servidores compatibles con la interfaz de transformers. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sillok-LM 350M | 347,1 M | 1.024 | 5.000 pasos, ~41 M posiciones de token, desde cero sobre los Anales | Apache 2.0 | Hugging Face, estudio web |
| Sillok-LM 100M | 100,7 M | No disponible en la información | 4.400 pasos, ~760 M tokens, multi-época | Apache 2.0 | Hugging Face |
| Otros modelos especializados en chino clásico coreano | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo hermano de 100M, que alcanza menor perplejidad (18,41 frente a 25,81) por haber visto más tokens, pese a tener 3,45 veces menos parámetros. No se dispone de datos de benchmarks frente a modelos de propósito general.

## Limitaciones y advertencias

- Checkpoint inmaduro: solo ha visto ~0,65 épocas del split de entrenamiento; su perplejidad es peor que la del modelo de 100M y no debe tratarse como modelo final.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos completos o conversaciones largas.
- No está ajustado por instrucciones ni por preferencias humanas: no sigue órdenes de forma fiable y puede generar continuaciones incoherentes fuera del dominio Sillok.
- Riesgo alto de alucinación histórica: puede inventar fechas, nombres de monarcas o sucesos con apariencia plausible; toda salida requiere verificación contra la fuente primaria.
- Sesgo de dominio: entrenado solo sobre crónicas oficiales de la corte Joseon, refleja la perspectiva institucional y de la élite letrada; no representa otras fuentes históricas ni el coreano moderno.
- Cobertura lingüística limitada: fuera del chino clásico y el coreano histórico su rendimiento en inglés y coreano moderno es previsiblemente bajo.
- Licencia Apache 2.0 permite uso comercial, pero el corpus fuente está bajo KOGL Tipo 1; conviene revisar las condiciones de atribución de la fuente en productos derivados.
- Diferencia entre el recuento de parámetros de la model card (347,1 M) y el de safetensors (380,7 M); verificar antes de dimensionar despliegues.
- No se publican pesos cuantizados ni formatos GGUF, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkstar-11e/sillok-350m
- Modelo hermano de 100M: https://huggingface.co/darkstar-11e/sillok-100m
- Repositorio GitHub: https://github.com/tsarkr/sillok
- Estudio web interactivo: https://sillok.tsar.kr
- Espejo del estudio web: https://sillok-blue.vercel.app/
- Resumen del proyecto para IA: https://sillok.tsar.kr/llms.txt
- Fuente de datos primaria (National Institute of Korean History): https://www.history.go.kr
