# Emergent-Knowledge/kestrel

## Resumen

Kestrel es un modelo de lenguaje base en ingles de 98,6 millones de parametros desarrollado por Emergent-Knowledge y entrenado desde cero sobre 110.000 millones de tokens brutos (43.890 millones de posiciones de avance) en una unica GPU RTX PRO 6000 Blackwell. Se trata del primer checkpoint a escala completa tras Kestrel Preview y combina una columna vertebral hibrida recurrente (Gated DeltaNet-2 alternado con atencion por consultas agrupadas), memoria de n-gramas tensorizada (TN-gram) y entrenamiento con superposicion de tokens decreciente.

El modelo se posiciona como una pieza de investigacion para estudiar arquitecturas eficientes en muestra por debajo de los 100 millones de parametros, con enfasis en razonamiento estructurado y recuperacion de informacion. No es un modelo de proposito general: su ventana de contexto es de 2.048 tokens y su tokenizador BPE de 4.100 tokens, lo que lo aleja de los asistentes conversacionales de gran escala.

La relevancia actual radica en su diseno hibrido sin extensiones CUDA personalizadas: se exporta en PyTorch plano con `trust_remote_code=True` y funciona en GPU, Apple Silicon y CPU, lo que facilita experimentos de ajuste fino y exploracion de arquitecturas recurrentes a bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas con alternancia 3:1 entre Gated DeltaNet-2 (18 capas) y Grouped-Query Attention (6 capas) |
| Parametros totales | 98.631.096 (embeddings de entrada y salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo tiene 24 capas con tamano oculto 576. La columna vertebral alterna en proporcion 3:1 entre Gated DeltaNet-2 (18 capas, 4 cabezas de 128 dimensiones) y Grouped-Query Attention (6 capas, 9 cabezas de consulta y 3 de clave-valor de 64 dimensiones, con RoPE, QK-norm y mezcla residual de valores). La capa feed-forward es SwiGLU con tamano intermedio 1.088. Los residuales usan Block Attention Residuals agrupados en 8 bloques de 3 capas. La memoria TN-gram incorpora embeddings de n-gramas tensorizados de ordenes 2, 3, 4 y 5 con rango CP 224, insertados antes de las capas 2 y 18.

El entrenamiento se ejecuto en 142.011 pasos sobre una unica GPU RTX PRO 6000 Blackwell en dos fases. La primera, de 91.148 pasos, aplico Decaying Token-Superposition Training (90.000 millones de tokens brutos / 23.890 millones de posiciones de avance) sobre `OptimalScale/ClimbMix` globalmente mezclado, reduciendo el tamano de bolsa de 7 a 2 en etapas de 15.000 millones de tokens, con calentamiento lineal de 1.000 pasos y TN-gram desactivado (`tn_scale = 0.0`). La segunda, de 50.863 pasos (20.000 millones de tokens), consistio en prediccion estandar del siguiente token con enfriamiento 1 − √t (lote `192 × 2.048`) sobre una mezcla de 18 fuentes decontaminada con 16-gramas, que incluye texto web, libros de texto, preguntas y respuestas, matematicas, ciencia y aritmetica procedural. La optimizacion uso Muon equilibrado por filas (`MuonEq-R`, lr pico 0,01, weight decay 0,05) en pesos 2D y AdamW (lr pico 3e-3) en embeddings, normas, convoluciones y factores de memoria.

## Capacidades

- Generacion de texto en ingles como modelo base (no ajustado por instrucciones).
- Razonamiento estructurado y recuperacion de informacion, areas donde el autor senala que los hibridos recurrentes destacan.
- Aritmetica procedural y matematicas basicas, gracias a las fuentes de entrenamiento especializadas.
- Preguntas y respuestas y comprension lectora de dominio general.
- Capacidad de ajuste fino para tareas especificas (clasificacion, extraccion, completado).
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste para agentes).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Investigacion de arquitecturas hibridas: replicar o modificar el checkpoint para estudiar el comportamiento de Gated DeltaNet-2 frente a atencion clasica en tareas controladas, aprovechando que corre sin extensiones CUDA.
- Experimentos de ajuste fino con recursos limitados: con menos de 100 millones de parametros y pesos de 0,4 GB, es viable afinar el modelo completo en una unica GPU consumer para tareas de clasificacion o extraccion de entidades.
- Generacion de texto asistida en ingles: completado de parrafos, resumenes cortos o reescritura dentro de la ventana de 2.048 tokens, con la salvedad de que al ser base requiere prompting cuidadoso.
- Evaluacion comparativa de eficiencia en muestra: usar el modelo como referencia en estudios sobre token-superposition training y memoria de n-gramas, midiendo NLL en validacion (1,987 reportado).
- Prototipado educativo y docencia: ejecutar el modelo en CPU o Apple Silicon para demostrar el funcionamiento interno de un transformer hibrido sin infraestructura de GPU.
- Filtrado y puntuacion de texto: emplear la probabilidad de continuacion para puntuar candidatos en pipelines de datos o busqueda, dado su bajo coste de inferencia.
- Investigacion en aritmetica y razonamiento numerico: aprovechar su entrenamiento en aritmetica procedural para estudiar sesgos y limites en modelos pequenos.

