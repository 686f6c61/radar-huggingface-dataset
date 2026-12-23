# MAIN-Lab/clip-vit-b16-wildlife

## Resumen

CLIP ViT-B/16 · wildlife es un modelo de clasificación de imágenes de MAIN-Lab, obtenido mediante destilación de conocimiento desde SigLIP 2 giant (el "profesor") sobre el CLIP ViT-B/16 de OpenAI (el "alumno"). Su tarea concreta es nombrar animales en fotografías de cámaras trampa, un caso de uso con condiciones duras: imágenes nocturnas, animales parcialmente ocultos y fondos cambiantes. El entrenamiento no utilizó etiquetas humanas en la función de pérdida, solo las probabilidades del profesor; las etiquetas humanas se emplearon únicamente para seleccionar hiperparámetros en validación y para puntuar.

El resultado es un modelo pequeño (86,2 M de parámetros, 172 MB) que alcanza un Macro-F1 de 70,6 en un conjunto de test de 2.743 fotos de 9 emplazamientos no vistos, frente a 54,4 del CLIP original y 69,2 del profesor SigLIP 2 giant. La mejora es especialmente marcada de noche (55,6 % de acierto frente a 26,9 % del CLIP base) y reduce las falsas alarmas en fotos vacías del 93,6 % al 28,0 %. Es relevante porque demuestra que un modelo de 86 M puede igualar en la práctica a un profesor mucho mayor en un dominio estrecho, con un coste de inferencia de 2,3 ms por recorte en una T4 frente a 74 ms del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (Vision Transformer, parche 16x16) como codificador de imagen de CLIP; se conserva solo la mitad visual |
| Parametros totales | 86.201.361 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,2 GB) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de clase están en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de la mitad visual de `openai/clip-vit-base-patch16`, con entrada de 224 px. La pérdida de entrenamiento es la divergencia KL entre las probabilidades del alumno y las del profesor SigLIP 2 giant, sin etiquetas humanas en la pérdida. Se entrenó con 14.682 recortes sin etiquetar procedentes de Caltech Camera Traps, excluyendo cualquier imagen de los emplazamientos de test. Se seleccionó la época 7 mediante validación sobre 635 fotos.

Una innovación operativa destacable es que el modelo **requiere un paso de zoom previo**: el script `wildclip.py` localiza primero el animal con Grounding DINO base (modelo separado, descargado en el primer uso), recorta y aclara la foto, y después la clasifica. Este paso no está incluido en las cifras de tamaño ni de velocidad del modelo. Originalmente el profesor iba a ser Gemma 4 E4B, pero su rendimiento en validación fue demasiado bajo y se cambió el profesor antes de puntuar ninguna foto de test.

## Capacidades

- Clasificación de imágenes en 17 clases: opossum, raccoon, coyote, bobcat, cat, dog, squirrel, rabbit, skunk, bird, rodent, deer, fox, cow, other, car y empty.
- Solo 12 clases tienen suficientes fotos de test (25 o más) para ser evaluadas; rodent, deer, fox, cow y other no se miden.
- Detección implícita de fotos vacías (clase `empty`), con una tasa de falsas alarmas del 28,0 %.
- Funciona mejor con el pipeline de dos etapas (Grounding DINO + recorte/brillo + CLIP), no como clasificador directo de la foto completa.
- No dispone de generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- **Monitorización de fauna con cámaras trampa**: clasificar automáticamente las fotos nocturnas y diurnas de una red de cámaras, con 70,6 de Macro-F1 y 55,6 % de acierto nocturno, sustituyendo la revisión manual de miles de imágenes.
- **Filtrado de fotos vacías en pipelines de campo**: usar la clase `empty` para descartar imágenes sin animal antes de pasar a un modelo mayor o a un revisor humano; la tasa de falsas alarmas del 28 % lo hace adecuado como primer filtro, no como decisión final.
- **Preetiquetado para anotación humana**: generar etiquetas preliminares sobre recortes de Caltech Camera Traps o datasets similares para acelerar el etiquetado, dado su coste de 2,3 ms por recorte en una T4.
- **Despliegue en hardware modesto**: al ocupar 172 MB y ejecutarse en una T4 a 2,3 ms por recorte, cabe en GPUs de consumo y en estaciones de campo con GPU integrada, algo inviable para el profesor SigLIP 2 giant.
- **Investigación en destilación de dominio**: servir de referencia reproducible para estudiar cómo un alumno de 86 M iguala a un profesor mucho mayor en una tarea estrecha (empate global, p = 0,06; victoria nocturna, p = 0,0003).
- **Sistemas de alerta temprana en zonas del suroeste de Estados Unidos**: detectar presencia de coyote, bobcat o zorrillo en cámaras de seguimiento, siempre con revisión humana por las debilidades en bird (F1 47,5) y skunk (58,0).

