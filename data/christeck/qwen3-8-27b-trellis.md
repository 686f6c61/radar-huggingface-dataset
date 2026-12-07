# Christeck/Qwen3.8-27B-Trellis

## Resumen

Qwen3.8-27B-Trellis es una redistribución cuantizada del modelo base Qwen/Qwen3.8-27B (familia Qwen3.5, denso y multimodal), publicada por Christeck Lab (Christian Leyva) en noviembre de 2026. El autor ha aplicado el cuantizador Trellis, de la familia EXL3 (exllamav3 v1.x), para reducir los pesos a aproximadamente 3,0 bits por peso y reempaquetarlos en un contenedor GGUF v3 de 11,6 GB, pensado específicamente para Apple Silicon.

El problema que resuelve es el de ejecutar un modelo de gran tamaño en hardware de consumo con memoria unificada: el pack permite cargar el modelo en una máquina con 64 GB de RAM unificada (verificado en un M1 Max) manteniendo, según el autor, una salida 100 % idéntica en tokens al control Q8_0 en las pruebas realizadas. No obstante, los pesos solo se decodifican correctamente con el motor metal-trellis, un fork de llama.cpp con soporte Trellis/EXL3 para el backend Metal; el llama.cpp estándar carga el archivo pero produce decodificación incorrecta.

