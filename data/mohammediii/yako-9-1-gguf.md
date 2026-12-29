# mohammediii/YAKO-9.1-GGUF

## Resumen
YAKO 9.1 es un ajuste fino mediante LoRA de Qwen2.5-1.5B-Instruct (Apache-2.0) orientado al razonamiento matemático paso a paso en árabe y a la generación de código Python. Lo desarrolla el usuario de Hugging Face mohammediii y se distribuye en formato GGUF cuantizado en Q4_K_M, dividido en tres ficheros. Está pensado para un caso de uso muy acotado: tareas aritméticas y de programación en contextos donde el presupuesto de cómputo es mínimo.

El entrenamiento se realizó en una CPU de 4 núcleos con 4.464 ejemplos, 388 pasos, rango LoRA 16 y capas 8 a 27. La pérdida de validación sobre 96 ejemplos reservados bajó de 0,795 a 0,520, pero el propio autor advierte de que no se ha medido ninguna métrica de benchmark, por lo que no existe evidencia de que supere al modelo base.

Su relevancia es limitada y de nicho: sirve como ejemplo de ajuste fino de bajo coste sobre una base de 1,5 B de parámetros, pero sus garantías de calidad son mínimas y su repositorio no registra descargas ni interacciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen2.5-1.5B-Instruct) con adaptador LoRA fusionado durante la cuantización |
| Parametros totales | 1,5 B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Arabe, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF dividido en tres ficheros (00001-of-00003, 00002-of-00003, 00003-of-00003) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 B de parámetros, y aplica un ajuste fino con LoRA de rango 16 sobre las capas 8 a 27. El entrenamiento se ejecutó en una CPU de 4 núcleos durante 388 pasos con 4.464 ejemplos. No se ha publicado el número total de tokens procesados ni la proporción exacta de cada fuente en la mezcla final.

La mezcla de datos incluye IFM/Arabic-gsm8k_verified (MIT), oddadmix/arabic-math-reasoning-synth (Apache-2.0), meta-math/MetaMathQA (MIT), ise-uiuc/Magicoder-OSS-Instruct-75K (MIT), CohereLabs/aya_dataset (Apache-2.0) y google-research-datasets/tydiqa (Apache-2.0). Se declara una reducción de la pérdida de validación de 0,795 a 0,520 sobre 96 ejemplos reservados. No se indica si se aplicó RLHF, DPO u otra fase de alineamiento adicional; las etiquetas de chat conversacional como `conversational` provienen del modelo base. El prompt de sistema empleado en entrenamiento fue: "You are YAKO 9.1, a precise assistant for reasoning and programming."

## Capacidades
- Generación de texto conversacional en árabe e inglés, heredada del modelo base.
- Razonamiento matemático paso a paso en árabe, principal objetivo del ajuste.
- Generación de código Python, segundo objetivo declarado del ajuste.
- Soporte de plantilla de chat conversacional (tag `conversational` y `endpoints_compatible`).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso fuera del dominio matemático.
- No se declara capacidad de visión, audio ni modo de pensamiento explícito con etiquetas think.
- Capacidades multilingües limitadas a árabe e inglés según los metadatos.

## Casos de uso
- Asistencia en ejercicios aritméticos escolares en árabe: el ajuste sobre Arabic-gsm8k_verified busca resolver problemas verbales paso a paso; con 1,5 B de parámetros es adecuado solo para problemas de baja complejidad y con verificación humana.
- Generación de fragmentos de Python en entornos con recursos mínimos: al caber en GGUF Q4_K_M y ejecutarse con llama.cpp, puede desplegarse en portátiles o contenedores pequeños para autocompletar scripts sencillos.
- Prototipado de asistentes conversacionales bilingües árabe-inglés: la plantilla de chat del modelo base permite montar un endpoint compatible con la API de OpenAI en llama-server para pruebas internas.
- Ajuste fino educativo y experimentación con LoRA: el repositorio documenta hiperparámetros (rango 16, capas 8-27, 388 pasos en CPU de 4 núcleos) y sirve como referencia reproducible para aprender a adaptar un modelo de 1,5 B con hardware modesto.
- Pruebas de cuantización GGUF en pipelines de CI: los tres ficheros permiten validar el flujo de carga fragmentada de llama.cpp y medir tiempos de arranque en entornos de integración.
- Extracción de respuestas breves sobre corpus en árabe en tareas de investigación: su uso como modelo de comparación frente a bases de 1,5 B en experimentos de bajo coste, siempre que se acepte la ausencia de benchmarks publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato medido es la pérdida de validación sobre 96 ejemplos del conjunto de entrenamiento:

