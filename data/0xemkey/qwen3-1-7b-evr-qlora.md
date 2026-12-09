# 0xemkey/qwen3-1.7b-evr-qlora

## Resumen

Qwen3-1.7B-EVR es un adaptador PEFT LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base Qwen/Qwen3-1.7B, publicado por el desarrollador independiente Mehmet Kara (0xemkey). No es un modelo completo: se distribuye únicamente el adaptador (0,1 GB en el repositorio), y el usuario debe descargar por separado los pesos del modelo base. Está orientado a generación de código para robótica ("Execution-Verified Robotics", EVR-Code v1) y se publica con una vocación explícitamente transparente, incluyendo tanto las mejoras como las regresiones observadas.

El interés del artefacto es metodológico más que de rendimiento absoluto: documenta el comportamiento dependiente de capacidad del fine-tuning supervisado (SFT) en modelos compactos. Con 1,7 mil millones de parámetros, el ajuste mejora la diversidad en muestreo (Pass@10 sube 8,34 puntos porcentuales en el benchmark propio ART v1) pero degrada la precisión determinista de un solo disparo (Pass@1 greedy cae 4,17 pp y HumanEval cae 8,5 pp). Es, por tanto, un caso de estudio útil para investigadores que evalúan si el SFT merece la pena en modelos pequeños para tareas de código.

