# Asher-Wu/vectaix-c1-pro

## Resumen

Vectaix C1 Pro es un modelo de lenguaje especializado en razonamiento quimico, desarrollado por Shuai Wu (University of Colorado Boulder) y Zhijun Wang (University of North Dakota) dentro de la familia abierta Vectaix C1. Se construye mediante un ajuste fino de parametros completos en cuatro etapas sobre Qwen3.5-9B-Base, con un total de 8.95B parametros en formato BF16 safetensors. El modelo esta disenado como un asistente bilingue (ingles y chino) para calculo cuantitativo, elucidacion estructural y auditoria de razonamiento quimico, y actua como adjudicador dentro de un pipeline de fusion multi-modelo.

La propuesta diferencial es el equilibrio entre tamano compacto y rendimiento especializado: con 8.95B parametros alcanza 0.5512 en el benchmark oficial `inspect-chembench` (2.785 items, presupuesto de 1.536 tokens), lo que supone +7.32 puntos porcentuales sobre Qwen3.5-9B sin modo thinking y +45.24 puntos sobre ChemDFM-v1.5-8B. Ademas, mantiene capacidades generales cercanas al modelo base (94.45% en ARC-Challenge), lo que reduce el olvido catastrofico tipico de los ajustes de dominio.

El modelo soporta el esquema ChatML de Qwen3.5 con modo hibrido de razonamiento (thinking y no-thinking) y cabe en una unica GPU de estacion de trabajo de 24-48 GB en BF16. Su licencia Apache 2.0 y su compatibilidad con endpoints lo hacen apto para despliegue en produccion, aunque con las advertencias de uso cientifico responsable que el propio autor explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B-Base) |
| Parametros totales | 8.95B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B-Base, un transformer denso decoder-only, y se somete a un ajuste fino de parametros completos en cuatro etapas segun la model card: (1) preentrenamiento continuado de dominio quimico con 337.98M tokens (CPT); (2) SFT hibrido con thinking sobre 18.008 items; (3) entrenamiento con GRPO verificable sobre 21 generadores; y (4) una etapa adicional de calibracion reflejada en el linaje descrito como "4-stage full-parameter chemistry specialization". El proceso de GRPO con recompensas verificables apunta a mejorar la precision en respuestas numericas y de formato, lo que se refleja en el 69.14% de acierto en items numericos abiertos.

La innovacion tecnica principal no reside en la arquitectura, sino en el pipeline de especializacion y en la integracion con el ecosistema de fusion: el modelo actua como "ScreamingFace Fusion Adjudicator", combinando sus salidas con las de otros modelos de la familia mediante votacion y adjudicacion calibrada. El modelo conserva el esquema nativo de Qwen3.5 ChatML con modo hibrido de razonamiento (etiquetas think) y admite `enable_thinking=True/False`. La model card declara integridad SHA-256 verificada en 73/73 archivos.

## Capacidades

