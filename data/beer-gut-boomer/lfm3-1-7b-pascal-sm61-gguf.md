# Beer-Gut-Boomer/LFM3-1.7B-Pascal-sm61-GGUF

## Resumen

LFM3-1.7B-Pascal-sm61-GGUF es una redistribución cuantizada en formato GGUF del modelo base LiquidAI/LFM3-1.7B, publicada por el usuario Beer-Gut-Boomer. El objetivo declarado es ofrecer una versión optimizada específicamente para GPUs NVIDIA Pascal (arquitectura sm_61, desde GT 1030 hasta Tesla P40 y Quadro P6000) y para hosts antiguos con CPU Ivy Bridge (AVX1+F16C, sin AVX2 ni FMA), un nicho que las cuantizaciones comunitarias habituales suelen dejar desatendido.

El autor aplica un pipeline propio que combina un LoRA de ajuste fino supervisado sobre proyecciones de atención (r=16, lora_alpha=32, 100 pasos, 3.783 ejemplos verificados de código y tool calling), una calibración con `llama-imatrix` sobre un corpus de aproximadamente 630.000 tokens con predominio de código Python/C++17/CUDA, y una cuantización estricta en K-quant lineal (Q4_K, Q6_K, Q8_0) con auditoría automática que garantiza la ausencia de tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4.

Es relevante porque demuestra un flujo reproducible para mantener modelos modernos de 1,7B parámetros operativos en hardware de hace más de una década, con énfasis en la compatibilidad con instrucciones INT8 `__dp4a` de Pascal y en la preservación de la precisión en tareas de código y llamadas a herramientas. El repositorio tiene un tamaño de 2,9 GB y muy poca tracción pública (17 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1,7B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quant lineal); normas y routers en F32 |
| Idiomas soportados | No disponibles |
| Licencia | other (LFM Open License, heredada del modelo base) |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base LiquidAI/LFM3-1.7B, cuyos detalles internos (tipo de transformer, atencion, contexto nativo) no se describen en la informacion proporcionada. Lo que sí se documenta es el proceso de adaptacion y cuantizacion aplicado por el autor.

