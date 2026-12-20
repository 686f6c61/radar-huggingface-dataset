# kmewhort/finger-painting-sketchnet

## Resumen

SketchNet es un modelo de reconocimiento de dibujos a mano alzada desarrollado por Kent Mewhort (usuario `kmewhort` de Hugging Face) dentro de su proyecto Finger Painting, una instalación de arte interactivo. El sistema recibe una secuencia ordenada de trazos (coordenadas y marcas temporales) y predice la etiqueta del objeto dibujado entre 1.124 etiquetas en inglés, pudiendo sugerir un nombre antes de que el usuario levante el bolígrafo y revisarlo cuando el dibujo está completo.

El repositorio distribuye dos variantes: un transformer en streaming (`runtime/sketchnet.pt`) pensado para inferencia incremental durante el trazo, y un modelo de ocho capas con estados ocultos agregados (`read2/pooled.pt`) para dibujos terminados, que puede combinarse de forma adaptativa con un clasificador visual basado en SigLIP 2 So400m congelado. Se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado a una aplicación concreta más que a uso general.

Su relevancia es limitada fuera del contexto del proyecto: no es un modelo de lenguaje ni un modelo multimodal generalista, sino un clasificador de trazos entrenado con QuickDraw y TU-Berlin y evaluado también sobre un conjunto propio de 149 objetos de festival. La licencia no está declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en streaming (variante `runtime`) y modelo de 8 capas con pooling de estados ocultos (variante `read2/pooled.pt`); cascada opcional con SigLIP 2 So400m congelado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: secuencia ordenada de trazos con coordenadas y timestamps) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch state dict y arrays NumPy) |
| Idiomas soportados | no disponible (las etiquetas de salida son 1.124 etiquetas en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dict (`.pt`) y NumPy (`.npz`) |

## Arquitectura y entrenamiento

La variante de streaming es un transformer que procesa trazos de forma incremental, con vocabulario de etiquetas ordenado (`vocab.npz`) que debe respetarse en el mismo orden. La variante `read2/pooled.pt` es un modelo de ocho capas sobre trazos que agrega los estados ocultos (pooling) para clasificar dibujos completos. El repositorio incluye además cabeceras auxiliares (`heads_v1.npz`, `heads_v2.npz`) para juicios como escritura, múltiples objetos y añadidos, así como un readout calibrado y un ajuste de dominio (`read2/readout.pt`, `read2/style.pt`) para la cascada opcional con SigLIP 2 So400m.

El modelo pooled recibió 2.000 actualizaciones adicionales con ejemplos de entrenamiento de QuickDraw y TU-Berlin. El readout visual utiliza características de imagen congeladas de SigLIP 2 So400m. Un clasificador de dominio separado incluyó 471 ejemplos de festival sin revisar. No se detalla en la información disponible el número total de tokens, la composición completa del dataset ni si hubo etapas de RLHF o DPO (en un clasificador de trazos no es el mecanismo habitual).

## Capacidades

- Reconocimiento de dibujos a mano alzada a partir de trazos con coordenadas y marcas temporales.
- Predicción incremental durante el trazo (sugerencia antes de levantar el bolígrafo) y revisión al completar el dibujo.
- Clasificación sobre 1.124 etiquetas en inglés.
- Cabeceras auxiliares para detectar escritura, múltiples objetos y añadidos.
- Cascada opcional con un codificador visual (SigLIP 2 So400m) para dibujos terminados.
- Agrupación de trazos y coeficientes de propiedad calculados en cliente (`browser/*.json`).
- No es un modelo de generación de texto ni soporta tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Reconocimiento incremental en lienzos interactivos: el transformer de streaming permite sugerir una etiqueta mientras el usuario dibuja, usando la secuencia de trazos con timestamps para actualizar la predicción sin esperar al final.
- Clasificación de dibujos completados en aplicaciones educativas: la variante `read2/pooled.pt` clasifica dibujos terminados sobre 1.124 etiquetas, adecuada para juegos de adivinanza o ejercicios de vocabulario en inglés.
- Filtrado de escritura frente a dibujo: las cabeceras auxiliares (`heads_v1.npz`, `heads_v2.npz`) permiten distinguir trazos de escritura de objetos dibujados, útil para enrutar la entrada en una aplicación de canvas.
- Detección de dibujos con varios objetos: la cabecera de múltiples objetos ayuda a decidir si conviene segmentar la escena antes de clasificar.
- Integración en instalaciones de arte interactivo: el proyecto Finger Painting (kiosco con FLUX) usa este componente dentro de un runtime mayor; el modelo se descarga con `python -m engine.scripts.download_models --group recognition`.
- Evaluación de modelos de sketch recognition: los conjuntos QuickDraw y TU-Berlin y el slice de festival permiten reproducir comparativas de precisión entre la variante pooled y la combinación adaptativa con SigLIP 2.
- Clasificación asistida por imagen en dibujos terminados: la cascada con SigLIP 2 So400m congelado mejora la precisión en TU-Berlin (3.443/4.000 frente a 2.851/4.000 del modelo pooled), a costa de precisión en QuickDraw.

## Benchmarks y rendimiento

Resultados publicados en la model card (coincidencias de mismo concepto con sinónimos):

| Conjunto de prueba (dibujo terminado) | Pooled strokes | Combinación adaptativa |
|---|---:|---:|
| QuickDraw | 3.888 / 4.980 | 3.352 / 4.980 |
| TU-Berlin | 2.851 / 4.000 | 3.443 / 4.000 |
| Objetos de festival | 28 / 149 | 55 / 149 |

La combinación adaptativa sacrifica precisión en QuickDraw a cambio de mejorar en TU-Berlin y en el slice de festival. El slice de festival es pequeño (149 ejemplos) y los solapamientos entre varias personas siguen siendo difíciles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,1 GB, por lo que el modelo cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con unos pocos GB de VRAM debería bastar, pero no se especifican requisitos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX o incluso en CPU, aunque no hay datos confirmados.
- Opciones de despliegue: no hay integración con vLLM, llama.cpp, Ollama ni TGI; la inferencia se realiza con PyTorch mediante `engine/recognition_trial.py` y los archivos fijados por el instalador del proyecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. Como referencia interna, el propio repositorio compara su variante pooled con la combinación adaptativa (pooled + SigLIP 2 So400m) en la tabla de benchmarks anterior. No hay datos de parámetros, contexto ni licencia de alternativas como SketchRNN o clasificadores de QuickDraw en la información proporcionada.

## Limitaciones y advertencias

- El slice de festival es pequeño (149 ejemplos) y los solapamientos entre varias personas siguen siendo un caso difícil.
- La combinación adaptativa reduce la precisión en QuickDraw respecto a la variante pooled.
- La licencia no está declarada en el repositorio; el autor remite a los términos de los modelos y datasets subyacentes (QuickDraw, TU-Berlin, SigLIP 2) antes de cualquier uso.
- El modelo predice etiquetas en inglés; no hay información sobre otros idiomas.
- La model card advierte explícitamente de no usar las predicciones para inferir rasgos sensibles ni para moderar contenido automáticamente.
- Es un componente de un proyecto mayor (Finger Painting): el runtime integrado y los logs de experimentos requieren acceso al repositorio del proyecto, no solo a los archivos de Hugging Face.
- No se incluyen logs de sesiones de visitantes ni imágenes de entrenamiento en el repositorio.
- Riesgo de alucinación y sesgos: no disponible; al ser un clasificador de trazos, el riesgo relevante es la clasificación errónea, no la generación de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kmewhort/finger-painting-sketchnet
- Proyecto Finger Painting (rama `finger-painting-revamp`): https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp
- Notas de experimento (evaluación y limitaciones): https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp/docs/experiments/2026-12-15-read2.md
- SigLIP 2 So400m (dependencia para la ruta de imagen): https://huggingface.co/google/siglip2-so400m-patch14-384
