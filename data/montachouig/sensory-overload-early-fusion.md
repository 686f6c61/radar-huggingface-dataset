# montachouig/sensory-overload-early-fusion

## Resumen

Sensory-overload-early-fusion es un modelo multimodal de fusión temprana desarrollado por el usuario montachouig que combina visión (YOLOv8s) y audio (Audio Spectrogram Transformer) para producir una puntuación continua de "carga sensorial" en el rango [0, 1]. El modelo toma como entrada 10 segundos de audio a 16 kHz y aproximadamente 10 fotogramas de vídeo a 1 fps, y devuelve un único escalar que indica, según una heurística de entrenamiento, cuánta sobrecarga sensorial presenta el material.

La relevancia del modelo es limitada y muy específica: no es un modelo de propósito general, sino un prototipo de investigación que ilustra una arquitectura de fusión multimodal ligera (solo se entrena la cabeza de fusión, unos 0,43 M de parámetros). Tanto el extractor de audio como el de visión están congelados y empaquetados junto con el modelo.

Es fundamental señalar que las etiquetas de entrenamiento son pseudo-etiquetas sintéticas generadas por una heurística documentada a partir de nombres de clases de sonido (ESC-50, UrbanSound8K) y recuentos de peatones (MOT20). No hubo anotación humana de malestar o sobrecarga sensorial, por lo que el modelo no es clínicamente válido ni constituye una herramienta de diagnóstico. Su licencia es "other" y las dependencias subyacentes imponen restricciones no comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Fusión temprana: YOLOv8s (visión, congelado) + AST (audio, congelado) + cabeza de fusión lineal (entrenada) |
| Parámetros totales | No disponible (cabeza de fusión: ~0,43 M; extractores no cuantificados en la información) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija: 10 s de audio + ~10 fotogramas de vídeo |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (el modelo no procesa texto) |
| Licencia | other (see-licensing-section); componentes: YOLOv8 AGPL-3.0, AST BSD-3-Clause, datos de entrenamiento no comerciales |
| Formato de pesos | safetensors (cabeza: `head.safetensors`; YOLO: `yolov8s.pt`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de fusión temprana por concatenación de características. El audio de 10 segundos a 16 kHz se procesa con un Audio Spectrogram Transformer preentrenado y congelado, que produce un vector agrupado de 768 dimensiones. Los fotogramas de vídeo (a 1 fps, redimensionados a 960×544) pasan por el backbone y el neck de YOLOv8s, también congelados, y se agrupan las características de P3, P4 y P5 en un vector de 896 dimensiones promediado sobre los fotogramas. Ambos vectores se estandarizan, se concatenan (1664 dimensiones) y pasan por una cabeza lineal de 256 unidades con GELU, dropout y una capa final de 1 unidad con activación sigmoide.

Solo se entrena la cabeza de fusión (~0,43 M de parámetros). La mejor semilla reportada es la 42, con un MSE de validación de 0,01222 en la época 3. El objetivo de entrenamiento es una pseudo-etiqueta sintética calculada mediante una heurística documentada a partir de nombres de clases de sonido (ESC-50, UrbanSound8K) y recuentos de peatones reales (MOT20). Audio y vídeo se emparejaron de forma aleatoria durante el entrenamiento. No se menciona RLHF, DPO ni ningún otro ajuste por preferencias humanas.

## Capacidades

- Regresión multimodal: produce una puntuación continua en [0, 1] a partir de audio y vídeo combinados.
- Procesamiento de audio: acepta audio mono float32 a 16 kHz (otras frecuencias se remuestrean), usando los últimos 10 segundos.
- Procesamiento de vídeo: acepta hasta ~10 fotogramas de la misma ventana temporal (JPEG, PIL o array RGB uint8), redimensionados a 960×544.
- Diagnóstico: la salida incluye un campo `diagnostics` con nivel de audio, fotogramas utilizados y advertencias.
- Autocomprobación: el método `SensoryScorer.selftest()` verifica la coherencia con una puntuación dorada almacenada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto. No es un modelo de lenguaje.

## Casos de uso

- Investigación sobre percepción sensorial: el modelo puede usarse como banco de pruebas para estudiar cómo se combinan señales de audio y vídeo en la estimación de carga sensorial, siempre con la advertencia de que las etiquetas son sintéticas.
- Prototipado de sistemas de monitorización de entornos: se podría integrar en un pipeline que analice vídeo y audio de espacios públicos (con las limitaciones de distribución fuera de MOT20) para generar una señal indicativa de densidad y ruido.
- Evaluación comparativa de arquitecturas de fusión: sirve como referencia reproducible de fusión temprana frente a alternativas de fusión tardía o por atención, dado que la cabeza es ligera y el resto está congelado.
- Docencia y demostraciones: su contrato de entrada sencillo (audio + fotogramas) y su API mínima lo hacen adecuado para ejemplos didácticos de multimodalidad.
- Análisis de contenido audiovisual en investigación urbana: combinado con los recuentos de peatones de MOT20, puede explorar correlaciones entre ruido y densidad en escenas de multitud.
- Generación de características intermedias: los vectores de 768 y 896 dimensiones pueden reutilizarse como embeddings para otras tareas de clasificación o regresión, aunque con las mismas restricciones de licencia.

## Benchmarks y rendimiento

Métricas de test sobre pares reservados, medidas contra el objetivo sintético (media y desviación típica entre semillas):

| Modelo | MAE (media) | MAE (std) | MSE (media) | MSE (std) | RMSE (media) | RMSE (std) | R² (media) | R² (std) |
|---|---|---|---|---|---|---|---|---|
| Baseline (media de train) | 0,1441 | NaN | 0,0308 | NaN | 0,1755 | NaN | -0,0009 | NaN |
| Solo audio | 0,0948 | 0,0011 | 0,0144 | 0,0005 | 0,1200 | 0,0019 | 0,5316 | 0,0148 |
| Solo visión | 0,1367 | 0,0004 | 0,0274 | 0,0001 | 0,1656 | 0,0004 | 0,1090 | 0,0042 |
| Fusión temprana | 0,0790 | 0,0010 | 0,0105 | 0,0003 | 0,1022 | 0,0013 | 0,6602 | 0,0087 |

La fusión temprana supera a las modalidades individuales en todas las métricas, pero estos resultados miden únicamente la concordancia con la heurística sintética, no con juicios humanos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB e incluye YOLOv8s y AST, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos ~2-4 GB de VRAM debería ser suficiente para los extractores congelados y la cabeza ligera; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060 o superiores, aunque no se proporcionan mediciones.
- Opciones de despliegue: el modelo se distribuye como paquete Python con `sensory_fusion.py` y requiere fijar `transformers` y `ultralytics` a las versiones de `requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un modelo muy específico y de nicho, sin alternativas directas identificadas en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sensory-overload-early-fusion | ~0,43 M (cabeza) | 10 s audio + ~10 frames | R² 0,66 vs. heurística | other (no comercial por dependencias) | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son sintéticas: ninguna persona evaluó sobrecarga o malestar sensorial. El modelo no es clínicamente válido ni una herramienta de diagnóstico.
- Las métricas miden solo la concordancia con la heurística, no el rendimiento real en la tarea nominal.
- Audio y vídeo se emparejaron aleatoriamente durante el entrenamiento, lo que limita la coherencia multimodal.
- Los datos visuales provienen de solo 4 escenas densas de MOT20; escenas de baja densidad o material muy distinto quedan fuera de distribución.
- El audio de entrenamiento se sitúa en un RMS de −36 a −12 dBFS; se recomienda desactivar AGC y supresión de ruido.
- Licencia "other" con dependencias problemáticas para uso comercial: YOLOv8 es AGPL-3.0, y los datos MOT20 (CC BY-NC-SA 3.0), ESC-50 (CC BY-NC 3.0) y UrbanSound8K (CC BY-NC 4.0) son no comerciales.
- Riesgo de alucinación no aplica en el sentido habitual, pero la puntuación puede ser engañosa fuera de la distribución de entrenamiento.
- No hay información sobre sesgos demográficos, geográficos o culturales.
- El modelo no procesa texto ni soporta interacción conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/montachouig/sensory-overload-early-fusion
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