## Benchmarks y rendimiento

Test: 2.743 fotos de 9 emplazamientos no vistos, 1.303 de ellas nocturnas.

| Modelo | Macro-F1 [IC 95 %] | Acierto noche, % | Acierto día, % | Falsas alarmas en fotos vacías | Animales perdidos |
|---|---|---|---|---|---|
| CLIP ViT-B/16 original | 54,4 [52,4; 56,2] | 26,9 | 60,4 | 93,6 % | 1,4 % |
| **Este modelo** | **70,6** [68,8; 72,3] | **55,6** | 79,0 | 28,0 % | 10,7 % |
| SigLIP 2 giant (profesor) | 69,2 [67,5; 70,8] | 51,7 | 80,1 | 37,6 % | 9,6 % |
| BioCLIP 2 | 56,3 [54,5; 57,9] | 47,4 | 49,7 | 100 % | 0 % |
| Gemma 4 E4B (foto completa) | 34,3 [32,5; 36,0] | 22,7 | 45,8 | 12,8 % | 30,5 % |

El modelo empata con el profesor en global (p = 0,06) y gana de noche (p = 0,0003). Es 12 veces más pequeño que el profesor y 32 veces más rápido por recorte en una T4 (2,3 ms frente a 74 ms).

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para el modelo en safetensors (172 MB de pesos) en fp32/fp16; hay que sumar el coste de Grounding DINO base, que se descarga aparte y no está cuantificado en la información disponible.
- GPU recomendadas: una NVIDIA T4 es suficiente (2,3 ms por recorte); también cabe en GPUs de consumo con suficiente memoria para el pipeline completo.
- Cabe en GPU de consumo: sí, al tratarse de un ViT-B/16 de 86 M de parámetros.
- Opciones de despliegue: `transformers` + `torch` + `pillow` + `safetensors` + `huggingface_hub`, según el script `wildclip.py` del repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: 2,3 ms por recorte en una T4 (sin contar el paso de zoom con Grounding DINO).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Macro-F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CLIP ViT-B/16 wildlife) | 86,2 M | imagen 224 px | 70,6 | MIT | Hugging Face |
| CLIP ViT-B/16 original | 86,2 M (mitad visual) | imagen 224 px | 54,4 | MIT | Hugging Face |
| SigLIP 2 giant (profesor) | no disponible | no disponible | 69,2 | Apache-2.0 | no disponible en la información |
| BioCLIP 2 | no disponible | no disponible | 56,3 | no disponible | no disponible en la información |
| Gemma 4 E4B | no disponible | foto completa | 34,3 | no disponible | no disponible en la información |

## Limitaciones y advertencias

- La noche sigue siendo difícil: casi la mitad de las fotos nocturnas se clasifican mal (55,6 % de acierto).
- El modelo aprendió las cámaras del suroeste de Estados Unidos; se espera peor rendimiento en otras regiones.
- Clases más débiles: bird (F1 47,5) y skunk (58,0). No debe usarse en solitario para decisiones sobre fauna o seguridad.
- Cinco clases (rodent, deer, fox, cow, other) no se midieron por falta de fotos de test suficientes.
- El pipeline necesita el paso de zoom con Grounding DINO base; sin él, el rendimiento no está garantizado y el coste de ese paso no se incluye en las cifras de tamaño y velocidad.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay falsas alarmas del 28,0 % en fotos vacías y un 10,7 % de animales perdidos.
- Licencia MIT, igual que el CLIP de OpenAI; el profesor SigLIP 2 es Apache-2.0 y las fotos de Caltech Camera Traps están alojadas por LILA BC (conviene revisar sus términos para uso comercial).
- El profesor se cambió de Gemma 4 E4B a SigLIP 2 giant antes de puntuar el test, lo que conviene tener en cuenta al interpretar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/MAIN-Lab/clip-vit-b16-wildlife
- Sitio del laboratorio: https://main-lab.pages.dev
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch16
- Dataset de fotos: Caltech Camera Traps, alojado por LILA BC (enlace directo no disponible en la información proporcionada)
