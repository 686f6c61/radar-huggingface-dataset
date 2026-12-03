# doji-tech/tiny-random-Qwen2ForCausalLM-GGUF

## Resumen

`doji-tech/tiny-random-Qwen2ForCausalLM-GGUF` es un modelo de pruebas publicado por el desarrollador doji-tech dentro del ecosistema del paquete de Unity `tools.doji.transformers`. No es un modelo entrenado para producir lenguaje util: se trata de un `Qwen2ForCausalLM` de 2 capas con pesos aleatorios, convertido a formato GGUF de llama.cpp, cuyo proposito es servir como fixture de tests para validar la implementacion de inferencia en C# y Unity. Genera texto aleatorio por diseno.

El modelo tiene 4.880.672 parametros totales y reutiliza el tokenizador de `Qwen/Qwen2.5-0.5B-Instruct` (licencia Apache 2.0) con el pre-tokenizador `qwen2`. La arquitectura declarada en los ficheros GGUF es `qwen2`, con 4 cabezas de query y 2 cabezas de key/value, e incluye los sesgos de las proyecciones de query, key y value propias de Qwen2.

Su relevancia es acotada pero concreta: es un banco de pruebas reproducible para desarrolladores que implementan o verifican motores de inferencia GGUF en entornos Unity, y permite comparar logits de referencia entre tipos de tensor (F32, BF16, Q8_0) sin depender de un modelo grande. No debe emplearse en produccion ni evaluarse como modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen2ForCausalLM`), 2 capas, pesos aleatorios |
| Parametros totales | 4.880.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, BF16, Q8_0 (ficheros `model-f32.gguf`, `model-bf16.gguf`, `model-q8_0.gguf`) |
| Idiomas soportados | no disponible (tokenizador de Qwen2.5, sin capacidades linguisticas reales) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py` de llama.cpp, commit `244640b7f26e2a7301b27a24edc4f7feaf97d52f`) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de la familia Qwen2 con solo 2 capas, 4 cabezas de atencion para query y 2 para key/value, y con los sesgos en las proyecciones Q, K y V que caracterizan a esta arquitectura. Los pesos son aleatorios: no ha habido preentrenamiento, ajuste supervisado, RLHF ni DPO. El unico componente "real" es el tokenizador, heredado de `Qwen/Qwen2.5-0.5B-Instruct`, con el pre-tokenizador `qwen2`.

La generacion de los ficheros se realiza con el script `tools/causal_lm/make_models.py tiny --arch qwen2 --no-onnx` del repositorio del paquete, seguido de la conversion a GGUF con `--outtype f32`, `bf16` o `q8_0`. Ademas, el script `make_models.py gguf-references --f32` produce logits y tokens de referencia para los tests, lo que convierte al modelo en una herramienta de verificacion numerica entre implementaciones.

## Capacidades

- Generacion de texto aleatorio: es su unico comportamiento funcional, derivado de pesos sin entrenar.
- No dispone de razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (el tokenizador es multilingue, pero el modelo no produce lenguaje coherente).
- Uso previsto como fixture de tests para validar carga de GGUF, tokenizacion y calculo de logits en `tools.doji.transformers`.

## Casos de uso

- Validacion de motores de inferencia GGUF en Unity: sirve para comprobar que `AutoModelForCausalLM.FromGguf` y `AutoTokenizer.FromGguf` cargan correctamente ficheros F32, BF16 y Q8_0 y producen logits coincidentes con las referencias generadas por el script.
- Tests de regresion en CI: al ser un modelo de 0,1 GB con pesos fijos, se puede versionar y ejecutar en pipelines sin coste de GPU, detectando roturas en la capa de conversion o de atencion.
- Verificacion de cuantizacion: comparar la salida de `model-q8_0.gguf` frente a `model-f32.gguf` permite medir el error introducido por Q8_0 en una implementacion concreta.
- Pruebas de tokenizacion: al usar el tokenizador de Qwen2.5, valida la integracion del pre-tokenizador `qwen2` y el manejo de vocabulario en C#.
- Desarrollo de herramientas de inspeccion de GGUF: util para probar parsers de metadatos, cabeceras y tensores sin descargar modelos de varios GB.
- Docencia y ejemplos minimos: permite ilustrar el flujo completo de carga y generacion en Unity con un artefacto pequeno y de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo genera texto aleatorio, por lo que cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquiera de las tres variantes (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: cualquier GPU con soporte CUDA, o incluso CPU; no requiere aceleradores de gama alta.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, integradas) y en CPU.
- Opciones de despliegue: llama.cpp y el propio runtime de `tools.doji.transformers` en Unity; no se ha validado con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; al tener 2 capas y menos de 5 millones de parametros, la latencia sera despreciable frente a modelos reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `doji-tech/tiny-random-Qwen2ForCausalLM-GGUF` | 4,88 M | no disponible | Fixture de tests en Unity | Apache 2.0 | GGUF en Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,5 B | no disponible en esta ficha | Modelo instruct real | Apache 2.0 | Hugging Face |
| Modelos "tiny-random" de transformers (p. ej. `hf-internal-testing/tiny-random-*`) | variable (tipicamente < 10 M) | no disponible | Tests de integracion | variable | Hugging Face |

La comparativa con modelos de produccion no es significativa: este artefacto solo es comparable con otros modelos de prueba cuyo objetivo sea validar infraestructura, no generar contenido.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no produce lenguaje coherente y no debe usarse en produccion ni en evaluaciones de calidad.
- Riesgo de alucinacion total por construccion; cualquier salida es ruido estadistico.
- No hay informacion sobre sesgos porque no ha habido entrenamiento con datos.
- Longitud de contexto no documentada; no se debe asumir ninguna ventana concreta.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo carece de utilidad comercial real; el tokenizador heredado de Qwen2.5 tambien es Apache 2.0.
- El modelo esta pensado exclusivamente para el ecosistema `tools.doji.transformers`; su integracion con otros runtimes no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/doji-tech/tiny-random-Qwen2ForCausalLM-GGUF
- Repositorio del paquete Unity: https://github.com/julienkay/tools.doji.transformers
- llama.cpp (conversion GGUF): https://github.com/ggml-org/llama.cpp
- Tokenizador de referencia: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
