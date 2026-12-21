# Drop-by-Drop/Qwen3-4B-DbyD-234W-2to4-FT

## Resumen

Qwen3-4B-DbyD-234W-2to4-FT es un checkpoint cuantizado del modelo Qwen/Qwen3-4B desarrollado por el equipo Drop-by-Drop (Liza Babaoglu, Shuangyi Chen y Ashish Khisti). Su particularidad es que implementa cuantizacion aditiva de precision variable (any-precision): un unico archivo de pesos permite ejecutar el modelo a 2, 3 o 4 bits por peso, y las precisiones bajas son prefijos de las altas, de modo que se puede cambiar de bitwidth en tiempo de ejecucion sin recargar ni recuantizar el modelo.

El modelo resuelve el problema de desplegar LLMs en entornos con restricciones de memoria variables: en lugar de mantener checkpoints separados por bitwidth, un solo artefacto cubre el rango 2-4 bits mediante cuatro codebooks aditivos de 8 bits, rotacion Block-Hadamard y ajuste fino con Matryoshka KL. El checkpoint ocupa 2,6 GB en el Hub y declara 2.209.938.944 parametros en los metadatos (el base Qwen3-4B tiene alrededor de 4.000 millones, por lo que el recuento refleja los pesos ya cuantizados).

Es relevante para investigadores y desarrolladores interesados en tecnicas de cuantizacion de vanguardia y en despliegues flexibles, y acompania al paper "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con cuantizacion aditiva any-precision |
| Parametros totales | 2.209.938.944 (metadatos del Hub, pesos cuantizados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (evaluado en ese contexto; contexto nativo del base no disponible) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (4 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; carga via `load_dbyd` del repo GitHub) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de la familia Qwen3, y le aplica el metodo Drop-by-Drop de cuantizacion multi-bitwidth. La representacion usa cuatro codebooks aditivos con codigos de 8 bits sobre grupos de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 256, signos aleatorios) para reducir valores atipicos antes de cuantizar. El calibrado se realizo sobre el conjunto de entrenamiento de WikiText-2 con 1024 secuencias de 4096 tokens.

Sobre esa base se aplico calibracion capa por capa y posteriormente un ajuste fino con Matryoshka KL simultaneo a 2, 3 y 4 bits, lo que permite que las representaciones de menor precision sean prefijos de las de mayor precision. El resultado es un unico checkpoint del que se pueden extraer pesos a 2, 3 o 4 bits (medidos como 2,01, 3,01 y 4,01 bits por peso respectivamente) y cambiar de bitwidth en inferencia mediante `model.set_bits(n)` sin recargar.

## Capacidades

- Generacion de texto conversacional y de proposito general heredada de Qwen3-4B.
- Razonamiento y matematicas basicas (capacidades del modelo base, no reevaluadas en la model card).
- Generacion de codigo (capacidad del base, no reevaluada en la model card).
- Cambio dinamico de precision en tiempo de ejecucion (2, 3 o 4 bits) sin recargar pesos.
- Compatible con text-generation-inference y endpoints de Hugging Face (etiquetas del Hub).
- Soporte de tool calling y agentes: no documentado en la informacion disponible (depende del base Qwen3-4B).
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo thinking o vision: no disponible en esta variante (Qwen3-4B es solo texto).

## Casos de uso

