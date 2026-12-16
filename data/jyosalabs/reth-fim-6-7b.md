# jyosalabs/Reth-FIM-6.7B

## Resumen

Reth-FIM 6.7B es un adaptador LoRA (formato PEFT) desarrollado por Jyosa Labs sobre el modelo base DeepSeek-Coder-6.7B-base, orientado a completado de codigo fill-in-the-middle (FIM) especifico para el repositorio Rust reth de Paradigm. El adaptador convierte el modelo base en un autocompletador de codigo que rellena huecos sintacticos y de cursor en archivos `.rs`, con especial enfasis en saber cuando detenerse: la perdida se calcula unicamente sobre el fragmento intermedio y el token de fin de secuencia.

El modelo se entrena con QLoRA (4-bit NF4, doble cuantizacion, computo en bf16), rango 64, alpha 128 y dropout 0.05 sobre las siete proyecciones de atencion y MLP de las 32 capas. Sobre 888 muestras retenidas de 26 archivos nunca vistos, duplica con creces la tasa de coincidencia exacta del modelo base (9.8% a 26.0%) sin degradar la capacidad general de programacion (HumanEval single-line infilling pasa de 88.8% a 90.6%). Es relevante porque demuestra un flujo reproducible de especializacion por repositorio con evaluacion honesta (split por archivo, intervalos de confianza bootstrap) y despliegue local via GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso estilo Llama (DeepSeek-Coder-6.7B-base) con adaptador LoRA PEFT |
| Parametros totales | 6.7B (modelo base) + 159,907,840 parametros entrenables en el adaptador LoRA |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4,096 tokens usados en entrenamiento; contexto nativo del base: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion en entrenamiento; builds GGUF q4_k_m y q8_0 publicados |
| Idiomas soportados | Ingles (etiqueta de idioma en; el codigo objetivo es Rust) |
| Licencia | DeepSeek Model License (etiqueta `other`, `license_name: deepseek`) |
| Formato de pesos | safetensors (adaptador PEFT, 639,691,872 bytes en fp32) y GGUF (q4_k_m 4.1 GB, q8_0 7.2 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-Coder-6.7B-base, un transformer denso de 6.7B parametros con arquitectura estilo Llama. El entrenamiento usa QLoRA con cuantizacion 4-bit NF4, doble cuantizacion y computo en bf16, con rango 64, alpha 128 y dropout 0.05 sobre las siete proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` en las 32 capas, lo que suma 159,907,840 parametros entrenables. El formato del adaptador es PEFT 0.22.0.

Los datos provienen del repositorio `paradigmxyz/reth` en el commit `92ee83ff5e09b379e323542f4c4d7d0d5737eeae`: 1,283 archivos `.rs` parseados y divididos por archivo en 1,191 de entrenamiento (36,850 muestras), 30 de validacion (862) y 26 de test (888). La tarea es fill-in-the-middle con esquema prefix-suffix-middle (PSM) usando los tokens FIM propios de DeepSeek-Coder; la mitad de los huecos son sintacticos (AST) y la otra mitad aleatorios tipo cursor. La innovacion principal es que la perdida se calcula solo sobre el fragmento intermedio y el token de fin de secuencia, lo que ensena al modelo a detenerse: las completaciones del base tienen una longitud mediana 2.3 veces la del fragmento real, frente a 1.0 veces del adaptador ajustado.

## Capacidades

- Completado de codigo fill-in-the-middle (PSM) especifico para Rust en el repositorio reth.
- Relleno de huecos sintacticos (AST) y huecos aleatorios tipo cursor.
- Deteccion de fin de secuencia: el modelo sabe cuando terminar la completacion.
- Mantiene capacidad general de programacion: HumanEval single-line infilling pass@1 de 90.6% sobre 1,033 tareas con tests ejecutados.
- Generacion de texto con pipeline `text-generation` (heredada del modelo base).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.
- Capacidad multilingue no documentada: el comportamiento fuera de reth y de Rust no esta probado salvo la comprobacion de HumanEval.

## Casos de uso

- Autocompletado en editor para el repositorio reth: integrado en un servidor OpenAI-compatible de completions, el modelo recibe el codigo antes y despues del cursor y devuelve solo el fragmento intermedio, con una tasa de coincidencia exacta del 26.0% en archivos no vistos.
- Relleno de imports de crate (`ast:use`): con un 28.4% de coincidencia exacta frente al 7.1% del base, es util para generar y completar lineas de importacion en archivos Rust del proyecto.
- Asistencia en pull requests y revision de codigo: el modelo puede proponer el cuerpo de funciones o bloques faltantes en diffs de reth, aprovechando que conoce la convencion del repositorio.
- Generacion de codigo en pipelines de CI/CD: desplegado via GGUF q4_k_m (4.1 GB) en una maquina local, permite completar snippets en tareas de mantenimiento sin salida a la nube.
- Entrenamiento de modelos de completado por repositorio: el adaptador sirve de referencia reproducible del harness `fim-coder` de Jyosa Labs, aplicable a otros repositorios Rust o Python.
- Evaluacion comparativa de FIM: el conjunto de 888 muestras retenidas y las metricas de coincidencia exacta y similitud de edicion sirven como banco de pruebas para medir adaptadores alternativos sobre el mismo base.

## Benchmarks y rendimiento

| Benchmark | N | Reth-FIM 6.7B | DeepSeek-Coder-6.7B-base | Delta (IC 95%) |
|---|---|---|---|---|
| Coincidencia exacta (reth retenido) | 888 | 26.0% | 9.8% | +16.2 pts [+13.9, +18.7] |
| Similitud de edicion (reth retenido) | 888 | 62.2% | 34.7% | +27.6 pts [+25.3, +29.7] |
| Coincidencia exacta, huecos AST | 444 | 16.2% | 5.6% | +10.6 pts [+7.7, +13.7] |
| Coincidencia exacta, huecos aleatorios | 444 | 35.8% | 14.0% | +21.9 pts [+18.2, +25.9] |
| Coincidencia exacta, linea unica | 203 | 56.2% | 23.6% | +32.5 pts [+25.6, +39.4] |
| Coincidencia exacta, imports de crate (`ast:use`) | 141 | 28.4% | 7.1% | +21.3 pts [+14.9, +27.7] |
| Coincidencia exacta, multilinea | 241 | 18.7% | 5.8% | +12.9 pts [+8.7, +17.0] |
| HumanEval single-line infilling pass@1 | 1,033 | 90.6% | 88.8% | +1.8 pts [+0.7, +3.1] |

Evaluacion con decodificacion greedy, split por archivo, intervalos de confianza bootstrap emparejados y tests ejecutados en HumanEval. Los builds GGUF q4_k_m y q8_0 puntuan igual que el modelo fusionado en bf16 dentro del intervalo del 95%.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en bf16: aproximadamente 13-14 GB; con cuantizacion q8_0 (7.2 GB de pesos) alrededor de 8-9 GB; con q4_k_m (4.1 GB de pesos) alrededor de 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con margen de contexto; RTX 4090 (24 GB) para bf16 o q8_0; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, con GGUF q4_k_m en GPUs de 8 GB o superiores; q8_0 requiere aproximadamente 10-12 GB.
- Opciones de despliegue: llama.cpp y Ollama mediante los builds GGUF publicados; servidor de completions compatible con OpenAI segun el harness de Jyosa Labs; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reth-FIM 6.7B | 6.7B + 160M LoRA | 4,096 en entrenamiento | 26.0% exact match en reth retenido; 90.6% HumanEval infilling | DeepSeek Model License | Hugging Face (adaptador y GGUF) |
| DeepSeek-Coder-6.7B-base | 6.7B | no disponible | 9.8% exact match en reth retenido; 88.8% HumanEval infilling | DeepSeek Model License | Hugging Face |
| Adaptadores FIM por repositorio equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de completado FIM especifico de repositorio en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en Rust dentro del repositorio reth; su comportamiento en otros repositorios o lenguajes no esta probado salvo la comprobacion de HumanEval.
- Riesgo de alucinacion en completaciones de codigo: la coincidencia exacta en huecos AST es solo del 16.2%, por lo que las sugerencias requieren revision humana.
- La ventana de contexto usada en entrenamiento es de 4,096 tokens; fragmentos mas largos pueden degradar la calidad.
- Licencia DeepSeek Model License: revisar restricciones de uso comercial antes de desplegar en produccion.
- Los datos de entrenamiento son fragmentos de codigo de `paradigmxyz/reth`, con licencia dual MIT / Apache-2.0; el adaptador es derivado del modelo base.
- El conjunto de datos `jyosalabs/reth-fim-dataset` no estaba publicado en el momento de la ficha; el split v1 mas antiguo (`viplismism/reth-fim-dataset`) tiene 46,769 filas de entrenamiento.
- El numero de descargas y likes es 0, lo que indica un modelo muy reciente y sin validacion comunitaria extendida.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jyosalabs/Reth-FIM-6.7B
- Builds GGUF: https://huggingface.co/jyosalabs/Reth-FIM-6.7B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/deepseek-coder-6.7b-base
- Licencia DeepSeek Model: https://github.com/deepseek-ai/DeepSeek-Coder/blob/main/LICENSE-MODEL
- Repositorio reth: https://github.com/paradigmxyz/reth
- Jyosa Labs: https://jyosalabs.ai/
