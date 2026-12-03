# FresnelIA/fresnel-ia

## Resumen

Fresnel IA — Arthur es un proyecto personal de investigación desarrollado por un autor independiente bajo el nombre FresnelIA, con sede en los Vosgos (Francia). No se trata de un modelo único, sino de una familia de módulos entrenados íntegramente desde cero sobre hardware de consumo (una RTX 4070 de 12 GB y una RTX 2060 de 6 GB), sin reutilizar pesos de modelos preentrenados externos. El repositorio de Hugging Face no contiene pesos: la model card indica explícitamente que "les poids ne sont pas publiés pour l'instant", por lo que el tamaño del repo es de 0.0 GB.

El proyecto cubre seis capacidades distintas: generación de imagen a 256 × 256 (IMAGE V10, 379 M de parámetros), animación de vídeo de 16 fotogramas (46 M), anotación de imágenes (Annotateur V2), síntesis de voz en francés (VOIX V2), reconocimiento de voz (Écoute, con aproximadamente un 21 % de errores) y dos módulos de lenguaje experimental (TEXTE V2, 508 M de parámetros, y CODE, 560 M). La relevancia del proyecto es fundamentalmente metodológica y divulgativa: documenta el coste real de entrenar desde cero con recursos limitados y publica las cifras de progreso entre versiones.

Los idiomas declarados son francés e inglés, aunque las capacidades descritas se centran en el francés. La licencia es "other", sin texto de licencia publicado, lo que impide determinar condiciones de uso comercial. La información disponible es escasa, no hay benchmarks independientes y el propio autor reconoce que las evaluaciones son internas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor no detalla la arquitectura de ningun modulo) |
| Parametros totales | Modulos separados: IMAGE V10 379 M, Movimiento 46 M, TEXTE V2 508 M, CODE 560 M; Annotateur V2, VOIX V2 y Ecoute sin cifra publicada |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | other (sin texto de licencia publicado) |
| Formato de pesos | No disponible; los pesos no estan publicados |

## Arquitectura y entrenamiento

No se especifica la arquitectura de ninguno de los módulos: la model card no menciona si se trata de transformers, difusión, GAN, arquitecturas híbridas ni detalles de atención. Lo que sí se documenta es el proceso de escalado del módulo de imagen: en diez versiones pasó de 23 M a 379 M de parámetros y de 7 000 a aproximadamente 1,76 millones de imágenes de entrenamiento. Desde la versión V7 el tamaño queda estancado porque 379 M es el máximo entrenable en una RTX 4070 de 12 GB según el autor.

Los datos de entrenamiento declarados son Open Images (licencia CC BY 2.0) para las fotos, descritas en parte por el propio anotador del proyecto, y la SIWIS French Speech Synthesis Database (Honnet et al., 2017, CC BY 4.0) para la voz, con pronunciación basada en Lexique 4.1 (lexique.org, New, Pallier et al.). No se indica el número de tokens de texto, la composición del corpus lingüístico, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de imagen a partir de texto a resolución 256 × 256 (módulo IMAGE V10); el autor reconoce que los rostros aún salen deformados.
- Animación de vídeo: convierte una imagen en 16 fotogramas (unos 2 segundos) mediante el módulo Movimiento de 46 M de parámetros.
- Anotación o captioning de imágenes: el módulo Annotateur V2 produce descripciones de una frase; según el autor, acierta aproximadamente 15 de cada 25.
- Síntesis de voz en francés (VOIX V2), con un ejemplo de audio publicado en el repositorio.
- Reconocimiento de voz en francés (Écoute), con una tasa de error aproximada del 21 %.
- Conversación en francés (TEXTE V2, 508 M de parámetros), en estado experimental.
- Completado de funciones Python (CODE, 560 M de parámetros), en estado experimental.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, modo thinking ni capacidades de audio más allá de la síntesis y el reconocimiento descritos.

