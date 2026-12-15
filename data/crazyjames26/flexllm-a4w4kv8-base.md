# CrazyJames26/FlexLLM-A4W4KV8-Base

## Resumen

FlexLLM-A4W4KV8-Base es un repositorio de checkpoints cuantizados en formato binario propio, no un modelo entrenado desde cero. Lo publica el usuario CrazyJames26 y contiene exportaciones de pesos en precisión A4W4KV8 (activaciones y pesos en INT4, KV cache en 8 bits) de cuatro modelos base: Llama 3.2 1B y 3B de Meta, y Qwen 2.5 0.5B y 1.5B de Alibaba. El objetivo es alimentar la librería de aceleración en FPGA `flexllm_new`, orientada a placas AMD/Xilinx Alveo U280 para fases de prefill y decode.

La cuantización sigue un esquema tipo SpinQuant con escalas estáticas para Q/K/V, LM head cuantizado, una transformada de Hadamard rápida antes de la proyección down del FFN, redondeo half-away para la entrada y aritmética de filas adaptada a FPGA. Los ficheros se empaquetan como binarios por capa más cabeceras C con escalas y normas, y no son checkpoints estándar de `transformers`, por lo que no se pueden cargar directamente con `AutoModelForCausalLM`.

Su relevancia es de nicho: sirve como material de simulación a tamaño real y pruebas de placa para investigación en aceleradores FPGA de LLM. No aporta un modelo nuevo ni mejoras de calidad respecto a los modelos originales; el interés está en el formato de cuantización y en la infraestructura de despliegue asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 y Qwen 2.5 subyacentes) |
| Parametros totales | 0.5B, 1B, 1.5B y 3B segun el checkpoint incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | A4W4KV8 (pesos INT4, activaciones INT4, KV cache 8 bits), escalas estaticas Q/K/V, LM head cuantizado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Sin licencia nueva; se heredan Llama 3.2 Community License y Apache 2.0 de Qwen 2.5 |
| Formato de pesos | Binarios propios por capa (`*_proj_Lxx.bin`, `lm_head.bin`), embeddings FP32, cabeceras C con escalas y normas, `RoPE_sin_cos.h`, `run_metadata.json` |

## Arquitectura y entrenamiento

Los modelos subyacentes son los transformers decoder-only estándar de Llama 3.2 (1B y 3B) y Qwen 2.5 (0.5B y 1.5B). No hay entrenamiento nuevo: el repositorio solo redistribuye pesos cuantizados a partir de revisiones concretas de los modelos originales (`4e20de36` para Llama 3.2 1B, `13afe512` para 3B, `060db649` para Qwen 2.5 0.5B y `8faed761` para 1.5B).

La innovación técnica está en el pipeline de cuantización: esquema SpinQuant-style W4A4 con KV en 8 bits, escalas estáticas por proyección Q/K/V, LM head también cuantizado, transformada de Hadamard rápida antes de la proyección down del FFN (con una variante de layout 76×64 para el prefill de Qwen 0.5B), redondeo half-away en la entrada y aritmética de filas pensada para FPGA. Cada directorio `parameters/` incluye pesos INT4 por capa, sesgos para Qwen, escalas y normas como cabeceras C, tabla seno/coseno de RoPE y metadatos de cuantización en JSON.

## Capacidades

- Generación de texto en inglés con los modelos base Llama 3.2 y Qwen 2.5 subyacentes.
- Razonamiento, código y matemáticas heredados de los modelos originales, degradados por la cuantización A4W4KV8.
- Prefill y decode acelerados en FPGA mediante `flexllm_new`, no mediante GPUs convencionales.
- Simulación a tamaño real y pruebas de placa sobre Alveo U280.
- No soporta tool calling ni function calling de forma nativa en este formato.
- No incluye modo thinking, visión ni audio.
- Multilingüe limitado al inglés declarado en la model card.
- No es compatible con la API estándar de `transformers`; los pesos requieren los packers propios de FlexLLM.

## Casos de uso