El adaptador se entrenó en una única GPU Tesla T4 de 16 GB con un pico de VRAM de 5.677 MB y un tiempo de pared de 1.583,8 segundos (unos 26 minutos), lo que lo convierte en un ejemplo reproducible de ajuste de bajo coste. La licencia es restrictiva (todos los derechos reservados, solo investigación no comercial), lo que limita seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-1.7B); QLoRA de 4 bits NF4 en entrenamiento |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B); el adaptador LoRA es una fracción (r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens en entrenamiento (max_len=1536); contexto nativo del modelo base no especificado en la informacion disponible |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4; el adaptador se publica en safetensors (precision del adaptador no detallada) |
| Idiomas soportados | No disponible |
| Licencia | All rights reserved, solo investigación no comercial (el modelo base Qwen3-1.7B es Apache 2.0) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. El ajuste se realizó con QLoRA de 4 bits en formato NF4, con rango r=16, alpha=32, dropout de 0,05 y adaptadores en las siete proyecciones lineales. Se usó pérdida enmascarada solo sobre el turno del asistente (assistant-only masked loss), con una longitud máxima de 1.536 tokens y 2 épocas de entrenamiento. La pérdida de validación descendió de 1,7113 a 0,3870, lo que indica un ajuste fuerte al dominio de entrenamiento (código de robótica), aunque no se detalla la composición ni el tamaño del dataset, que permanece privado.

El entrenamiento se ejecutó en una sola NVIDIA Tesla T4 de 16 GB con un pico de VRAM de 5.677 MB y 1.583,8 segundos de tiempo de pared. No se mencionan innovaciones arquitectónicas adicionales (decodificación especulativa, atención lineal, etc.); la contribución es el pipeline de ajuste y el protocolo de evaluación ("Protocol B — Unified Phase 3, seed=42") sobre el benchmark propio ART v1, que mide la generación de código ejecutable para control robótico.

## Capacidades

- Generación de código para robótica: el adaptador está especializado en producir código ejecutable orientado a tareas de control (benchmark ART v1).
- Generación de código general: conserva parte de la capacidad del modelo base, aunque con regresión medida en HumanEval (65,2% a 56,7% Pass@1).
- Razonamiento y matemáticas: heredados del modelo base Qwen3-1.7B; no se han evaluado de forma específica en este adaptador.
- Muestreo diverso: el principal beneficio documentado es el aumento de Pass@10 (diversidad de soluciones correctas al muestrear varias veces).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales (visión, audio, modo thinking): no documentadas para este adaptador.

## Casos de uso

- Investigación sobre SFT en modelos compactos: el adaptador sirve como caso controlado para estudiar el intercambio entre precisión determinista (Pass@1) y diversidad en muestreo (Pass@10) al ajustar modelos de 1,7B, gracias a que el autor publica las regresiones junto a las mejoras.
- Generación de código robótico con muestreo múltiple: en pipelines que pueden permitirse generar 10 candidatos y validarlos por ejecución, el Pass@10 de 29,17% frente al 20,83% del base lo hace útil para exploración de soluciones de control.
- Reproducción de experimentos de bajo coste: el entrenamiento cabe en una T4 de 16 GB en unos 26 minutos, lo que permite replicar el pipeline en hardware de consumo para docencia o validación metodológica.
- Evaluación de protocolos de benchmark: útil para investigadores que quieran contrastar el protocolo ART v1 y el harness de evaluación publicado en el repositorio GitHub del autor.
- Estudio de licencias y redistribución de adaptadores: caso práctico de artefacto PEFT con licencia restrictiva sobre base Apache 2.0, útil para analizar implicaciones legales en investigación.
- Prototipado académico no comercial: experimentos de laboratorio que necesiten un modelo pequeño de código para robótica sin requisitos de producción ni despliegue comercial.

## Benchmarks y rendimiento

Resultados verificados del autor (Protocol B — Unified Phase 3, seed=42):

| Metrica | Qwen3-1.7B base | Qwen3-1.7B-EVR | Delta |
|---|---:|---:|---:|
| ART v1 Greedy Pass@1 | 12,5% (3/24) | 8,33% (2/24) | -4,17 pp |
| ART v1 Sampled Pass@1 | 16,25% | 10,00% | -6,25 pp |
| ART v1 Pass@5 | 20,49% | 19,91% | -0,58 pp |
| ART v1 Pass@10 | 20,83% (5/24) | 29,17% (7/24) | +8,34 pp |
| ART v1 Syntax Validity | 95,83% | 95,83% | 0,0 pp |
| Latencia media (T4) | 13,85 s | 11,43 s | -17,5% |
| HumanEval Pass@1 | 65,2% | 56,7% | -8,5 pp |
| EvalPlus (HumanEval+) Pass@1 | 60,4% | 52,4% | -8,0 pp |

## Requisitos de hardware

- VRAM para inferencia: el modelo base de 1,7B en fp16 ocupa aproximadamente 3,4 GB de pesos; con el adaptador LoRA el sobrecoste es mínimo (decenas de MB). En cuantización de 4 bits cabría en torno a 1-1,5 GB, aunque la cuantización del adaptador no está documentada.
- VRAM para entrenamiento: pico medido de 5.677 MB en una T4 de 16 GB con QLoRA de 4 bits y max_len=1536.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para inferencia en fp16; una T4, RTX 3060 (12 GB) o RTX 4090 son suficientes. Para entrenamiento, T4 de 16 GB ya validada.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060 Ti, RTX 4090 y similares.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador, aunque podrían requerir fusión previa del adaptador con el modelo base.
- Latencia y throughput: latencia media de 11,43 s por generación en T4 según el benchmark del autor (frente a 13,85 s del base). Throughput no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-EVR (este) | 1,7B + LoRA | 1.536 (entrenamiento) | 56,7% | Todos los derechos reservados, no comercial | Adaptador PEFT en HF |
| Qwen3-1.7B (base) | 1,7B | No disponible | 65,2% | Apache 2.0 | Pesos completos en HF |
| Alternativas de ~1,5-2B para código | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa y con datos verificados es con el propio modelo base, que supera al adaptador en HumanEval y Pass@1 greedy. No se dispone de datos de otros adaptadores comparables de robótica en la información proporcionada.

## Limitaciones y advertencias

- Regresión en precisión determinista: HumanEval cae 8,5 pp y Pass@1 greedy cae 4,17 pp; no es adecuado para generación de un solo disparo en producción.
- Beneficio limitado a muestreo: la mejora solo aparece en Pass@10, lo que exige generar y validar múltiples candidatos, con el coste computacional asociado.
- Licencia restrictiva: todos los derechos reservados, solo investigación no comercial; prohibido el uso comercial, el despliegue de pago y la redistribución sin licencia escrita del autor. Esto entra en conflicto práctico con la licencia Apache 2.0 del modelo base.
- Dataset privado: no se publica la composición ni el tamaño de los datos de entrenamiento, lo que dificulta auditar sesgos o cobertura.
- Riesgo de alucinación: no evaluado específicamente; se hereda el del modelo base Qwen3-1.7B.
- Contexto corto de entrenamiento: max_len=1536 limita las tareas que requieren contexto largo; el contexto nativo del base no se detalla.
- Idiomas no documentados: no hay información sobre cobertura multilingüe del adaptador.
- Artefacto incompleto por diseño: requiere descargar el modelo base por separado; no es autónomo.
- Madurez baja: 37 descargas y 0 likes en el momento de la consulta; sin validación independiente de terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/0xemkey/qwen3-1.7b-evr-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Demostración en vivo: https://0xemkey.github.io/robotics-llm-tuning-and-harness/
- Repositorio GitHub: https://github.com/0xemkey/robotics-llm-tuning-and-harness
- Perfil GitHub del autor: https://github.com/0xemkey
- Perfil Hugging Face del autor: https://huggingface.co/0xemkey
- Perfil X del autor: https://x.com/0xemkey
