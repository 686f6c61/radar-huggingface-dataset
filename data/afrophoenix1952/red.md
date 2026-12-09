# Afrophoenix1952/Red

## Resumen

Red es una familia de modelos derivada de `Qwen4-35B-A3B` (arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos, más un componente Engram de n-gramas de 20B transmitido desde SSD) y de un compañero denso de 2B (`Qwen3.5-2B`), desarrollada por Afrophoenix1952. El modelo se presenta como una especialización en análisis político-económico de orientación comunista de izquierda y marxista, combinada con capacidades generales de ingeniería de software, ingeniería inversa, SQL y razonamiento técnico. Se distribuye como adaptador LoRA PEFT sobre el modelo base, además de exportaciones GGUF cuantizadas.

La relevancia del modelo reside en su pipeline de entrenamiento en cuatro etapas (continued pretraining quirúrgico sobre textos primarios, SFT limpio, DPO anclado a referencias y un pulido final) y en su estrategia de cuantización agresiva con protección de capas sensibles, que permite ejecutar un modelo de 35B en portátiles de 16 GB mediante streaming por mmap del Engram desde NVMe. El repositorio ocupa 453,3 GB e incluye adaptadores, GGUF por niveles de cuantización, una importance matrix y variantes "abliterated" selectivas.

