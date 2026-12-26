# Mateenkhan1122/alif-arabic-03-100m

## Resumen
alif-arabic-03-100m (tambien referido como MSSE-100M-Arabic-3) es un modelo de generacion de texto en arabe tipo MoE disperso (Multi-scale Sparse Expert) de aproximadamente 98,55 millones de parametros totales, con unos 61 millones activos por token. Lo desarrolla Abdul Mateen (usuario Mateenkhan1122) y se ha entrenado desde cero, sin modelo base previo, con un objetivo de 625 millones de tokens.

El modelo es una base preentrenada: no ha pasado por etapas de ajuste por instrucciones ni de alineacion de seguridad, por lo que no debe esperarse que siga instrucciones de forma fiable. Su interes practico es acotado: sirve como banco de pruebas pequeno para investigacion sobre MoE dispersos, como material educativo y como punto de partida para fine-tuning. La arquitectura combina 12 capas, atencion por grupos de consultas (8 cabezas de consulta, 2 de clave-valor), atencion global en las capas 3, 7 y 11 y ventana deslizante de 4096 tokens en el resto, ademas de expertos compartidos y enrutados con enrutador top-2.

El contexto entrenado es de 2048 tokens, aunque la configuracion admite hasta 8192 (no entrenado por encima de 2048). El vocabulario es de 48.000 tokens y usa su propio tokenizador (MSSE-Tokenizer). El repositorio ocupa 0,2 GB y los pesos se publican en FP16 safetensors.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE disperso (expertos compartidos + enrutados), atencion GQA y atencion local/global multi-escala |
| Parametros totales | 98.550.272 |
| Parametros activos | ~61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan otras cuantizaciones) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento
El modelo tiene 12 capas con tamano oculto 512. La atencion usa 8 cabezas de consulta y 2 cabezas de clave-valor (GQA), con ventana deslizante local de 4096 tokens en la mayoria de capas y atencion global en las capas 3, 7 y 11. Cada capa incluye un experto compartido que se ejecuta siempre y 6 expertos enrutados de los que se emplean los 2 mejores por token; el bloque de experto es SwiGLU con tamano intermedio 512. El enrutador usa una perdida auxiliar de equilibrado de carga con coeficiente 0,01. Otros detalles: RMSNorm en pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida atados y ninguna capa lineal con sesgo. Del total de parametros, 66.060.288 corresponden a expertos, 24.576.000 a embeddings (atados), 7.864.320 a atencion, 36.864 a enrutadores y 12.800 a normalizacion.

El entrenamiento usa AdamW con betas (0,9, 0,95), tasa de aprendizaje pico de 6e-4, calentamiento de 200 pasos y decaimiento coseno hasta el 10% del pico, weight decay 0,1, recorte de gradiente 1,0, 131.072 tokens por paso, unos 4.769 pasos planificados y precision mixta (bfloat16 o float16). La semilla de inicializacion es 1234, compartida en toda la familia MSSE. Los datos provienen de MSSE-Dataset-Arabic; cada registro se procesa extrayendo el texto y uniendo campos como instruccion y respuesta con saltos de linea, y cada documento se tokeniza, termina en `</s>` y se empaqueta en secuencias de longitud fija. La perdida reportada por el autor es aproximadamente 2 a 3, sin resultados de benchmarks asociados.

## Capacidades
- Generacion de texto autoregresiva en arabe (modelo base, sin ajuste por instrucciones).
- Razonamiento y respuesta a indicaciones: no garantizado, dado que no hay etapa de instruction tuning.
- Codigo, matematicas y tool calling: no disponible; no se documenta ninguna de estas capacidades.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al arabe; el autor advierte de resultados debiles fuera de ese idioma.
- Capacidad especial: modo de pensamiento (thinking) no disponible; sin vision ni audio.

