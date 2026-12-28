# multimolecule/esmc-600m-step250k

## Resumen
ESMC-600M-step250k es un checkpoint intermedio de ESM Cambrian (ESMC), un modelo de lenguaje de proteínas encoder-only desarrollado originalmente por Biohub y reempaquetado por MultiMolecule en la librería `multimolecule`. El modelo se entrena de forma auto-supervisada con un objetivo de modelado de lenguaje enmascarado (MLM) sobre miles de millones de secuencias de proteínas, y aprende representaciones prediciendo aminoácidos enmascarados a partir del contexto de la secuencia.

Este checkpoint concreto corresponde al estudio de escalado de ESMC en el paso 250.000 de entrenamiento, con 574.974.757 parámetros (≈600M). Es relevante porque permite analizar la evolución de las representaciones durante el escalado y porque la implementación de MultiMolecule reproduce las representaciones intermedias de la implementación oficial de Biohub, lo que facilita su uso en investigación de biología computacional con PyTorch y safetensors.

No es un modelo generativo de texto ni un asistente conversacional: su pipeline es `fill-mask` sobre secuencias de proteínas, con un token de máscara `<mask>` y un vocabulario de aminoácidos (incluye símbolos como `J`, `?`, `*` y `<null>` en las salidas del widget).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ESM Cambrian, ESMC) |
| Parámetros totales | 574.974.757 (≈600M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones precalculadas) |
| Idiomas soportados | no disponible (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `multimolecule`, framework PyTorch) |

## Arquitectura y entrenamiento
ESMC es un modelo encoder-only de tipo transformer entrenado con un objetivo de masked language modeling sobre secuencias de proteínas. El modelo predice tokens de aminoácidos enmascarados a partir del contexto de la secuencia, lo que produce representaciones por residuo y por secuencia útiles para tareas biológicas posteriores. La model card indica que se entrenó sobre miles de millones de secuencias de proteínas de forma auto-supervisada.

Los conjuntos de datos declarados en los metadatos son `multimolecule/uniref`, `multimolecule/mgnify` y `multimolecule/jgi`. Este checkpoint pertenece al estudio de escalado de ESMC y corresponde al paso 250.000; Biohub publicó 14 checkpoints de escalado, y los checkpoints de 300M y 600M en 1.500.000 pasos tienen pesos distintos de los modelos principales listados. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO (no disponible). MultiMolecule confirma que el modelo y los checkpoints proporcionados producen las mismas representaciones intermedias que la implementación original.

## Capacidades
- Predicción de aminoácidos enmascarados en secuencias de proteínas (tarea `fill-mask` con token `<mask>`).
- Generación de representaciones (embeddings) por residuo y por secuencia para proteínas.
- Soporte de vocabulario de aminoácidos ampliado, con símbolos especiales observados en las salidas del widget (`J`, `?`, `*`, `<null>`).
- Uso como modelo base para fine-tuning en tareas biológicas (clasificación, predicción estructural, etc.), al estar etiquetado como `base_model:finetune`.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de lenguaje natural (no aplica).
- No dispone de modo thinking, visión ni audio.

