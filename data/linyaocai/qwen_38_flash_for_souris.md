# linyaocai/Qwen_38_flash_for_Souris

## Resumen

Qwen_38_flash_for_Souris es un paquete de pesos publicado por el usuario linyaocai para el motor de inferencia Souris, un runtime experimental orientado a ejecutar modelos grandes en GPU de consumo. El repositorio no contiene un modelo entrenado desde cero, sino una conversión del modelo Qwen3.8 Flash Next a un contenedor propietario denominado SRS1 v1, empaquetado en cuantización IQ2_XXS junto con un módulo MTP (multi-token prediction) y un proyector de visión en GGUF.

El interés del artefacto es operativo: según la model card, permite ejecutar el modelo con 32K de contexto íntegramente en GPU sobre una RTX 4090 de 24 GB, con 1855,4 tok/s de prefill y 58,0 tok/s de decodificación medidos. Los pesos ocupan 118,7 GB, lo que implica que la cuantización IQ2_XXS es lo que hace viable el despliegue en hardware de gama alta de consumo, a costa de una pérdida de calidad no documentada.

La información disponible es muy limitada: la licencia no está declarada, el pipeline no está definido, el único idioma listado es chino y el repositorio tiene 29 descargas y ningún "like". Se trata, por tanto, de un artefacto de nicho para usuarios del runtime Souris, no de una distribución oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del modelo sugiere Qwen3.8 Flash Next; la model card no describe la arquitectura) |
| Parametros totales | 448.931.056 según metadatos de safetensors; no obstante, el repo pesa 120,8 GB y los pesos IQ2_XXS ocupan 118,7 GB, lo que es incompatible con ese recuento y apunta a un error o a un subconjunto de tensores |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según la model card, ejecutable en 24 GB de VRAM) |
| Tipos de cuantizacion | IQ2_XXS para pesos principales, Q4_0 en capas seleccionadas; combinación validada `(IQ2_XXS, IQ2_XXS, Q4_0)`; otras rutas existen en código pero sin validación de rendimiento |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | contenedor SRS1 v1 (`souris-iq2xxs.bin`, 12 partes de 118,7 GB en total); MTP en `mtp/weights.bin` (1,37 GiB) con `manifest.json`; proyector de visión en GGUF (`mmproj-Qwen3.8-Flash-Next-Q8_0.gguf`, 616,7 MB) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento: la model card no detalla número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. El nombre "Qwen3.8 Flash Next" sugiere una variante de la familia Qwen con orientación a eficiencia, pero no se aporta confirmación técnica.

Lo que sí se documenta es el formato de distribución. Los pesos se empaquetan en SRS1 v1, un contenedor propio del runtime Souris que, según el autor, no es GGUF ni safetensors. Se incluye un módulo MTP (multi-token prediction) con su manifiesto de layout y checksums, y un proyector de visión cuantizado en Q8_0, lo que indica que el modelo base es multimodal. La combinación de cuantización validada es `(IQ2_XXS, IQ2_XXS, Q4_0)`, es decir, dos niveles IQ2_XXS y uno Q4_0 aplicado a un subconjunto de capas; el autor advierte que otras combinaciones tienen código pero no han sido verificadas en rendimiento.

## Capacidades

