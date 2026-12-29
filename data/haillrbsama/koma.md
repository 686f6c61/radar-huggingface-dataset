# HailLRBSama/koma

## Resumen

Koma es un clasificador de vídeo muy ligero (25.445 parámetros, según la model card) desarrollado por HailLRBSama (Rushil, con ayuda de Claude) que determina, para cada par de fotogramas consecutivos de un clip de animación anime, si el dibujo es nuevo o se mantiene. El resultado permite inferir el *timing* de la animación: si está animada "a unos" (un dibujo por fotograma), "a doses", "a treses" o en *hold*.

El problema que resuelve es difícil porque comparar píxeles no basta: la lluvia, los movimientos de cámara y el ruido de vídeo alteran la imagen aunque el dibujo subyacente no cambie. Koma aplica un preprocesado (eliminación de lluvia y compensación de movimiento de cámara), extrae 14 características numéricas de diferencia entre fotogramas y las procesa con cinco pequeñas redes convolucionales 1D que se promedian. Nunca ve la imagen en sí.

Es relevante por su extrema eficiencia: al operar solo sobre 14 números y sumar 25.445 parámetros, se ejecuta en un portátil corriente sin GPU. Es el modelo detrás de la demo web Lrb-Lens, orientada a analizar el ritmo de las peleas animadas. La información disponible sobre el modelo es escasa (repo de 0,0 GB, 0 descargas, 0 likes, publicado en el Hub el 28 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cinco redes convolucionales 1D pequeñas sobre 14 características numéricas extraídas de pares de fotogramas |
| Parametros totales | 25.445 (la model card indica "25,445"; los metadatos del Hub registran 25.531) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador por pares de fotogramas); no disponible |
| Tipos de cuantizacion | No disponible (modelo de 25.445 parámetros; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de visión/clasificación de vídeo, no textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

Koma no es un transformer ni un modelo de lenguaje. El pipeline descrito en la model card tiene cuatro pasos: (1) se elimina la lluvia y se deshace el movimiento de cámara entre dos fotogramas; (2) se calculan 14 números que describen cuánto sigue siendo diferente, incluida el área contigua cambiada más grande; (3) cinco redes convolucionales 1D pequeñas leen esos números para un par de fotogramas y para los 4 pares a cada lado, y sus respuestas se promedian; (4) si nada supera el umbral de ruido de vídeo, el dibujo se considera en *hold* (mantenido).

El entrenamiento se realizó con 1.179 pares de fotogramas procedentes de 7 clips, etiquetados manualmente como "nuevo" o "mantenido" por una sola persona. Los clips no se comparten por pertenecer a sus creadores, pero las etiquetas están en el repositorio de GitHub del proyecto. Se usó AdamW durante 60 épocas con dropout y algo de ruido añadido; cada clip pondera por igual independientemente de su duración. No se mencionan RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Clasificación binaria por par de fotogramas: "dibujo nuevo" o "dibujo mantenido".
- Inferencia del *timing* de animación (a unos, a doses, a treses, *hold*) a partir de las clasificaciones por par y la agrupación en dibujos consecutivos (por ejemplo, "117 frames, 70 drawings").
- Robustez parcial a lluvia (eliminada en preprocesado) y a movimientos de cámara (compensados antes de comparar).
- Ejecución en CPU en un portátil corriente, sin GPU.
- Salida CLI: número de fotogramas, número de dibujos y tramos de fotogramas etiquetados.
- No reconoce personajes ni objetos.
- No convierte velocidades de fotogramas distintas de ~24 fps ni detecta cortes de plano en `koma.py` (el proyecto completo sí lo hace).
- No dispone de soporte de tool calling, agentes, capacidades multilingües ni capacidades de texto, visión general o audio.

## Casos de uso

- Análisis del ritmo en batallas animadas: procesar un clip de pelea (como hace la demo Lrb-Lens) y obtener el desglose de *timing* por tramos para explicar por qué una secuencia se percibe rápida o lenta.
- Docencia y estudio de animación: comparar clips reales y ver en qué tramos se anima a doses o treses frente a *holds*, útil para clases de animación 2D.
- Investigación sobre estilos de estudio: aplicar Koma a muestras de distintos estudios para medir diferencias sistemáticas de *timing* (siempre que el usuario disponga de los clips).
- Herramienta de retiming en preproducción: detectar pares de fotogramas redundantes en un clip propio para estimar en cuántos dibujos únicos se podría reducir la animación.
- Dataset y etiquetado asistido: usarlo como preetiquetador de pares de fotogramas "nuevo"/"mantenido" que luego revise un humano, aprovechando que funciona en CPU sin infraestructura.
- Integración en pipelines de análisis offline: por su tamaño (25.445 parámetros) y su dependencia mínima (PyTorch, NumPy, OpenCV, safetensors), se puede ejecutar por lotes en cualquier máquina para cataloga bibliotecas de clips.
- Comprobación de anomalías en vídeo: detectar tramos donde el dibujo apenas cambia pese a haber movimiento de cámara, como paso previo a una revisión manual del clip.

## Benchmarks y rendimiento

Resultados de precisión por par de fotogramas publicados en la model card, comparados con una línea base de reglas escritas a mano:

| Prueba | Pares | Reglas | Koma |
|---|---|---|---|
| Clips de entrenamiento, cada uno oculto a su vez | 1.179 | 90,1% | 94,7% |
| Escenas nuevas de una serie del entrenamiento | 223 | 94,6% | 91,9% |
| Serie nunca vista, un clip de pelea* | 162 | 90,7% | 93,2% |

\* Etiquetado por un modelo de IA (Claude) con los fotogramas barajados y antes de ejecutar Koma; la ventaja de Koma es de solo 4 pares. La model card señala que, tras esa prueba, se añadió el paso 4 (regla de umbral de ruido), lo que eleva a Koma a 96,0% en las escenas nuevas; se reporta 91,9% por haberse introducido después de observar los errores. La línea base tonta (dar siempre la respuesta más frecuente) ronda el 61% en ambas pruebas nuevas.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo pesa 25.445 parámetros y opera sobre 14 números por par de fotogramas, así que cabe en CPU sin problemas. El coste dominante es el preprocesado de vídeo (OpenCV), no la red.
- GPU recomendadas: ninguna en particular; la model card indica explícitamente que funciona en un portátil corriente sin tarjeta gráfica. Con GPU (por ejemplo, una RTX 4090) el cuello de botella seguiría siendo la lectura y decodificación del vídeo.
- ¿Cabe en GPU de consumo? Sí, de forma trivial; también en CPU.
- Opciones de despliegue: script `koma.py` junto a `model.safetensors` con `torch`, `numpy`, `opencv-python` y `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La salida de ejemplo de la model card procesa 117 fotogramas; no se indica tiempo de ejecución.
- Tamaño del repositorio en el Hub: 0,0 GB (los pesos son de unos pocos kilobytes).

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información disponible. La línea base que el propio autor reporta es un conjunto de reglas escritas a mano, con los resultados de precisión ya listados en la sección de benchmarks (90,1% / 94,6% / 90,7% frente a 94,7% / 91,9% / 93,2% para Koma). No hay datos de otros clasificadores de *timing* de animación para establecer una comparativa.

## Limitaciones y advertencias

- Fuego y humo: en la serie no vista, 10 de sus 11 errores procedieron de efectos moviéndose detrás de un personaje inmóvil, que el modelo contabilizó como dibujos nuevos.
- Falla al detectar algunos dibujos nuevos en peleas oscuras y rápidas y durante movimientos de cámara veloces.
- Entrenado con muy pocos clips (7), etiquetados por una sola persona, y evaluado con un único clip de una serie nueva: el rendimiento fuera de esa distribución es incierto.
- Un *hold* no significa que nada se mueva: un movimiento de cámara rápido sobre un solo dibujo también cuenta como *hold*.
- Asume unos ~24 fotogramas por segundo; `koma.py` no convierte otras velocidades ni detecta cortes de plano (el proyecto completo sí lo hace, por lo que sus resultados pueden diferir ligeramente).
- No reconoce personajes ni objetos.
- Riesgo de sobreajuste a los estilos de los 7 clips de entrenamiento; la model card admite que las reglas manuales superan a Koma en escenas nuevas de una serie vista.
- Licencia MIT, permisiva para uso comercial, pero los clips de entrenamiento no se distribuyen, por lo que no se puede reproducir exactamente el entrenamiento.
- No se reportan sesgos sociales ni de idioma (el modelo no procesa texto), pero sí un sesgo hacia el estilo de animación de los clips de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HailLRBSama/koma
- Código del proyecto Lrb-Lens: https://github.com/lrb69/lrb-lens
- Etiquetas de datos: https://github.com/lrb69/lrb-lens/tree/main/data
- Demo en vivo: https://lrb-lens.vercel.app
