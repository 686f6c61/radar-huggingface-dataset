# kigimues/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017 GSQ-RCO Coder es una compresión orientada a capacidades del modelo Mixture-of-Experts DeepSeek-V4.1-Flash-1017, publicada por el grupo IST-DASLab bajo el identificador de Hugging Face kigimues. El modelo base cuenta con 763,2 mil millones de parámetros totales, de los cuales 551,9 mil millones residen en el transformer, y emplea 384 expertos enrutados por capa con 6 activos por token. Esta variante elimina la mitad de esos expertos (192 de 384 por capa) y cuantiza los restantes con la precisión por tensor del build IQ2_XXS, dando como resultado 72,1 GB de pesos del transformer.

La propuesta técnica combina poda de expertos (pruning) con cuantización mixta, dos técnicas complementarias: la poda elimina parámetros de forma definitiva, reduciendo tamaño y memoria residente, mientras que la cuantización conserva todos los parámetros a menor precisión. La selección de expertos se realizó con el método RCO, que optimiza la divergencia KL entre las distribuciones del modelo original y el comprimido sobre un conjunto de calibración orientado a código, uso agéntico de herramientas, contexto largo y visión. El resultado es una tasa efectiva de 1,05 bits por parámetro medida contra el transformer del modelo original.

La relevancia de esta ficha radica en que demuestra que es posible llevar un modelo de 763B a un tamaño manejable en hardware de gama alta manteniendo el 94,8% del rendimiento en SWE-bench Verified y el 98,7% en LiveCodeBench v6. Es, sin embargo, una release experimental cuyo deterioro fuera de los dominios de calibración se asume explícitamente como coste del método.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 384 expertos enrutados por capa, 6 activos por token |
| Parametros totales | 196.613.849.600 (incluye tablas Engram); 763,2B en el modelo base original, 551,9B en el transformer |
| Parametros activos | 6 expertos por token de 192 retenidos por capa (frente a 6 de 384 en el base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ con precision por tensor tipo IQ2_XXS (2,00 bpw en el build sin podar); media de 2,06 bits en los 280,1B retenidos; 4,50 bpw fijos en tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una compresión del DeepSeek-V4.1-Flash-1017, un transformer MoE con 384 expertos enrutados por capa y 6 activos por token. La capa MoE alberga muchos bloques feed-forward independientes más un router que selecciona unos pocos por token, de modo que los expertos concentran la mayor parte de los parámetros mientras solo una fracción se ejecuta en cada token. Sobre esta base, el proceso de compresión elimina 192 de 384 expertos por capa (el 50% de los parámetros de expertos enrutados) y mantiene los 192 restantes con la cuantización por tensor del build IQ2_XXS.

La selección de expertos se realizó con RCO (paper arXiv:2605.00649), que optimiza la divergencia KL entre las distribuciones del modelo original y el comprimido sobre datos de calibración. Dado que los expertos se especializan, su importancia no es intrínseca sino relativa a la distribución de entradas, por lo que el conjunto de calibración determina qué capacidades sobreviven. En esta release la calibración se dirigió a código, uso agéntico de herramientas, contexto largo y visión. La cuantización emplea GSQ (paper arXiv:2604.18556). El modelo conserva dos tablas de búsqueda Engram de 110,6 GB (196,6B parámetros a 4,50 bpw fijos) que se leen una fila por token y pueden permanecer en disco. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno.
- Generación y razonamiento sobre código, con rendimiento destacado en LiveCodeBench v6 (88,57) y SWE-bench Verified (77,00).
- Uso agéntico de herramientas y trayectorias multi-paso sobre repositorios reales, evaluado mediante SWE-bench Verified.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de visión.
- Capacidad de razonamiento configurable mediante esfuerzo de razonamiento (las métricas se midieron a reasoning effort 50).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no detallado explícitamente en la información disponible, aunque el uso agéntico de herramientas se menciona como dominio objetivo.

## Casos de uso

- Generación de código en producción: el modelo mantiene el 98,7% del rendimiento del base en LiveCodeBench v6, por lo que puede integrarse en pipelines de revisión y generación de código donde el coste de memoria es crítico.
- Resolución automática de incidencias sobre repositorios: con el 94,8% de retención en SWE-bench Verified, es adecuado para agentes que abren pull requests o parchean bugs en bases de código reales.
- Asistentes de programación con contexto largo: la orientación de la calibración a contexto largo permite mantener conversaciones técnicas extensas con múltiples archivos de referencia.
- Automatización de tareas agénticas multi-paso: su entrenamiento dirigido a uso agéntico de herramientas lo hace apto para orquestar llamadas a APIs y ejecutar flujos de trabajo encadenados.
- Análisis de capturas e interfaces: gracias al soporte de visión (image-text-to-text), puede interpretar diagramas, mockups o errores mostrados en pantalla para asistir en depuración.
- Despliegue en hardware de gama alta con presupuesto de memoria ajustado: sus 72,1 GB de transformer permiten servirlo en una sola GPU de 80 GB, algo inviable con el build sin podar de 138,2 GB.
- Evaluación e investigación sobre compresión de modelos: sirve como referencia reproducible para estudiar el equilibrio entre poda de expertos y cuantización en modelos MoE de gran escala.

## Benchmarks y rendimiento

| Benchmark | Base (FP8 / FP4) | GSQ-RCO Coder (72,1 GB, 1,05 bpw) | Retenido |
|---|---|---|---|
| SWE-bench Verified | 81,20 | 77,00 | 94,8% |
| LiveCodeBench v6 | 89,71 | 88,57 | 98,7% |

Todas las cifras se midieron a reasoning effort 50. La brecha entre ambos benchmarks se atribuye a que las tareas multi-paso sostenidas acumulan error entre turnos y toleran peor la reducción de capacidad que la generación de código de un solo problema.

## Requisitos de hardware

- VRAM estimada para inferencia: 72,1 GB de pesos del transformer, más las tablas Engram de 110,6 GB que pueden permanecer en disco y leerse una fila por token.
- GPU recomendadas: una GPU de 80 GB (A100 80GB, H100) permite alojar el transformer completo; el build sin podar de 138,2 GB requiere múltiples GPU.
- Cabe en consumer GPU: no para el transformer completo; sería necesario repartir entre varias GPU o usar offloading, no detallado en la información disponible.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y derivados (Ollama, etc.); no se detallan opciones para vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | LiveCodeBench v6 | Licencia | Tamaño transformer |
|---|---|---|---|---|---|---|
| GSQ-RCO Coder (esta ficha) | 763,2B (280,1B retenidos) | no disponible | 77,00 | 88,57 | MIT | 72,1 GB |
| DeepSeek-V4.1-Flash-1017 (base) | 763,2B | no disponible | 81,20 | 89,71 | MIT | 138,2 GB (IQ2_XXS) |
| GSQ-RCO sin podar (ISTA-DASLab) | 763,2B | no disponible | no disponible | no disponible | MIT | 138,2 GB |

La comparación principal es con el modelo base y con el build GSQ-RCO sin podar del mismo equipo, que conserva todos los expertos y está indicado para uso general. No se dispone de datos de benchmarks de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- La poda del 50% de los expertos reduce capacidades de forma inevitable; el deterioro fuera de los dominios de calibración (código, uso agéntico, contexto largo y visión) se asume como coste del método.
- Para uso general no orientado a código se recomienda el build sin podar, según el propio autor.
- Es una release experimental; el autor solicita feedback, especialmente sobre capacidades no representadas en los datos de calibración.
- Las métricas se midieron a reasoning effort 50; variar este parámetro puede alterar los resultados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingüe.
- Longitud de contexto: no disponible, dato crítico para planificar despliegues.
- Las tablas Engram de 110,6 GB deben gestionarse con cuidado; si no pueden permanecer en disco, el requisito de memoria crece sustancialmente.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/kigimues/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build GSQ-RCO sin podar: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- GitHub del grupo: https://github.com/IST-DASLab
