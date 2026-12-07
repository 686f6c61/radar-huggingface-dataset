# drguilhermeapolinario/gtmedics_sat_to_pixel_klein-4b_v1

## Resumen

El modelo `gtmedics_sat_to_pixel_klein-4b_v1` es un adaptador LoRA desarrollado por drguilhermeapolinario dentro del proyecto Contagem Pixel Art, diseñado para convertir ortofotos aéreas 2D en representaciones isométricas de pixel art con paleta cálida. No es un modelo base autónomo, sino un adaptador que se carga sobre FLUX.2 Klein 4B de Black Forest Labs, un modelo de difusión de 4.000 millones de parámetros para generación y edición de imágenes. La tarea es una traducción de estilo controlada: el adaptador aprende a extruir volúmenes, tejados, fachadas y vegetación a partir de una imagen de satélite ya preproyectada en geometría isométrica.

El interés del modelo radica en su especialización extrema. En lugar de un estilo pixel art genérico, el LoRA está calibrado para respetar el trazado de calles, la disposición de edificaciones y la distinción entre césped, matorral y suelo expuesto de la imagen de entrada. Esto lo hace útil para visualización urbana, cartografía estilizada y generación de assets para videojuegos a partir de datos geoespaciales reales.

La versión v1 se publicó en noviembre de 2026, cuenta con 67 descargas y el autor reporta resultados cualitativamente satisfactorios en las 58 imágenes de prueba evaluadas, sin métricas cuantitativas de fidelidad geométrica. La licencia es Apache 2.0, lo que permite uso comercial, aunque el modelo base FLUX.2 Klein 4B tiene sus propias condiciones que deben respetarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32) sobre modelo de difusión FLUX.2 Klein 4B |
| Parametros totales | No disponible (el adaptador LoRA es de 0,1 GB; el modelo base tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; resolución de trabajo 1024 × 1024 px) |
| Tipos de cuantizacion | BF16 para el modelo base; el adaptador se distribuye en safetensors; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible (los prompts de inferencia del autor están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); el modelo base en formato diffusers |

## Arquitectura y entrenamiento

El adaptador se entrena sobre FLUX.2 Klein Base 4B, un modelo de difusión de tipo transformer con 4.000 millones de parámetros, y se infiere sobre la variante destilada FLUX.2 Klein 4B. El LoRA tiene rango 32 y alpha 32, y se aplica mediante la librería diffusers con la clase `Flux2KleinPipeline`. No se apila el adaptador FastCello en inferencia porque el estilo visual ya está incorporado en las imágenes objetivo refinadas del conjunto de entrenamiento.

El conjunto de entrenamiento consta de 100 pares satélite → pixel art a resolución 1024 × 1024, con una división espacial que reserva el 20% del área objetivo para validación y una franja de guarda de un índice en el eje de corte para evitar fugas de información. El entrenamiento se realizó con AI Toolkit durante 1.200 pasos, batch de 1, tasa de aprendizaje de 5 × 10⁻⁵, optimizador AdamW de 8 bits y precisión BF16. Las imágenes de entrada se generaron por remuestreo afín de ortofoto aérea municipal (Imagen_2023, Web Mercator zoom 20, ~0,149 m/px) al mismo espacio de pantalla de la cámara isométrica del objetivo, con azimut −15° y elevación −45° (compresión vertical por sen 45° ≈ 0,707). El alineamiento del plano de suelo se calibró contra un render 3D mediante NCC sobre bordes Sobel, con apoyo del modelo digital del terreno (~4,83 px/m de altitud).

La innovación principal no está en la arquitectura del LoRA, sino en la ingeniería del dato de entrada: el adaptador espera una ortofoto ya rotada y comprimida verticalmente, de modo que pueda concentrarse en extruir volúmenes y aplicar la textura pixel art alineada píxel a píxel con el trazado del suelo. La palabra gatillo `mgwarm` activa la paleta cálida y el acabado pixel art aprendidos.

## Capacidades

- Conversión de ortofotos aéreas 2D preproyectadas en isométrico a pixel art isométrico con paleta cálida.
- Preservación del trazado de calles, la disposición de edificaciones y la distinción entre césped, matorral y suelo expuesto de la imagen de entrada.
- Extrusión de volúmenes, tejados y fachadas alineados con el plano del suelo.
- Control de estilo mediante la palabra gatillo `mgwarm` y un prompt de texto que describe el restyling.
- Generación image-to-image con 4 pasos de inferencia y guidance scale de 1.0.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo de imagen.
- Capacidades multilingües no documentadas; los prompts de ejemplo están en inglés.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la edición de imagen.

## Casos de uso

