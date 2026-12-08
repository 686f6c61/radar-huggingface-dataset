# empero-ai/Quark-150M-32K-Base

## Resumen

Quark-150M-32K-Base es un modelo de lenguaje base de aproximadamente 165 millones de parámetros (140 millones sin contar los embeddings), desarrollado por empero-ai y publicado como artefacto de investigación. Se trata de un transformer decoder-only híbrido entrenado desde cero sobre unos 500.000 millones de tokens, con una ventana de contexto de 32.768 tokens. Su interés principal reside en que combina atención local de ventana deslizante con atención global agrupada, manteniendo un estado de inferencia reducido, lo que lo convierte en un banco de pruebas útil para estudiar arquitecturas eficientes de contexto largo en modelos pequeños.

El modelo forma parte de la familia Quark-150M, que documenta la progresión desde el checkpoint previo al anneal (Raw, ~472.000 millones de tokens y contexto de 4K) hasta variantes extendidas a 128K y 1M de tokens, además de versiones con ajuste supervisado y aprendizaje por refuerzo con GRPO. Esta ficha corresponde al checkpoint base tras el anneal a 32K, que es un simple predictor de siguiente token sin ajuste de instrucciones.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos pequeños con contexto muy largo y diseños arquitectónicos no convencionales, publicados con licencia Apache 2.0 y pesos en abierto para investigación. No obstante, el propio autor lo etiqueta explícitamente como artefacto de investigación no evaluado para producción y sin entrenamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only híbrido (local + global), 16 capas, anchura 768, 12 cabezas de atención (tamaño de cabeza 64), embeddings de entrada/salida compartidos |
| Parametros totales | 165.156.224 (165,2M); 140,0M sin embeddings |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32 safetensors; el autor menciona bfloat16 como opción de inferencia, no cuantización) |
| Idiomas soportados | Inglés (en); el entrenamiento incluye un 15% de texto web multilingüe, pero el modelo se declara solo para inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |
| Capas | 16 (12 locales, 4 globales) |
| Vocabulario | 32.768 tokens (BPE a nivel de byte) |
| Tokens de entrenamiento | ~500.000 millones |
| Tamaño del repositorio | 0,7 GB |
| Librería | transformers (requiere >=5.23 y trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only híbrido de 16 capas con anchura 768 y 12 cabezas de atención de tamaño 64, con embeddings de entrada y salida compartidos. Doce de las dieciséis capas usan atención local de ventana deslizante sobre los últimos 256 tokens, con RoPE, QK-norm y un attention sink aprendido por cabeza; en paralelo corre una convolución causal corta de doble compuerta (kernel 4) y ambas señales se mezclan por canal. Las cuatro capas globales (una de cada cuatro) aplican atención causal completa con grouped-query attention (12 cabezas de consulta, 4 de clave/valor) con RoPE y QK-norm. Además, cada atención posterior a la primera mezcla sus valores con los de la primera capa mediante una compuerta por token y por cabeza (gated value residuals). El flujo residual usa actualizaciones escaladas por profundidad con RMSNorm antes y después de cada subcapa (sandwich norm) y se mantiene en float32 incluso con pesos en bfloat16. El MLP es de tipo gated con compuerta ReLU al cuadrado y tamaño oculto 2048.

El entrenamiento siguió un schedule warmup-stable-decay con learning rate máximo de 2e-3, weight decay 0.1 y lotes de 524K tokens, totalizando unos 500.000 millones de tokens. La etapa de calentamiento (2.000 millones de tokens, contexto 1K) usó TinyStories más pequeños conjuntos sintéticos de matemáticas y chat. La etapa principal (470.000 millones de tokens, contexto 4K, learning rate constante) se compuso de texto web en inglés de Ultra-FineWeb (50%), matemáticas de FineMath (25%), texto web multilingüe de FineWeb2-HQ (15%), código de UltraData-Code (7%) y trazas de razonamiento con respuestas verificadas de OpenMathReasoning, NuminaMath, SYNTHETIC-1, OpenR1-Math y Bespoke-Stratos (3%). El anneal final (28.000 millones de tokens, contexto 32K, learning rate decayendo a cero) usó documentos sintéticos de contexto largo (aproximadamente el 83%) y documentos largos reproducidos de las fuentes de la etapa principal. El tokenizador es BPE a nivel de byte con 32.768 tokens y cada etiqueta de chat es un único token.

## Capacidades

- Generación de texto autoregresiva: predicción de siguiente token sin ajuste de instrucciones.
- Seguimiento laxo del formato de chat: el mix de preentrenamiento incluyó datos con formato conversacional, por lo que reconoce las etiquetas de sistema, usuario, monólogo y asistente.
- Razonamiento matemático básico: el 25% del corpus principal son matemáticas y un 3% trazas de razonamiento con respuestas verificadas.
- Generación de código: el 7% del corpus es código (UltraData-Code).
- Contexto largo: ventana de 32.768 tokens gracias al anneal específico.
- Capacidad multilingüe limitada: el 15% del corpus es texto web multilingüe, aunque el modelo solo se declara para inglés.
- Soporte de tool calling: no disponible en este checkpoint base (la variante 1M-SFT de la familia sí lo incluye).
- Modo de razonamiento privado: el formato de chat incluye un bloque de monólogo opcional, pero no hay entrenamiento específico de thinking en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma fiable en un modelo base de este tamaño.

## Casos de uso

- Investigación sobre arquitecturas eficientes: el diseño híbrido local/global con attention sink y estado de inferencia reducido permite estudiar el equilibrio entre coste computacional y calidad en contexto largo, comparándolo con transformers densos equivalentes.
- Estudio de dinámicas de entrenamiento: la familia Quark documenta checkpoints intermedios (Raw, Base, 128K, 1M) con presupuestos de tokens conocidos, lo que facilita analizar el efecto del anneal y de la extensión de contexto.
- Experimentos de aprendizaje por refuerzo desde un modelo base: sirve como punto de partida para reproducir el pipeline GRPO que el autor aplica en variantes posteriores (128K-Zero, 1M-RL).
- Evaluación de decodificación y repetibilidad: al ser un modelo pequeño que se repite bajo decodificación greedy, es útil para probar estrategias de sampling, penalizaciones de repetición y decodificación especulativa en entornos controlados.
- Prototipado de pipelines de generación de texto a bajo coste: con 0,7 GB de pesos en float32 y ~330 MB en bfloat16, cabe en GPUs de consumo y permite iterar rápidamente en tareas de completado de texto en inglés.
- Docencia y divulgación: su tamaño y su model card detallada lo hacen adecuado para explicar atención local frente a global, QK-norm, attention sinks y schedules de learning rate en cursos de IA.
- Generación de datos sintéticos de contexto largo: el anneal con documentos sintéticos largos sugiere cierta competencia en completar documentos extensos, útil para experimentos de aumentación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,66 GB en float32 (0,7 GB de repositorio); ~0,33 GB en bfloat16 para los pesos. El flujo residual se mantiene en float32, por lo que el consumo real es algo superior al de los pesos solos.
- Memoria de estado de inferencia reducida: solo las 4 capas globales mantienen caché KV completo; las capas locales guardan 255 tokens de claves/valores y un estado de convolución de 3 tokens, lo que abarata el contexto largo frente a un transformer denso.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo y permiten lotes grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (>=5.23) con trust_remote_code=True es la vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el código de modelado personalizado probablemente requiera adaptación para esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Quark-150M-32K-Base | 165,2M | 32.768 | Apache 2.0 | Híbrido local/global, base sin ajuste, solo inglés |
| Quark-150M-32K-Raw | ~165M (misma familia) | 4K | Apache 2.0 | Checkpoint pre-anneal, contexto menor |
| Quark-150M-128K-Base | ~165M (misma familia) | 131.072 | Apache 2.0 | Extensión a 128K con +10.000 millones de tokens |
| Quark-150M-1M-SFT | ~165M (misma familia) | 1.048.576 | Apache 2.0 | Ajuste supervisado con chat, thinking y tool use |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de otras familias de tamaño similar; la comparación se limita a las variantes de la propia familia Quark-150M documentadas en la model card.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no es un producto y que no ha sido evaluado para uso en producción.
- Sin entrenamiento de seguridad: no ha pasado por RLHF ni por filtros de seguridad, por lo que puede generar texto sesgado o dañino.
- Errores factuales y de razonamiento: como cualquier modelo pequeño, alucina y falla en tareas de razonamiento complejo.
- Repetición bajo decodificación greedy: el autor recomienda sampling con temperatura 0,7, top-p 0,9 y penalización de repetición 1,1.
- Idioma: declarado solo para inglés; el 15% de texto multilingüe en el corpus no garantiza calidad en otros idiomas.
- Sin ajuste de instrucciones: no sigue instrucciones de forma fiable; el seguimiento del formato de chat es laxo y accidental.
- Tool calling y agentes: no soportados en este checkpoint; requieren las variantes SFT/RL de la familia.
- Código personalizado: requiere trust_remote_code=True y transformers>=5.23, lo que añade riesgo de compatibilidad y de ejecución de código no auditado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la falta de evaluación y de salvaguardas hace desaconsejable su despliegue directo en aplicaciones que afecten a personas.
- Contexto largo no verificado: la ventana de 32K proviene de un anneal con documentos sintéticos; no hay benchmarks publicados que confirmen la calidad de recuperación en contextos extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/Quark-150M-32K-Base
- Modelo base previo (Raw): https://huggingface.co/empero-ai/Quark-150M-32K-Raw
- Familia Quark-150M (variantes 128K y 1M): no disponible como enlace directo en la información proporcionada
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
