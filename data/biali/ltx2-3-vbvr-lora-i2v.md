# biali/Ltx2.3-VBVR-lora-I2V

## Resumen

Ltx2.3-VBVR-lora-I2V es un adaptador LoRA de ajuste fino sobre el modelo base Lightricks/LTX-2.3 (22B), orientado a la generación de vídeo a partir de imagen (image-to-video, I2V) con un énfasis explícito en el razonamiento lógico y físico de la escena. Lo publica el usuario biali bajo el paraguas del proyecto VBVR (A Very Big Video Reasoning Suite), un conjunto de datos de aproximadamente un millón de vídeos etiquetados con 100 categorías de tareas de razonamiento (trayectorias de objetos, colisiones, gravedad, relaciones causales y espaciales). El adaptador no introduce una arquitectura nueva: hereda la del LTX-2.3 de Lightricks y solo modifica un subconjunto de módulos de atención y feed-forward mediante LoRA de rango 32.

El problema que aborda es la pérdida de coherencia física y temporal en la generación de vídeo condicionada por imagen cuando los prompts describen interacciones complejas entre varios objetos. El LoRA se entrena en tres etapas (96K, 240K y 390K vídeos) para reforzar la dinámica de movimiento, la consistencia temporal y el control de ritmo, manteniendo el resto de capacidades del modelo base. Es relevante ahora porque el ecosistema de generación de vídeo open source está migrando hacia adaptadores especializados de bajo coste que se pueden apilar sobre modelos grandes ya desplegados, sin necesidad de reentrenar los 22B de parámetros completos.

