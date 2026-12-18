# LouisBruandet/geoguessr-qwen-lora

## Resumen

GeoGuessr Qwen LoRA es un adaptador LoRA publicado por LouisBruandet que ajusta el modelo base Qwen/Qwen3.5-4B (cuantizado a 4 bits en formato MLX) para la tarea de identificar el pais en el que se ha tomado una fotografia de nivel de calle, eligiendo entre un conjunto cerrado de 30 paises. El adaptador se entrena sobre el conjunto de datos OpenStreetView-5M (osv5m/osv5m) y se distribuye bajo licencia MIT, con un tamano de repositorio de aproximadamente 0,1 GB, lo que confirma que se trata unicamente de los pesos del adaptador y no de un modelo completo.

El problema que resuelve es acotado pero practico: dado un modelo vision-lenguaje general, forzarlo a producir una respuesta valida y consistente en una tarea de clasificacion geografica de 30 clases. Segun la model card, el ajuste mejora la precision del 44,1% al 47,9% sobre 900 imagenes de test no vistas durante el entrenamiento, pero el mayor beneficio es que elimina por completo las respuestas no parseables (de 160/900 a 0/900). Es relevante como ejemplo reproducible de fine-tuning de un VLM en hardware de consumo (MacBook con mlx-vlm) y como caso de estudio de que, en tareas de clasificacion cerrada, gran parte de la mejora percibida proviene de la adherencia al formato de salida.

