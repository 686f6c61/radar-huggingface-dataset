# Drop-by-Drop/gemma-2b-DbyD-24W-2to4-FT

## Resumen

`gemma-2b-DbyD-24W-2to4-FT` es un checkpoint cuantizado de `google/gemma-2b` publicado por Drop-by-Drop (DbyD) que implementa una cuantizacion de precision variable ("any-precision") basada en codebooks aditivos. El mismo archivo de pesos permite ejecutar el modelo a 2, 3 o 4 bits por peso, ya que las precisiones bajas son prefijos de las altas y se pueden conmutar en tiempo de ejecucion sin recargar ni recuantizar el modelo.

El modelo resuelve un problema practico de despliegue: adaptar el compromiso entre memoria y calidad a las restricciones de hardware disponibles, en lugar de fijar una unica precision por checkpoint. Se apoya en el articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876), y combina codebooks aditivos, rotacion Block-Hadamard, calibracion por capas y fine-tuning KL tipo Matryoshka.

El checkpoint tiene 1.517.526.016 parametros (los del Gemma-2B original) y un tamano de repositorio de 2,1 GB, coherente con pesos almacenados a 4 bits. La evaluacion publicada se limita a perplejidad en WikiText-2 y C4 con contexto de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: google/gemma-2b) |
| Parametros totales | 1.517.526.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto usado en la evaluacion publicada) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un unico checkpoint (codebooks aditivos, codigos de 8 bits, grupos de 8 pesos) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors (libreria transformers, con codigo de carga `hf.dbyd_hf.load_dbyd`) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de `google/gemma-2b`, un transformer decoder-only de 2B parametros. Sobre esa base se aplica el metodo DbyD de cuantizacion multi-bitwidth: cuatro codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, una rotacion Block-Hadamard (bloque de 256 con signos aleatorios) para reducir valores atipicos y calibracion por capas sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens). No se indica en la model card el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO en Gemma-2B.

Tras la calibracion por capas se aplica un fine-tuning KL tipo Matryoshka sobre 2 y 4 bits, lo que alinea las representaciones de las distintas precisiones dentro del mismo juego de pesos. La propiedad clave es la anidacion: los bits de precision inferior son prefijos de los de precision superior, de modo que `model.set_bits(2)` conmuta la precision sin recargar el checkpoint. La model card no detalla innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles (idiomas soportados no declarados en la model card).
- Razonamiento y comprension de lenguaje heredados del Gemma-2B base, degradados de forma controlada segun la precision elegida.
- Conmutacion dinamica de precision (2, 3 o 4 bits) en tiempo de ejecucion mediante `set_bits`, sin recargar pesos.
- Integracion con el ecosistema `transformers` y con `text-generation-inference` (tag `endpoints_compatible`).
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Despliegue en GPU de gama de consumo: con pesos a 2 o 3 bits el modelo cabe en tarjetas con 4-8 GB de VRAM, permitiendo servir Gemma-2B en portatiles o estaciones con RTX 3060/4060.
- Servicio con presupuesto de memoria variable: un mismo checkpoint puede arrancar a 4 bits en produccion y degradar a 2 o 3 bits bajo picos de carga o en instancias mas pequenas, sin mantener copias separadas del modelo.
- Prototipado y evaluacion rapida: permite medir el impacto de la precision en la calidad de generacion (perplejidad y salida real) con un unico artefacto, util en investigacion sobre cuantizacion.
- Inferencia en el borde o en contenedores con memoria limitada: el tamano de 2,1 GB del repositorio y la posibilidad de operar a 2 bits lo hacen adecuado para entornos con restricciones estrictas de RAM/VRAM.
- Generacion de texto en lote con contexto medio (hasta 4096 tokens): tareas de resumen, clasificacion o redaccion asistida donde la perplejidad a 4 bits (8,81 en WikiText-2) se mantiene cerca del modelo FP16 (8,34).
- Banco de pruebas para tecnicas de cuantizacion: sirve como referencia reproducible para comparar codebooks aditivos frente a metodos como GPTQ o AWQ en el mismo modelo base.

## Benchmarks y rendimiento

Perplejidad publicada en la model card (contexto 4096; menor es mejor):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 8,34 | 11,57 |
| 4 bits | 4,01 | 8,81 | 12,42 |
| 3 bits | 3,01 | 11,22 | 15,56 |
| 2 bits | 2,01 | 18,22 | 25,84 |

Los datos proceden de una unica ejecucion segun el autor. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB de pesos a 4 bits, ~1,6 GB a 3 bits y ~1,1 GB a 2 bits, mas overhead de activaciones y cache KV para contexto de hasta 4096 tokens (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para 4 bits; A100, H100 o L40S para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, especialmente a 2-3 bits.
- Opciones de despliegue: `transformers` con el cargador `hf.dbyd_hf.load_dbyd` del repositorio GitHub del autor; compatible con `text-generation-inference` segun los tags del Hub. No hay soporte declarado para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisiones | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-2b-DbyD-24W-2to4-FT | 1,52B | 4096 | 2, 3 y 4 bits en un checkpoint | Gemma Terms of Use | Cuantizacion any-precision con codebooks aditivos |
| google/gemma-2b | 2,5B (pesos completos) | 8192 | FP16/BF16 | Gemma Terms of Use | Modelo base sin cuantizar; mayor huella de memoria |
| google/gemma-2-2b | ~2,6B | 8192 | FP16/BF16 | Gemma Terms of Use | Generacion posterior de Gemma; no comparable en cuantizacion |
| Cuantizaciones GPTQ/AWQ de Gemma-2B | 2,5B | 8192 | 4 u 8 bits fijos | Gemma Terms of Use | Una precision por checkpoint; no permiten conmutar sin recargar |

## Limitaciones y advertencias

- La perplejidad a 2 bits se degrada notablemente (18,22 en WikiText-2 frente a 8,34 en FP16); el uso a 2 bits debe validarse en la tarea concreta.
- Los resultados publicados provienen de una unica ejecucion y solo cubren perplejidad; no hay evaluaciones de tareas downstream.
- El modelo hereda los sesgos y riesgos de alucinacion de Gemma-2B; la cuantizacion puede amplificarlos a baja precision.
- Los idiomas soportados no estan declarados en la model card; no se garantiza un rendimiento multilingue.
- La licencia Gemma Terms of Use impone restricciones y obligaciones especificas para uso comercial; deben revisarse antes de desplegar.
- Requiere codigo externo (`hf.dbyd_hf`) para la carga; no funciona con un `AutoModelForCausalLM` estandar sin adaptaciones.
- El contexto evaluado es de 4096 tokens; no se confirma soporte mas alla de esa longitud.
- La model card advierte de que los pesos han sido modificados mediante cuantizacion respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/gemma-2b-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/google/gemma-2b
- Codigo de carga (GitHub): https://github.com/liza-babaoglu/Drop-by-Drop
- Paper (arXiv): https://arxiv.org/abs/2606.12876
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
