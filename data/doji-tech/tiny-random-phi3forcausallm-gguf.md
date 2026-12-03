# doji-tech/tiny-random-Phi3ForCausalLM-GGUF

## Resumen

`doji-tech/tiny-random-Phi3ForCausalLM-GGUF` es un artefacto de pruebas, no un modelo de lenguaje funcional. Se trata de una implementación minúscula de la arquitectura `Phi3ForCausalLM` con pesos inicializados aleatoriamente (2.072.736 parámetros totales, 2 capas), convertida a formato GGUF mediante el script `convert_hf_to_gguf.py` de llama.cpp. Su propósito es servir como fixture de tests para el paquete de Unity `tools.doji.transformers`, que implementa inferencia de transformers en C# dentro del motor Unity.

El modelo genera texto aleatorio por diseño: los pesos no han sido entrenados y el autor lo indica explícitamente en la model card. Utiliza el tokenizador sentencepiece de `microsoft/Phi-3-mini-4k-instruct` (licencia MIT) para que la tokenización sea realista y los tests puedan validar el pipeline completo de tokenización, carga de pesos y decodificación sin depender de un modelo grande.

Su relevancia es por tanto de ingeniería de software: permite validar la corrección numérica (logits de referencia) de una implementación de inferencia GGUF en un entorno Unity sin coste computacional ni requisitos de hardware. No debe confundirse con un modelo Phi-3 real ni usarse para ninguna tarea de generación de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Phi-3 (`phi3` en GGUF), 2 capas, pesos aleatorios |
| Parametros totales | 2.072.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el tokenizador asociado es de Phi-3-mini-4k, pero no se declara contexto efectivo) |
| Tipos de cuantizacion | F32, BF16, Q8_0 (tres ficheros GGUF publicados) |
| Idiomas soportados | no disponible (el modelo no genera lenguaje real) |
| Licencia | MIT |
| Formato de pesos | GGUF (variantes `model-f32.gguf`, `model-bf16.gguf`, `model-q8_0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es la de `Phi3ForCausalLM` tal como la interpreta llama.cpp: un decoder-only transformer con 2 capas y pesos aleatorios. Los ficheros GGUF declaran arquitectura `phi3` y tokenizador `llama` (sentencepiece). En la variante BF16 las matrices están en BF16 y las normas en F32; en Q8_0 las matrices están cuantizadas a 8 bits y las normas permanecen en F32.

No ha habido entrenamiento: el modelo se genera con el script `tools/causal_lm/make_models.py tiny --arch phi3` del repositorio del paquete y se convierte con llama.cpp en el commit `244640b7f26e2a7301b27a24edc4f7feaf97d52f`. El autor publica además logits y tokens de referencia (generados con `make_models.py gguf-references --f32`) para comparar la salida de la implementación bajo test contra una referencia determinista.

## Capacidades

- No genera lenguaje: produce texto aleatorio por construcción.
- Sirve como fixture de test para validar carga de GGUF, tokenización sentencepiece y cálculo de logits en Unity (C#).
- Permite comparar la implementación `Doji.AI.Transformers` contra logits de referencia en F32.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües reales.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Tests de integración del paquete `tools.doji.transformers`: cargar `model-q8_0.gguf` con `AutoModelForCausalLM.FromGguf` y verificar que los logits coinciden con las referencias publicadas.
- Validación de tokenizadores en C#: usar el tokenizador sentencepiece de Phi-3-mini para comprobar la codificación/decodificación de cadenas dentro del pipeline de Unity.
- Pruebas de regresión de cuantización: comparar las salidas F32, BF16 y Q8_0 para detectar desviaciones introducidas por la cuantización en la implementación.
- CI/CD de plugins de Unity: ejecutar tests de inferencia sin GPU ni modelos grandes, manteniendo tiempos de build bajos.
- Desarrollo de tooling de conversión GGUF: servir como entrada mínima para validar scripts de conversión y parseo de metadatos.
- Docencia o demostración de pipelines de inferencia: ilustrar la estructura de un GGUF `phi3` con un artefacto de tamaño despreciable (repo de 0.0 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en cualquier cuantización (2,07 M de parámetros); cabe holgadamente en cualquier GPU o incluso en CPU.
- GPU recomendadas: cualquiera; no requiere aceleración dedicada.
- Cabe en GPU consumer: sí, en cualquier modelo (incluidas iGPU).
- Opciones de despliegue: llama.cpp, y el runtime propietario del paquete Unity `tools.doji.transformers` (C#). No está pensado para vLLM, TGI ni Ollama en producción.
- Latencia y throughput: no disponibles; irrelevantes para su propósito de test.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doji-tech/tiny-random-Phi3ForCausalLM-GGUF | 2,07 M | no disponible | Fixture de tests para Unity | MIT | Hugging Face (GGUF) |
| doji-tech/tiny-random-Phi3ForCausalLM-onnx | no disponible | no disponible | Fixture de tests (ONNX) | MIT | Hugging Face |
| microsoft/Phi-3-mini-4k-instruct | 3,8 B | 4.096 tokens | Modelo instructivo real | MIT | Hugging Face |

La comparación con Phi-3-mini solo es pertinente por compartir arquitectura y tokenizador; el artefacto de doji-tech no es un modelo funcional y no admite comparación de calidad.

## Limitaciones y advertencias

- Los pesos son aleatorios: cualquier salida es texto sin sentido. No usar en producción ni en demos de cara al usuario.
- No se han publicado datos de sesgos, alucinación o evaluación, porque no ha habido entrenamiento.
- El contexto efectivo no está declarado; el tokenizador asociado proviene de Phi-3-mini-4k, pero eso no garantiza un límite de 4.096 tokens en este artefacto.
- Licencia MIT: permite uso comercial del artefacto, pero al no ser un modelo funcional el permiso es irrelevante en la práctica.
- El tokenizador sentencepiece procede de `microsoft/Phi-3-mini-4k-instruct` (MIT); conviene conservar la atribución si se redistribuye.
- El modelo está atado a un commit concreto de llama.cpp para la conversión; cambios en el formato GGUF pueden romper la compatibilidad con los tests.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-random-Phi3ForCausalLM-GGUF
- Modelo origen ONNX: https://huggingface.co/doji-tech/tiny-random-Phi3ForCausalLM-onnx
- Tokenizador de referencia: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- llama.cpp (conversión GGUF): https://github.com/ggml-org/llama.cpp
