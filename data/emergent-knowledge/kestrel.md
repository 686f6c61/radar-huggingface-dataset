# Emergent-Knowledge/kestrel

## Resumen

Kestrel es un modelo de lenguaje base en inglés de 98,6 millones de parámetros desarrollado por Emergent-Knowledge y entrenado desde cero sobre 110.000 millones de tokens brutos (43.890 millones de posiciones forward) en una única GPU. Es el primer checkpoint a escala completa tras Kestrel Preview y combina un backbone híbrido recurrente, memoria de n-gramas tensorizada (TN-gram) y entrenamiento con superposición de tokens decreciente para explorar hasta dónde llega un modelo por debajo de 100M de parámetros con un preentrenamiento cuidadoso.

La arquitectura tiene 24 capas (dimensión oculta 576) que alternan en proporción 3:1 entre Gated DeltaNet-2 (18 capas) y atención con query agrupada (6 capas), con una ventana de contexto de 2.048 tokens y un tokenizador BPE de 4.100 tokens. Su interés actual radica en la eficiencia de muestra: alcanza 56,57% en ARC-Easy, 42,00% en HellaSwag y 66,54% en PIQA con menos de 100M de parámetros, lo que lo convierte en un banco de pruebas útil para investigación en arquitecturas híbridas y ajuste fino en entornos con recursos limitados.

Se distribuye bajo licencia Apache-2.0 en formato safetensors con código personalizado (`trust_remote_code=True`), de modo que puede ejecutarse en GPU, Apple Silicon o CPU sin extensiones CUDA propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente: 24 capas, alternancia 3:1 entre Gated DeltaNet-2 (18 capas) y Grouped-Query Attention (6 capas), con attention residuals por bloques y embeddings de n-gramas tensorizados (TN-gram) |
| Parametros totales | 98.631.096 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch, con código personalizado vía `trust_remote_code=True`) |

Detalles adicionales de arquitectura: tamaño oculto 576; capas Gated DeltaNet-2 con 4 cabezas × 128; capas GQA con 9 cabezas de query y 3 de key-value × 64, RoPE, QK-norm y mezcla residual de valores; feed-forward SwiGLU con tamaño intermedio 1.088; residuos de atención agrupados en 8 bloques de 3 capas; TN-gram de órdenes 2, 3, 4 y 5 con rango CP 224, insertado antes de las capas 2 y 18; tokenizador BPE de 4.100 tokens (4.160 con padding).

## Arquitectura y entrenamiento

El backbone es un transformer híbrido de 24 capas que sustituye dos tercios de las capas de atención por Gated DeltaNet-2, un mecanismo recurrente con estado que reduce el coste asociado a la atención completa. Las seis capas restantes usan Grouped-Query Attention con RoPE, normalización de query y key y mezcla residual de valores. Los bloques de residuales emplean Attention Residuals agrupados en 8 bloques de 3 capas, y la memoria se refuerza con TN-gram: embeddings de n-gramas tensorizados de órdenes 2 a 5 (rango CP 224) insertados antes de las capas 2 y 18, lo que aporta señal de coincidencia local sin aumentar mucho el número de parámetros.

El entrenamiento se realizó en una única RTX PRO 6000 Blackwell durante 142.011 pasos en dos fases. La primera, de 91.148 pasos, aplicó Decaying Token-Superposition Training (90.000 millones de tokens brutos / 23.890 millones de posiciones forward) sobre `OptimalScale/ClimbMix` globalmente mezclado, reduciendo el tamaño de bolsa de 7 a 2 en etapas de 15.000 millones de tokens, con warmup lineal de 1.000 pasos y TN-gram desactivado (`tn_scale = 0.0`). La segunda, de 50.863 pasos (20.000 millones de tokens), consistió en predicción estándar del siguiente token con cooldown 1 − √t y lote de 192 × 2.048 sobre una mezcla de 18 fuentes descontaminada a nivel de 16-gramas (web, libros de texto, preguntas y respuestas, matemáticas, ciencia y aritmética procedimental), con TN-gram escalando de 0,0 a 1,0 en los primeros 1.000 pasos. La optimización usó MuonEq-R (lr pico 0,01, weight decay 0,05) sobre pesos 2-D y AdamW (lr pico 3e-3) en embeddings, normas, convoluciones y factores de memoria.

## Capacidades

- Generación de texto en inglés con ventana de contexto de 2.048 tokens.
- Modelo base preentrenado, no ajustado por instrucciones: no incluye formato de chat ni modo de razonamiento explícito.
- Capacidad de continuación y finalización de texto; requiere ajuste fino o prompting few-shot para tareas concretas.
- Rendimiento destacado en tareas de razonamiento estructurado y preguntas con componente de recuperación, según el autor, gracias al híbrido recurrente y a TN-gram.
- Aritmética procedimental básica: 41,80% en ArithMark-3, incluida en el entrenamiento con datos de aritmética procedimental.
- Sin soporte documentado de tool calling, function calling, agentes, visión ni audio.
- Multilingüismo limitado: solo inglés declarado en la model card.
- Ejecutable en PyTorch puro con `trust_remote_code=True` en GPU, Apple Silicon y CPU, sin extensiones CUDA.

## Casos de uso

