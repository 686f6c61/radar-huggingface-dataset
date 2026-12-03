# Manprot/MSP-01.2-Snake

## Resumen

MSP-01.2-Snake es un modelo de visión para juegos desarrollado por el equipo Manprot, entrenado desde cero para jugar al Snake sobre un tablero de 10×10 a partir de rejillas espaciales cenitales (top-down). Se trata de una red neuronal convolucional residual de apenas 317.441 parámetros (unos 1,27 MB en fp32 en formato Safetensors), lo que lo sitúa en la categoría de modelos minúsculos orientados a una tarea única y muy acotada.

La versión 1.2 amplía el entrenamiento a 2.000.000 de partidas simuladas de Pro Snake (4.010 millones de pasos), profundiza el backbone espacial y añade penalizaciones explícitas altas por colisiones contra paredes y contra el propio cuerpo, así como por atajos ilegales de ruptura de ciclo. Según la model card, alcanza un 99,5 % de tableros completados (199 de 200) y cero muertes por colisión sobre 200 semillas no vistas.

Es relevante ahora como ejemplo de clonación de comportamiento y destilación desde un profesor oráculo (Pro C Teacher) hacia una política neuronal compacta, con técnicas de DAgger y auto-mejora recursiva. No es un modelo de lenguaje: no procesa ni genera texto, y su uso está restringido al entorno de juego Snake.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (residual CNN) para visión top-down |
| Parametros totales | 317.441 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: rejilla de 4×10×10) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; 1,27 MB) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache 2.0 (pesos); MIT (código de inferencia) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es una red convolucional residual que recibe una rejilla de visión cenital de 4×10×10 (cuatro canales sobre un tablero de 10×10) y produce cuatro acciones discretas. El backbone espacial se profundizó respecto a la versión 1.0 (174K parámetros). La tarea es Snake en tablero de 10×10 con una puntuación máxima de 97 manzanas.

El entrenamiento parte de 500.000 tableros estratificados muestreados de 2.000.000 de partidas simuladas (4.010 millones de pasos). La model card menciona clonación de comportamiento y DAgger como técnicas de entrenamiento, con un profesor oráculo (Pro C Teacher) como techo de referencia, y etiquetas de auto-mejora recursiva. Se añadieron penalizaciones explícitas altas por colisión contra paredes y cuerpo, y por atajos ilegales de ruptura de ciclo. No se detalla la composición exacta del dataset ni si hubo RLHF/DPO (no aplicable a este dominio).

## Capacidades

- Juego autónomo de Snake en tablero de 10×10 a partir de visión cenital.
- Selección de acciones discretas (4 acciones) con enmascaramiento del giro de 180°.
- Política determinista por selección codiciosa (argmax) en la evaluación.
- Generalización a semillas no vistas (evaluado en 200 semillas held-out).
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle del juego.
- Sin capacidades multilingües (modelo no lingüístico).
- Sin modo de razonamiento, visión general, audio ni otras modalidades.

## Casos de uso

- Agente de referencia para el juego Snake: se puede integrar como política jugadora en un entorno de 10×10 para demostraciones o torneos internos, gracias a su tamaño mínimo y a su 99,5 % de tableros completados.
- Baseline en investigación de RL y clonación de comportamiento: sirve como punto de comparación reproducible (317K parámetros) frente a políticas más grandes o a profesores oráculo.
- Destilación y compresión de políticas: al ser una CNN minúscula entrenada desde un profesor, es un caso de estudio para pipelines de destilación y DAgger en dominios discretos.
- Evaluación de robustez de políticas: sus métricas por semilla (peor semilla, muertes por colisión) permiten analizar la varianza de una política determinista en entornos con aleatoriedad.
- Educación y divulgación: modelo ligero apto para explicar visión por computador y aprendizaje por refuerzo en tableros pequeños sin requerir hardware especializado.
- Pruebas de integración de inferencia: por su tamaño (1,27 MB) se puede desplegar en entornos embebidos o de CI para validar pipelines de inferencia PyTorch/Safetensors con un coste ínfimo.

## Benchmarks y rendimiento

Evaluación con selección determinista codiciosa (argmax con giro de 180° enmascarado) sobre 200 semillas no vistas (80000–80199), tablero 10×10, máximo 97 manzanas.

| Metrica | MSP-01.2-Snake (317K) | MSP-01-Snake v1.0 (174K) | Pro C Teacher (oraculo) | Random |
|---|---|---|---|---|
| Media de manzanas (sobre 97) | 96,74 | 93,83 | 97,00 | 0,15 |
| Tableros completados (97/97) | 99,5 % (199/200) | 95,0 % (190/200) | 100,0 % | 0,0 % |
| Peor semilla (puntuacion minima) | 45 | 4 | 97 | 0 |
| Muertes por colision | 0 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en fp32 (1,27 MB de pesos); cabe en cualquier GPU, CPU o incluso microcontrolador.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Funciona en CPU sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en entornos embebidos.
- Opciones de despliegue: PyTorch nativo con Safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia despreciable.

## Comparativa con modelos similares

| Modelo | Parametros | Entorno | Tableros completados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSP-01.2-Snake | 317.441 | Snake 10×10 | 99,5 % (199/200) | Apache 2.0 (pesos) / MIT (codigo) | Hugging Face |
| MSP-01-Snake (v1.0) | 174K | Snake 10×10 | 95,0 % (190/200) | no disponible en el extracto | Hugging Face |
| Pro C Teacher | no disponible | Snake 10×10 | 100,0 % | no disponible | oraculo de referencia, no publicado como modelo |

## Limitaciones y advertencias

- Modelo específico del dominio: solo juega Snake en tablero 10×10; no generaliza a otros juegos, tamaños de tablero ni tareas.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas ni soporta tool calling.
- La evaluación es determinista (argmax); el comportamiento en modo estocástico no se documenta.
- Peor semilla de 45 manzanas sobre 97: existe varianza notable en casos adversos pese a la media alta.
- Las cifras de rendimiento provienen de la model card del autor y no se han verificado de forma independiente.
- Licencia Apache 2.0 para pesos y MIT para código: permite uso comercial, pero conviene revisar los ficheros LICENSE y LICENSE-CODE del repositorio.
- No se documentan sesgos (no aplicable), pero tampoco se detalla la composición exacta del dataset de entrenamiento.
- Riesgo de sobreajuste al profesor oráculo y al generador de semillas de entrenamiento; la generalización se limita a las 200 semillas de evaluación reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manprot/MSP-01.2-Snake
- Versión anterior MSP-01-Snake: https://huggingface.co/Manprot/MSP-01-Snake
- Modelo de chat del mismo autor: https://huggingface.co/Manprot/MP-01-100M-Chat
- Perfil del equipo Manprot: https://huggingface.co/Manprot
- Licencia de pesos (Apache 2.0): LICENSE en el repositorio
- Licencia de código (MIT): LICENSE-CODE en el repositorio
