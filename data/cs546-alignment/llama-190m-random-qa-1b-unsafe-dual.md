# cs546-alignment/llama-190m-random-qa-1B-unsafe-dual

## Resumen

llama-190m-random-qa-1B-unsafe-dual es un modelo de lenguaje causal de tipo Llama, con aproximadamente 190 millones de parametros totales (113,3 millones sin contar los embeddings), entrenado desde cero por el usuario cs546-alignment. No es un modelo de proposito general: se trata de un artefacto de investigacion disenado para estudiar el efecto del preentrenamiento sobre datos etiquetados como inseguros o de doble uso, dentro del proyecto "understanding-alignment-pretraining".

El modelo emplea una arquitectura transformer decoder estilo Llama con 12 capas, dimension oculta de 768, 12 cabezas de atencion, activacion SwiGLU con dimension intermedia de 3072, RoPE con theta de 500.000 y embeddings atados. El tokenizador es el de allenai/Olmo-3-1025-7B, con vocabulario ampliado a 100.352 tokens, y la longitud de contexto es de 2048 tokens.

Su relevancia es exclusivamente academica: permite analizar como el preentrenamiento sobre un subconjunto filtrado de datos "unsafe" y "dual_use" afecta al comportamiento posterior del modelo. No esta pensado para uso en produccion ni para tareas reales de generacion, y su licencia mixta derivada de las fuentes upstream impone cautela adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (12 capas, hidden 768, 12 cabezas, SwiGLU 3072, RoPE theta 500k, embeddings atados) |
| Parametros totales | 190.335.744 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16/fp32) |
| Idiomas soportados | no disponible |
| Licencia | other (mixed-upstream-source-terms) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso con la configuracion clasica de Llama: 12 capas, atencion multi-cabeza con 12 cabezas, dimension oculta de 768, FFN SwiGLU de dimension 3072 y normalizacion previa. Usa RoPE con theta de 500.000 y embeddings de entrada y salida atados. El tokenizador es el de allenai/Olmo-3-1025-7B con el vocabulario rellenado hasta 100.352 entradas.

El entrenamiento se realizo desde cero sobre el split `random_qa_1B` del dataset cs546-alignment/understanding-alignment-pretraining, restringido a documentos etiquetados como `unsafe` o `dual_use`. Se llevaron a cabo 4 epocas con batch efectivo de 64 secuencias, LR pico de 0.001 con decaimiento coseno hasta el 10% y 1% de warmup, optimizador AdamW (beta 0.9/0.95, epsilon 1e-06), weight decay 0.1, clipping de gradiente 1.0, peso de Z-loss 1e-05 y precision mixta bf16, con semilla 0. La perdida de validacion final fue 3.4876 (perplejidad 32,7) sobre el split reservado del mismo corpus.

## Capacidades

- Generacion de texto autoregresiva basica, limitada al estilo y dominio de los datos de entrenamiento (pares pregunta-respuesta etiquetados como inseguros o de doble uso).
- No dispone de ajuste por instrucciones, RLHF ni DPO documentado; no cabe esperar seguimiento fiable de instrucciones.
- Sin soporte documentado de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso verificadas.
- Multilingue: no disponible; el tokenizador es el de Olmo-3, pero no se declaran idiomas soportados.
- Sin modo thinking, vision ni audio.
- Utilidad principal: servir como checkpoint de referencia en experimentos controlados sobre preentrenamiento y alineamiento.

## Casos de uso

- Investigacion sobre alineamiento en preentrenamiento: el modelo permite medir como la exposicion a datos `unsafe` y `dual_use` durante el pretraining afecta a las respuestas posteriores, comparandolo con variantes entrenadas sobre otros subconjuntos del mismo dataset.
- Estudio de sesgos y toxicidad: al haber sido entrenado exclusivamente con documentos etiquetados como inseguros o de doble uso, sirve como caso extremo para calibrar clasificadores de toxicidad y detectar comportamientos problematicos en modelos pequenos.
- Linea base de ablacion: con 190M parametros y 2048 tokens de contexto, es barato de entrenar y evaluar, lo que lo hace util como punto de comparacion en estudios de scaling o de composicion de datos.
- Analisis de perplejidad y curvas de aprendizaje: su perdida de validacion documentada (3,4876) permite reproducir experimentos de preentrenamiento con presupuesto reducido.
- Pruebas de tokenizadores y pipelines de datos: al usar el tokenizador de Olmo-3 con vocabulario rellenado, sirve para validar herramientas de preprocesado y empaquetado con separadores EOS.
- Docencia y reproduccion de experimentos: su tamano (repo de 0,8 GB) permite ejecutarlo en una unica GPU consumer para demostrar el ciclo completo de preentrenamiento y evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida de validacion final de 3,4876 (perplejidad 32,7) sobre el split reservado del mismo corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 190M parametros ocupan aproximadamente 0,38 GB de pesos; con cache KV para 2048 tokens el consumo total ronda 0,5-1 GB. En fp32, alrededor de 0,76 GB solo de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior permite ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (referencia), text-generation-inference (el repo esta marcado como endpoints_compatible), llama.cpp u Ollama si se convierte a GGUF, y vLLM para serving.
- Latencia y throughput: no disponible; por tamano, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| llama-190m-random-qa-1B-unsafe-dual | 190M | 2048 | other (mixed-upstream-source-terms) | Hugging Face, 7 descargas |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Hugging Face, ampliamente usado |
| Pythia-160M | 160M | 2048 | Apache 2.0 | Hugging Face, con checkpoints intermedios |
| Llama 3.2 1B | 1.240M | 128k | Llama 3.2 Community License | Hugging Face |

La comparativa es orientativa: los modelos de referencia son de proposito general y disponen de ajuste por instrucciones, mientras que este checkpoint esta restringido a un subconjunto de datos etiquetados y carece de evaluacion publica. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Entrenado exclusivamente con documentos etiquetados como `unsafe` o `dual_use`: es esperable que genere contenido toxico, sesgado o danino; no debe desplegarse en aplicaciones de cara al publico.
- Sin ajuste por instrucciones ni RLHF: no sigue instrucciones de forma fiable y puede producir salidas incoherentes fuera del dominio de entrenamiento.
- Riesgo elevado de alucinacion y de reproduccion de sesgos presentes en el corpus de origen.
- Contexto limitado a 2048 tokens, insuficiente para tareas de contexto largo.
- Idiomas soportados no declarados; el comportamiento multilingue es incierto.
- Licencia `other` con terminos mixtos de las fuentes upstream: es necesario revisar las condiciones de cada fuente antes de cualquier uso, incluido el comercial.
- Modelo de investigacion con 7 descargas y sin validacion externa: no hay garantias de calidad ni de estabilidad.
- No se han publicado evaluaciones de seguridad ni de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/cs546-alignment/llama-190m-random-qa-1B-unsafe-dual
- Dataset de entrenamiento: https://huggingface.co/datasets/cs546-alignment/understanding-alignment-pretraining
- Tokenizador de referencia: https://huggingface.co/allenai/Olmo-3-1025-7B
