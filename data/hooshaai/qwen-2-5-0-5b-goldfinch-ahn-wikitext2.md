# Hooshaai/qwen-2.5-0.5b-goldfinch-ahn-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-goldfinch-ahn-wikitext2` es un checkpoint experimental de `Qwen/Qwen2.5-0.5B` en el que 18 de sus 24 bloques de atencion del decodificador han sido sustituidos por el operador `goldfinch_ahn` (`GoldFinchAHNBlock`), una atencion hibrida de ventana deslizante combinada con memoria recurrente con compuerta, perteneciente a la libreria NeuralOps. El resultado es un modelo hibrido transformer/SSM de 564.314.020 parametros de pesos (frente a los 494M del modelo base declarados en la model card) con 1076,41 MB en FP16 y un adaptador asociado.

El objetivo del trabajo no es producir un modelo competitivo para produccion, sino servir como banco de pruebas reproducible de "cirugia de atencion" y destilacion de representaciones ocultas: se mide cuanto rendimiento se pierde al reemplazar la atencion softmax GQA nativa por un operador subcuadratico y cuanto se recupera tras dos etapas de knowledge distillation sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

La relevancia actual es metodologica: documenta de forma explicita la caida de perplejidad tras el trasplante (de 15,38 del profesor a 121.396,70 en zero-shot) y la recuperacion parcial hasta 316,25 tras la destilacion, con un protocolo de cache offline de representaciones ejecutado en una RTX 3090 de 24 GB y 0 MB de VRAM dedicada al profesor. La licencia es MIT y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 18/24 capas con `goldfinch_ahn` (ventana deslizante + memoria recurrente con compuerta) y 6/24 capas con GQA softmax nativa de Qwen2 |
| Parametros totales | 564.314.020 (metadatos del Hub); 494M en el modelo base Qwen2.5-0.5B segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion se realizo a longitud de secuencia 512. El modelo base Qwen2.5-0.5B soporta 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo de 1076,41 MB mas adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (enlace a `github.com/tahamajs/NeuralOps/blob/main/LICENSE`) |
| Formato de pesos | Safetensors (FP16 completo) mas adaptador; libreria `neuralops` |
| Dimensiones del bloque | D=896, H_q=14, H_kv=2, d_h=64, RoPE con theta=1.000.000 |
| Topologia de cirugia | `hybrid_3_1`: 18 capas trasplantadas (indices 0,1,2,4,5,6,8,9,10,12,13,14,16,17,18,20,21,22) y 6 anclas GQA (3,7,11,15,19,23) |
| Dispatch de kernels | Tres niveles: CUDA / Triton / PyTorch |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, D=896, 14 cabezas de consulta y 2 de clave/valor). Sobre esa base se aplica una "cirugia" determinista con ratio 3:1: tres de cada cuatro bloques de atencion se sustituyen por `GoldFinchAHNBlock`, un operador de la familia `ssm` que combina atencion de ventana deslizante (radio efectivo = window_size // 2, con 0 o >= seq_len para contexto causal completo) con memoria recurrente con compuerta controlada por un sesgo inicial por cabeza (`gate_init_bias`). Las seis capas restantes conservan la atencion softmax GQA preentrenada para mantener el enrutamiento contextual global y las cabezas de induccion. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una unica `o_proj` y expansion de cabezas KV de 2 a 14, evitando el colapso de proyecciones no inicializadas. El adaptador `QwenAttentionAdapter` gestiona GQA y RoPE.

El entrenamiento consiste en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2, realizada con la arquitectura de cache offline de representaciones de NeuralOps en una RTX 3090 de 24 GB y 0 MB de VRAM del profesor. La etapa 1 (30% del presupuesto, 119 pasos) congela el backbone y entrena solo modulos de atencion y normalizacion de capa, con pesos maestros FP32, AMP FP16 con `GradScaler`, AdamW (lr=2,0e-4, weight decay 0,01, clipping de gradiente 1,0) y una perdida de MSE por capa mas 0,25 veces (1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 270 pasos) realiza destilacion de representaciones de extremo a extremo. La model card no detalla la composicion completa del dataset mas alla de WikiText-2 ni menciona RLHF o DPO.

## Capacidades

- Generacion de texto causal autorregresiva en ingles.
- Soporte de atencion con consultas agrupadas (GQA) mediante adaptador.
- Contexto causal completo o de ventana deslizante configurable segun el parametro `window_size` del operador.
- Capacidad de memoria recurrente con compuerta por cabeza, ajustable mediante `gate_init_bias`.
- Perfil conversacional declarado en los tags del Hub (`conversational`), heredado de la pipeline de Qwen2.5-0.5B.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion reproducible de cirugia de atencion: el checkpoint permite comparar directamente la perplejidad de WikiText-2 entre el profesor (15,38), el estudiante zero-shot tras el trasplante (121.396,70) y el estudiante destilado (316,25), sirviendo de linea base para nuevos operadores subcuadraticos.
- Validacion de protocolos de knowledge distillation: las dos etapas documentadas (alineamiento de subespacio con backbone congelado y destilacion de extremo a extremo) se pueden replicar o modificar sobre este checkpoint para medir el impacto de cada fase en la recuperacion de perplejidad.
- Pruebas de operadores SSM y hibridos en entornos academicos: util para evaluar el comportamiento de `GoldFinchAHNBlock` con ventana deslizante y compuerta de memoria en un modelo de 0,5B que cabe en una GPU de consumo.
- Desarrollo de adaptadores de atencion para modelos Qwen2: el `QwenAttentionAdapter` con manejo de GQA y RoPE (theta=1.000.000) sirve como referencia de implementacion para trasplantar operadores a otros tamanos de la familia Qwen2.5.
- Experimentos de eficiencia en inferencia: el dispatch CUDA/Triton/PyTorch permite medir latencia y throughput de un operador subcuadratico frente a la atencion softmax nativa en una RTX 3090.
- Docencia y formacion en tecnicas de destilacion: el caso ilustra de forma cuantitativa el coste de reemplazar mecanismos de atencion y las estrategias para mitigarlo, con telemetria completa de pasos, hiperparametros y presupuesto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card, medidos en el split de validacion de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512, batch_size=8, grad_accum=4, sobre una NVIDIA GeForce RTX 3090 de 24 GB. La metrica de perplejidad figura como no verificada (`verified: false`).

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con GQA softmax causal exacta |
| Perplejidad del estudiante zero-shot tras el trasplante | 121.396,70 | Inmediatamente despues de sustituir 18/24 capas |
| Perplejidad del estudiante tras la destilacion | 316,25 | Tras destilacion en dos etapas de estados ocultos |
| Delta absoluto de perplejidad | -121.080,45 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,74% | Recuperacion respecto al pico zero-shot |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP16 completos ocupan 1076,41 MB, por lo que la inferencia en FP16 requiere aproximadamente 1,1 GB solo de pesos, mas cache KV y activaciones; con cuantizacion a 8 bits o 4 bits (no publicada en el repo) el requisito bajaría a menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para FP16 en este tamano; el autor uso una NVIDIA GeForce RTX 3090 de 24 GB para la destilacion, con 0 MB de VRAM dedicada al profesor gracias a la cache offline de representaciones.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, dado el reducido tamano de pesos.
- Opciones de despliegue: la libreria declarada es `neuralops`; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI, y la presencia de un operador `goldfinch_ahn` personalizado implica que los runners estandar de Qwen2 no cargaran las capas trasplantadas sin el codigo de NeuralOps.
- Latencia y throughput estimados: no disponibles; el dispatch CUDA/Triton/PyTorch sugiere que el rendimiento dependera del backend seleccionado, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `Hooshaai/qwen-2.5-0.5b-goldfinch-ahn-wikitext2` | 564.314.020 (pesos) | No disponible (evaluado a 512) | 316,25 (destilado) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 | 15,38 (referencia del autor) | Apache 2.0 (modelo base) | Hugging Face, transformers |
| Otros modelos de 0,5B de la familia Qwen2.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye resultados de terceros ni de otros checkpoints de la misma categoria.

## Limitaciones y advertencias

- La perplejidad de 316,25 es mas de veinte veces superior a la del profesor (15,38): el modelo no es apto para tareas de generacion de calidad en produccion, sino para experimentacion.
- El idioma declarado es unicamente ingles; no hay evaluacion multilingue.
- La metrica de perplejidad del model-index figura como no verificada (`verified: false`), por lo que conviene reproducirla antes de citarla.
- La evaluacion se realizo a longitud de secuencia 512; el comportamiento con contextos mas largos, donde el operador de ventana deslizante y la memoria recurrente deberian mostrar ventajas, no esta documentado.
- La licencia MIT del repositorio se enlaza al proyecto NeuralOps; el modelo base Qwen2.5-0.5B tiene su propia licencia Apache 2.0, que debe respetarse en redistribuciones.
- El modelo depende de la libreria `neuralops` y de kernels CUDA/Triton personalizados; no es cargable directamente con `transformers` sin el adaptador correspondiente.
- No hay datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad; al estar destilado solo sobre WikiText-2, la distribucion de entrenamiento es muy estrecha (texto enciclopedico en ingles).
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse compatibilidad con pipelines de function calling.
- El checkpoint se creo en noviembre de 2026 y se actualizo en diciembre de 2026, con 130 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-goldfinch-ahn-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion `goldfinch_ahn`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/goldfinch_ahn.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