- Generacion de texto y razonamiento cientifico especializado en quimica.
- Razonamiento cuantitativo: calculos de pH, estequiometria, equilibrio y problemas numericos con respuesta en formato `\boxed{}`.
- Elucidacion estructural y cristalografia: 9/11 en tareas de difraccion de rayos X (XRD) y 11/17 en elucidacion estructural dentro de ChemBench Analytical Generation.
- Modo hibrido de razonamiento: thinking conciso para problemas complejos y respuesta directa para consultas simples.
- Bilinguismo ingles-chino con calidad mantenida en ambos idiomas.
- Capacidades generales preservadas: 94.45% en ARC-Challenge, 87.3%-90.5% en C-Eval Chemistry CoT y 66.0%-69.0% en MMLU College Chemistry CoT.
- Integracion en pipelines de fusion multi-modelo como adjudicador calibrado.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito en el modo thinking, pero no documentado explicitamente.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Auditoria de calculos quimicos en laboratorio: el modelo resuelve problemas de equilibrio, pH y estequiometria con respuesta numerica verificable, lo que permite usarlo como segunda opinion en revision de cuadernos de laboratorio antes de la validacion experimental.
- Asistencia en elucidacion estructural: con 11/17 aciertos en tareas de estructura y 9/11 en XRD, puede proponer candidatos estructurales a partir de datos espectroscopicos para que el quimico los contraste.
- Educacion quimica bilingue: genera explicaciones paso a paso en ingles y chino con modo thinking, adecuado para plataformas de tutoria que necesiten razonamiento visible y trazable.
- Generacion de codigo y scripts de analisis quimico: aunque no se documenta tool calling, el modelo puede producir scripts de calculo y procesamiento de datos experimentales dentro de un pipeline supervisado.
- Adjudicacion en ensembles multi-modelo: actua como juez calibrado en Fusion Adjudicator, elevando el rendimiento agregado de 0.5512 a 0.5867 en `inspect-chembench`; util en sistemas que combinan varios solvers.
- Filtrado y clasificacion de literatura cientifica: con contexto suficiente y bilinguismo, puede extraer y normalizar datos cuantitativos de articulos en ingles y chino.
- Despliegue en estaciones de trabajo: al caber en una GPU de 24-48 GB en BF16, permite inferencia local en entornos con requisitos de confidencialidad de datos experimentales.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| `inspect-chembench` (2.785 items, 1.536 tok) | 0.5512 | Solo; +7.32 pp vs Qwen3.5-9B nothink; +45.24 pp vs ChemDFM-v1.5-8B |
| `inspect-chembench` con Fusion Adjudicator | 0.5867 | +10.88 pp vs base |
| `inspect-chembench` items numericos abiertos | 69.14% | Subconjunto de respuesta abierta |
| MMLU-Pro Chemistry (1.132 items, 10 opciones) | 0.6714 | Solo; 352.1 tokens medios; 0.35% truncamiento |
| MMLU-Pro Chemistry con Fusion Vote | 0.7420 | +8.30 pp vs Qwen3.5-9B nothink |
| ChemBench Analytical Generation | 30.8% (24/78) | 3x-8x sobre baselines <=10B |
| XRD crystallography | 9/11 | Subconjunto de elucidacion |
| Structure elucidation | 11/17 | Subconjunto de elucidacion |
| Suite bilingue congelada (`quant_130` estricto) | 98.5% (100.0% con Decision) | Precision cuantitativa |
| C-Eval Chemistry CoT | 87.3%-90.5% | Rango segun configuracion |
| MMLU College Chemistry CoT | 66.0%-69.0% | Rango segun configuracion |
| ARC-Challenge | 94.45% | Capacidad general preservada |
| Chemistry bits/byte | 0.6233 | Metrica de compresion de dominio |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica requiere 24-48 GB segun longitud de contexto y batch.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 6000 Ada; en consumer, RTX 4090 (24 GB) es el minimo practico en BF16 con batch pequeno.
- Cabe en GPU consumer: si, en RTX 4090 24 GB con cuantizacion o batch reducido; en BF16 estricto puede requerir offloading parcial.
- Opciones de despliegue: transformers (referencia oficial), vLLM y TGI por compatibilidad con arquitectura Qwen; llama.cpp/Ollama requeririan conversion a GGUF no documentada oficialmente.
- Latencia y throughput: no disponibles de forma oficial; la model card reporta 352.1 tokens medios por respuesta en MMLU-Pro Chemistry, lo que da una referencia de longitud de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | `inspect-chembench` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vectaix C1 Pro | 8.95B | No disponible | 0.5512 (0.5867 con Fusion) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (nothink) | ~9B | No disponible | ~0.478 (inferido del +7.32 pp) | Apache 2.0 | Hugging Face |
| ChemDFM-v1.5-8B | ~8B | No disponible | ~0.099 (inferido del +45.24 pp) | No disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros modelos quimicos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no debe usarse como autoridad autonoma para sintesis peligrosa, evaluacion de toxicidad, cumplimiento normativo ni ejecucion en laboratorio humedo sin verificacion experimental independiente y revision de fichas de seguridad.
- Riesgo de alucinacion en datos experimentales, referencias bibliograficas y valores numericos no verificados; el modo thinking no garantiza correccion.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada en la model card; no se puede garantizar el comportamiento en documentos largos.
- No se documentan capacidades de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines autonomos.
- El modelo esta especializado en quimica; su uso fuera de dominio puede degradar respecto al base Qwen3.5-9B.
- Aunque la licencia es Apache 2.0, el uso en entornos regulados (farmacia, clinico, industrial) requiere validacion adicional y trazabilidad de las respuestas.
- No se han publicado resultados de benchmarks independientes fuera de los reportados por los autores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asher-Wu/vectaix-c1-pro
- Repositorio tecnico y codigo: https://github.com/Asher-S-Wu/Vectaix-LLM
- Familia completa de checkpoints: https://huggingface.co/Asher-Wu
- Vectaix C1 (4.21B): https://huggingface.co/Asher-Wu/vectaix-c1
- Vectaix C1 Lite (0.75B): https://huggingface.co/Asher-Wu/vectaix-c1-lite
- Vectaix C1 Decision (verificador 4.21B): https://huggingface.co/Asher-Wu/vectaix-c1-decision
- Vectaix C1 Exp (1.01B control): https://huggingface.co/Asher-Wu/vectaix-c1-exp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
