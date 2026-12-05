# doji-tech/tiny-random-LlamaForCausalLM-onnx

## Resumen

`doji-tech/tiny-random-LlamaForCausalLM-onnx` es un modelo de prueba (fixture) publicado por doji-tech: un `LlamaForCausalLM` de solo dos capas con pesos aleatorios, exportado a ONNX plano con operaciones estándar (opset 17). No es un modelo entrenado ni destinado a producción: su propósito es servir como caso de prueba para el paquete de Unity `tools.doji.transformers`, que implementa inferencia de transformers dentro del motor Unity a través de Unity Inference Engine. Genera texto aleatorio por construcción, ya que sus pesos nunca pasaron por un proceso de entrenamiento.

El modelo emplea atención con consultas agrupadas (grouped-query attention) y reproduce la interfaz de entrada y salida de las exportaciones de optimum: recibe `input_ids`, `attention_mask`, `position_ids` y las cachés `past_key_values.{i}.key/value`, y devuelve `logits` junto con `present.{i}.key/value`. Un único grafo procesa tanto el prompt como cada token nuevo, lo que simplifica la integración en el runtime de Unity.

Su relevancia es puramente instrumental: permite validar pipelines de exportación, carga de ONNX y decodificación autoregresiva en entornos Unity sin incurrir en el coste computacional de un modelo real. El repositorio incluye además carpetas con tokenizers de otros modelos (GPT-2, Qwen2.5, Phi-3 y CLIP) para las pruebas de tokenización del paquete. No debe confundirse con un modelo de lenguaje utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (LlamaForCausalLM), 2 capas, atención con consultas agrupadas (GQA) |
| Parametros totales | no disponible (modelo "tiny" con pesos aleatorios; el número exacto no se indica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportación ONNX en precisión original, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (el tokenizer asociado es el de SmolLM2-135M-Instruct; el modelo no produce lenguaje real) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, operaciones estándar); tokenizers en formato Hugging Face |

## Arquitectura y entrenamiento

La arquitectura es un decoder-only transformer de tipo Llama con dos capas y atención con consultas agrupadas, según describe la model card. Los pesos son aleatorios: no ha habido preentrenamiento, ajuste supervisado, RLHF ni DPO. El modelo se generó con el script `tools/causal_lm/make_models.py tiny` del repositorio del paquete `tools.doji.transformers`.

La innovación técnica relevante no está en el modelo en sí, sino en su formato de exportación: un único grafo ONNX que cubre tanto la fase de prompt como la generación token a token, con la misma firma de entradas y salidas que producen las exportaciones de optimum (incluidas las cachés KV por capa). Esto permite validar en Unity Inference Engine el bucle de decodificación autoregresiva completo con un artefacto mínimo. El tokenizer utilizado es el de `HuggingFaceTB/SmolLM2-135M-Instruct`.

## Capacidades

- Generación de texto aleatorio: el modelo produce secuencias sin significado lingüístico, útil únicamente para verificar que el pipeline de inferencia funciona de extremo a extremo.
- Ejecución de decodificación autoregresiva con caché KV: soporta el patrón de prompt más generación token a token con `past_key_values` y `present.{i}.key/value`.
- Compatibilidad con la interfaz de exportación de optimum: mismas entradas (`input_ids`, `attention_mask`, `position_ids`) y salidas (`logits`, cachés) que los modelos exportados convencionalmente.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni capacidades multilingües reales.
- No dispone de modo de razonamiento ni de etiquetas think.
- Sirve como fixture para pruebas de tokenización gracias a las carpetas incluidas con tokenizers de GPT-2, Qwen2.5, Phi-3 y CLIP.

## Casos de uso

- Pruebas de integración en Unity: verificar que el paquete `tools.doji.transformers` carga un ONNX, ejecuta el prompt y genera tokens con caché KV dentro del motor, sin depender de un modelo grande.
- Validación de pipelines de exportación ONNX: comparar la firma de entradas y salidas con la de exportaciones de optimum para detectar regresiones en el conversor.
- Pruebas de tokenización: usar las carpetas `tokenizers/gpt2`, `tokenizers/qwen2_5`, `tokenizers/phi3` y `tokenizers/clip` para validar el comportamiento del tokenizer del paquete frente a distintos vocabularios y licencias.
- CI/CD de la librería: ejecutar tests automáticos rápidos en cada commit con un artefacto de tamaño despreciable (el repositorio ocupa 0.0 GB).
- Desarrollo de runtimes de inferencia: banco de pruebas para medir el coste del bucle de decodificación y de la gestión de cachés sin que el tiempo de cómputo del modelo domine la medición.
- Demostraciones de integración ONNX en Unity: mostrar el flujo completo de carga y generación en entornos donde no es viable distribuir pesos de un modelo real por tamaño o licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, cualquier métrica de calidad (MMLU, HumanEval, GSM8K) carecería de sentido.

## Requisitos de hardware

- VRAM estimada: mínima; el repositorio ocupa 0.0 GB y el modelo tiene dos capas, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquiera; no requiere A100, H100 ni RTX 4090. Una GPU integrada o la CPU es suficiente para los tests.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, etc.) y en dispositivos móviles compatibles con Unity Inference Engine.
- Opciones de despliegue: ONNX Runtime, Unity Inference Engine (a través de `tools.doji.transformers`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo de dos capas, la latencia estará dominada por la sobrecarga del runtime, no por el cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doji-tech/tiny-random-LlamaForCausalLM-onnx | 2 capas, pesos aleatorios (total no disponible) | no disponible | Fixture de pruebas ONNX para Unity | Apache-2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | no disponible en la informacion | Modelo pequeño real de instrucciones | Apache-2.0 | Hugging Face |
| Modelos "tiny-random" de transformers (p. ej. hf-internal-testing) | variable, pesos aleatorios | no disponible | Fixtures de pruebas de la librería transformers | variable | Hugging Face |

La comparación con SmolLM2-135M-Instruct solo es pertinente por el tokenizer compartido; no son alternativas funcionales. Frente a otros fixtures de pruebas, la diferencia es el formato ONNX con interfaz de optimum y la orientación explícita a Unity.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no genera lenguaje coherente y no debe usarse en ninguna aplicación real.
- No ha recibido entrenamiento, por lo que no hay sesgos aprendidos, pero tampoco utilidad práctica; cualquier salida es ruido estadístico.
- No se especifican longitud de contexto, idiomas ni número de parámetros en la model card; estos datos no están disponibles.
- La licencia Apache-2.0 cubre el modelo, pero las carpetas de tokenizers conservan la licencia de su origen (MIT para GPT-2, Phi-3 y CLIP; Apache-2.0 para Qwen2.5); hay que respetarlas por separado si se redistribuyen.
- El repositorio incluye tokenizers de terceros sin modificar; no deben interpretarse como parte del modelo ni como indicación de capacidades multilingües.
- No apto para producción, evaluación de calidad ni benchmarks de rendimiento lingüístico.
- La fecha de creación indicada (2026-11-23) es la registrada en Hugging Face y puede resultar anómala según el contexto temporal del lector.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doji-tech/tiny-random-LlamaForCausalLM-onnx
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- Tokenizer de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Tokenizer GPT-2: https://huggingface.co/openai-community/gpt2
- Tokenizer Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Tokenizer Phi-3: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Tokenizer CLIP: https://huggingface.co/openai/clip-vit-base-patch32
