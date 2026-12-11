# AdityaJoglekar/Ortho2CAD_SFT_RL

## Resumen

Ortho2CAD_SFT_RL es un modelo de visión-lenguaje publicado por Aditya Joglekar (con Amit Regmi, Kenji Shimada y Levent Burak Kara como coautores) que aborda la generación automática de modelos CAD 3D a partir de dibujos ortográficos. El modelo se presenta como el artefacto entrenado del trabajo de investigación "Ortho2CAD: 3D CAD generation from orthographic drawings using vision language models", disponible en arXiv con el identificador 2607.08891. El repositorio de Hugging Face ocupa 27,9 GB y se distribuye bajo licencia Apache 2.0.

El nombre del checkpoint indica un pipeline de ajuste supervisado (SFT) seguido de aprendizaje por refuerzo (RL), una combinación habitual para especializar modelos de visión-lenguaje en tareas de razonamiento estructurado y generación de secuencias. La tarea objetivo —convertir vistas ortográficas 2D en geometría CAD 3D— es relevante para ingeniería inversa, digitalización de planos y automatización de flujos de diseño mecánico, donde la transcripción manual de planos a CAD consume gran cantidad de horas.

La información pública disponible es muy limitada: la model card únicamente enlaza al repositorio de GitHub y al paper, y no detalla arquitectura, número de parámetros, longitud de contexto ni datos de entrenamiento. Esta ficha recoge lo verificable y marca explícitamente como "no disponible" todo aquello que no figura en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión-lenguaje; detalles no especificados) |
| Parámetros totales | no disponible (el repo ocupa 27,9 GB, lo que sugiere pesos de gran tamaño, posiblemente con múltiples precisiones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |
| Pipeline declarado | no disponible |
| Fecha de creación | 2026-10-28 |
| Última actualización | 2026-11-03 |

## Arquitectura y entrenamiento

No se detalla la arquitectura en la información proporcionada. Por el nombre del checkpoint (`SFT_RL`) y la naturaleza de la tarea, se infiere un modelo de visión-lenguaje entrenado en dos fases: un ajuste supervisado inicial sobre pares (vistas ortográficas, representación CAD) y una fase posterior de aprendizaje por refuerzo, presumiblemente orientada a mejorar la validez sintáctica y geométrica de las secuencias CAD generadas. Esta inferencia no está confirmada por la model card.

Tampoco se especifican el volumen de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El paper enlazado (arXiv 2607.08891) es la fuente indicada para obtener estos detalles.

## Capacidades

- Generación de modelos CAD 3D a partir de imágenes de dibujos ortográficos (vistas frontal, superior y lateral).
- Procesamiento de entrada visual (visión) combinado con generación de secuencias estructuradas.
- Razonamiento espacial orientado a la reconstrucción de geometría tridimensional.
- Generación de representaciones CAD en formato textual/secuencial (el formato exacto no se especifica en la información disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Digitalización de planos mecánicos heredados: el modelo puede tomar escaneos de vistas ortográficas y producir una representación CAD inicial, reduciendo el trabajo manual de reconstrucción en proyectos de ingeniería inversa.
- Ingeniería inversa de piezas: a partir de dibujos técnicos de componentes existentes, generar geometría editable para análisis de elementos finitos o re-fabricación.
- Automatización de flujos de diseño conceptual: integrar el modelo en un pipeline que convierta bocetos ortográficos en borradores CAD que el ingeniero refine después, acelerando la iteración temprana.
- Generación de datasets sintéticos CAD: usar el modelo para producir pares (vista 2D, modelo 3D) que alimenten otros sistemas de aprendizaje automático en dominios de diseño.
- Educación en dibujo técnico: herramienta de apoyo que muestra la correspondencia entre vistas ortográficas y geometría 3D, útil en entornos docentes de ingeniería.
- Verificación de consistencia de planos: comparar la geometría CAD generada con el plano original para detectar inconsistencias entre vistas antes de fabricar.
- Prototipado rápido en impresión 3D: generar mallas CAD a partir de bocetos para impresión y validación física temprana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paper enlazado (arXiv 2607.08891) es la fuente indicada para consultar métricas de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (27,9 GB) sugiere que los pesos en precisión completa o media no caben en GPUs de consumo de 24 GB sin cuantización.
- GPU recomendadas: no disponible. Por el tamaño del repo, se requerirían GPUs de datacenter (A100 80 GB, H100) para inferencia en precisión completa; una RTX 4090 (24 GB) probablemente necesitaría cuantización, no documentada.
- ¿Cabe en GPU de consumo? No confirmado; depende de la cuantización, que no está documentada.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (visión-lenguaje para generación CAD) ni datos de rendimiento que permitan una comparación fundamentada.

## Limitaciones y advertencias

- Información pública muy escasa: la model card no documenta arquitectura, parámetros, contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación geométrica: en tareas de generación CAD, el modelo puede producir secuencias sintácticamente válidas pero geométricamente inconsistentes; se recomienda validación automática de la geometría resultante.
- Sesgos: no documentados; al entrenarse presumiblemente con un conjunto limitado de piezas y estilos de dibujo, puede generalizar mal a dominios no vistos (mecánica, arquitectura, electrónica).
- Limitaciones de idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento y de las herramientas CAD con las que se integre.
- Checkpoint de investigación: el nombre `SFT_RL` y la ausencia de pipeline declarado sugieren un artefacto experimental más que un modelo listo para producción.
- Sin métricas publicadas en la información disponible: no es posible estimar su precisión frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/AdityaJoglekar/Ortho2CAD_SFT_RL
- Paper: https://huggingface.co/papers/2607.08891
- Repositorio GitHub: https://github.com/AdityaJoglekar/Ortho2CAD