## Casos de uso
- Investigacion educativa sobre MoE: permite estudiar el comportamiento de un MoE con experto compartido, enrutador top-2 y perdida de equilibrado en un modelo de menos de 100 millones de parametros, cabiendo en GPU de consumo.
- Experimentos de fine-tuning como punto de partida: al ser un modelo base con licencia CC-BY-4.0, se puede adaptar a tareas concretas de generacion de texto en arabe antes de escalar a modelos mayores.
- Estudio de atencion local/global multi-escala: la combinacion de ventana deslizante de 4096 tokens y capas globales en 3, 7 y 11 permite analizar el efecto de patrones de atencion hibridos.
- Prototipado rapido de pipelines de generacion en arabe: con un repo de 0,2 GB y pesos FP16, es viable cargarlo en entornos de desarrollo modestos para pruebas de integracion con su codigo `model.py`.
- Evaluacion comparativa de tokenizadores: el uso de un tokenizador propio de 48.000 tokens sobre un corpus arabe permite analizar cobertura y eficiencia de tokenizacion frente a otros tokenizadores.
- Docencia sobre ciclo de entrenamiento: parametros documentados (LR pico 6e-4, warmup de 200 pasos, recorte 1,0, packing de 131.072 tokens por paso) permiten reproducir el procedimiento en laboratorios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una perdida aproximada de 2 a 3, y advierte de que la perdida por si sola no indica utilidad ni exactitud del modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: unos 0,2 GB en FP16 (pesos) mas el coste de activaciones y caché KV para contextos de hasta 2048-8192 tokens; el uso real es muy reducido y cabe comodamente en cualquier GPU de consumo (8-12 GB) e incluso en CPU con `torch` estándar.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 4 GB (por ejemplo RTX 3050, RTX 4060, RTX 4090) es mas que suficiente; en datacenter no se necesita A100 ni H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con unos pocos GB de VRAM.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo necesita su propio codigo (`model.py` con `ALIF` y `Cfg`) y no carga con `AutoModelForCausalLM`. Se usan `safetensors`, `tokenizers` y `huggingface_hub`.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| alif-arabic-03-100m (MSSE-100M-Arabic-3) | 98,55 M totales, ~61 M activos | 2048 entrenados (max. configurado 8192) | CC-BY-4.0 | Modelo base arabe, MoE disperso, requiere codigo propio |
| MSSE-100M-Urdu-1 a MSSE-100M-Urdu-8 | ~100 M familia MSSE | 2048 entrenados | No disponible en la informacion | Misma familia y semilla, idioma urdu; 8 variantes publicadas |
| Otros modelos arabes de ~100 M | no disponible | no disponible | no disponible | No se proporcionan alternativas comparables en la informacion |

## Limitaciones y advertencias
- Modelo base pequeno: puede producir texto falso, repetitivo o incoherente y no sigue instrucciones de forma fiable.
- Sesgos y contenido nocivo: puede reflejar sesgos, errores u contenido ofensivo presente en los datos de entrenamiento.
- Limitacion de idioma: entrenado solo para arabe; cabe esperar resultados debiles en otros idiomas.
- Contexto limitado: solo entrenado hasta 2048 tokens; no debe explotarse el maximo configurado de 8192 sin validacion.
- Restriccion de licencia comercial: CC-BY-4.0 permite uso comercial y derivados siempre que se cite autor y licencia; el autor pide exponer la redaccion de responsabilidad pero no las declara siendo condiciones que modifiquen la licencia.
- Caveats para produccion: licencia CC-BY-4.0 con atribucion; no apto para decisiones medicas, legales, financieras o de seguridad; usar solo como investigacion, educacion o base para fine-tuning.
- Limitacion de conformidad: no se documenta ningun tipo de evaluacion estandarizada, por lo que no hay garantia de rendimiento en produccion.
- Riesgo de alucinacion: alto dado el tamano reducido y la ausencia de alineacion.

## Enlaces
- Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-03-100m
- Tokenizador: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Variantes de la familia (urdu): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