- Despliegue con presupuesto de memoria variable: un mismo checkpoint permite servir a 4 bits cuando hay VRAM holgada y bajar a 2 o 3 bits bajo presion de memoria, cambiando con `set_bits` sin reiniciar el proceso.
- Investigacion en cuantizacion: referencia reproducible del metodo Drop-by-Drop para comparar perplejidad a 2, 3 y 4 bits frente a tecnicas como GPTQ, AWQ o bitsandbytes.
- Inferencia en GPU de consumo: a 2 bits el modelo cabe en GPUs con 4-8 GB de VRAM, lo que permite ejecutar un modelo de la familia Qwen3-4B en equipos modestos.
- Servicio de generacion de texto en CPU o entornos edge: con llama.cpp u otro runtime compatible (si se convierte a GGUF, no disponible en el repo) el checkpoint de 2,6 GB es manejable en memoria.
- Evaluacion de compromiso calidad/memoria en produccion: medir en el propio dominio la caida de perplejidad al pasar de 4 a 3 o 2 bits antes de fijar la precision de servicio.
- Fine-tuning o adaptacion sobre pesos cuantizados: usar el checkpoint como punto de partida para experimentos de ajuste con presupuesto de bits fijo.
- Prototipado conversacional con transformers: carga directa via `load_dbyd` y `AutoTokenizer` para pruebas de generacion de texto.

## Benchmarks y rendimiento

Perplejidad del checkpoint (contexto 4096, menor es mejor), segun la model card:

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 12,43 | 15,46 |
| 4 bits | 4,01 | 12,00 | 16,21 |
| 3 bits | 3,01 | 12,55 | 18,14 |
| 2 bits | 2,01 | 19,14 | 29,90 |

Los datos provienen de una unica ejecucion segun el autor. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,6 GB; a 4 bits los pesos rondan 2,2 GB, a 3 bits aproximadamente 1,7 GB y a 2 bits aproximadamente 1,1 GB, mas overhead de activaciones y KV cache para 4096 tokens.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para 2-3 bits; 6-8 GB para 4 bits con contexto 4096. A100, H100 o RTX 4090 sobran para este tamano.
- GPU de consumo: cabe en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 y superiores; a 2 bits puede caber en GPUs de 4 GB.
- Opciones de despliegue: transformers con el codigo `hf.dbyd_hf` del repo GitHub (unica via documentada); text-generation-inference y endpoints de Hugging Face aparecen como etiquetas de compatibilidad. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-DbyD-234W-2to4-FT | 2,21 B (pesos cuantizados) | 4096 (evaluado) | 2/3/4 bits en un checkpoint | Apache 2.0 | Hugging Face + GitHub |
| Qwen/Qwen3-4B (base) | ~4 B | no disponible en esta ficha | FP16/BF16 | Apache 2.0 | Hugging Face |
| GPTQ/AWQ de Qwen3-4B | ~4 B | no disponible en esta ficha | 4 bits fijo | Apache 2.0 | Hugging Face (terceros) |

La ventaja diferencial frente a cuantizaciones fijas (GPTQ, AWQ, bitsandbytes) es la capacidad de operar a 2, 3 o 4 bits con el mismo artefacto y sin recuantizar; el coste es la dependencia de un codigo de carga especifico (`load_dbyd`) fuera de transformers estandar. No se dispone de comparativas de rendimiento frente a estos metodos en la informacion proporcionada.

## Limitaciones y advertencias

- A 2 bits la perplejidad en C4 casi se duplica respecto a FP16 (29,90 frente a 15,46) y en WikiText-2 sube de 12,43 a 19,14; el uso a 2 bits debe validarse en la tarea concreta.
- Los resultados de perplejidad son de una unica ejecucion segun el autor, sin intervalos de confianza.
- Requiere codigo externo (`hf.dbyd_hf` del repo GitHub) para cargar el modelo; no es un checkpoint transformers estandar.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingue mas alla del modelo base.
- Riesgo de alucinacion y sesgos heredados de Qwen3-4B; no se han publicado analisis especificos para esta variante cuantizada.
- Contexto evaluado limitado a 4096 tokens; el contexto nativo del base no se detalla en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que los pesos han sido modificados por cuantizacion.
- No se documenta soporte en runtimes de produccion como vLLM o llama.cpp, lo que limita el despliegue a transformers o TGI/endpoints.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen3-4B-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo de carga (GitHub): https://github.com/liza-babaoglu/Drop-by-Drop
- Paper (arXiv): https://arxiv.org/abs/2606.12876
- Cita: Babaoglu, Chen, Khisti, "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", ICLR 2027.
