# dendriteholdings/Ingot-XLIV-27B-MLX-2bit

## Resumen

Ingot-XLIV-27B-MLX-2bit es un modelo de lenguaje de 27.359.638.768 parámetros (aproximadamente 27B) en formato ternario de 2 bits, empaquetado para Apple Silicon mediante MLX. Lo publica el usuario `dendriteholdings` como espejo público de una submission ganadora del subred Bittensor llamado Ingot, donde los mineros cuantizan un modelo profesor fijo y el validador selecciona la copia que permanece más próxima al original. El modelo deriva de Prism ML Ternary Bonsai 2 27B, cuyos códigos ternarios se conservan y cuyos pesos restantes se reajustan para acercarse a Qwen3.8-27B.

La relevancia del modelo no reside en una capacidad nueva, sino en el proceso: demuestra que una cuantización ternaria de 2 bits puede mantener una divergencia KL de 0,08572 frente al profesor BF16, ligeramente inferior a la del rey anterior (0,08825). El pack ocupa 8,60 GB en un único `model.safetensors` con 2,25 bits por peso efectivos, lo que permite ejecutar un modelo de 27B en hardware de consumo de Apple con decodificación de 55-60 tokens por segundo.

La arquitectura subyacente es la de Qwen3.5 adaptada por Prism ML con layout `prism_hadamard_qwen35`, que incluye transformadas de Hadamard y vectores de signo para la cuantización. El modelo no es cargable con mlx-lm estándar; requiere el runtime MTPLX o el fork de llama.cpp de Dendrite.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5, con layout de cuantización `prism_hadamard_qwen35` y transformada de Hadamard |
| Parámetros totales | 27.359.638.768 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria de 2 bits (códigos ternarios con escala fp16 y bias por bloque de 128 pesos), 2,25 bits por peso efectivos |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX affine 2-bit), 8,60 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en la familia Qwen3.5, refinado por Prism ML como Ternary Bonsai 2 27B. La innovación central es la cuantización ternaria: cada bloque de 128 pesos conserva sus códigos ternarios y una escala fp16, de modo que cada peso se decodifica al mismo valor numérico que emplea el kernel gguf equivalente. La conversión a MLX affine 2-bit (escala `d`, bias `−d`) es sin pérdida respecto a la submission original del minero.

El entrenamiento combina dos fases: primero Prism ML produce el modelo ternario base con sus vectores de signo de Hadamard y su torre de visión; después, en el subred Ingot, el minero `5Dhr8cedsU9XpPCoKaEgyTJDJk6BmvqUr2FEDFRibuniPr5L` (uid 183) reajusta los pesos restantes para minimizar la divergencia KL frente al profesor Qwen3.8-27B en BF16. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El modelo no incluye cabeza de borrador MTP (multi-token prediction), por lo que decodifica un token por paso salvo que se empareje con el drafter DFlash 2 publicado aparte.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline declarado `text-generation`.
- Razonamiento y respuesta conversacional, heredados del profesor Qwen3.8-27B.
- Generación de código, respaldada por las pruebas de velocidad sobre prompts de código del autor.
- Torre de visión incluida (procedente de Prism ML), aunque no se detallan sus capacidades concretas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Decodificación especulativa opcional mediante el drafter DFlash 2 (`dendriteholdings/Ingot-27B-DFlash2-MLX`).

## Casos de uso

- Inferencia local en Mac con memoria unificada: con 8,60 GB de pesos, el modelo cabe en equipos Apple Silicon de gama alta y permite ejecutar un 27B sin GPU dedicada, a 55-60 tok/s en un M3 Ultra.
- Asistente de código en el escritorio del desarrollador: el modelo alcanza unos 90 tok/s en respuestas de código con el drafter DFlash 2, suficiente para autocompletado interactivo y generación de funciones.
- Evaluación de técnicas de cuantización: sirve como referencia reproducible para comparar divergencia KL frente a un profesor BF16 en pipelines de investigación sobre compresión de modelos.
- Despliegue como API compatible con OpenAI: MTPLX expone el modelo con `mtplx serve`, lo que permite integrarlo en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de cliente.
- Prototipado de agentes conversacionales en local: la ventana de contexto no está documentada, pero el formato conversacional y la torre de visión permiten construir demos de chat multimodales sin depender de la nube.
- Reproducción de competiciones de cuantización: el pack permite verificar que los pesos del minero ganador decodifican a los mismos valores que el kernel gguf, útil para auditar submissions en el subred Ingot.
- Fine-tuning ligero o experimentación con MLX: al estar en safetensors nativo de MLX, se puede cargar en scripts de investigación para estudiar el efecto de la cuantización ternaria en tareas concretas.

