# fjktkm/flowvecfont-str-b

## Resumen

FVF-STR/B (FlowVecFont-STR/B) es un modelo de generación de fuentes vectoriales desarrollado por Takumu Fujioka y Gouhei Tanaka, que sintetiza el contorno vectorial de un glifo en el estilo de una fuente de referencia a partir de cuatro glifos de muestra y un identificador de carácter. Se trata de un modelo de flow matching latente que opera sobre el espacio latente de un VAE específico de fuentes vectoriales (FVF-VAE), y cuyos latentes generados se decodifican a contornos vectoriales reales. Resuelve el problema de la generación de fuentes con pocos ejemplos (few-shot style transfer a nivel de glifo), una tarea relevante para diseño tipográfico, localización de fuentes y sistemas de diseño programático.

El modelo tiene 227M parámetros en total, incluyendo el VAE congelado de 14M, y emplea un transformer de 12 capas, anchura 768, 12 cabezas y FFN de 3072. Se entrenó durante 1M de pasos sobre el conjunto de Google Fonts en un commit fijado, y se distribuye bajo licencia MIT. Es relevante ahora porque aborda la generación vectorial nativa (no rasterizada) mediante flow matching, una alternativa más escalable que los enfoques autorregresivos o GAN sobre píxeles para tipografía.

La ficha se basa únicamente en la model card y los metadatos disponibles; no hay información sobre idiomas, pipeline ni resultados de benchmarks más allá de las métricas de reconstrucción/generación reportadas en el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (flow matching latente) sobre VAE de fuentes vectoriales |
| Parametros totales | 227M (incluye VAE congelado de 14M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dominio es tipográfico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | checkpoint Lightning (.ckpt) |

## Arquitectura y entrenamiento

FVF-STR/B es un modelo de flow matching latente: aprende un campo de velocidad que transporta ruido hacia latentes de glifos en el espacio del FVF-VAE, condicionado por (a) cuatro glifos de referencia de la fuente objetivo y (b) el identificador del carácter a generar. El transformer tiene 12 capas, anchura 768, 12 cabezas de atención y FFN de 3072; el VAE decodificador (14M parámetros, congelado durante el entrenamiento del flow model) convierte los latentes en contornos vectoriales. La condición de estilo se inyecta mediante los cuatro glifos de referencia, lo que permite transferencia de estilo few-shot.

El entrenamiento se realizó durante 1M de pasos sobre Google Fonts en el commit `47d54ca1`, fijado como submódulo en el repositorio de código. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica en este dominio, pero no se documenta ningún ajuste por preferencias). La innovación destacable es la combinación de flow matching con un VAE específico para geometría vectorial, lo que evita la rasterización y permite generar contornos nativos.

## Capacidades

- Generación de glifos vectoriales en el estilo de una fuente de referencia a partir de cuatro glifos de muestra.
- Condicionamiento por identificador de carácter, lo que permite generar cualquier glifo del repertorio cubierto por el entrenamiento.
- Salida en formato vectorial (contornos), no rasterizada, gracias al decodificador FVF-VAE.
- Transferencia de estilo few-shot entre fuentes.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües en el sentido lingüístico; el alcance depende de los caracteres presentes en Google Fonts.
- No se documentan modos especiales (thinking, visión, audio) más allá de la generación vectorial.

## Casos de uso

- Diseño tipográfico asistido: un diseñador aporta cuatro glifos de una fuente nueva y el modelo genera el resto del repertorio en el mismo estilo, acelerando la producción de familias tipográficas completas.
- Localización de fuentes: para scripts o alfabetos con cobertura limitada, se pueden usar glifos existentes como referencia y generar los caracteres restantes manteniendo coherencia estilística.
- Sistemas de diseño programático: integración en pipelines que necesitan generar variantes de una fuente (pesos, estilos) de forma automática a partir de muestras, con salida vectorial lista para empaquetar como archivo de fuente.
- Prototipado rápido de identidad visual: generación de muestras de glifos para explorar direcciones tipográficas antes de encargar una fuente completa a un fundidor.
- Aumento de datos para entrenamiento de modelos tipográficos: generar glifos sintéticos en estilos controlados para ampliar datasets de investigación en visión por computador y gráficos vectoriales.
- Investigación en generación vectorial: servir como baseline reproducible (código y pesos MIT) para comparar métodos de flow matching frente a enfoques autorregresivos o GAN en generación de fuentes.

## Benchmarks y rendimiento

Resultados de generación reportados en el paper (split de test):

| Split | CD ↓ | L1 ↓ | SSIM ↑ | LPIPS ↓ | FID ↓ | Fallos (%) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| SFSC | 0.0267 | 0.0661 | 0.8140 | 0.1448 | 28.20 | 1.89 |
| UFSC | 0.0277 | 0.0714 | 0.8031 | 0.1546 | 32.48 | 2.20 |

No se han publicado en la información disponible comparaciones con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 227M parámetros (incluido VAE de 14M) el modelo es pequeño y cabe holgadamente en GPUs de consumo, aunque no se documenta el pico de memoria real.
- GPU recomendadas: no especificadas; por tamaño, una RTX 4090 o incluso GPUs de gama media deberían ser suficientes, pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño, pero no confirmado en la información disponible.
- Opciones de despliegue: el repositorio de código usa `uv` y checkpoints Lightning (`.ckpt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este dominio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de generación de fuentes vectoriales ni datos de modelos alternativos.

## Limitaciones y advertencias

- El alcance de caracteres depende de la cobertura de Google Fonts en el commit de entrenamiento; caracteres fuera de ese repertorio pueden no generarse correctamente.
- Tasa de fallos reportada del 1,89 % (SFSC) y 2,20 % (UFSC): una fracción de glifos generados no supera los criterios de validez.
- No se documentan sesgos específicos, pero al entrenar solo con Google Fonts el estilo generado estará limitado a la distribución de esas fuentes.
- Riesgo de alucinación en el sentido de generar contornos inválidos o estilísticamente inconsistentes; las métricas CD/L1/LPIPS cuantifican esta desviación.
- Licencia MIT permite uso comercial, pero las fuentes de entrenamiento (Google Fonts) no se redistribuyen; verificar las licencias de las fuentes de referencia que se usen como entrada.
- No se documentan limitaciones de contexto ni de idioma en sentido lingüístico.
- Para producción: el modelo requiere el VAE asociado y el pipeline de código del repositorio; no hay integración documentada con frameworks de serving estándar.

## Enlaces

- Hugging Face: https://huggingface.co/fjktkm/flowvecfont-str-b
- Paper (arXiv): https://arxiv.org/abs/2611.32327
- Código (GitHub): https://github.com/fjktkm/flowvecfont
- VAE asociado: https://huggingface.co/fjktkm/flowvecfont-vae
- Google Fonts (dataset): https://github.com/google/fonts/tree/47d54ca1ebb14fd864695f1d39dc734f39017c33