El pipeline tiene tres fases. Primero, un LoRA SFT de 100 pasos sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` con rango 16, alpha 32, learning rate 2e-5 y scheduler coseno, entrenado sobre 3.783 ejemplos de código y tool calling verificados por ejecución, sin solapamiento con el conjunto de evaluación `coding_eval_v1`; el adaptador se fusiona en BF16. Segundo, una calibración con `llama-imatrix` sobre un corpus de aproximadamente 630.000 tokens compuesto por un 40% de Python/C++17/CUDA sm_61, un 25% de tool calling y JSON, un 20% de matemáticas y razonamiento, y un 15% de prosa, para proteger los pesos sensibles al código frente a la pérdida por cuantización a 4 bits. Tercero, cuantizacion estricta a K-quant lineal con auditoría mediante `pascal_gguf_audit.py` y verificación SHA256SUMS.

La motivación técnica es que Pascal sm_61 carece de Tensor Cores y tiene una tasa nativa de FP16 de 1:64, pero soporta instrucciones INT8 `__dp4a` rápidas. El bloque `block_q4_K` (144 bytes, con `qs[128]`) se alinea a líneas de caché GPU de 128 bytes y descomprime nibbles de 4 bits en dos operaciones ALU antes de `__dp4a`, evitando las tablas de búsqueda de 9 operaciones de IQ4_XS y el tráfico extra de máscaras de Q5_K.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas no confirmados en la ficha).
- Generacion de codigo con enfasis en Python, C++17 y CUDA sm_61, reforzada por el LoRA SFT y la calibracion imatrix.
- Soporte de tool calling y function calling mediante formato JSON estructurado, reforzado durante el ajuste fino.
- Razonamiento de multiples pasos y agentes, segun los ejemplos de entrenamiento con etiquetas think y tool_call.
- Matematicas y razonamiento, presentes en un 20% del corpus de calibracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estaciones de trabajo antiguas: el modelo puede generar y completar codigo Python, C++17 y CUDA en equipos con GT 1030, GTX 1050 Ti o Quadro P2000, donde las cuantizaciones estandar no se ejecutan con eficiencia. La calibracion imatrix sobre codigo protege la sintaxis y las estructuras JSON.
- Automatizacion de tool calling en pipelines de agentes: el LoRA SFT sobre ejemplos de tool_call verificados permite emitir llamadas a funciones en JSON de forma fiable, integrable en flujos multi-paso con contexto conversacional.
- Generacion de scripts de mantenimiento y automatizacion en entornos con CPU Ivy Bridge sin AVX2: al estar cuantizado en K-quant lineal compatible con `__dp4a` y con auditoría de tensores prohibidos, puede ejecutarse en llama.cpp sin caer en kernels no soportados.
- Prototipado de asistentes conversacionales en hardware de bajo presupuesto: con el archivo Q4_K de 0,98 GiB cabe en una GT 1030 de 2 GB y permite iterar sobre prompts y esquemas de herramientas sin necesidad de GPUs modernas.
- Educacion e investigacion sobre cuantizacion: el repositorio documenta un pipeline reproducible de LoRA, imatrix y auditoría de GGUF que sirve como referencia para estudiar el impacto de la cuantizacion en modelos pequeños.
- Despliegue en servidores de inferencia con GPUs Pascal heredadas (Tesla P40, Quadro P6000): el autor documenta recetas para motores como `ik_llama.cpp`, `llama.cpp` personalizado y PolyStrata para configuraciones in-VRAM y out-of-VRAM.
- Evaluacion de calidad de cuantizaciones en tareas de codigo: al comparar Q4_K, Q6_K y Q8_0 sobre el mismo modelo base, permite medir la degradacion introducida por la cuantizacion en benchmarks de programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K ocupa 0,98 GiB en disco y se indica como opcion de menor consumo, apta para GT 1030 de 2 GB. Los tamaños de Q6_K y Q8_0 no aparecen completos en la informacion proporcionada.
- GPU recomendadas para sm_61: GT 1030 (2 GB, Q4_K), GTX 1050 Ti (4 GB, Q8_0), Quadro P2000/P2200, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40, Quadro P6000.
- Cabe en GPU de consumo: si, en GT 1030 y GTX 1050 Ti con las cuantizaciones indicadas.
- Opciones de despliegue: `llama.cpp` personalizado para sm_61, `ik_llama.cpp` (sm_61), `Pascal-GP102-sFNX-Port`, y `PolyStrata` (`strata-poly`) para configuraciones out-of-VRAM. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisitos de CPU: el pipeline apunta a hosts Ivy Bridge con AVX1+F16C y sin AVX2, FMA ni BMI2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion orientada a Pascal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Pascal-sm61-GGUF | 1,7B | No disponible | Si (Q4_K/Q6_K/Q8_0 auditados) | other (LFM Open License) | Hugging Face, 17 descargas |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | No (pesos originales) | other (LFM Open License) | Hugging Face |
| Cuantizaciones GGUF comunitarias de LFM3-1.7B | 1,7B | No disponible | No (orientadas a Ampere/Hopper y AVX2/AVX-512) | other (LFM Open License) | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales y de compatibilidad de hardware.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de LFM3-1.7B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado; el ajuste fino en codigo y tool calling puede reducir errores de formato pero no elimina las alucinaciones de contenido.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se especifican; el LoRA SFT se centro en codigo y tool calling, lo que puede sesgar el comportamiento hacia esas tareas.
- Restricciones de licencia: la licencia es "other" y remite a la LFM Open License del modelo base; es necesario revisar sus terminos antes de uso comercial.
- Advertencias de produccion: el modelo tiene muy poca traccion publica (17 descargas, 0 likes) y el pipeline esta vinculado a repositorios personales del autor; conviene validar el comportamiento en el caso de uso concreto antes de desplegarlo.
- El recuento de parametros no esta verificado en la ficha de Hugging Face; el tamaño de 1,7B proviene del nombre del modelo base.
- La auditoría garantiza ausencia de ciertos tipos de tensor, pero no sustituye una evaluacion de calidad especifica del dominio de aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/LFM3-1.7B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del pipeline: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Motor sFNX para GP102: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Motor Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Motor Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