- Investigación en aceleradores FPGA: usar los checkpoints para validar el pipeline de prefill y decode en placas Alveo U280 con modelos de tamaño real (0.5B a 3B) antes de pasar a modelos mayores.
- Simulación de precisión cuantizada: reproducir el comportamiento de A4W4KV8 con SpinQuant-style y medir degradación de perplejidad frente a los modelos originales en un entorno controlado.
- Desarrollo de packers y tooling: los ficheros `pack_parameters.py` y las cabeceras C sirven para construir o depurar herramientas de empaquetado de pesos para FPGA.
- Pruebas de aritmética de filas y transformada de Hadamard: evaluar el impacto de la FHT antes de la proyección down del FFN en calidad de salida.
- Benchmark de infraestructura de inferencia: comparar throughput y latencia entre prefill y decode en FPGA frente a implementaciones GPU con vLLM o llama.cpp.
- Educación e investigación académica: material reproducible para estudiar cuantización extrema (4 bits en pesos y activaciones) con KV en 8 bits en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el flujo principal, ya que el despliegue objetivo es FPGA (Alveo U280). El repositorio ocupa 11.6 GB en disco para los cuatro checkpoints.
- GPU recomendadas: no especificadas; los checkpoints no son cargables directamente con `transformers`, por lo que no hay ruta GPU estándar documentada.
- Consumer GPU: no hay indicación de que estos binarios puedan ejecutarse en GPUs de consumo; el formato es específico de FlexLLM.
- Despliegue: librería `flexllm_new` con scripts `setup/download_checkpoints.sh`, `models/<model>/{prefill,decode}/pack_parameters.py` y descarga vía `huggingface-cli`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlexLLM-A4W4KV8-Base (Llama 3.2 1B/3B) | 1B / 3B | No disponible | A4W4KV8 FPGA | Llama 3.2 Community License | Hugging Face (binarios propios) |
| meta-llama/Llama-3.2-1B | 1B | 128K (segun model card original) | FP16/BF16, GGUF via terceros | Llama 3.2 Community License | Hugging Face oficial |
| Qwen/Qwen2.5-0.5B | 0.5B | 32K (segun model card original) | FP16/BF16, GGUF via terceros | Apache 2.0 | Hugging Face oficial |
| Qwen/Qwen2.5-1.5B | 1.5B | 32K (segun model card original) | FP16/BF16, GGUF via terceros | Apache 2.0 | Hugging Face oficial |

La diferencia clave frente a los originales es el formato: FlexLLM no es un checkpoint estándar y solo tiene sentido dentro del ecosistema `flexllm_new`. Para uso general en GPU, los modelos originales o sus versiones GGUF son la opción práctica.

## Limitaciones y advertencias

- Formato propietario: los ficheros son binarios y cabeceras C específicos de FlexLLM, no checkpoints de `transformers`; no se pueden cargar con `AutoModelForCausalLM`.
- Licencia heredada: los derivados de Llama 3.2 están sujetos a la Llama 3.2 Community License y su política de uso aceptable; los de Qwen 2.5 a Apache 2.0. No hay licencia nueva asignada a los pesos derivados.
- Idioma: solo inglés declarado; el rendimiento en otros idiomas no está documentado.
- Cuantización agresiva: A4W4KV8 con activaciones en 4 bits y escalas estáticas puede degradar la calidad respecto a los modelos originales; no hay métricas publicadas que cuantifiquen esa pérdida.
- Riesgo de alucinación: heredado de los modelos base; la cuantización puede agravarlo, aunque no hay evaluación disponible.
- Repositorio sin descargas ni likes: no hay evidencia de uso en producción ni de validación externa.
- Dependencia de hardware específico: el flujo de ejecución documentado apunta a Alveo U280; no se describe una ruta alternativa.
- Fecha de creación posterior a la fecha actual en la información proporcionada (2026-12-15); conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/CrazyJames26/FlexLLM-A4W4KV8-Base
- Modelo base Llama 3.2 1B: https://huggingface.co/meta-llama/Llama-3.2-1B
- Modelo base Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Modelo base Qwen 2.5 0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo base Qwen 2.5 1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
