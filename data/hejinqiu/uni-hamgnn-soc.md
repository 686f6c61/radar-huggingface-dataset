# hejinqiu/uni-hamgnn-soc

## Resumen

Uni-HamGNN SOC predictor es un espejo no modificado del archivo de pesos `predictor.pkl.zip` publicado originalmente por Yang Zhong para el modelo universal de Hamiltoniano con acoplamiento espín-órbita (SOC) denominado Uni-HamGNN. No es un modelo de lenguaje ni un transformer generativo: es una red neuronal de grafos (GNN) entrenada para predecir matrices hamiltonianas de estructura electrónica en materiales, incorporando el término de acoplamiento espín-órbita.

El repositorio aloja únicamente el artefacto de inferencia serializado en formato pickle, de aproximadamente 927 MB descomprimido (204 MB comprimido), sin reentrenamiento, conversión ni reserialización. El código compatible con estos pesos se encuentra en el proyecto upstream HamGNN del QuantumLab-ZY.

Su relevancia radica en que permite reproducir predicciones de Hamiltonianos SOC a partir de estructuras cristalinas sin necesidad de ejecutar cálculos de primeros principios DFT, lo que acelera flujos de cribado de materiales para propiedades topológicas, espintrónica y semiconductores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (Uni-HamGNN), predictora de Hamiltonianos con acoplamiento espín-órbita |
| Parametros totales | no disponible (pesos serializados en `predictor.pkl`, 927.022.084 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos atómicos, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de dominio científico, sin capacidades lingüísticas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Pickle de Python (`predictor.pkl` dentro de `predictor.pkl.zip`) |

## Arquitectura y entrenamiento

Uni-HamGNN es una red neuronal de grafos orientada a la construcción de Hamiltonianos electrónicos de materiales. El modelo toma como entrada la estructura cristalina (átomos y sus vecindades) representada como grafo y produce como salida los bloques del Hamiltoniano en una base de orbitales atómicos, incluyendo el término de acoplamiento espín-órbita. La arquitectura concreta (número de capas, dimensión de embeddings, funciones de agregación) no está detallada en la información disponible de este repositorio.

El entrenamiento fue realizado por Yang Zhong y publicado en Zenodo (DOI 10.5281/zenodo.15568557) en 2025. La composición del dataset, el número de estructuras de entrenamiento y si se emplearon técnicas como fine-tuning o regularización no están documentados en la model card de este espejo. Este repositorio no contiene información sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.), ya que no es un modelo de lenguaje.

## Capacidades

- Predicción de matrices hamiltonianas de estructura electrónica a partir de estructuras cristalinas.
- Modelado explícito del acoplamiento espín-órbita (SOC), relevante para materiales con elementos pesados.
- Inferencia sobre grafos atómicos (representación de materiales), no sobre texto.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas simbólicas ni visión.
- No soporta tool calling, function calling ni flujos de agentes.
- No tiene capacidades multilingües ni modo de razonamiento explícito.
- Compatible con el proyecto HamGNN (QuantumLab-ZY) para carga del predictor.

## Casos de uso

- Cribado de materiales topológicos: usar el predictor para estimar Hamiltonianos SOC de candidatos cristalinos y calcular invariantes topológicos sin ejecutar DFT completa, acelerando la selección de aislantes topológicos y semimetal Weyl.
- Espintrónica y materiales magnéticos: predecir el Hamiltoniano con SOC para estimar desdoblamientos de banda y anisotropías relevantes en heteroestructuras y óxidos con elementos pesados.
- Generación de datasets de entrenamiento: emplear las predicciones como etiquetas aproximadas para preentrenar modelos más ligeros o para aumentar datasets de estructura electrónica.
- Semiconductores y optoelectrónica: estimar estructuras de banda con SOC para evaluar gaps y transiciones en materiales candidatos a dispositivos.
- Validación de pipelines DFT: usar el predictor como referencia rápida para detectar errores en configuraciones de cálculo de primeros principios antes de lanzar campañas costosas.
- Investigación reproducible: al ser un espejo con SHA-256 y MD5 documentados, permite reproducir exactamente los resultados del artículo original en entornos controlados.
- Integración en flujos HPC de materiales: cargar `predictor.pkl` desde el código de HamGNN en pipelines de alto rendimiento para evaluar miles de estructuras por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto pesa 927 MB descomprimido, por lo que el modelo cabe holgadamente en GPUs con 4-8 GB de VRAM, aunque el consumo real depende de la arquitectura interna y del tamaño de los grafos de entrada.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) debería ser suficiente para inferencia, y A100/H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs consumer con 8 GB o más, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: carga mediante el proyecto HamGNN (QuantumLab-ZY) en Python; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-HamGNN SOC (este) | GNN para Hamiltonianos SOC | no disponible (pesos 927 MB) | no aplica | CC BY 4.0 | Hugging Face + Zenodo |
| HamGNN (versión base) | GNN para Hamiltonianos | no disponible | no aplica | según proyecto upstream | GitHub QuantumLab-ZY |
| Modelos DFT/ML de estructura electrónica (p. ej. DeepH) | GNN para Hamiltonianos | no disponible | no aplica | varía | repositorios académicos |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El archivo es un pickle de Python: cargarlo ejecuta código arbitrario. Solo debe cargarse tras verificar el SHA-256 (`b251bdc84ec9f864eca4ec9210d859f9b72ddc8c1b815aea4ac5a282918e8d22`) y el MD5 del archivo Zenodo (`a36e3b761026f307392ad74d3270e314`).
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni usarse para tareas textuales.
- No hay información sobre sesgos, dominios de validez (familias químicas cubiertas) ni límites de precisión del predictor en esta model card.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar al autor original (Yang Zhong, 2025) y la fuente Zenodo.
- El repositorio no incluye código de inferencia; depende del proyecto HamGNN upstream, cuya compatibilidad de versiones no está garantizada en la información disponible.
- No se documentan limitaciones de contexto ni de idioma porque no aplican; las limitaciones reales son de dominio científico (validez fuera de la distribución de entrenamiento).
- Al ser un espejo sin modificación, cualquier actualización del modelo original no se reflejará automáticamente aquí.

## Enlaces

- Hugging Face: https://huggingface.co/hejinqiu/uni-hamgnn-soc
- Zenodo (pesos originales y ejemplos): https://doi.org/10.5281/zenodo.15568557
- Proyecto HamGNN upstream: https://github.com/QuantumLab-ZY/HamGNN
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
