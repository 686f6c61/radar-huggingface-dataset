# forbesjon2/penstroke

## Resumen
Penstroke v2.3-large es un modelo generativo de escritura manual online desarrollado por el usuario forbesjon2. A diferencia de los modelos habituales de síntesis de escritura, que generan imágenes rasterizadas, Penstroke produce trazos de bolígrafo con coordenadas (x, y, t) y estados de levantamiento de pluma, es decir, escritura vectorial con temporización real.

El modelo escribe un carácter cada vez en el estilo de un escritor concreto, inferido a partir de un pequeño conjunto de muestras de ese mismo escritor mediante un codificador de estilo. Un módulo de layout externo coloca los caracteres y dibuja trazos continuos para fracciones, raíces y superíndices. Admite texto Unicode plano y un subconjunto de LaTeX.

Con 7,4 millones de parámetros, 249 caracteres soportados y licencia Apache 2.0 sobre datos de entrenamiento exclusivamente abiertos (CC BY 4.0 y MIT), es relevante para aplicaciones donde la tinta debe parecer escrita a mano en tiempo real: pizarras digitales, tutores interactivos o plotters, sin coste de licencia para uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (d_model 256, 6 capas, 8 cabezas) con codificador de estilo |
| Parametros totales | 7,4 M (modelo de caracteres `hws-v2.3-large-final.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa secuencias de puntos de un solo carácter con tope de longitud) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de caracteres, no de texto; soporta 249 glifos Unicode y LaTeX) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors únicamente (sin pickle) |

## Arquitectura y entrenamiento
El modelo es un Transformer causal sobre la secuencia de puntos de pluma de un único carácter. Recibe en cada posición la identidad del carácter y un vector de estilo obtenido por un codificador que procesa entre 3 y 8 muestras de otros caracteres del mismo escritor durante el entrenamiento (16 en inferencia), lo que permite adaptarse a escritores nuevos sin reentrenamiento. Para cada punto predice un estado de pluma (continuar, levantar o terminar) y una mezcla gaussiana de 20 componentes para el siguiente desplazamiento. La duración de cada carácter se limita a aproximadamente el doble de su longitud habitual para garantizar la terminación.

La temporización no procede del Transformer, sino de un modelo de velocidad ajustado a datos reales de tiempo de escritura (más lento en extremos de trazo y esquinas). El layout coloca caracteres con una regla de espaciado y genera trazos continuos (barras de fracción, raíces, overlines) ajustados a la anchura medida del contenido, con una ligera irregularidad manual. Las etiquetas think no están presentes en el modelo. Se entrenó con 250.000 caracteres de los conjuntos UJI Pen Characters v2 (11.640 caracteres, 60 escritores), Pendigits (10.992 dígitos, 44 escritores) y PluColl, todos con licencias CC BY 4.0 o MIT, con partición de escritores 80/10/10.

## Capacidades
- Generación de escritura manual online como secuencia de puntos (x, y, t) con estados de pluma, no como imagen.
- Síntesis en el estilo de un escritor determinado a partir de pocas muestras (estilo few-shot, sin entrenamiento adicional).
- Soporte de 249 caracteres: dígitos, letras latinas mayúsculas y minúsculas, signos de puntuación, operadores matemáticos, flechas, letras griegas y caracteres acentuados.
- Composición de expresiones matemáticas: superíndices, subíndices, fracciones vulgares, fracciones, raíces de índice arbitrario y overlines mediante el módulo de layout.
- Entrada en Unicode plano (`x² ≤ π`, `∀ε ∃δ`) o subconjunto de LaTeX (`\frac`, `\sqrt[n]{}`, `^`, `_`, `\overline`).
- Control de variedad frente a limpieza mediante el parámetro `neatness` (0 a 1).
- Generación determinista dado `(text, style, seed, neatness)`.
- No dispone de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso
- Pizarras digitales colaborativas: el modelo entrega los trazos con tiempos para animar la escritura punto a punto, de modo que la pizarra reproduce el proceso de escritura en lugar de mostrar el texto ya renderizado.
- Aplicaciones de tutoría matemática: con entrada LaTeX (`\frac`, `\sqrt[n]{}`) y el layout de trazos continuos, un tutor puede anotar paso a paso una ecuación cuadrática con escritura manuscrita legible.
- Plotters y máquinas de dibujo: las secuencias de puntos con levantamiento de pluma se traducen directamente a comandos de control del cabezal, sin necesidad de vectorización posterior.
- Generación de datasets sintéticos de reconocimiento de escritura: combinando el estilo de distintos escritores con `neatness` se obtienen muestras etiquetadas para aumentar corpus de OCR entrenados con trazos.
- Simulación de escritura manuscrita para contenidos educativos o editoriales donde se requiere apariencia no tipográfica, con estilos asignables por personaje o autor.
- Animación de firmas y notas en vídeo o aplicaciones de mensajería: la temporización realista (más lenta en esquinas y extremos) produce animaciones convincentes con coste computacional mínimo.
- Evaluación de modelos de reconocimiento de escritura online: los dos reconocedores incluidos (`recognizer.safetensors` y `reader-broad.safetensors`) sirven como banco de pruebas para medir robustez de sistemas OCR frente a hablantes y glifos sintéticos.

## Benchmarks y rendimiento
Evaluación sobre los 6 escritores de letras del conjunto de test (no vistos en entrenamiento), 2 semillas y `neatness` 0,9. La métrica "legible" indica que el reconocedor lee el carácter pretendido; "broad" usa el reconocedor amplio de formas matemáticas y griegas.

| Modelo | Legible | Broad | Core | Math | Sup/sub | Griego | Latin ext. | Letras de palabra leídas | Palabras legibles | Caracteres math leídos |
|---|---|---|---|---|---|---|---|---|---|---|
| v2.3-large | 82,2 % | 83,2 % | 86,3 % | 89,7 % | 90,2 % | 77,6 % | 76,4 % | 85,9 % | 54,4 % | 92,9 % |
| Muestras reales (banco de glifos) | 87,6 % | 87,1 % | 88,3 % | 93,6 % | 94,2 % | 94,6 % | 81,5 % | 83,3 % | 62,8 % | 92,9 % |

El propio reconocedor lee el 89 % de las muestras reales y construidas de los escritores de test, lo que actúa como techo de la medida. Los caracteres más débiles (por debajo del 50 % en ambos reconocedores) son μ, Λ, ∇, Ψ, ψ, Γ, τ, κ, Φ y una docena de letras acentuadas.

## Requisitos de hardware
- VRAM estimada para inferencia: por debajo de 1 GB, dado el tamaño de 7,4 M de parámetros en precisión FP32 (unos 30 MB de pesos más activaciones).
- GPU recomendadas: cualquier GPU con soporte CUDA; A100, H100 o RTX 4090 son sobradamente suficientes.
- Cabe en GPU de consumo: cualquier GPU consumidora desde hace una década, e incluso en CPU.
- Opciones de despliegue: la model card indica que se necesita el código del repositorio de GitHub (`src/weights.py`, `src.hws`) para cargar los safetensors y aplicar layout y muestras de estilo; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es de texto generativo estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye modelos comparables de síntesis de escritura online con especificaciones o resultados que permitan una comparación cuantitativa. El único punto de referencia interno es el banco de glifos reales (techo de 87,6 % de legibilidad) frente al 82,2 % del modelo.

## Limitaciones y advertencias
- La legibilidad de palabras completas es del 54,4 %, frente al 62,8 % de muestras reales: la composición a nivel de palabra y el layout introducen una pérdida notable.
- Glifos problemáticos: μ, Λ, ∇, Ψ, ψ, Γ, τ, κ, Φ y alrededor de una docena de caracteres acentuados quedan por debajo del 50 % de legibilidad.
- Los símbolos × y ÷ se generan por composición (la x sobre el eje matemático y el − con dos puntos propios del modelo) porque sus versiones aprendidas salieron incorrectas con demasiada frecuencia.
- Requiere el código externo de GitHub para funcionar: los safetensors por sí solos no incluyen layout, temporización ni muestras de estilo; probado con Python 3.11.
- El estilo solo puede tomarse de escritores de los conjuntos UJI Pen Characters y Pendigits; no hay mecanismo documentado para estilos ajenos a esos conjuntos.
- Riesgo de alucinación no aplica en sentido generativo de texto, pero las formas pueden ser incorrectas para glifos poco representados; conviene validar con el reconocedor incluido antes de producción.
- Licencias: los pesos son Apache 2.0, pero los datos de entrenamiento son CC BY 4.0 y MIT, por lo que la model card indica que el uso comercial requiere atribución.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, señales de un modelo muy reciente (creado el 19 de diciembre de 2026) sin adopción comunitaria documentada.
- El tamaño del repositorio se reporta como 0.0 GB, aunque la model card cita tres archivos safetensors (modelo de 7,4 M más dos reconocedores); no se detalla el tamaño exacto de estos últimos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/forbesjon2/penstroke
- Dataset: https://huggingface.co/datasets/forbesjon2/penstroke
- Código: https://github.com/forbesjon2/penStroke
- UJI Pen Characters v2: https://archive.ics.uci.edu/dataset/177/uji+pen+characters+version+2
- Pendigits: https://archive.ics.uci.edu/dataset/81/pen+based+recognition+of+handwritten+digits
- PluColl: https://zenodo.org (enlace completo no disponible)