## Benchmarks y rendimiento

El autor solo publica la divergencia KL frente al profesor y métricas de velocidad. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

| Métrica | Ingot-XLIV-27B-MLX-2bit | Rey anterior (misma eval) |
|---|---|---|
| KL(profesor ‖ modelo), media ponderada por dominio | 0,08572 | 0,08825 |

| Motor | Modo | Decodificación (tok/s) |
|---|---|---|
| MTPLX 2.12 (mlx 0.32), servidor | plain | 55,3 |
| mlx-lm 0.31 con kernels ternarios de MTPLX, in-process | plain | 59,9 |
| DFlash 2 drafter, greedy single-stream | especulativa | ~73 (hasta ~90 en código) |
| llama.cpp fork de Dendrite (gemelo gguf), M3 Ultra | plain | 56,4 |
| llama.cpp fork de Dendrite (gemelo gguf), RTX PRO 6000 | plain | 137 |

Mediciones sobre Mac Studio M3 Ultra (GPU de 80 núcleos, 512 GB).

## Requisitos de hardware

- VRAM/memoria: 8,60 GB de pesos en 2 bits; se recomienda al menos 12-16 GB de memoria unificada para margen de contexto y caché KV.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra, M2 Ultra, M4 Max); el autor mide sobre M3 Ultra de 80 núcleos.
- ¿Cabe en GPU de consumo? Sí en Apple Silicon con memoria unificada suficiente; no se documenta soporte para GPUs NVIDIA de consumo con este pack MLX (el gemelo gguf sí corre en RTX PRO 6000 a 137 tok/s).
- Opciones de despliegue: MTPLX (`mtplx serve`, API compatible con OpenAI); mlx-lm 0.31 con kernels ternarios de MTPLX en proceso; fork de llama.cpp de Dendrite para el gemelo gguf; drafter DFlash 2 para decodificación especulativa.
- Latencia y throughput: 55,3 tok/s vía servidor MTPLX, 59,9 tok/s in-process, ~73 tok/s con DFlash 2 y ~90 tok/s en código, todo en M3 Ultra a batch 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ingot-XLIV-27B-MLX-2bit | 27,36B | 2 bits ternaria (2,25 bpw) | No disponible | KL 0,08572; 55-60 tok/s en M3 Ultra | No disponible | Hugging Face (MLX) |
| Ingot-XLIV-27B-Q2 (gemelo gguf) | 27,36B | 2 bits ternaria | No disponible | KL no publicada; 56,4 tok/s en M3 Ultra, 137 tok/s en RTX PRO 6000 | No disponible | Hugging Face (gguf) |
| Prism ML Ternary Bonsai 2 27B | 27B aprox. | 2 bits ternaria | No disponible | No disponible | No disponible | Hugging Face (gguf y mlx) |
| Qwen3.8-27B (profesor) | 27B aprox. | BF16 | No disponible | Referencia de KL (profesor) | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia no está declarada; no se puede asumir uso comercial sin verificar los términos del modelo base y del profesor.
- La cuantización ternaria de 2 bits introduce degradación frente al profesor BF16 (KL de 0,08572); tareas sensibles a precisión numérica pueden sufrir.
- El pack no carga con mlx-lm estándar: requiere MTPLX o los kernels ternarios específicos, lo que limita la portabilidad.
- No incluye cabeza MTP, por lo que sin el drafter DFlash 2 la decodificación es de un token por paso.
- No se documentan sesgos, idiomas soportados ni comportamiento en contextos largos; el contexto máximo es desconocido.
- Riesgo de alucinación inherente a los modelos de 27B, agravado por la compresión ternaria; no hay evaluaciones de fidelidad publicadas.
- El modelo proviene de una competición de cuantización, no de un ciclo de alineación documentado; el ajuste del minero optimiza KL, no seguridad ni utilidad conversacional.
- La torre de visión está presente pero sin documentación de uso; no se garantiza su correcto funcionamiento en este pack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLIV-27B-MLX-2bit
- Modelo base (MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo base (gguf): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Gemelo gguf de esta submission: https://huggingface.co/dendriteholdings/Ingot-XLIV-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2-MLX
- Runtime MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
