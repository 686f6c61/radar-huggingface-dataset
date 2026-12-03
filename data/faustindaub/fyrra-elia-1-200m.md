# faustindaub/Fyrra-Elia-1-200M

## Resumen

Fyrra Elia 1 200M es un modelo de lenguaje experimental de tipo Llama con 199.781.376 parámetros y una ventana de contexto de 2.048 tokens, desarrollado por el usuario independiente faustindaub. Se trata de un modelo bilingüe francés-inglés preentrenado desde cero sobre texto en francés extraído de FineWeb2-HQ y posteriormente adaptado mediante LoRA supervisado para conversaciones cortas, aritmética básica y pequeños ejercicios de Python.

El modelo se distribuye en dos formatos: safetensors para su uso con MLX LM en Apple Silicon y un GGUF en FP32 (sin cuantización, aproximadamente 800 MB) para llama.cpp. Ambos exports incorporan el LoRA bilingüe ya fusionado y el GGUF incluye tokenizador y plantilla de chat.

Su relevancia es acotada y de carácter experimental: el propio autor documenta que el modelo falla en operaciones aritméticas no vistas durante el entrenamiento y genera código incorrecto en prompts sencillos. Resulta útil como referencia de entrenamiento de bajo coste en hardware Apple Silicon y como base para experimentación con LoRA, no como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (13 bloques) |
| Parámetros totales | 199.781.376 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | FP32 en GGUF (sin cuantización); safetensors en BF16 durante entrenamiento |
| Idiomas soportados | francés (fr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (FP32) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama con 13 bloques. El preentrenamiento se realizó desde cero en BF16 sobre MLX en Apple Silicon, procesando aproximadamente 500 millones de tokens procedentes de la configuración `fra_Latn` de FineWeb2-HQ. Una parte del split de entrenamiento se reservó para validación local.

El ajuste supervisado empleó LoRA de rango 8 aplicado a los 13 bloques, con optimizador Adam, tasa de aprendizaje 1.5e-4, tamaño de lote 4 y 1.000 iteraciones. La mezcla de datos incluyó 160 ejemplos de GSM8K (16 de validación), 140 instrucciones en inglés con contexto de Dolly 15k (14 de validación), 100 ejemplos de MBPP sanitized (10 de validación) y ejemplos sintéticos de diálogos cortos en francés e inglés con sumas de respuesta calculada. En total, 1.122 entradas de entrenamiento (con repeticiones) y 46 de validación. La función de pérdida enmascara el prompt del usuario.

## Capacidades

- Generación de texto conversacional en francés e inglés, orientada a turnos cortos.
- Aritmética básica de sumas, limitada a patrones vistos en entrenamiento.
- Generación de pequeños ejercicios de Python, con calidad baja según el propio autor.
- Instrucciones con contexto en inglés (procedentes de Dolly 15k).
- Plantilla de chat incluida en el GGUF.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de visión, audio ni modo thinking.
- Capacidad multilingüe limitada a francés e inglés.

## Casos de uso

- Experimentación con MLX en Apple Silicon: el modelo sirve como banco de pruebas para flujos de entrenamiento y generación con `mlx_lm` en equipos Mac, dado su tamaño reducido y su formato nativo.
- Pruebas de integración con llama.cpp: el GGUF FP32 permite validar pipelines de inferencia, tokenizador y plantilla de chat en entornos llama.cpp sin coste de cuantización.
- Base para fine-tuning con LoRA: su reducido número de parámetros y su licencia Apache 2.0 lo hacen adecuado como punto de partida para experimentos de adaptación supervisada en francés o inglés.
- Demostraciones educativas de entrenamiento desde cero: ilustra el ciclo completo de preentrenamiento y SFT con un presupuesto de cómputo mínimo.
- Generación de respuestas cortas en francés para prototipos internos: útil para validar interfaces conversacionales antes de migrar a un modelo mayor, siempre con revisión humana.
- Evaluación comparativa de metodologías de ajuste: permite medir el efecto de LoRA de rango 8 sobre un modelo pequeño en tareas de aritmética y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una verificación cualitativa: en generación determinista local, el modelo devolvió respuestas adecuadas en cuatro prompts de regresión dirigidos (incluidas dos formulaciones de `1 + 1`), todos ellos presentes o muy próximos a los datos de entrenamiento. Falló en las tres sumas retenidas para validación y produjo código incorrecto en un prompt sencillo de Python.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el GGUF (aproximadamente 800 MB de pesos); el safetensors ocupa un tamaño similar.
- GPU recomendadas: no requiere GPU dedicada; el flujo principal documentado es MLX sobre Apple Silicon.
- Compatibilidad con GPU de consumo: cabe holgadamente en cualquier GPU de consumo con 2 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: MLX LM (safetensors), llama.cpp (`llama-cli` con el GGUF F32). No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fyrra-Elia-1-200M | 199,8 M | 2.048 | fr, en | Apache 2.0 | HF (safetensors, GGUF) |
| Modelos comparables de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El autor confirma fallos en las tres sumas retenidas para validación, lo que indica ausencia de generalización aritmética más allá de los patrones vistos.
- Genera código Python incorrecto en prompts sencillos, según la verificación del propio autor.
- Puede repetirse o producir fragmentos incoherentes.
- Ventana de contexto muy reducida (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Cobertura lingüística limitada a francés e inglés; no se documenta rendimiento en castellano.
- Riesgo elevado de alucinación y de sobreajuste a los prompts de entrenamiento, dado el reducido volumen de datos de SFT (1.122 entradas).
- No se documentan sesgos específicos, pero el preentrenamiento sobre una única fuente web en francés puede arrastrar sesgos del corpus.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo desaconseja su empleo en producción sin verificación exhaustiva de salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faustindaub/Fyrra-Elia-1-200M
- Model card en francés: https://huggingface.co/faustindaub/Fyrra-Elia-1-200M/blob/main/README.fr.md
- Dataset de preentrenamiento FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