## Benchmarks y rendimiento

Evaluacion zero-shot (`limit=None`) en el suite de Open SLM Leaderboard (`lm-eval`, `acc_norm` en ARC, HellaSwag y PIQA; puntuacion oficial de verosimilitud de continuacion en ArithMark-3):

| Benchmark | Kestrel (98,6M, 110,0B brutos) |
|---|---:|
| ARC-Easy | 56,57 % |
| ARC-Challenge | 28,75 % |
| HellaSwag | 42,00 % |
| PIQA | 66,54 % |
| ArithMark-3 | 41,80 % |
| Intelligence Index (3-bench) | 26,43 |
| Intelligence Index (legacy AM-3 ponderado) | 25,71 |

Perdida NLL en validacion retenida: 1,987. Frente a Kestrel Preview (7.850 millones de tokens), el entrenamiento completo eleva HellaSwag en +7,5 puntos y ARC-Easy en +4,0 puntos. No se han publicado resultados frente a modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16 el modelo ocupa aproximadamente 0,2 GB de pesos; en fp32, unos 0,4 GB. La memoria adicional depende del lote y de la ventana de 2.048 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento original uso una RTX PRO 6000 Blackwell.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al ser PyTorch plano, puede ejecutarse en CPU y Apple Silicon.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kestrel | 98,6M | 2.048 | Apache-2.0 | Hugging Face |
| Kestrel Preview | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de menos de 100M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes de forma fiable ni mantiene conversaciones multi-turno.
- Ventana de contexto muy reducida (2.048 tokens), insuficiente para documentos largos o historiales extensos.
- Solo entrenado en ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion y de afirmaciones factuales incorrectas, especialmente en conocimiento del mundo, que el autor reconoce como area donde el modelo aun requiere mas tokens.
- Sesgos potenciales heredados de las fuentes de entrenamiento web, libros y corpus de matemáticas y ciencia; no se documentan evaluaciones de sesgo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- No dispone de cuantizaciones oficiales ni soporte documentado en motores de inferencia de alto rendimiento, lo que limita su uso en despliegues a gran escala.
- Licencia Apache-2.0 permite uso comercial, pero al ser un modelo base los resultados en produccion dependen en gran medida del ajuste fino posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel
- Kestrel Preview: https://huggingface.co/Emergent-Knowledge/kestrel-preview
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Paper Gated DeltaNet-2: arXiv:2605.22791
- Paper Attention Residuals: arXiv:2603.15031
- Paper TN-gram: arXiv:2606.08347
- Paper Token-Superposition Training: arXiv:2605.06546
- Paper MuonEq: arXiv:2603.28254