El repositorio ocupa 2,1 GB y se distribuye en formato diffusers, con licencia comunitaria LTX-2 (no plenamente permisiva). Los idiomas declarados en la model card son inglés y chino. No se han publicado resultados cuantitativos de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusión para vídeo (base LTX-2.3, 22B) |
| Parámetros totales | no disponible (adaptador LoRA de rango 32; el modelo base tiene 22B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (entrenado en BF16; el adaptador puede combinarse con cuantizaciones del modelo base, no especificadas) |
| Idiomas soportados | en, zh |
| Licencia | ltx-2-community-license-agreement (other) |
| Formato de pesos | diffusers (adaptador LoRA; el repositorio pesa 2,1 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LTX-2.3, un modelo de difusión para generación de vídeo de 22B parámetros desarrollado por Lightricks. El LoRA tiene rango 32 y se entrena en precisión mixta BF16 con optimizador AdamW, learning rate 1e-4 (5e-5 en la tercera etapa), scheduler coseno, batch efectivo de 16 mediante acumulación de gradientes y recorte de norma de gradiente a 1.0. Los módulos objetivo son `to_q`, `to_k`, `to_v`, `to_out.0`, `ff.net.0.proj` y `ff.net.2`; en la etapa 3 se congelan los módulos feed-forward y solo se ajustan los de atención.

El entrenamiento se estructura en tres fases sobre el dataset VBVR: una primera con 96K vídeos generales, una segunda con 240K y una tercera con 240K vídeos generales más 150K de razonamiento de alta dificultad. El autor indica que preprocesó el millón de vídeos completo del dataset oficial y muestrea aleatoriamente durante el entrenamiento para preservar diversidad, y que eligió rango 32 explícitamente para evitar olvido catastrófico asociado a rangos excesivamente grandes. El dataset cubre 100 categorías de tareas con unas 10.000 variantes cada una, centradas en trayectorias de objetos, razonamiento físico, relaciones causales y relaciones espaciales.

## Capacidades

- Generación de vídeo condicionada por imagen (I2V) con el modelo base LTX-2.3.
- Comprensión de prompts complejos con múltiples objetos, condiciones espaciales detalladas y secuencias temporales.
- Dinámica de movimiento mejorada: aceleración, deceleración y curvas de trayectoria físicamente plausibles.
- Consistencia temporal de apariencia, iluminación y escena a lo largo de la secuencia, con reducción de parpadeo y artefactos entre fotogramas.
- Control preciso de ritmo: duración de acciones, cadencia y sincronización entre elementos móviles según la semántica del prompt.
- Interacción multiobjeto: colisiones, seguimiento, evasión y movimientos coordinados.
- Estabilidad de cámara y encuadre durante toda la secuencia.
- Soporte multilingüe limitado a inglés y chino según la model card.

## Casos de uso

- Previsualización de animáticas en producción audiovisual: a partir de un fotograma clave y un prompt descriptivo, el adaptador genera una secuencia con movimiento plausible que sirve para validar encuadre y ritmo antes del render final.
- Simulación educativa de física: generación de clips que ilustran colisiones, caída libre o reacciones en cadena para material didáctico, aprovechando la mejora en razonamiento físico del entrenamiento VBVR.
- Prototipado de videojuegos: creación de cinemáticas o animaciones de objetos interactuando (persecuciones, choques, trayectorias) a partir de una imagen de concepto, sin pipeline de animación manual.
- Publicidad y redes sociales: conversión de una imagen de producto en un clip corto con movimiento de cámara estable y control de ritmo, útil para variantes creativas rápidas.
- Visualización de guiones técnicos: traducción de descripciones textuales de procesos (ensamblaje, movimiento de piezas) a vídeo para documentación o formación interna.
- Investigación en razonamiento visual: uso del adaptador como referencia para estudiar hasta qué punto un LoRA de vídeo mejora la coherencia física frente al modelo base, comparando las salidas de las etapas 240K y 390K que el autor publica como demos.
- Generación de datos sintéticos para entrenamiento: producción de clips con trayectorias etiquetables que alimenten otros modelos de percepción o de razonamiento temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye comparativas cualitativas en vídeo (modelo original frente a las etapas de 240K y 390K), sin métricas numéricas como FVD, CLIP score o precisión de razonamiento.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 2,1 GB, pero la inferencia requiere cargar el modelo base LTX-2.3 de 22B, que domina los requisitos de memoria.
- VRAM estimada: no disponible de forma oficial; un transformer de difusión de 22B en BF16 exige del orden de decenas de GB, por lo que no cabe en GPUs de consumo de 24 GB sin cuantización o descarga por etapas.
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo base, se orienta a A100/H100 o GPUs profesionales con memoria amplia.
- Despliegue: la librería declarada es diffusers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| biali/Ltx2.3-VBVR-lora-I2V | LoRA I2V sobre LTX-2.3 | Adaptador rango 32 sobre base 22B | no disponible | LTX-2 community | Hugging Face |
| Lightricks/LTX-2.3 (base) | Modelo de difusión de vídeo | 22B | no disponible | LTX-2 community | Hugging Face |
| Alternativas de la misma categoría (p. ej. otros LoRA de razonamiento físico para vídeo) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre el adaptador y el modelo base más allá de las demos cualitativas del autor.

## Limitaciones y advertencias

- No se han publicado métricas objetivas de calidad ni de mejora frente al modelo base; la evidencia es únicamente cualitativa.
- El adaptador hereda los sesgos del dataset VBVR y del modelo LTX-2.3, no documentados en la información disponible.
- Riesgo de alucinación visual: el modelo puede generar movimientos físicamente imposibles o inconsistencias si el prompt excede la distribución de entrenamiento.
- Idiomas limitados a inglés y chino; los prompts en castellano no están cubiertos explícitamente.
- La licencia ltx-2-community-license-agreement no es una licencia open source permisiva; conviene revisar sus términos antes de uso comercial.
- El repositorio no tiene descargas ni likes y fue creado y actualizado en la misma fecha, lo que sugiere escasa validación por parte de la comunidad.
- No se documentan requisitos de hardware ni pasos de inferencia reproducibles, lo que dificulta la puesta en producción.
- El autor indica que preprocesó el millón de vídeos del dataset, pero no detalla la composición final ni posibles filtrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biali/Ltx2.3-VBVR-lora-I2V
- Modelo base: https://huggingface.co/Lightricks/LTX-2.3
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE
- Dataset VBVR: https://video-reason.com/
- Repositorio LTX-2: https://github.com/Lightricks/LTX-2
