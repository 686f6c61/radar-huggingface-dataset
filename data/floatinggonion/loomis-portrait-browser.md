# FloatinggOnion/loomis-portrait-browser

## Resumen

Loomis portrait browser es un modelo de imagen a imagen desarrollado por FloatinggOnion que convierte una fotografía de retrato en un dibujo a lápiz siguiendo el método Loomis: primero la construcción geométrica de la cabeza, después las facciones como líneas y finalmente el sombreado forma por forma. El modelo decide por sí mismo qué parte dibujar a continuación y cuándo ha terminado, sin que el usuario fije el número de pasos.

El componente de dibujo tiene 5,06 millones de parámetros (aunque el repositorio completo, incluyendo el lector de fotos DINOv2 small, suma 24,2 millones de valores cuantizados a 8 bits, con un total de 37 MB), y está pensado para ejecutarse en el navegador mediante ONNX Runtime Web, de modo que la fotografía nunca sale del dispositivo. El repositorio completo ocupa 0,1 GB.

Su relevancia radica en la eficiencia: sustituye a un modelo anterior (`loomis-portrait-steps`) que requería FLUX.2 klein (unos 15 GB) y siempre ejecutaba 22 pasos, por un pipeline ligero que funciona sin GPU (10-25 segundos en Python con 4 núcleos; unos 35 segundos en Chrome con un solo núcleo) y que se detiene automáticamente tras 20-30 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (componentes: lector DINOv2 small + etapas Look, Choose y Draw; lápiz implementado en código) |
| Parametros totales | 5.059.099 (componente de dibujo según metadatos Hub); 24,2 millones en el lector de fotos; 29 millones de valores en total según la model card |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (procesa imágenes a 512 px) |
| Tipos de cuantizacion | 8 bits (lector) y media precisión (Look, Choose, Draw) en ONNX; precisión completa en safetensors para PyTorch |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`reader.onnx`, `look.onnx`, `draw.onnx`, `choose.onnx`) y safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El pipeline se divide en tres fases. Primero, un lector de fotos basado en DINOv2 small, con sus últimas 4 capas reentrenadas, más seis etapas que extraen 18 valores de forma (círculo, línea de cejas, línea central, plano lateral, tercios, barbilla y mandíbula); código convierte esos valores en líneas de construcción. Después, la etapa Look transforma la foto y la información del lector en tres mapas para el módulo de dibujo. Finalmente, el modelo opera por turnos: Choose observa la foto y el papel dibujado hasta el momento, recuerda lo que ya ha trazado y elige una de 22 partes o la opción "Finished"; Draw especifica cómo debe ser esa parte (nuevas líneas o nivel de oscuridad por zonas); y el lápiz, implementado en código plano, añade trazos hasta alcanzar la densidad objetivo, únicamente de manera aditiva.

El entrenamiento se realizó con dibujos generados por código, no por artistas ni generadores de imágenes. Las fotografías proceden de 1.296 personas sintéticas del dataset Synthetic Identity Faces (willalexm, CC BY 4.0), con 50 personas reservadas para validación. Para cada foto, Informative Drawings (Chan, Durand e Isola) extrajo las líneas, MediaPipe localizó puntos faciales y regiones de pelo, piel y ropa, y un script ordenó las líneas por parte y aplicó los trazos en el orden pedagógico clásico. Las etapas Look, Choose y Draw se entrenaron a 512 px con copias espejadas; un tercio del entrenamiento usó dibujos inacabados del propio modelo para que aprendiese a continuar desde sus propios errores. También se utilizó el dataset AqibRadius/Step-by-Step_Sketch_Predictor_Dataset según las etiquetas del Hub.

## Capacidades

- Conversión de retrato fotográfico a dibujo a lápiz con construcción geométrica Loomis en fases secuenciales.
- Planificación automática del orden de dibujo: 22 partes posibles (cejas, nariz, boca, contorno facial y orejas, pelo, cuello, ropa, ojos en fase de líneas; y formas de sombra, tono base, cuencas, lado oscuro, lado claro, barbilla, frente, mechones, ropa y últimos oscuros en fase de sombreado).
- Decisión autónoma de finalización: el modelo se detiene solo tras 20-30 pasos en 80 de 80 casos probados.
- Generación de trazos solo aditivos mediante un módulo de lápiz implementado en código.
- Ejecución en navegador con ONNX Runtime Web sin enviar la imagen fuera del dispositivo.
- Ejecución en Python sin GPU (`draw.py`, `construction.py`, `pencil.py`).
- Salida por pasos: cada fase del dibujo se guarda como imagen intermedia (`all-steps.png`, `drawing.gif`).
- Sin soporte documentado de tool calling, agentes, texto ni capacidades multilingües.

## Casos de uso

