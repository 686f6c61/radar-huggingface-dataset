# Asher-Wu/vectaix-c1-lite

## Resumen

Vectaix C1 Lite es un modelo de lenguaje compacto de 0,75B parámetros (752.393.024 exactos según los pesos en safetensors) especializado en razonamiento químico bilingüe inglés-chino. Lo desarrollan Shuai Wu (University of Colorado Boulder) y Zhijun Wang (University of North Dakota) como parte de la familia abierta Vectaix C1, que incluye variantes de 1,01B, 4,21B y 8,95B orientadas a resolución de problemas químicos, verificación calibrada y fusión multi-modelo con presupuesto óptimo.

El modelo parte de Qwen3.5-0.8B-Base y se somete a un proceso de especialización de cuatro etapas con ajuste completo de parámetros: preentrenamiento continuado (CPT), SFT con razonamiento híbrido (thinking y no-thinking) y GRPO verificable. Su rol declarado es el de solver químico bilingüe para dispositivos edge y ancla de escalado por debajo de 1B parámetros, con una huella BF16 de aproximadamente 1,5 GiB desplegable en CPU.

La relevancia actual reside en su relación rendimiento/tamaño: declara un 90,0% de precisión estricta en química cuantitativa (conjunto `quant_130`, +60 puntos sobre la base) y un 54,42% en ChemBench de opción única (+12,6 puntos sobre Qwen3.5-0.8B), con licencia Apache 2.0 y soporte nativo de plantilla ChatML con modo thinking conmutable.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (linaje Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 (0,75B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en safetensors; no se documentan otras cuantizaciones oficiales (GGUF, AWQ, GPTQ) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso heredado de Qwen3.5-0.8B-Base, con 752 millones de parámetros en BF16. La especialización se articula en cuatro etapas de ajuste completo de parámetros: preentrenamiento continuado (CPT) sobre dominio químico, SFT con razonamiento híbrido que alterna modo thinking y no-thinking, y una fase final de GRPO (Group Relative Policy Optimization) verificable, es decir, con recompensas derivadas de comprobación automática de respuestas. El autor reporta verificación de integridad SHA-256 con 14/14 ficheros correctos y 0 discrepancias.

Como innovación destacable, el modelo soporta plantilla ChatML nativa con el flag `enable_thinking=True` o `False`, lo que permite conmutar entre razonamiento extendido y respuesta directa. La model card advierte que, bajo envoltorios `[ANSWER]` de 2-shot no vistos durante el entrenamiento, los modelos RLVR por debajo de 1B tienden a preferir salidas con formato `\boxed{}`; este comportamiento se documenta en la sección 6.3 del informe técnico. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento químico especializado, con énfasis en cálculos cuantitativos (equilibrios, pH, estequiometría, constantes).
- Modo thinking híbrido conmutable mediante `enable_thinking`, que separa razonamiento interno y respuesta final.
- Razonamiento matemático aplicado a problemas químicos, con salida en formato `\boxed{}` para verificación automática.
- Bilingüe inglés-chino, incluyendo resolución de problemas de química de nivel escolar en chino (C-Eval Middle School CoT).
- Conversación multi-turno mediante plantilla ChatML.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Resolución de problemas de química cuantitativa en entornos educativos: el modelo calcula pH, concentraciones de equilibrio y rendimientos con salida verificable en `\boxed{}`, adecuado para corrección automática de ejercicios.
- Asistente de laboratorio en dispositivos edge: con ~1,5 GiB en BF16 y despliegue en CPU, puede ejecutarse localmente en portátiles o equipos sin GPU para consultas químicas offline.
- Auditoría de cálculos en investigación: actúa como asistente de soporte a la decisión para revisar cálculos numéricos y detectar errores en hojas de datos químicas.
- Tutor bilingüe inglés-chino: gestiona conversaciones multi-turno en ambos idiomas, útil en plataformas educativas con alumnado mixto.
- Preprocesado y normalización de datos químicos: extracción y reformateo de resultados numéricos en pipelines de curación de datasets científicos.
- Componente de bajo coste en sistemas de fusión multi-modelo: por su tamaño reducido, puede usarse como primer solver o generador de candidatos dentro de la familia Vectaix C1, reservando modelos mayores para verificación.
- Prototipado rápido en investigación: ancla de escalado sub-1B para experimentos de RLVR y razonamiento verificable sin requerir hardware de gama alta.

## Benchmarks y rendimiento

| Benchmark | Vectaix C1 Lite | Referencia base | Diferencia |
|---|---|---|---|
| Química cuantitativa (`quant_130`, precisión estricta) | 90,0% | No disponible (base sin cifra) | +60,0 pp sobre base |
| ChemBench opción única (`ChemBench-SC`) | 54,42% | Qwen3.5-0.8B | +12,6 pp sobre base |
| Química en chino (`C-Eval` Middle School CoT) | 80,0% | No disponible | No disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: ~1,5 GiB en BF16 para los pesos; con overhead de activaciones y caché KV, un presupuesto de 2-3 GiB es realista para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4); también A100/H100 para despliegues por lotes de alta concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más; también en CPU.
- Opciones de despliegue: transformers (referencia oficial), vLLM y TGI para servir; llama.cpp/Ollama solo si se generan cuantizaciones GGUF propias, ya que no se publican oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño reducido sugiere latencias bajas en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vectaix C1 Lite | 0,75B | No disponible | Química bilingüe en/zh | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-Base | 0,8B | No disponible | Generalista | No disponible | Hugging Face |
| Vectaix C1 Exp | 1,01B | No disponible | Control denso desde cero (Llama) | No disponible | Hugging Face |
| Vectaix C1 | 4,21B | No disponible | Química de alto rendimiento y fusión | No disponible | Hugging Face |

La comparación con modelos generalistas de tamaño similar (por ejemplo, Qwen3.5-0.8B) favorece a Vectaix C1 Lite en tareas químicas específicas, según las cifras declaradas por el autor, a costa de una especialización estrecha que probablemente reduzca su rendimiento en tareas generales.

## Limitaciones y advertencias

- Especialización muy estrecha: el ajuste intensivo en química puede degradar capacidades generales respecto a la base Qwen3.5-0.8B.
- Riesgo de alucinación en datos químicos: el propio autor advierte que no debe usarse como autoridad autónoma para síntesis peligrosas, evaluación de toxicidad, cumplimiento normativo ni ejecución en laboratorio húmedo sin verificación experimental independiente y revisión de fichas de seguridad.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Longitud de contexto no especificada, lo que impide planificar despliegues con documentos largos.
- Comportamiento frágil ante formatos de prompt no vistos: bajo envoltorios `[ANSWER]` de 2-shot tiende a emitir `\boxed{}` en lugar del formato esperado.
- Sin cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en herramientas como Ollama sin conversión propia.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre verificación científica recae en el usuario.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; ecosistema y validación comunitaria inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Asher-Wu/vectaix-c1-lite
- Repositorio técnico y código: https://github.com/Asher-S-Wu/Vectaix-LLM
- Checkpoints de la familia Vectaix C1: https://huggingface.co/Asher-Wu
- Vectaix C1 Pro (8,95B): https://huggingface.co/Asher-Wu/vectaix-c1-pro
- Vectaix C1 (4,21B): https://huggingface.co/Asher-Wu/vectaix-c1
- Vectaix C1 Decision (4,21B verificador): https://huggingface.co/Asher-Wu/vectaix-c1-decision
- Vectaix C1 Exp (1,01B): https://huggingface.co/Asher-Wu/vectaix-c1-exp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