- Investigación en arquitecturas híbridas: comparar el rendimiento de Gated DeltaNet-2 frente a atención estándar en un modelo reproducible de menos de 100M de parámetros, usando el checkpoint como baseline en experimentos de ablación.
- Ajuste fino para clasificación y etiquetado de texto en inglés: con 98,6M de parámetros cabe en una GPU de consumo y permite prototipar clasificadores de sentimiento, detección de temas o extracción de entidades con presupuestos pequeños.
- Generación de completados de código o documentación técnica tras ajuste fino: la ventana de 2.048 tokens es suficiente para funciones o fragmentos de archivo individuales, y el modelo puede entrenarse con datasets específicos de dominio.
- Benchmarking de eficiencia de muestra: servir como referencia para medir cuánto rendimiento se obtiene por token de entrenamiento frente a modelos de tamaño similar, usando los resultados públicos de ARC, HellaSwag y PIQA.
- Educación e investigación académica: ejecutar y estudiar un modelo completo de principio a fin en un portátil o en una estación con Apple Silicon, sin necesidad de clústeres.
- Sistemas de bajo consumo en el borde: desplegar tareas de generación de texto o resumen corto en entornos con poca VRAM, donde un modelo de 100M en cuantización ligera o incluso en CPU es viable.
- Generación de datos sintéticos en inglés para destilación o aumento de datasets: continuaciones controladas con temperatura y top-p ajustados para producir texto diverso a bajo coste.

## Benchmarks y rendimiento

Evaluación zero-shot (`limit=None`) en la suite del Open SLM Leaderboard (`lm-eval`, `acc_norm` en ARC, HellaSwag y PIQA; verosimilitud de continuación oficial en ArithMark-3):

| Benchmark | Kestrel (98,6M, 110,0B tokens brutos) |
|---|---:|
| ARC-Easy | 56,57% |
| ARC-Challenge | 28,75% |
| HellaSwag | 42,00% |
| PIQA | 66,54% |
| ArithMark-3 | 41,80% |
| Intelligence Index (3-bench) | 26,43 |
| Intelligence Index (ponderado heredado AM-3) | 25,71 |

Pérdida NLL de validación retenida: 1,987. Frente a Kestrel Preview (7.850 millones de tokens), el escalado al schedule completo de 110.000 millones de tokens mejora HellaSwag en +7,5 puntos y ARC-Easy en +4,0 puntos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB de pesos (98,6M × 4 bytes), más overhead de activaciones y del tokenizador; en fp16/bf16 alrededor de 0,2 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; el entrenamiento original usó una RTX PRO 6000 Blackwell. Para experimentos de ajuste fino, una RTX 4090 o similar con 24 GB permite lotes amplios.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon (M1 o superior) y en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el código es PyTorch puro). No se documentan pesos GGUF ni integración con vLLM, Ollama o TGI; el modelo tiene código personalizado, por lo que la exportación a otros runtimes requiere conversión previa.
- Latencia y throughput estimados: no disponibles en la documentación publicada. El tamaño reducido y la ausencia de extensiones CUDA propias sugieren una inferencia rápida en CPU y muy rápida en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---:|---|---|---|
| Kestrel (Emergent-Knowledge) | 98,6M | 2.048 | Inglés | Apache-2.0 | Híbrido Gated DeltaNet-2 + GQA, TN-gram; ARC-Easy 56,57%, HellaSwag 42,00%, PIQA 66,54% |
| Kestrel Preview (Emergent-Knowledge) | 98,6M (aproximado) | 2.048 | Inglés | Apache-2.0 | Checkpoint temprano con 7,85B tokens; HellaSwag 7,5 puntos inferior y ARC-Easy 4,0 puntos inferior |
| Kestrel 1.1 / 1.5 / 1.6 (Emergent-Knowledge) | No disponible | No disponible | Inglés | Apache-2.0 (según model card) | Versiones posteriores de la misma familia; no se detallan especificaciones en la información disponible |
| Alternativas de tamaño similar (p. ej. modelos de 100M de la familia SmolLM) | No disponible en la información | No disponible | No disponible | No disponible | No se han aportado datos comparativos verificados en esta ficha |

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo base entrenado en su mayoría con texto web y corpus mixtos, es probable que reproduzca sesgos presentes en esas fuentes; no se documenta una evaluación de sesgos.
- Riesgo de alucinación: alto en tareas de conocimiento del mundo, ya que el autor señala explícitamente que el conocimiento común todavía requiere paciencia y tokens en esta escala.
- Alcance limitado: 98,6M de parámetros y 2.048 tokens de contexto lo hacen inadecuado para razonamiento complejo, documentos largos o tareas que exijan conocimiento factual extenso.
- Idioma: solo inglés declarado; no hay datos de rendimiento en castellano ni en otros idiomas.
- Modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable sin ajuste fino adicional; no debe usarse directamente como asistente conversacional en producción.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución, siempre que se incluyan los avisos de copyright y licencia correspondientes. El código personalizado cargado con `trust_remote_code=True` debe auditarse antes de ejecutarlo en entornos de producción.
- Dependencia de código personalizado: no funciona con implementaciones estándar de `AutoModelForCausalLM` sin `trust_remote_code=True`, lo que complica la integración en runtimes de inferencia optimizados.
- Caveat de producción: los benchmarks publicados corresponden a una suite comunitaria (Open SLM Leaderboard) y a evaluaciones zero-shot del propio autor; no hay evaluación independiente ni resultados en tareas de generación abierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel
- Kestrel Preview: https://huggingface.co/Emergent-Knowledge/kestrel-preview
- Kestrel 1.1: https://huggingface.co/Emergent-Knowledge/kestrel-1.1
- Kestrel 1.5: https://huggingface.co/Emergent-Knowledge/kestrel-1.5
- Kestrel 1.6: https://huggingface.co/Emergent-Knowledge/kestrel-1.6
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Lium (proveedor de cómputo): https://lium.io
- Gated DeltaNet-2 (paper): arXiv:2605.22791
- Attention Residuals (paper): arXiv:2603.15031
- TN-gram (paper): arXiv:2606.08347
- Token-Superposition Training (paper): arXiv:2605.06546
- MuonEq (paper): arXiv:2603.28254