- Aplicación web de edición de retratos: el modelo se ejecuta en el navegador con ONNX Runtime Web, de forma que la foto del usuario no abandona el dispositivo; encaja en demos de privacidad y en herramientas de creator content con requisitos de protección de datos.
- Generación de avatares e ilustraciones para perfiles: el pipeline dibuja paso a paso desde una foto clara de una sola cabeza, ideal para sitios con imagen personalizada sin coste de servidor.
- Herramientas educativas de dibujo: como el modelo genera la construcción Loomis y la ordena por partes, puede usarse para mostrar a estudiantes la secuencia correcta de dibujo de un retrato (líneas, formas de sombra, tonos).
- Integración en flujos de diseño offline: en Python con 4 núcleos produce un dibujo en 10-25 segundos sin GPU, adecuado para procesar lotes pequeños en portátiles o equipos sin aceleración.
- Prototipado de pipelines image-to-image de bajo consumo: sustituye a pipelines de difusión de 15 GB (como el anterior con FLUX.2 klein) en escenarios donde se requiere reducir modelo y latencia.
- Aplicaciones de escritorio o PWA sin backend: el modelo (37 MB cuantizado) cabe en el presupuesto de una aplicación ligera y permite procesar fotos locales con una sola petición de carga de 52 MB en la primera ejecución.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Reconocimiento de identidad entre 30 candidatos (26 retratos reales y 4 personas generadas) | 28 de 30 |
| Reconocimiento de identidad entre 30 candidatos (50 personas generadas adicionales) | 48 de 50 |
| Reconocimiento entre 44 fotos (50 personas; piel clara, media y oscura) | 97%, 98%, 77% |
| Detención automática | 80 de 80 |
| Vuelta a líneas tras iniciar el sombreado | 0 de 80 |
| Error de líneas de construcción frente al artista (25 retratos no vistos) | ~7% del radio del círculo de la cabeza (frente a 14,5% usando la media de cabeza) |
| Comparación con el modelo anterior (FLUX.2 klein) | 26 de 30 en la misma prueba de identidad |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al ser un modelo de imagen a imagen.

## Requisitos de hardware

- El código Python funciona sin GPU: 10-25 segundos en 4 núcleos de CPU.
- En navegador: unos 35 segundos en Chrome con un solo núcleo de CPU; primera carga de 52 MB (modelo y ONNX Runtime Web).
- Tamaño en disco: 0,1 GB de repositorio; 37 MB de pesos cuantizados (26 MB el lector en 8 bits + 10 MB las etapas Look/Choose/Draw en media precisión).
- GPU recomendada: no disponible; no se ha medido con GPU ni con navegadores que usen la tarjeta gráfica (dato explícitamente no probado según la model card).
- Opciones de despliegue: ONNX Runtime Web en navegador (vía `browser/`) y scripts Python (`draw.py`, `construction.py`, `pencil.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de texto.
- Latencia y throughput: ~35 s por retrato en Chrome con 1 núcleo; 10-25 s en Python con 4 núcleos; cada dibujo completo requiere entre 20 y 30 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento (identidad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loomis portrait browser (este modelo) | 5,06 M en el componente de dibujo; 24,2 M en el lector; 29 M valores totales | Entrada de retrato a 512 px | 28/30; detención automática 80/80 | Apache 2.0 | ONNX y safetensors en HF; ejecutable en navegador |
| Loomis portrait steps (modelo anterior del mismo autor) | No disponible | No disponible | 26/30 | No disponible | Requiere FLUX.2 klein (~15 GB) y siempre 22 pasos |
| Informative Drawings (Chan, Durand, Isola) | No disponible | No disponible | No disponible (herramienta de extracción de líneas) | No disponible | Repositorio GitHub |
| FLUX.2 klein (generador de imágenes) | No disponible | No disponible | No disponible en la información | No disponible | No disponible |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de tono de piel: la fidelidad de identidad cae al 77% en piel oscura frente al 97-98% en piel clara y media; la muestra de piel oscura era pequeña (14 personas) y las sombras duras en piel oscura pierden detalle.
- Inclinaciones fuertes de cabeza hacia arriba o abajo salen demasiado horizontales en la construcción.
- Los rizos muy apretados pueden quedar demasiado regulares.
- El modelo dibuja también texto que aparezca en la foto o personas en el fondo; se recomienda usar una sola cabeza clara por imagen.
- No se ha medido el rendimiento en teléfonos ni en navegadores con aceleración por GPU.
- Riesgo de alucinación visual: al basarse en un estilo generado por código y en un orden fijo, no reproduce el trazo de un artista real.
- No dispone de ningún pipeline de texto ni de idiomas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento (Synthetic Identity Faces CC BY 4.0 y Step-by-Step_Sketch_Predictor_Dataset) para atribución.
- El botón "Generate" de Hugging Face no puede ejecutar este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FloatinggOnion/loomis-portrait-browser
- Modelo anterior (Loomis portrait steps): https://huggingface.co/FloatinggOnion/loomis-portrait-steps
- Dataset Synthetic Identity Faces (willalexm): https://huggingface.co/datasets/willalexm/synthetic-identity-faces
- Repositorio Informative Drawings: https://github.com/carolineec/informative-drawings
- Página del proyecto (archivo `browser/` dentro del repositorio): http://localhost:8000/browser/ (servido localmente con `python -m http.server 8000`)
