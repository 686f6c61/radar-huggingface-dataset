# HyperionGrayAI/cybermodels-memory-safety-8b

## Resumen

HyperionGrayAI/cybermodels-memory-safety-8b (v0.4) es un adaptador LoRA de especializacion en seguridad defensiva de memoria, desarrollado por HyperionGrayAI sobre el modelo base Qwen/Qwen3-8B. Su dominio concreto es la programacion de sistemas en C, C++ y Rust orientada a la deteccion de vulnerabilidades, el uso de idioms seguros y la aplicacion de sanitizers y endurecimiento de compilador.

El adaptador se ha entrenado con una tecnica que el autor denomina GPUless native averaged MeZO + pTPU VNNI, con adaptacion rank-8 dispersa sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion. Se distribuye como adaptador PEFT (`adapter_model.safetensors` y `adapter_config.json`), como LoRA nativo GGUF v3 para llama.cpp (`adapter.gguf`) y acompanado de un indice SQLite FTS5 de referencia anclado offline.

Es relevante porque ejemplifica un patron de publicacion muy ligero (adaptador sobre un 8B ya existente, con evaluacion held-out trazable y artefactos de recuperacion incluidos) orientado a un nicho tecnico concreto, en lugar de un modelo generalista. La licencia Apache 2.0 y el soporte de GGUF facilitan su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; adaptacion rank-8 dispersa en `lm_head` |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-8B (recuento exacto no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador safetensors y LoRA GGUF v3; el base admite las cuantizaciones propias de GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT `adapter_model.safetensors`, `adapter_config.json`, LoRA GGUF v3 (`adapter.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre Qwen/Qwen3-8B, con adaptacion dispersa en la capa `lm_head`. El entrenamiento se realizo, segun la model card, con "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin gradientes basada en MeZO con promediado nativo y aceleracion mediante pTPU con instrucciones VNNI, sin necesidad de GPU dedicada durante el ajuste.

El dominio de entrenamiento es estrictamente defensivo: seguridad de memoria en C, C++ y Rust, deteccion de vulnerabilidades, idioms seguros, sanitizers y endurecimiento de compilador. El autor indica que no hay fuga de pasajes entre los splits de entrenamiento y de evaluacion (zero train/test passage leakage), y publica `eval/scores.json` como evidencia. Se incluye ademas un indice de referencia SQLite FTS5 anclado offline (`references.sqlite`) para uso combinado con recuperacion.

## Capacidades

- Generacion de texto en ingles con foco en conocimiento tecnico de seguridad de memoria.
- Deteccion y explicacion de vulnerabilidades en C, C++ y Rust.
- Recomendacion de idioms seguros y practicas de programacion defensiva.
- Soporte de sanitizers (por ejemplo, los habituales en toolchains de C/C++) y opciones de endurecimiento de compilador.
- Integracion con recuperacion mediante el indice FTS5 incluido (modo RAG), que mejora sustancialmente la precision en la evaluacion del autor.
- Ajuste ligero desplegable sobre el modelo base Qwen3-8B sin reentrenar el modelo completo.
- Capacidades generales del base Qwen3-8B (razonamiento, codigo, tool calling, etiquetas think) heredadas, aunque el adaptador esta especializado en dominio defensivo.
- Capacidad multilingue limitada: la model card declara solo ingles.

## Casos de uso

- Revision de codigo en C y C++ en pipelines de CI: el adaptador puede senalar patrones inseguros (desbordamientos de buffer, use-after-free, dobles liberaciones) y proponer correcciones basadas en idioms seguros, apoyandose en el indice FTS5 para citar referencias.
- Auditoria de crates y modulos Rust: ayuda a identificar usos de `unsafe` justificados o no y a proponer alternativas seguras sin bloquear el rendimiento.
- Asistente de formacion en seguridad defensiva: responde preguntas tecnicas sobre sanitizers y flags de endurecimiento de compilador con material de referencia anclado offline.
- Documentacion interna de politicas de memoria segura: genera guias y checklists por lenguaje a partir de las referencias indexadas.
- Triaje de hallazgos de analizadores estaticos: explica el impacto de cada aviso y sugiere mitigaciones concretas en el codigo.
- Preparacion de parches en entornos sin conexion: al incluir el indice SQLite FTS5, el sistema puede funcionar sin acceso a red en entornos aislados de desarrollo o laboratorio.
- Soporte a equipos de sistemas embebidos: revision de codigo C con restricciones de memoria y recomendacion de hardening a nivel de compilador.

## Benchmarks y rendimiento

Evaluacion held-out publicada por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 251 | 45.82% | 47.01% | 5.740 | 5.705 |
| Con recuperacion FTS5 (`test-rag`) | 647 | 77.74% | 77.74% | 2.924 | 2.886 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es de rango 8 y su repositorio ocupa 0.0 GB segun Hugging Face; el requisito real de VRAM viene determinado por el modelo base Qwen3-8B.
- Para inferencia del base Qwen3-8B en BF16 se estima en torno a 16 GB de VRAM (estimacion orientativa; no publicada por el autor). En cuantizacion de 4 bits cabe en GPUs consumer de 8-12 GB (por ejemplo, RTX 3070/3080/4070/4080/4090); en 8 bits, en torno a 10-12 GB.
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S o RTX 4090 para despliegues pequenos.
- Despliegue: compatible con llama.cpp mediante el LoRA GGUF v3 incluido; el adaptador PEFT puede cargarse con transformers + peft y servirse con vLLM o TGI aplicando el adaptador. No se han publicado latencias ni throughput.
- Entrenamiento: el autor indica que el ajuste se realizo sin GPU (GPUless MeZO + pTPU VNNI), aunque no se detallan los requisitos de CPU/memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-memory-safety-8b | Adaptador LoRA r8 sobre Qwen3-8B | No disponible (heredado del base) | Seguridad de memoria C/C++/Rust | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B (no verificado) | No disponible en la informacion | Generalista, codigo y razonamiento | Apache 2.0 | Hugging Face |
| Otros adaptadores de dominio sobre Qwen3-8B | Variable (LoRA) | Heredado del base | Variable segun autor | Variable | No disponible |

No se dispone de datos comparativos de rendimiento frente a otros modelos de seguridad ofensiva/defensiva en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado solo en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Es un adaptador especializado en seguridad defensiva: no debe usarse como modelo generalista ni para tareas ajenas al dominio, donde el rendimiento puede degradarse respecto al base.
- La mejora en evaluacion cerrada (sin recuperacion) es pequena: +1.19 puntos de Top-1 y -0.035 de NLL frente al base. En modo RAG el Top-1 no mejora (77.74% igual), aunque la NLL baja ligeramente. Las mejoras medidas son modestas.
- Riesgo de alucinacion en detalles tecnicos de APIs, flags de compilador o vulnerabilidades concretas; conviene verificar frente a la documentacion oficial y al indice FTS5.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones independientes.
- El recuento de parametros del modelo base aparece sin verificar; no se deben inferir tamanos de pesos ni VRAM a partir de ese dato.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribucion y avisos de la licencia, y las condiciones del modelo base Qwen3-8B.
- El repositorio tiene tamano 0.0 GB; conviene comprobar los artefactos reales antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-memory-safety-8b
- Dataset de equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