No hay informacion disponible sobre la arquitectura interna del adaptador (rango, modulos objetivo), el numero de pasos de entrenamiento ni la composicion exacta del dataset mas alla de su identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer multimodal (VLM) Qwen3.5-4B; arquitectura interna del adaptador no disponible |
| Parametros totales | No disponible (modelo base Qwen3.5-4B; tamano del adaptador no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en 4 bits (MLX); el adaptador se aplica sobre esa version |
| Idiomas soportados | Ingles (segun la model card); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | Adaptador LoRA para MLX (pesos del adaptador en el repo, ~0,1 GB); el modelo base se descarga aparte en formato MLX 4-bit |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un modelo vision-lenguaje de 4.000 millones de parametros, en su variante cuantizada a 4 bits para MLX (mlx-community/Qwen3.5-4B-MLX-4bit). El entrenamiento se realizo en un MacBook utilizando la libreria mlx-vlm, lo que implica un flujo de fine-tuning orientado a Apple Silicon y no a GPUs NVIDIA. No se especifican en la informacion disponible el rango del LoRA, los modulos a los que se aplica, la tasa de aprendizaje, el numero de epocas ni si se congelaron las capas visuales.

Los datos de entrenamiento provienen de osv5m/osv5m (OpenStreetView-5M). La evaluacion se realizo sobre 900 fotografias de nivel de calle del split de test de ese dataset (30 paises x 30 fotos), nunca vistas durante el entrenamiento. No hay informacion sobre si se aplico RLHF, DPO u otra fase de alineacion; por la naturaleza de la tarea, el ajuste parece ser puramente supervisado sobre pares imagen-etiqueta de pais. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Clasificacion geografica de imagenes de nivel de calle entre 30 paises concretos.
- Generacion de texto en ingles como formato de respuesta (nombre del pais).
- Percepcion visual a traves del encoder del modelo base Qwen3.5-4B.
- Razonamiento multimodal basico heredado del modelo base (no evaluado de forma especifica en la model card).
- Adherencia estricta al formato de respuesta: 0 respuestas no parseables en 900 imagenes de test, frente a 160 del modelo base.
- Capacidad multilingue: no disponible; la model card declara unicamente ingles.
- Tool calling, function calling y comportamiento agentico: no disponibles o no documentados para este adaptador.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion automatica de fotos de nivel de calle por pais: el adaptador devuelve directamente un nombre de pais valido entre 30, lo que permite integrarlo en un pipeline de etiquetado sin post-procesado de cadenas libres.
- Verificacion de geolocalizacion en conjuntos de datos: dado un dataset de imagenes de Street View, el modelo sirve para comprobar o anotar la etiqueta de pais de cada imagen y detectar posibles errores de metadatos.
- Filtrado previo en tareas de vision geografica: como clasificador de primera etapa para descartar imagenes que no pertenecen a los 30 paises de interes antes de pasar a un modelo mayor.
- Prototipado en Apple Silicon: al ejecutarse con mlx-vlm sobre un MacBook, es adecuado para experimentos de investigacion o demos locales sin GPU dedicada.
- Educacion y evaluacion de modelos: sirve como caso reproducible de fine-tuning LoRA de un VLM y de analisis de la brecha entre precision bruta y respuestas validas.
- Integracion en aplicaciones tipo juego o trivia geografica: el modelo puede puntuar imagenes de usuario y comparar la respuesta con la ubicacion real, siempre que el pais este dentro de las 30 clases cubiertas.
- Analisis de sesgos geograficos: al comparar la precision por pais sobre el split de test, permite estudiar que regiones el modelo reconoce peor.

## Benchmarks y rendimiento

Evaluacion sobre 900 fotografias de nivel de calle del split de test de OpenStreetView-5M (30 paises x 30 fotos), no vistas durante el entrenamiento:

| Modelo | Precision | Respuestas no parseables |
|---|---|---|
| Qwen3.5-4B (base) | 44,1% | 160 / 900 |
| + adaptador LoRA (este modelo) | 47,9% | 0 / 900 |
| Azar (30 clases) | 3,3% | No aplica |

La model card senala que la mayor parte de la ganancia proviene de que el modelo responde siempre con un nombre de pais valido. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-4B en 4 bits ocupa aproximadamente 2-3 GB de memoria; el adaptador anade un overhead minimo (el repositorio completo pesa ~0,1 GB). No hay cifras oficiales en la informacion disponible.
- GPU recomendadas: no se especifican; el flujo documentado es MLX sobre Apple Silicon (MacBook), por lo que el hardware de referencia son chips Apple M-series con memoria unificada.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 6-8 GB de VRAM o mas, aunque el adaptador esta pensado para MLX y no se documenta su uso en CUDA.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate` con `--adapter-path`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoGuessr Qwen LoRA (este) | Base 4B + LoRA | No disponible | 47,9% (30 paises) | MIT | Hugging Face, adaptador MLX |
| Qwen3.5-4B (base) | 4B | No disponible | 44,1% (30 paises) | No disponible en esta ficha | Hugging Face |
| Otros adaptadores geoespaciales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre alternativas comparables de la misma categoria (clasificacion de pais en imagenes de nivel de calle con VLMs) en el material proporcionado.

## Limitaciones y advertencias

- La tarea esta restringida a 30 paises concretos; el modelo no esta entrenado para reconocer paises fuera de ese conjunto y probablemente forzara una respuesta dentro de las 30 clases.
- La precision absoluta es moderada (47,9%), solo 3,8 puntos por encima del modelo base; no es adecuada para aplicaciones donde se requiera alta fiabilidad.
- El modelo base esta cuantizado a 4 bits, lo que puede degradar la calidad respecto a la version en precision completa.
- La model card declara unicamente ingles como idioma; no hay informacion sobre el comportamiento en castellano u otros idiomas.
- No se documentan sesgos especificos, pero al tratarse de un ajuste sobre 30 paises del dataset OpenStreetView-5M, hereda los sesgos de cobertura geografica de ese dataset.
- Riesgo de alucinacion: aunque el adaptador elimina las respuestas no parseables, eso no garantiza que el pais devuelto sea correcto; de hecho, mas de la mitad de las respuestas son incorrectas.
- La licencia MIT del adaptador no cubre necesariamente la del modelo base Qwen3.5-4B, cuyos terminos deben verificarse por separado antes de un uso comercial.
- El codigo y el analisis completo se enlazan a una URL de GitHub con un marcador de posicion (`YOUR-GITHUB-USERNAME`), por lo que el repositorio puede no estar disponible.
- El adaptador esta orientado a MLX; su uso en entornos CUDA o con otras herramientas de inferencia no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/LouisBruandet/geoguessr-qwen-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version MLX 4-bit del modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
- Dataset: https://huggingface.co/datasets/osv5m/osv5m
- Repositorio de codigo y analisis (URL con marcador de posicion en la model card): https://github.com/YOUR-GITHUB-USERNAME/geoguessr-qwen