## Casos de uso

- Investigación sobre entrenamiento desde cero: el proyecto sirve como referencia reproducible de qué resultados se obtienen con 18 GB de VRAM total y datasets de licencia libre, útil para quienes planifican experimentos con presupuesto reducido.
- Docencia y divulgación técnica: la tabla de evolución V1 a V10 del módulo de imagen permite ilustrar empíricamente la relación entre parámetros, volumen de datos y calidad en un curso de aprendizaje automático.
- Prototipado de descripción automática de imágenes en francés: el Annotateur V2 puede emplearse para generar metadatos preliminares en catálogos pequeños, asumiendo una precisión aproximada del 60 % y revisión humana posterior.
- Pruebas de concepto de TTS francés: VOIX V2 permite generar locuciones de prueba para maquetas de aplicaciones antes de contratar un servicio comercial.
- Experimentación con reconocimiento de voz en francés: el módulo Écoute, pese a su 21 % de error, es adecuado para validar pipelines de transcripción en entornos controlados donde la corrección manual sea viable.
- Generación de ilustraciones de baja resolución: IMAGE V10 puede producir bocetos de 256 × 256 para ideación rápida, siempre que no se requieran rostros realistas.
- Completado de código en entornos de aprendizaje: el módulo CODE de 560 M puede servir para autocompletar ejercicios de Python en herramientas didácticas, dado su carácter experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que solo realiza evaluaciones internas y que no cuenta con validación independiente. Las únicas métricas publicadas son cualitativas o parciales: 15 descripciones correctas de 25 en el anotador y aproximadamente un 21 % de error en el reconocimiento de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia, el entrenamiento se realizó con una RTX 4070 de 12 GB y una RTX 2060 de 6 GB, y el módulo de imagen de 379 M de parámetros se estancó por el límite de 12 GB durante el entrenamiento.
- GPU recomendadas: no disponibles; el autor solo documenta las dos GPU de consumo empleadas en el desarrollo.
- Cabe en GPU de consumo: previsiblemente sí para los módulos de menos de 600 M de parámetros, pero no hay pesos publicados que permitan verificarlo.
- Opciones de despliegue: no disponible; sin pesos publicados no es posible usar vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables directamente, ya que el proyecto combina generación de imagen, voz y texto en módulos propios entrenados desde cero, y no publica pesos ni resultados que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos no están publicados, por lo que el modelo no es utilizable ni reproducible por terceros en la actualidad.
- La licencia es "other" sin texto publicado: no se puede determinar si se permite uso comercial, modificación o redistribución.
- Evaluación exclusivamente interna y sin validación independiente; el propio autor advierte que los resultados mostrados son representativos y no una selección sistemática.
- Calidad limitada en varias tareas: rostros deformados en generación de imagen, aproximadamente un 21 % de error en reconocimiento de voz y un 40 % de descripciones incorrectas en el anotador.
- Los módulos de texto y código están marcados como experimentales, sin datos de contexto, tokens de entrenamiento ni benchmarks.
- Cobertura lingüística real centrada en francés; el inglés figura como idioma declarado pero no se documentan evaluaciones en esa lengua.
- Riesgo de alucinación no cuantificado en los módulos de texto y anotación.
- Sin información sobre sesgos del dataset Open Images más allá de su licencia CC BY 2.0.
- Proyecto personal en desarrollo activo: las capacidades y cifras pueden cambiar entre versiones sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/FresnelIA/fresnel-ia
- Journal de desarrollo en X: https://x.com/ProjetFresnel
- Open Images (dataset de imágenes, CC BY 2.0): https://storage.googleapis.com/openimages/web/index.html
- SIWIS French Speech Synthesis Database (Honnet et al., 2017, CC BY 4.0): https://datashare.ed.ac.uk/handle/10283/2353
- Lexique 4.1 (lexique.org, New, Pallier et al.): http://www.lexique.org