- Generación de texto en chino, único idioma declarado en los metadatos.
- Procesamiento de visión: el repo incluye un proyector multimodal `mmproj-Qwen3.8-Flash-Next-Q8_0.gguf`, lo que implica entrada de imágenes.
- Predicción multi-token (MTP): el módulo `mtp/weights.bin` permite decodificación especulativa o generación de varios tokens por paso, lo que explica parte del throughput reportado.
- Contexto largo: 32K tokens ejecutables en 24 GB de VRAM según la model card.
- Tool calling, agentes, razonamiento multi-paso y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües adicionales: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el caso principal es ejecutar un modelo de gran tamaño con 32K de contexto en una RTX 4090 de 24 GB, algo que la cuantización IQ2_XXS y el runtime Souris hacen posible según las cifras del autor.
- Procesamiento de documentos largos en chino: con 32K de contexto se pueden resumir o extraer información de informes, contratos o artículos extensos sin truncar.
- Análisis de imágenes con texto asociado: el proyector de visión Q8_0 permite tareas de descripción de imágenes, OCR asistido o respuesta a preguntas sobre capturas y diagramas.
- Prototipado de asistentes conversacionales en chino: la decodificación a 58 tok/s es suficiente para interacción en tiempo real en un solo usuario.
- Evaluación de runtimes alternativos: útil para investigadores que comparan Souris frente a llama.cpp, vLLM o TGI en términos de throughput y huella de memoria.
- Experimentación con decodificación especulativa: el módulo MTP permite medir la ganancia de multi-token prediction sobre la decodificación autorregresiva estándar.
- Despliegue en entornos con requisitos de confidencialidad: al ser inferencia local, los datos no salen de la máquina, lo que encaja en escenarios con restricciones de privacidad.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de throughput del propio autor sobre una RTX 4090 de 24 GB:

| Metrica | Valor |
|---|---|
| Prefill | 1855,4 tok/s |
| Decode | 58,0 tok/s |
| Contexto | 32K |
| VRAM | 24 GB (RTX 4090) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB es el mínimo documentado para 32K de contexto con la cuantización IQ2_XXS; no se especifica el consumo exacto ni el margen libre.
- GPU recomendadas: RTX 4090 (única validada por el autor). Por capacidad de memoria, cabría esperar compatibilidad con A100 40/80 GB, H100 y RTX 6000 Ada, pero no está verificado.
- GPU de consumo: sí, en RTX 4090 de 24 GB. En tarjetas de 16 GB o menos no hay datos y el tamaño de pesos (118,7 GB) hace inviable la carga completa en VRAM, por lo que se dependería de offloading no documentado.
- Opciones de despliegue: exclusivamente el runtime Souris (repositorio GitHub KasugaSteps/Souris). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato SRS1 v1 no es GGUF ni safetensors.
- Latencia y throughput: 1855,4 tok/s en prefill y 58,0 tok/s en decode sobre RTX 4090, según medición del autor.
- Almacenamiento: 120,8 GB de repositorio, con 118,7 GB en el binario fusionado más 1,37 GiB de MTP y 616,7 MB del proyector de visión.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables ni resultados de calidad que permitan establecer una comparación rigurosa. Además, el formato propietario SRS1 v1 limita la comparación directa con distribuciones GGUF o safetensors de la misma familia.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; la ausencia de licencia es un riesgo legal relevante para producción.
- Idiomas: solo chino declarado; el rendimiento en castellano u otros idiomas no está documentado.
- Cuantización agresiva: IQ2_XXS implica una pérdida de calidad significativa frente a pesos de mayor precisión, no cuantificada por el autor.
- Inconsistencia en metadatos: el recuento de 448.931.056 parámetros de safetensors no cuadra con un repo de 120,8 GB ni con 118,7 GB de pesos IQ2_XXS; conviene tratar ese dato con cautela.
- Formato propietario: SRS1 v1 no es interoperable con el ecosistema estándar (llama.cpp, vLLM, Transformers); requiere compilar el runtime Souris.
- Validación parcial: solo se ha verificado la combinación `(IQ2_XXS, IQ2_XXS, Q4_0)`; otras rutas de cuantización existen en código pero sin pruebas de rendimiento.
- Madurez del artefacto: 29 descargas, 0 "likes" y publicación reciente (23 de noviembre de 2026), sin comunidad que valide resultados.
- Riesgo de alucinación y sesgos: no documentados por el autor; deben asumirse los habituales de los modelos de lenguaje y verificarse empíricamente.
- Dependencia de un único mantenedor: el runtime y los pesos proceden de un autor individual, sin gobernanza ni soporte formal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/linyaocai/Qwen_38_flash_for_Souris
- Código y guía de instalación del runtime Souris: https://github.com/KasugaSteps/Souris