La licencia es Apache 2.0, heredada del modelo base. El idioma principal declarado es el inglés, con capacidad multilingüe heredada de Qwen4/Qwen3.5. El modelo acumula 11.028 descargas y 1 like en Hugging Face, con creación el 5 de diciembre de 2026 y última actualización el 7 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE disperso (41 capas, 256 expertos enrutados, top-8 activos) + Engram de n-gramas de 20B transmitido por SSD + Hyper-Connections; componente denso de 2B en la variante Phone |
| Parametros totales | 55.518.065.792 (según safetensors); 35B en la variante principal, 2B en Red-Phone-2B |
| Parametros activos | 3B (variante 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS, UD-IQ3_XXS, UD-IQ2_XXS, UD-IQ1_S (35B); Q4_K_M (Phone 2B); IQ4_NL para el Engram; Q6_K, Q8_0, Q4_K y BF16 en capas sensibles |
| Idiomas soportados | Inglés (principal), multilingüe heredado de Qwen4/Qwen3.5 (no detallado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT), GGUF |

## Arquitectura y entrenamiento

La variante principal emplea una arquitectura MoE con 41 capas, 256 expertos enrutados con activación top-8, un componente Engram de n-gramas de 20B transmitido desde NVMe mediante mmap y Hyper-Connections. Incluye capas DeltaNet (SSM) y un cabezal MTP. El entrenamiento se realizó sobre 1× NVIDIA H100 NVL (94 GB) con Unsloth en bf16 y LoRA MoE fusionado, en cuatro etapas: continued pretraining quirúrgico (865 pasos, 49,5M tokens) sobre las obras completas de Marx y Engels (MECW vols. 1–50), Lenin (LCW vols. 1–45), 258 textos primarios de la izquierda comunista italiana e internacional y 9 atlas técnicos, con 536 fragmentos de replay SWE/STEM para evitar regresión (loss 2,676 → 2,160; token_acc 47,7% → 53,5%); SFT limpio (51 pasos, 266 filas; train_loss 1,723, token_acc 70,08%); DPO anclado a referencias (26 pasos, 104 pares negativos duros; rewards/accuracies 100%, márgenes +1,822); y un pulido final dirigido.

La cuantización emplea una importance matrix de 90 fragmentos ajustada al dominio y protección de capas sensibles al estilo Unsloth Dynamic: `token_embd` y `output` en Q6_K, expertos compartidos en Q6_K, atención en Q8_0, capas SSM DeltaNet en Q8_0, gates del router en Q8_0, convoluciones 1D en BF16 sin pérdida, y compresión IQ de baja precisión solo en los 256 expertos enrutados. El Engram de 20B se cuantiza a IQ4_NL (~10,7 GB) y se transmite por mmap, requiriendo solo ~2,1 GB de RAM privada durante la inferencia.

## Capacidades

- Generación de texto y razonamiento técnico general.
- Análisis político-económico marxista y de izquierda comunista, con precisión materialista histórica sobre temas como el capitalismo de Estado.
- Ingeniería de software: programación, depuración y razonamiento técnico.
- Ingeniería inversa y análisis de seguridad (defensiva y ofensiva en la variante abliterated).
- Consultas y razonamiento SQL.
- OSINT y análisis técnico.
- Capacidad multilingüe heredada de Qwen4/Qwen3.5 (no detallada).
- Variante abliterated selectiva que elimina rechazos falsos en ingeniería inversa, investigación de seguridad, privacidad/OpSec e historia política radical, manteniendo los límites frente a CSAM y pornografía explícita.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Análisis de teoría política y económica: el modelo puede generar análisis materialistas históricos sobre textos primarios (MECW, LCW, Bordiga, Damen) con la terminología y el marco de la izquierda comunista, adecuado para investigación y divulgación.
- Asistencia en ingeniería de software: puede integrarse en flujos de desarrollo para generación y depuración de código, con capacidad de razonamiento técnico heredada del modelo base.
- Ingeniería inversa y análisis de binarios: la variante abliterated elimina rechazos falsos en investigación de seguridad, permitiendo análisis de malware, reversing y auditoría de binarios en entornos controlados.
- Endurecimiento de privacidad y OpSec: útil para revisar configuraciones, analizar superficies de exposición y redactar guías de seguridad operacional.
- Consultas SQL y análisis de datos: generación y optimización de consultas sobre esquemas complejos.
- Despliegue en portátiles de 16 GB: la cuantización UD-IQ2_XXS (~21 GB) con Engram transmitido por mmap permite ejecutar el modelo de 35B en CPU a ~6–7 tok/s con solo ~2,1 GB de RAM privada.
- Despliegue en smartphones: la variante Red-Phone-2B en Q4_K_M (1,20 GB) cabe en cualquier iPhone o Android de 6–8 GB.
- Investigación histórica y documental: análisis de fuentes primarias del movimiento comunista con contexto de obras completas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: loss 2,676 → 2,160 y token_acc 47,7% → 53,5% en la etapa CPT; train_loss 1,723 y token_acc 70,08% en SFT; rewards/accuracies 100% y márgenes +1,822 en DPO. También se indica un rendimiento de ~6–7 tok/s en CPU para la cuantización UD-IQ2_XXS en portátiles de 16 GB.

## Requisitos de hardware

- VRAM/RAM estimada por cuantización (35B): UD-IQ4_XS ~29,3 GB; UD-IQ3_XXS ~24,7 GB; UD-IQ2_XXS ~21,0 GB; UD-IQ1_S ~19,1 GB.
- GPU recomendadas: 24 GB o más (RTX 4090, A100, H100) para UD-IQ4_XS; 24 GB para UD-IQ3_XXS; 18–24 GB en Macs para UD-IQ3_XXS.
- Consumer GPU: UD-IQ2_XXS cabe en portátiles de 16 GB con ~2,1 GB de RAM privada mediante mmap del Engram; UD-IQ1_S está pensado para móviles y tablets de gama alta de 12–16 GB.
- Red-Phone-2B Q4_K_M (1,20 GB): cualquier iPhone o Android de 6–8 GB.
- Opciones de despliegue: GGUF compatible con llama.cpp y derivados (Ollama, etc.); adaptador LoRA PEFT para el modelo base Qwen4-35B-A3B; el repositorio se marca como endpoints_compatible. vLLM y TGI no se mencionan explícitamente.
- Latencia y throughput: ~6–7 tok/s en CPU para UD-IQ2_XXS en portátil de 16 GB; resto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Red (Qwen4-35B-A3B) | 35B totales / 3B activos + Engram 20B | no disponible | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base de Phone) | 2B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgo ideológico explícito: el modelo está entrenado para adoptar el marco de la izquierda comunista y el materialismo histórico, lo que condiciona sus respuestas en temas políticos y económicos.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en citas textuales de obras primarias y datos históricos.
- Longitud de contexto no documentada; puede limitar tareas de contexto largo.
- Idiomas soportados no detallados; el inglés es el idioma principal declarado.
- La variante abliterated elimina rechazos en ingeniería inversa y seguridad, lo que requiere uso responsable y marcos legales adecuados.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B.
- El despliegue del Engram requiere almacenamiento NVMe y depende del rendimiento de mmap; el throughput en CPU es bajo (~6–7 tok/s).
- El repositorio es muy grande (453,3 GB), lo que complica la descarga y el almacenamiento.
- No se documentan resultados de benchmarks estándar, lo que dificulta la evaluación objetiva frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Afrophoenix1952/Red
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Modelo base del compañero Phone: https://huggingface.co/unsloth/Qwen3.5-2B
