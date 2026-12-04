# doji-tech/tiny-random-Qwen3_5ForCausalLM-onnx

## Resumen

`tiny-random-Qwen3_5ForCausalLM-onnx` es un modelo de pruebas publicado por doji-tech, no un modelo entrenado para uso real. Se trata de una implementación de la arquitectura `Qwen3_5ForCausalLM` con solo 4 capas y pesos aleatorios, exportada a formato ONNX (opset 17) para validar el motor de inferencia del paquete de Unity `tools.doji.transformers`. El modelo genera texto aleatorio por diseño y no tiene ninguna utilidad como modelo de lenguaje.

Su interes tecnico esta en que reproduce fielmente el esquema hibrido de atencion de Qwen3.5: las capas 0 a 2 emplean atencion lineal basada en Gated DeltaNet y la capa 3 usa atencion completa. Esto permite a los desarrolladores del paquete probar la carga de estados recurrentes y de cache KV en un grafo ONNX realista sin necesidad de descargar pesos de gran tamano (el repositorio ocupa 0,1 GB).

La relevancia es, por tanto, exclusivamente de ingenieria: sirve como fixture de test para validar la integracion de operadores personalizados (`ai.doji::GatedDeltaRule`) y el manejo de estados entre pasos de decodificacion. No debe confundirse con un modelo de la familia Qwen publicada por Alibaba; solo reutiliza el tokenizer de `Qwen/Qwen3.5-0.8B`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (Gated DeltaNet) en capas 0-2 y atencion completa en capa 3 |
| Parametros totales | No disponible (pesos aleatorios, 4 capas; el repo ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (exportado en ONNX, presumiblemente FP32) |
| Idiomas soportados | No disponible (tokenizer de Qwen/Qwen3.5-0.8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo implementa una variante hibrida de transformer con 4 capas. Las capas 0, 1 y 2 usan atencion lineal con la regla gated delta, empaquetada como un nodo de dominio personalizado `ai.doji::GatedDeltaRule` con entradas `query`, `key`, `value`, `g`, `beta` e `initialState`, salidas `output` y `finalState`, y un atributo float `scale`. La capa 3 usa atencion completa estandar con cache KV. El resto de nodos del grafo son operadores ONNX estandar.

No ha habido entrenamiento: los pesos son aleatorios. El objetivo es servir de fixture para el paquete `tools.doji.transformers`, que carga el modelo mediante `tools.doji.onnx-model-loader` y lo ejecuta a traves de `tools.doji.sentis-utils`. El grafo esta disenado para ejecutarse tanto en la fase de prompt como en cada token nuevo, gestionando explicitamente los estados: `past_key_values.{i}.key/value` para capas de atencion completa, `past_conv.{i}` (estado de la convolucion causal) y `past_recurrent.{i}` (estado de la regla gated delta) para capas lineales. Las salidas correspondientes son `logits`, `present.{i}.key/value`, `present_conv.{i}` y `present_recurrent.{i}`.

El modelo se genero con el script `tools/causal_lm/make_models.py tiny --arch qwen3_5` del repositorio del paquete, y emplea el tokenizer de `Qwen/Qwen3.5-0.8B` (revision `2fc06364715b967f1860aea9cf38778875588b17`).

## Capacidades

- No genera texto coherente: produce salida aleatoria por construccion.
- No soporta razonamiento, codigo, matematicas ni ninguna tarea cognitiva.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles (depende del tokenizer, pero la salida es aleatoria).
- Su unica funcion es validar la carga y ejecucion de grafos ONNX con atencion hibrida y estados recurrentes en el motor de Unity.

## Casos de uso

- Pruebas de integracion del paquete `tools.doji.transformers`: verificar que el cargador ONNX resuelve correctamente los nodos `ai.doji::GatedDeltaRule` y los tensores de estado en cada paso de decodificacion.
- Validacion de exportacion ONNX: comparar el grafo generado por `make_models.py` con el esperado para detectar regresiones en la firma de entradas y salidas.
- Test de gestion de cache KV y estados recurrentes: comprobar que `past_conv` y `past_recurrent` se actualizan correctamente entre tokens en un modelo con atencion hibrida.
- CI del motor de inferencia de Unity: ejecutar el modelo en pipelines automatizados para detectar roturas en la carga de operadores personalizados sin consumir recursos significativos.
- Desarrollo de kernels o backends alternativos: usar el modelo como referencia ligera para validar implementaciones de la regla gated delta.
- Benchmarking de latencia de carga y ejecucion de grafos ONNX pequenos en Sentis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, cualquier metrica de calidad seria irrelevante.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB (repositorio de 0,1 GB en ONNX, 4 capas).
- GPU recomendadas: cualquier GPU integrada o dedicada moderna; no requiere aceleradores de datacenter.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o superiores.
- Opciones de despliegue: ONNX Runtime, Unity Sentis a traves de `tools.doji.onnx-model-loader` y `tools.doji.sentis-utils`. No se ha validado con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo diminuto, la latencia estara dominada por la sobrecarga del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doji-tech/tiny-random-Qwen3_5ForCausalLM-onnx | No disponible (4 capas) | No disponible | Fixture de test ONNX | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | ~0,8B | No disponible en esta ficha | Modelo de lenguaje real | Apache 2.0 | Hugging Face |
| Otros tiny-random de Hugging Face | Variable (tipicamente <10M) | No disponible | Pruebas de pipelines | Variable | Hugging Face |

La comparacion relevante es con el modelo del que toma el tokenizer (`Qwen/Qwen3.5-0.8B`), que si es un modelo funcional, y con otros repositorios `tiny-random` usados como fixtures en tests de transformers. No compite en ninguna categoria de rendimiento.

## Limitaciones y advertencias

- Pesos aleatorios: la salida es texto sin sentido; no debe usarse en produccion ni en demos.
- No es un modelo de la familia Qwen oficial; solo comparte arquitectura y tokenizer.
- No se han publicado datos sobre sesgos, alucinacion o comportamiento multilingue porque no aplica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo carece de cualquier valor funcional.
- Depende de un operador de dominio personalizado (`ai.doji::GatedDeltaRule`) que no es estandar ONNX; otros runtimes distintos de los del ecosistema doji no podran cargarlo sin implementar dicho operador.
- El repositorio se actualizo por ultima vez el 2026-11-25 y tiene muy pocas descargas (29) y ningun like, lo que refleja su caracter interno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doji-tech/tiny-random-Qwen3_5ForCausalLM-onnx
- Repositorio del paquete de transformers para Unity: https://github.com/julienkay/tools.doji.transformers
- Cargador ONNX: https://github.com/julienkay/tools.doji.onnx-model-loader
- Utilidades Sentis: https://github.com/julienkay/tools.doji.sentis-utils
- Tokenizer de referencia: https://huggingface.co/Qwen/Qwen3.5-0.8B