| Metrica | Base (antes) | YAKO 9.1 (despues) |
|---|---|---|
| Pérdida de validación (96 ejemplos reservados) | 0,795 | 0,520 |

El autor indica explícitamente que no se ha medido precisión en GSM8K, MMLU, HumanEval ni ninguna otra tarea, y que no hay evidencia de que el modelo supere a Qwen2.5-1.5B-Instruct.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de 1,5 B en Q4_K_M, el peso ocupa aproximadamente 1,0 GB en disco (tamaño total del repositorio); la VRAM necesaria ronda 1,5-2 GB incluyendo la caché de contexto, aunque el autor no publica cifras de consumo.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1050 Ti, GTX 1660, RTX 3050, RTX 4060 o incluso en GPU integradas con memoria compartida.
- Ejecución en CPU: viable; el propio autor entrenó en CPU de 4 núcleos y documenta el uso con `llama-server`.
- Opciones de despliegue: llama.cpp y llama-server (comando documentado), LM Studio y Ollama mediante importación de GGUF; vLLM y TGI no tienen soporte garantizado para GGUF fragmentado de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YAKO-9.1-GGUF | 1,5 B | No disponible | Solo pérdida de validación (0,520) | Apache-2.0 | GGUF en HF, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (según la ficha oficial de Qwen) | Benchmarks oficiales de Qwen | Apache-2.0 | Múltiples formatos en HF |
| YAKO ajustado a otros dominios / LoRA menores de 1,5 B | ~1,5 B | No disponible | No disponible | Variable | No disponible |

La comparación significativa es con el propio modelo base: YAKO 9.1 no publica métricas que permitan sostener una mejora frente a Qwen2.5-1.5B-Instruct, y su única ventaja documentada es un ajuste de dominio en árabe matemático con una pérdida de validación menor dentro de su propia mezcla de entrenamiento.

## Limitaciones y advertencias
- Alucinación de hechos sobre personas, empresas y lugares; el autor recomienda dar fuentes o verificar las respuestas.
- El código generado puede ser incorrecto y las traducciones pueden distorsionar el significado.
- Es un modelo de 1,5 B: no debe usarse para decisiones médicas, legales, financieras o de seguridad.
- No hay benchmarks públicos que permitan compararlo con el modelo base ni con alternativas.
- El contexto máximo no está documentado en la ficha; conviene asumir el del modelo base solo tras verificarlo.
- La cuantización Q4_K_M introduce pérdida adicional de precisión frente a los pesos originales y el adaptador LoRA no se distribuye por separado.
- El repositorio no registra descargas ni likes, y el autor tiene historial no disponible en la información proporcionada; conviene auditar los ficheros antes de usarlos en producción.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y las fuentes de datos tienen sus propias condiciones (MIT, Apache-2.0) que deben respetarse.
- Los tres ficheros GGUF deben mantenerse juntos en la misma carpeta; de lo contrario, la carga falla.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/mohammediii/YAKO-9.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset IFM/Arabic-gsm8k_verified: https://huggingface.co/datasets/IFM/Arabic-gsm8k_verified
- Dataset oddadmix/arabic-math-reasoning-synth: https://huggingface.co/datasets/oddadmix/arabic-math-reasoning-synth
- Dataset meta-math/MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset ise-uiuc/Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset google-research-datasets/tydiqa: https://huggingface.co/datasets/google-research-datasets/tydiqa