Es relevante ahora porque demuestra una ruta de cuantización extrema (unos 3 bits por peso) con verificación numérica explícita, aunque su adopción está limitada por la dependencia de un motor no estándar y por la ausencia de benchmarks propios del modelo denso (el único dato de rendimiento publicado corresponde a un pack hermano MoE distinto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, base multimodal); pesos en formato tensorial Trellis (EXL3) |
| Parametros totales | 6.608.216.576 (según safetensors del repo); el nombre comercial indica 27B, discrepancia no aclarada en la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens probados por el autor; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Trellis/EXL3 a ~3,0 bits por peso (codebook `mcg`), embeddings en Q8_0, escalas y normas en FP32 |
| Idiomas soportados | Inglés y español (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (1.668 tensores: 401 tiles Trellis, 105 Q8_0, 1.162 FP32); fuente original en safetensors EXL3 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5, descrito en la model card como base multimodal. Sobre él no se ofrece información de entrenamiento (número de tokens, composición del dataset, fases de RLHF o DPO) en la información disponible. La contribución de este repositorio no es el entrenamiento, sino la cuantización: se parte de los safetensors ya cuantizados en EXL3 (`TrellisMLX3.8-27`) y se reempaquetan en un contenedor GGUF, es decir, los mismos pesos en otro formato.

La innovación técnica es el esquema Trellis de la familia EXL3: ~3,0 bits por peso con codebook `mcg` y calibración de 250 × 2048 filas, manteniendo embeddings en Q8_0 y escalas y normas en FP32 para preservar precisión. El autor reporta verificación numérica en un M1 Max con 64 GB (19 de noviembre de 2026): las puertas numéricas pasan (jueces mul1 con K=2..5, error máximo 7,2e-06) y la salida es 100 % idéntica en tokens al control Q8_0 en 128 tokens × 3 ejecuciones. El throughput de 2,7 tok/s medido en esa fase precede al decodificador optimizado y el propio autor lo califica de no representativo.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repo.
- Razonamiento y generación de código: el pack hermano MoE del mismo autor obtuvo 75 % (45/60) en CT-bench-mini, un conjunto de 60 tareas de programación; no hay resultados equivalentes publicados para este pack denso.
- Capacidades multimodales heredadas del modelo base (descrito como base multimodal), aunque la model card no detalla qué modalidades se conservan tras la cuantización.
- Soporte multilingüe limitado a inglés y español según la model card.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con APIs de inferencia, aunque el motor requerido es metal-trellis.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: cargar el GGUF de 11,6 GB en un equipo Apple Silicon de 64 GB permite ejecutar un modelo de escala 27B sin GPU dedicada, usando `llama-cli -m Qwen3.8-27B-Trellis.gguf -c 32768` con el motor metal-trellis.
- Asistentes conversacionales en local con privacidad de datos: al ejecutarse íntegramente en el equipo, es adecuado para prototipos de atención al cliente o asistentes internos donde los datos no pueden salir de la máquina, con contexto de hasta 32.768 tokens.
- Experimentación en cuantización extrema: sirve como referencia reproducible para investigadores que estudien el impacto de ~3 bits por peso, ya que el autor publica las puertas numéricas y la comparación token a token contra Q8_0.
- Desarrollo y revisión de código en estaciones de trabajo Mac: el modelo base de la familia Qwen3.5 tiene buen desempeño en programación (evidenciado indirectamente por el 75 % del pack hermano en CT-bench-mini), lo que permite usarlo como asistente de código offline.
- Procesamiento de documentos en español e inglés: con 32.768 tokens de contexto probados, puede resumir o extraer información de documentos largos en ambos idiomas en un portátil Apple Silicon.
- Evaluación comparativa de motores de inferencia: útil para equipos que comparen metal-trellis frente a llama.cpp estándar, midiendo velocidad y fidelidad de decodificación en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo denso en la información disponible. Los únicos datos de rendimiento citados corresponden a la verificación del propio pack y a un modelo distinto:

| Prueba | Resultado | Contexto |
|---|---|---|
| Fidelidad vs control Q8_0 | 100 % token-idéntico (128 tokens × 3 ejecuciones) | M1 Max 64 GB, 19-nov-2026 |
| Puertas numéricas mul1 (K=2..5) | Error máximo 7,2e-06 | Misma ejecución |
| Contexto probado | 32.768 tokens | Misma ejecución |
| Throughput medido | 2,7 tok/s (no representativo, previo al decodificador optimizado) | Misma ejecución |
| CT-bench-mini (60 tareas de código) | 75 % (45/60) | Pack hermano Qwen3.5-35B-A3B-Trellis, 23-nov-2026, no este modelo |

## Requisitos de hardware

- VRAM/RAM estimada: 11,6 GB de pesos más overhead de contexto; con memoria unificada de 64 GB se verificó con 32.768 tokens de contexto.
- GPU recomendadas: Apple Silicon (M1 Max verificado); el motor metal-trellis solo implementa backend Metal, por lo que no hay soporte documentado para CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (verificado en M1 Max de 64 GB); no hay datos para configuraciones menores.
- Opciones de despliegue: exclusivamente metal-trellis (fork de llama.cpp con soporte Trellis/EXL3); llama.cpp estándar carga el archivo pero no lo decodifica correctamente. No se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: el único dato publicado (2,7 tok/s) corresponde a una versión previa del decodificador y el autor lo descarta como referencia; no hay cifras actuales disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Trellis (este) | 27B nominales (6,6B en safetensors) | 32.768 probados | ~3,0 bits/peso Trellis EXL3 | Apache 2.0 | GGUF, solo metal-trellis |
| Qwen/Qwen3.8-27B (base) | 27B nominales | No disponible | BF16/FP16 original | Apache 2.0 | Safetensors en Hugging Face |
| Qwen3.5-35B-A3B-Trellis (hermano) | 35B totales, MoE | No disponible | Trellis EXL3 | Apache 2.0 | GGUF, metal-trellis; 75 % en CT-bench-mini |

No se dispone de datos de benchmarks del modelo base ni de alternativas de otros autores en la información proporcionada, por lo que la comparación de rendimiento queda limitada al dato del pack hermano MoE.

## Limitaciones y advertencias

- Dependencia crítica de motor: los pesos solo se decodifican correctamente con metal-trellis; usar llama.cpp estándar produce salida incorrecta pese a que el archivo carga.
- Discrepancia de tamaño: el nombre indica 27B pero los safetensors declaran 6.608.216.576 parámetros; conviene verificar antes de planificar requisitos de memoria.
- Sin benchmarks propios: no hay resultados de MMLU, HumanEval, GSM8K ni similares para este pack; el 75 % en CT-bench-mini pertenece a otro modelo.
- Rendimiento no representativo: la única cifra de velocidad publicada (2,7 tok/s) está obsoleta según el propio autor.
- Plataforma restringida: solo Apple Silicon con backend Metal; sin soporte CUDA documentado.
- Idiomas limitados a inglés y español según la model card.
- Riesgo de alucinación inherente a los modelos de lenguaje, no evaluado específicamente en este pack; la cuantización a ~3 bits puede degradar tareas sensibles a precisión aunque la verificación reportada sea favorable.
- Licencia Apache 2.0 permite uso comercial, pero la obligación práctica de usar un fork específico de llama.cpp puede afectar al soporte en producción.
- Repositorio sin descargas ni interacciones en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Christeck/Qwen3.8-27B-Trellis
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor metal-trellis: https://github.com/Christeck-AI/metal-trellis
- Pack hermano MoE: https://huggingface.co/Christeck/Qwen3.5-35B-A3B-Trellis
- Web del autor: https://christeck.com/