## Casos de uso
- Anotación funcional de proteínas: usar las representaciones del encoder para alimentar clasificadores de familia, localización subcelular o función enzimática; el modelo aporta embeddings contextuales por residuo entrenados sobre UniRef, MGnify y JGI.
- Predicción de efectos de variantes: enmascarar la posición de una mutación y consultar la distribución de probabilidad sobre aminoácidos para estimar la plausibilidad de la variante en el contexto de la secuencia completa.
- Diseño y cribado de secuencias: puntuar secuencias candidatas con la log-verosimilitud de aminoácidos enmascarados para priorizar variantes antes de validación experimental.
- Búsqueda de motivos y sitios funcionales: analizar las predicciones `fill-mask` en regiones conservadas (por ejemplo, péptidos señal o dominios) para localizar posiciones con restricciones fuertes de aminoácido.
- Estudio de escalado y reproducibilidad: utilizar este checkpoint de 250.000 pasos para comparar representaciones intermedias frente a checkpoints posteriores (500k, 750k, 1000k) y frente a los modelos finales de 300M y 600M.
- Integración en pipelines de bioinformática: cargar el modelo con la librería `multimolecule` en PyTorch y ejecutar inferencia por lotes sobre FASTA para extraer embeddings que alimenten modelos downstream.
- Análisis de proteínas virales y humanas: el widget de la model card muestra ejemplos funcionales sobre proteína prión (grupo sanguíneo Kanno), interleucina 10, Zaire ebolavirus, SARS coronavirus, insulina, CDKN2A y E6 de VPH-16, lo que indica cobertura de secuencias diversas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,3 GB solo para pesos (574.974.757 parámetros × 4 bytes), más activaciones y memoria de contexto; el repositorio ocupa 4,6 GB.
- En fp16/bf16: aproximadamente 1,15 GB para pesos, más activaciones.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3090/4090 con 24 GB) y en aceleradores de datacenter (A100, H100) sin problemas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en fp16, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: la librería `multimolecule` con PyTorch y pesos safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje natural y no aparecen en la información).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multimolecule/esmc-600m-step250k | 574.974.757 | no disponible | fill-mask (proteínas) | AGPL-3.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| multimolecule/esmc-600m | ≈600M | no disponible | fill-mask (proteínas) | no disponible en la información | Hugging Face |
| multimolecule/esmc-300m | ≈300M | no disponible | fill-mask (proteínas) | no disponible en la información | Hugging Face |
| multimolecule/esmc-6b | ≈6B | no disponible | fill-mask (proteínas) | no disponible en la información | Hugging Face |

Los tres modelos de la tabla son variantes de la misma familia ESMC; este checkpoint se distingue por ser un estado intermedio del estudio de escalado (250.000 pasos) y no el modelo final. No se dispone de datos de benchmarks que permitan comparar rendimiento entre variantes.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; al entrenarse sobre UniRef, MGnify y JGI, la cobertura depende de la composición de esos conjuntos y puede estar sesgada hacia organismos y familias sobrerrepresentadas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero las predicciones `fill-mask` son distribuciones probabilísticas y pueden asignar probabilidad alta a aminoácidos incorrectos en posiciones poco representadas en el entrenamiento.
- Limitaciones de contexto o idioma: no se documenta la longitud máxima de secuencia soportada; el modelo opera sobre secuencias de proteínas, no sobre lenguaje natural, por lo que no hay soporte multilingüe.
- Restricciones de licencia: AGPL-3.0 es una licencia copyleft fuerte; el uso comercial y la distribución de derivados pueden quedar sujetos a obligaciones de liberación de código, lo que conviene revisar antes de integrarlo en productos propietarios.
- Caveats para producción: es un checkpoint intermedio de un estudio de escalado, no el modelo final recomendado; la model card fue escrita por MultiMolecule y no por el equipo que entrenó ESMC; el modelo es una implementación no oficial (aunque verificada como equivalente en representaciones intermedias); el repositorio no registra descargas ni likes en la consulta, lo que sugiere adopción limitada.
- El widget muestra salidas con símbolos especiales (`?`, `*`, `<null>`) en algunos ejemplos, lo que indica que el vocabulario incluye tokens no estándar de aminoácidos que deben manejarse en los pipelines downstream.

## Enlaces
- Hugging Face: https://huggingface.co/multimolecule/esmc-600m-step250k
- Modelo base: https://huggingface.co/biohub/ESMC-600M-step250k
- Variante 600M final: https://huggingface.co/multimolecule/esmc-600m
- Variante 300M: https://huggingface.co/multimolecule/esmc-300m
- Variante 6B: https://huggingface.co/multimolecule/esmc-6b
- Checkpoints de escalado: https://huggingface.co/multimolecule/esmc-6b-step250k, https://huggingface.co/multimolecule/esmc-6b-step500k, https://huggingface.co/multimolecule/esmc-6b-step750k, https://huggingface.co/multimolecule/esmc-6b-step1000k
- Repositorio oficial de ESMC: https://github.com/Biohub/esm
- Artículo: https://doi.org/10.64898/2026.06.03.729735