- Visualización urbana estilizada: a partir de ortofotos municipales preproyectadas en isométrico, generar mapas pixel art para presentaciones, webs o material divulgativo, manteniendo el trazado real de calles y edificaciones.
- Generación de assets para videojuegos: producir tiles isométricos de pixel art coherentes con la geometría de una ciudad real, útiles como base para entornos de juego con ambientación urbana.
- Cartografía lúdica y educativa: crear mapas estilizados de barrios o municipios para talleres de geografía, planificación participativa o divulgación del territorio.
- Prototipado rápido de estilos visuales: evaluar la viabilidad de una estética pixel art isométrica sobre datos geoespaciales antes de invertir en arte manual, gracias a la inferencia en 4 pasos.
- Enriquecimiento de datasets sintéticos: generar pares satélite → pixel art adicionales para entrenar o aumentar otros modelos de traducción de estilo, partiendo de ortofotos existentes.
- Producción de material editorial y marketing: ilustraciones de ciudades en pixel art para portadas, campañas o publicaciones, con control de la paleta cálida mediante `mgwarm`.
- Investigación en traducción de estilo condicionada por geometría: estudiar cómo un LoRA de bajo rango puede aprender a respetar la estructura del suelo en tareas de restyling image-to-image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta una evaluación cualitativa satisfactoria en 58 de 58 imágenes probadas, sin métricas de fidelidad geométrica ni afirmación de desempeño en otras regiones.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base FLUX.2 Klein 4B en BF16 requiere del orden de 8-10 GB de VRAM para inferencia a 1024 × 1024; el adaptador LoRA añade una huella mínima (0,1 GB en disco).
- GPU recomendadas: NVIDIA A100, H100, L40S o RTX 4090 para BF16; GPUs con soporte BF16 y al menos 12 GB de VRAM para margen.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 4080/4070 Ti Super con 16 GB; en GPUs de 8 GB requeriría cuantización o descarga parcial, no documentada por el autor.
- Opciones de despliegue: diffusers con `Flux2KleinPipeline` (procedimiento oficial del autor), con dependencias `diffusers`, `transformers`, `accelerate`, `peft`, `huggingface_hub` y `pillow`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de difusión.
- Latencia y throughput: no disponibles de forma oficial; la inferencia se realiza en 4 pasos con guidance scale 1.0, lo que reduce el coste frente a muestreos de 20-50 pasos típicos en modelos de difusión.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gtmedics_sat_to_pixel_klein-4b_v1 | LoRA sobre difusión | 4.000 M (base) | 1024 × 1024 px | Apache 2.0 | Hugging Face |
| FLUX.2 Klein 4B (base) | Difusión image-to-image | 4.000 M | 1024 × 1024 px | Sujeta a condiciones del autor | Hugging Face |
| LoRA pixel art genéricos sobre FLUX | LoRA sobre difusión | Variable | 1024 × 1024 px | Variable | Hugging Face |
| Modelos de traducción satélite → mapa (p. ej. pix2pix/CycleGAN) | GAN condicional | Decenas de millones | Resolución variable | Variable | Repositorios académicos |

La comparación directa con otros LoRA de pixel art no está disponible en la información proporcionada; las alternativas GAN clásicas para traducción satélite → mapa no ofrecen el mismo control de estilo ni la misma calidad de detalle, pero sí métricas de fidelidad geométrica más establecidas.

## Limitaciones y advertencias

- El adaptador espera una entrada muy específica: ortofoto 1024 × 1024 px en RGB, ya rotada a azimut −15° y comprimida verticalmente a elevación −45°. Recortes nadir convencionales (norte arriba, proporción 1:1 en el suelo) quedan fuera de la distribución de entrenamiento y producen resultados inconsistentes.
- La evaluación es cualitativa (58 de 58 imágenes consideradas satisfactorias por el autor), sin métricas de fidelidad geométrica ni validación en regiones distintas a la del conjunto de entrenamiento.
- Riesgo de alucinación visual: el modelo puede inventar edificaciones, vegetation o detalles ausentes en la ortofoto original, especialmente en zonas con poca textura o ambigüedad.
- Sesgo geográfico: el entrenamiento usa ortofotos municipales de una región concreta (Imagen_2023, Web Mercator zoom 20); el rendimiento en otras latitudes, densidades urbanas o tipos de cubierta no está documentado.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial está condicionado por la licencia del modelo base FLUX.2 Klein 4B de Black Forest Labs, que debe verificarse por separado.
- El modelo no es apto para usos que requieran precisión cartográfica o mediciones: es una interpretación estilizada, no una reconstrucción fiel.
- No se documentan sesgos demográficos ni de contenido más allá de los derivados del dataset de ortofotos; al ser un modelo de imagen, puede reproducir estereotipos visuales presentes en los datos de entrenamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drguilhermeapolinario/gtmedics_sat_to_pixel_klein-4b_v1
- Modelo base FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Notebook de inferencia (Colab): inferencia_colab.ipynb (referenciado en la model card)
- AI Toolkit (herramienta de entrenamiento): https://github.com/ostris/ai-toolkit
- Librería diffusers: https://github.com/huggingface/diffusers
