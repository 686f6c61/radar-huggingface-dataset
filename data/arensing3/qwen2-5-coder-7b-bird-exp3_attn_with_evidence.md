# arensing3/qwen2.5-coder-7b-bird-exp3_attn_with_evidence

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) denominado `qwen2.5-coder-7b-bird-exp3_attn_with_evidence`, publicado por el usuario arensing3. No se trata de un modelo completo con pesos propios, sino de un conjunto de pesos delta que debe cargarse sobre el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct`. El nombre sugiere un ajuste fino orientado a tareas de text-to-SQL sobre el benchmark BIRD, con algun componente de "evidencia" y "atencion", aunque la model card no documenta ni confirma esa interpretacion.

El modelo base es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.600 millones de parametros desarrollado por Alibaba Qwen, especializado en generacion de codigo y con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante RoPE scaling). El adaptador se entreno con la libreria Unsloth y TRL bajo la tecnica SFT (supervised fine-tuning), y el repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un adaptador de bajo rango y no con pesos completos.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de investigacion sin descargas ni likes, con una model card generada a partir de la plantilla por defecto de Hugging Face y sin secciones rellenadas. Cualquier evaluacion en produccion debe partir del modelo base y tratar el adaptador como un artefacto experimental no validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7.600 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base; no confirmado para el adaptador |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base admite GGUF, AWQ, GPTQ y bitsandbytes |
| Idiomas soportados | no disponible (el modelo base soporta principalmente ingles y chino, con cobertura parcial de otros idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0 |
| Tamano del repositorio | 0,1 GB |
| Fecha de creacion | 2026-12-12 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion por causalidad estandar, RoPE, SwiGLU en las capas feed-forward y normalizacion RMSNorm. El modelo base fue preentrenado por Alibaba sobre un corpus de aproximadamente 5,5 billones de tokens con un sesgo fuerte hacia codigo (se reporta un 70 % de contenido de codigo en la mezcla), seguido de un ajuste supervisado y una fase de preferencia (DPO) para alineamiento conversacional. El adaptador aqui presentado se entrena con SFT sobre dicho modelo, usando Unsloth para acelerar el proceso y TRL como framework de entrenamiento.

La model card del adaptador no aporta informacion sobre el dataset de entrenamiento, el rango de LoRA, el alpha, el learning rate, el numero de pasos ni la composicion de los datos. El nombre del repositorio sugiere un experimento sobre el benchmark BIRD (text-to-SQL en dominios cruzados) con algun mecanismo de atencion sobre evidencia, pero no hay documentacion tecnica que lo respalde. No se han publicado resultados de evaluacion ni curvas de entrenamiento.

## Capacidades

- Generacion de texto y codigo heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento sobre esquemas de bases de datos y generacion de consultas SQL, presumiblemente reforzado por el ajuste fino (no verificado).
- Soporte de tool calling y function calling en el modelo base, no confirmado en el adaptador.
- Capacidad conversacional multi-turno del modelo base, sujeta a la ventana de contexto de 32.768 tokens.
- Capacidades multilingues limitadas al comportamiento del modelo base (principalmente ingles y chino).
- No se ha documentado ningun modo de razonamiento extendido, vision, audio ni etiquetas think para este adaptador.

## Casos de uso

- Investigacion en text-to-SQL: el adaptador puede emplearse como punto de partida para reproducir o comparar experimentos sobre el benchmark BIRD, cargandolo sobre el modelo base con PEFT y evaluando la exactitud de las consultas generadas.
- Prototipado de asistentes de bases de datos: integrado en un pipeline que reciba el esquema y la pregunta en lenguaje natural, puede generar SQL candidato para revision humana antes de ejecutarse.
- Fine-tuning incremental sobre dominios especificos: al ser un adaptador LoRA, permite seguir entrenando con datasets propios sin tocar los pesos del modelo base, lo que reduce el coste de GPU.
- Experimentacion con tecnicas de atencion sobre evidencia: el nombre del repositorio sugiere variantes de atencion que pueden servir como referencia para otros investigadores, siempre que se valide su comportamiento.
- Educacion y formacion: util para demostrar el flujo completo de entrenamiento con Unsloth + TRL + PEFT sobre un modelo de codigo de 7B.
- Despliegue en entornos con GPU limitada: al requerir solo el adaptador (0,1 GB) mas el modelo base cuantizado, puede ejecutarse en una unica GPU consumer para pruebas de concepto.
- No se recomienda su uso en produccion sin una evaluacion previa exhaustiva, dado que no hay benchmarks ni documentacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: ~15 GB en FP16/BF16, ~8-9 GB en cuantizacion de 8 bits y ~4-5 GB en cuantizacion de 4 bits. El adaptador anade un sobrecoste minimo (0,1 GB).
- GPU recomendadas para FP16: A100 40 GB, H100 80 GB, L40S, RTX A6000. Para cuantizacion 4 bits: RTX 4090, RTX 4080, RTX 3090.
- Cabe en GPU consumer (RTX 3060 12 GB o superior) si se usa cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM y TGI para servir el modelo base fusionado con el adaptador; llama.cpp y Ollama si se exporta a GGUF; transformers + PEFT para cargar el adaptador directamente.
- Latencia y throughput estimados: no disponibles para este adaptador. Como referencia, el modelo base de 7B en una RTX 4090 con cuantizacion 4 bits suele alcanzar decenas de tokens por segundo, pero no se ha medido en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| arensing3/qwen2.5-coder-7b-bird-exp3_attn_with_evidence | 7B (base) + LoRA | 32.768 (base) | no disponible | Hugging Face, 0 descargas | Adaptador experimental, sin benchmarks |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | 32.768 (extensible a 131.072) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo completo, con benchmarks publicados |
| CodeLlama-7B-Instruct | 7B | 16.384 | Llama 2 Community License | Hugging Face | Enfocado a codigo, sin soporte nativo de tool calling |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (2,4B activos, MoE) | 128.000 | DeepSeek License | Hugging Face | Mayor contexto y arquitectura MoE, requiere mas VRAM |

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluacion; no hay garantia de calidad ni de comportamiento seguro.
- Riesgo elevado de alucinacion en la generacion de SQL, especialmente en esquemas desconocidos o consultas complejas; se recomienda validacion automatica y revision humana.
- La licencia del adaptador no esta declarada, lo que impide confirmar si el uso comercial esta permitido. La licencia del modelo base (Apache 2.0) no cubre automaticamente al adaptador.
- No se especifican los idiomas soportados; el modelo base esta optimizado para ingles y chino, con rendimiento inferior en castellano.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en el mismo minuto, lo que sugiere un experimento puntual sin mantenimiento.
- El nombre del repositorio alude a "attn" y "evidence", pero no hay documentacion tecnica que explique esas modificaciones; no debe asumirse que el adaptador implementa mecanismos de atencion distintos a los del modelo base.
- No se han publicado resultados de benchmarks, por lo que no es posible comparar su rendimiento con alternativas de forma objetiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arensing3/qwen2.5-coder-7b-bird-exp3_attn_with_evidence
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct
- Repositorio Qwen2.5-Coder (GitHub): https://github.com/QwenLM/Qwen2.5-Coder
- Paper de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Benchmark BIRD: https://bird-bench.github.io/
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
