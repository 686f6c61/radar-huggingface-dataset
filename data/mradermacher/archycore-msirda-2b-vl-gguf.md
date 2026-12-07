# mradermacher/ArchyCore-Msirda-2B-VL-GGUF

## Resumen

ArchyCore-Msirda-2B-VL-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo multimodal ArchyCore-Msirda-2B-VL, publicado por el usuario medismera y convertido a GGUF por mradermacher. El modelo base esta etiquetado como VL (vision-language) y con 2B en el nombre, aunque los pesos en safetensors del repositorio GGUF declaran 189.380.352 parametros totales, una cifra notablemente inferior a los 2.000 millones que sugiere la nomenclatura. Esta discrepancia debe tenerse en cuenta antes de cualquier evaluacion.

El repositorio no incluye pipeline declarado, licencia, idiomas soportados ni model card detallada mas alla de los metadatos de cuantizacion. Se trata, por tanto, de un artefacto de conversion mas que de un lanzamiento documentado: su interes practico depende enteramente de las caracteristicas del modelo original, del que no se aporta informacion tecnica en la fuente disponible.

Por su tamano reducido (0,6 GB en el repositorio completo) y la disponibilidad de cuantizaciones desde Q2_K hasta F16, el modelo esta pensado para inferencia en hardware modesto, potencialmente CPU o GPUs de consumo con poca VRAM. No obstante, sin datos de arquitectura, entrenamiento ni benchmarks, cualquier afirmacion sobre su calidad o capacidades reales queda fuera del alcance de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 189.380.352 (segun safetensors); el nombre indica 2B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base ArchyCore-Msirda-2B-VL. La etiqueta VL sugiere un componente de vision integrado, probablemente mediante un proyector multimodal sobre un transformer de lenguaje, pero no hay confirmacion en la documentacion disponible. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El unico dato tecnico verificable es el proceso de cuantizacion: el repositorio contiene conversiones estaticas generadas con una version de herramienta de cuantizacion (quantize_version 2), con tensor de salida cuantizado y tipo de conversion hf, lo que indica que los pesos originales estaban en formato Hugging Face y se transformaron a GGUF. La lista de cuantizaciones incluye variantes K-quant e IQ4_XS, tipicas de llama.cpp.

## Capacidades

- Generacion de texto: presumible por tratarse de un modelo de lenguaje, aunque no hay confirmacion documental.
- Procesamiento de vision: la etiqueta VL del nombre sugiere entrada de imagenes, sin especificacion del tipo de tareas (captioning, VQA, OCR).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Prototipado local de pipelines multimodales: las cuantizaciones Q4_K_M e IQ4_XS permiten cargar el modelo en equipos con poca memoria para experimentar con entrada de imagen y texto antes de decidir si merece la pena escalar a un modelo mayor.
- Pruebas de integracion con llama.cpp: el repositorio sirve para validar flujos de carga, tokenizacion y generacion en entornos donde se quiera comprobar la compatibilidad de un modelo VL pequeno con la herramienta.
- Evaluacion comparativa de cuantizaciones: al ofrecer desde Q2_K hasta F16, permite medir la degradacion de calidad y el ahorro de memoria entre niveles de cuantizacion sobre el mismo modelo base.
- Despliegue en dispositivos de borde: con 0,6 GB de repositorio y pesos de menos de 200 millones de parametros, es candidato para entornos con restricciones severas de memoria, como Raspberry Pi o contenedores ligeros.
- Educacion y experimentacion: util como ejemplo practico de conversion HF a GGUF y de publicacion de cuantizaciones estaticas en Hugging Face.
- Filtrado o preprocesado multimodal de bajo coste: si el modelo base funciona en tareas de descripcion de imagen, podria emplearse como primer paso en pipelines donde un modelo grande solo procese los casos ambiguos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en F16 para 189 millones de parametros; en torno a 0,1-0,2 GB en Q4_K_M. Si el modelo real tuviera 2B parametros, las cifras serian aproximadamente 4 GB en F16 y 1,2-1,5 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las cuantizaciones pequenas; GTX 1650, RTX 3050 o superiores son suficientes. Para F16 con 2B reales harian falta 6 GB o mas.
- GPU de consumo: si, cabe en practicamente cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y en general cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para todos los modelos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ArchyCore-Msirda-2B-VL-GGUF | 189 M (declarados) | no disponible | no disponible | GGUF | Cuantizaciones de un modelo VL no documentado |
| Qwen2-VL-2B-Instruct | 2B | 32K | Apache 2.0 | safetensors, GGUF | Modelo VL documentado con benchmarks publicos |
| SmolVLM-256M-Instruct | 256 M | 2K | Apache 2.0 | safetensors, GGUF | Modelo VL ligero con model card completa |
| MiniCPM-V 2.0 | 2,8B | 4K | Apache 2.0 | safetensors | Modelo VL con evaluacion publicada |

La comparativa es orientativa: no existen datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa justa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre arquitectura, datos de entrenamiento, sesgos o evaluacion, lo que impide garantizar un comportamiento fiable en produccion.
- Discrepancia de parametros: el nombre indica 2B pero los safetensors declaran 189 millones; conviene verificar el modelo base antes de asumir capacidades.
- Licencia no especificada: no puede confirmarse el uso comercial ni las restricciones de redistribucion.
- Riesgo de alucinacion: inherente a cualquier modelo de lenguaje, agravado por la falta de documentacion sobre alineacion.
- Idiomas no declarados: no hay garantia de soporte correcto del castellano ni de otros idiomas.
- Cero descargas: el repositorio no ha sido validado por la comunidad, lo que aumenta el riesgo de artefactos defectuosos o incompletos.
- Componente de vision sin documentar: si el proyector multimodal no se convirtio correctamente, las cuantizaciones podrian no procesar imagenes.
- Fecha de creacion futura en los metadatos (2026): posible inconsistencia en el registro de Hugging Face que conviene contrastar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ArchyCore-Msirda-2B-VL-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-2B-VL
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
