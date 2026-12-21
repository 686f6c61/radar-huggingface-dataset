# HyperionGrayAI/cybermodels-windows-8b

## Resumen

HyperionGrayAI/cybermodels-windows-8b (v0.3) es un adaptador LoRA de especialización en seguridad defensiva para entornos Windows, desarrollado por Hyperion Gray. No es un modelo base independiente, sino un ajuste fino mediante PEFT sobre Qwen/Qwen3-8B, orientado a conocimiento técnico de seguridad defensiva y ingeniería de sistemas.

El adaptador se entrenó con una técnica denominada por el autor "GPUless native averaged MeZO + pTPU VNNI", con adaptación dispersa de rango 4 sobre `lm_head`, y se distribuye junto a un índice de referencia SQLite FTS5 para recuperación aumentada (RAG). Su relevancia radica en el enfoque de bajo coste computacional (sin GPU) y en la inclusión de artefactos de evaluación y procedencia reproducibles.

El modelo está orientado exclusivamente a inglés y su alcance declarado es estrictamente defensivo, no ofensivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA; el recuento del repo no es verificable y no debe inferirse el tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador safetensors y GGUF v3 LoRA) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT), adapter.gguf (llama.cpp GGUF v3 LoRA), adapter_config.json |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 con adaptación dispersa sobre la capa `lm_head`, aplicado sobre el modelo base Qwen/Qwen3-8B. Según la model card, el entrenamiento se realizó con "GPUless native averaged MeZO + pTPU VNNI", una combinación de optimización sin memoria de gradiente (MeZO, zeroth-order optimization) y aceleración mediante instrucciones VNNI en pTPU, lo que permite ajustar el modelo sin GPU dedicada.

El autor declara que no existe fuga de pasajes entre los conjuntos de entrenamiento y de evaluación ("zero passage leakage"). Se incluyen artefactos de procedencia (`release.json`), un índice de referencia SQLite FTS5 offline (`references.sqlite`) y resultados exactos de evaluación en `eval/scores.json`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a conocimiento técnico de seguridad defensiva en Windows.
- Especialización en seguridad defensiva y ingeniería de sistemas (alcance declarado estrictamente defensivo).
- Integración con recuperación aumentada mediante el índice SQLite FTS5 incluido (`references.sqlite`).
- Soporte de despliegue mediante PEFT (safetensors) y llama.cpp (GGUF v3 LoRA).
- Capacidades heredadas del modelo base Qwen3-8B (no detalladas específicamente para este adaptador en la información disponible).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento específicas de este adaptador.

## Casos de uso

- Asistencia en análisis de configuración defensiva de Windows: el adaptador puede responder consultas sobre hardening, políticas de grupo y registro apoyándose en el índice FTS5 incluido para fundamentar las respuestas en referencias.
- Base para sistemas RAG de seguridad defensiva: el paquete incluye `references.sqlite` con índice FTS5, lo que facilita montar un pipeline de recuperación y generación con citas verificables.
- Formación y concienciación en seguridad: generación de explicaciones técnicas sobre controles defensivos de Windows para equipos de TI.
- Documentación técnica asistida: redacción de guías y procedimientos de seguridad defensiva en inglés.
- Evaluación reproducible de adaptadores LoRA: los artefactos `eval/scores.json` y `release.json` permiten auditar el rendimiento y la procedencia del ajuste.
- Despliegue en entornos sin GPU: gracias al entrenamiento con MeZO y a la distribución en GGUF v3 LoRA, puede integrarse en infraestructura de CPU mediante llama.cpp.
- Investigación en optimización sin gradiente: sirve como caso de estudio de la técnica MeZO + pTPU VNNI aplicada a especialización de dominio.

## Benchmarks y rendimiento

La model card incluye una evaluación held-out sin fuga de pasajes entre entrenamiento y test:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 175 | 44.00% | 44.57% | 5.522 | 5.526 |
| Con recuperacion FTS5 (`test-rag`) | 371 | 75.20% | 74.93% | 3.080 | 3.070 |

Los resultados muestran que, en condiciones cerradas, el adaptador mejora ligeramente el Top-1 del base (44.57% frente a 44.00%) con un NLL prácticamente idéntico (5.526 frente a 5.522). Con recuperación FTS5, el Top-1 es ligeramente inferior al base (74.93% frente a 75.20%), con NLL marginalmente mejor (3.070 frente a 3.080). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3-8B y de la cuantización elegida.
- GPU recomendadas: no disponibles; el adaptador se entrenó sin GPU (GPUless) y se distribuye en GGUF v3 LoRA para llama.cpp.
- Compatibilidad con GPU de consumo: no disponible; el despliegue en CPU es viable mediante llama.cpp con el adaptador GGUF.
- Opciones de despliegue: PEFT (con el modelo base Qwen3-8B) y llama.cpp (GGUF v3 LoRA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador se apoya en Qwen/Qwen3-8B como modelo base, por lo que cualquier comparación de rendimiento debería realizarse frente a ese base (cuyos datos aparecen en la tabla de evaluación) o frente a otros adaptadores LoRA de seguridad defensiva, de los que no se aportan datos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado solo en inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el autor mitiga parcialmente mediante el índice FTS5 de referencias, pero las respuestas sin recuperación pueden contener imprecisiones.
- Limitaciones de contexto o idioma: solo inglés (en); la longitud de contexto no está documentada y se hereda del modelo base.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribución y cumplimiento de sus términos; debe verificarse también la licencia del modelo base Qwen3-8B.
- Caveats para producción: el adaptador está orientado exclusivamente a seguridad defensiva; su uso ofensivo queda fuera del alcance declarado. El recuento de parámetros del repo no es verificable y no debe usarse para estimar tamaño de pesos ni VRAM. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validación comunitaria es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-windows-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
