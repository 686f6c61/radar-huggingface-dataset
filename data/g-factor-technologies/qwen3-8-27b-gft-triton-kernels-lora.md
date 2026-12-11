# g-factor-technologies/Qwen3.8-27B-GFT-Triton-Kernels-LoRA

## Resumen

Qwen3.8-27B-GFT-Triton-Kernels-LoRA es un adaptador LoRA (PEFT) publicado por g-factor-technologies sobre el modelo base Qwen/Qwen3.8-27B. El adaptador está especializado en la generación de kernels de GPU en Triton, es decir, en la escritura de código de bajo nivel para acelerar operaciones en GPU, una tarea que exige razonamiento sobre semántica de memoria, paralelismo y restricciones del hardware. El entrenamiento combina SFT sobre un dataset verificado en H100 con técnicas de aprendizaje por refuerzo (GRPO y CISPO) orientadas a mejorar la corrección funcional del código generado.

El modelo es relevante porque aborda un nicho concreto y de alto valor: la optimización automática de kernels es una de las aplicaciones donde los LLM pueden aportar ganancias medibles de rendimiento, pero también donde los errores de corrección son costosos. El uso de recompensas verificables (ejecución real en GPU) y de un dataset filtrado por verificación en H100 sugiere un pipeline de datos orientado a la calidad más que al volumen.

Se distribuye como adaptador LoRA de aproximadamente 0,2 GB, con licencia Apache 2.0, acceso restringido y soporte declarado únicamente para inglés. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3.8-27B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.8-27B no detalla su recuento en la informacion) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B, sin dato explicito) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre Qwen/Qwen3.8-27B, un transformer decoder-only. El adaptador no modifica la arquitectura del modelo base: añade matrices de baja dimensionalidad en las capas seleccionadas, lo que permite cargarlo junto al modelo base sin duplicar los pesos completos. El repositorio ocupa 0,2 GB, coherente con un adaptador de rango reducido sobre un modelo de decenas de miles de millones de parámetros.

El entrenamiento combina dos fases. Primero, un ajuste supervisado (SFT) sobre el dataset g-factor-technologies/GFT-Triton-Kernels-SFT-H100-Verified, un conjunto de ejemplos de kernels Triton filtrados mediante verificación de ejecución en GPU H100. Después, se aplica aprendizaje por refuerzo con GRPO y CISPO, dos variantes de optimización de política que permiten usar recompensas verificables (compilación y corrección del kernel) en lugar de un modelo recompensador aprendido. Esta combinación SFT + RL con verificación es la innovación técnica principal: el modelo se optimiza contra la ejecución real del código, no contra preferencias humanas. No se dispone de datos sobre el número de tokens de entrenamiento, la mezcla del dataset ni los hiperparámetros del RL.

## Capacidades

- Generación de kernels Triton para operaciones en GPU, incluyendo reducciones, operaciones elemento a elemento y kernels de atención.
- Razonamiento sobre restricciones de hardware: gestión de memoria compartida, tamaños de bloque, ocupación y paralelismo.
- Generación de código Python y código de bajo nivel orientado a rendimiento.
- Comprensión de patrones de optimización (tiling, vectorización, fusión de operadores).
- Capacidad de razonamiento multi-paso para descomponer una operación en un kernel correcto y eficiente.
- Soporte de tool calling y function calling: heredado del modelo base, aunque no se documenta explícitamente en la model card del adaptador.
- Capacidades multilingües: limitadas al inglés según la información disponible.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido específicas del adaptador.

## Casos de uso

- Optimización de kernels en producción: el adaptador puede generar variantes Triton de operadores existentes en PyTorch, que el equipo de infraestructura valida con su propia suite de tests antes de desplegar. Es adecuado porque se entrenó con recompensas de ejecución real en H100.
- Aceleración de pipelines de inferencia: generación de kernels fusionados para operaciones frecuentes (normalización, activaciones, atención) que reduzcan el lanzamiento de kernels y el tráfico de memoria.
- Asistente de desarrollo para equipos de compiladores: integración en un IDE o en un flujo de revisión de código para proponer implementaciones Triton de referencia que el ingeniero compara con la versión de CUDA o CUTLASS.
- Generación de tests de corrección: a partir de un kernel propuesto, el modelo puede producir casos de prueba que comparen la salida con la implementación de referencia en PyTorch.
- Educación y formación interna: uso como herramienta de apoyo para que ingenieros menos familiarizados con Triton aprendan patrones de tiling y gestión de memoria con ejemplos ejecutables.
- Automatización de tareas de benchmarking: generación de scripts que midan latencia y throughput de distintas configuraciones de bloque para un mismo kernel.
- Exploración de espacio de diseño: propuesta de varias implementaciones de un mismo operador con distintos compromisos entre uso de memoria compartida y número de bloques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en safetensors; el requisito real de VRAM lo determina el modelo base Qwen3.8-27B.
- Para el modelo base en precisión completa (BF16), se estima un requisito en el orden de 54 GB de VRAM solo para pesos, más memoria para el contexto y el adaptador; esta cifra es una estimación a partir del tamaño declarado y no un dato publicado.
- GPU recomendadas para el modelo base en BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU con tensor parallelism.
- En GPU de consumo (RTX 4090, 24 GB) no cabe el modelo base en BF16; requeriría cuantización agresiva (por ejemplo, 4 bits) y aun así el margen es ajustado.
- Opciones de despliegue: vLLM y TGI para servicio de alto throughput con soporte de adaptadores LoRA; llama.cpp y Ollama si se convierte el modelo base a GGUF y se aplica el adaptador en formato compatible.
- No se dispone de datos de latencia ni throughput medidos para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GFT-Triton-Kernels-LoRA | Adaptador sobre 27B (recuento exacto no disponible) | No disponible | Kernels Triton | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B (segun denominacion) | No disponible | Proposito general | No disponible en la informacion | Hugging Face |
| Alternativas especializadas en generacion de kernels | No disponible | No disponible | Kernels GPU | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas especializadas en generación de kernels Triton; la comparación relevante es contra el modelo base sin adaptador, cuyo rendimiento específico en esta tarea no se ha publicado.

## Limitaciones y advertencias

- El adaptador solo declara soporte de inglés; el rendimiento en otros idiomas no está garantizado.
- Especialización estrecha: fuera de la generación de kernels Triton y código de bajo nivel, el adaptador puede degradar el comportamiento general del modelo base.
- Riesgo de alucinación en APIs de Triton y en detalles de hardware: el código generado puede compilar pero producir resultados incorrectos si no se valida con tests.
- El pipeline de RL con recompensas de ejecución reduce pero no elimina los errores de corrección; la verificación en la GPU objetivo sigue siendo obligatoria.
- El acceso al repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- No se documentan sesgos específicos del adaptador; los sesgos del modelo base se heredan.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.8-27B, que no se detalla en la información disponible.
- No se han publicado métricas de rendimiento ni comparaciones con el modelo base, lo que impide cuantificar la mejora real del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/g-factor-technologies/Qwen3.8-27B-GFT-Triton-Kernels-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de SFT: https://huggingface.co/datasets/g-factor-technologies/GFT-Triton-Kernels-SFT-H100-Verified
- Paper de referencia (arXiv 2502.10517): https://arxiv.org/abs/2502.10517
