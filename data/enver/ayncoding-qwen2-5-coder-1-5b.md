# enver/ayncoding-qwen2.5-coder-1.5b

## Resumen

AynCoding-Qwen2.5-Coder-1.5B es un ajuste fino del modelo Qwen2.5-Coder-1.5B publicado por el usuario enver bajo la iniciativa AynEngine, en colaboración declarada con la Universidad de Prishtina. El modelo se presenta como un generador de código y refactorizador arquitectónico "soberano" condicionado con lógica clásica árabe (mantiq) y lexicografía morfológica de raíces (ishtiqaq), y está diseñado para actuar como modelo borrador (drafter) ultrarrápido dentro de una arquitectura propietaria denominada H-MoE (MoE simbólico-neural jerárquico). Se distribuye principalmente en formato GGUF y su propósito declarado es la generación de sintaxis de alta velocidad bajo verificación lógica determinista.

El modelo conserva la arquitectura transformer decoder-only del Qwen2.5-Coder-1.5B original, con 1.543.714.304 parámetros totales (aproximadamente 1,5 mil millones), y añade una capa de especialización orientada a razonamiento lógico y morfología árabe. Su relevancia actual es limitada y muy específica: se trata de un experimento académico de nicho, con 145 descargas y ningún "like", que declara un Pass@1 de 78,4 en HumanEval (no verificado de forma independiente) y velocidades de 60-70 tokens por segundo en CPU.

La información pública disponible es escasa y en gran parte proviene de la propia model card, que mezcla afirmaciones técnicas con material promocional ajeno al modelo (un hub MCP/A2A). La licencia es personalizada y restrictiva, lo que condiciona fuertemente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B), con especialización declarada en lógica clásica árabe y morfología; se describe como drafter dentro de un esquema H-MoE propietario |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | no disponible (no es un MoE denso verificable; el "H-MoE" es una arquitectura externa declarada, no una propiedad del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas en la informacion disponible) |
| Idiomas soportados | en, ar |
| Licencia | aynengine-uni-prishtina-academic (licencia personalizada, solo académica/no comercial sin autorización) |
| Formato de pesos | GGUF (repo de 1,0 GB); safetensors referenciados en los metadatos de parámetros |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B |
| Pipeline | text-generation |
| Fecha de creacion | 2026-09-08 |
| Ultima actualizacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer decoder-only denso de aproximadamente 1,5 mil millones de parámetros. Sobre esa base, el autor declara un proceso de condicionamiento y alineamiento con lógica clásica árabe (mantiq) y lexicografía de raíces morfológicas (ishtiqaq), e introduce componentes propietarios denominados "RootAttention" e "Ishtiqaq-Attention", junto con una tokenización descrita como "BPE-Free Farāhīdian/Sībawayhian". No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineamiento.

La model card menciona el uso de decodificación especulativa, con el modelo actuando como drafter ultrarrápido (60-70 tok/s en CPU) dentro de un sistema mayor de verificación lógica determinista. No se aportan detalles sobre el verificador, el esquema de aceptación de tokens ni los datos concretos de entrenamiento. La mayor parte de las afirmaciones técnicas provienen exclusivamente del autor y no cuentan con validación externa.

## Capacidades

- Generación de código en inglés: el modelo está especializado en síntesis de código y refactorización arquitectónica.
- Razonamiento lógico y "epistémico": la model card declara condicionamiento con lógica clásica árabe (mantiq) y una métrica propia de "retención de invariantes epistémicos" del 94,2 %.
- Morfología árabe: soporte declarado de lexicografía de raíces (ishtiqaq), orientado a texto en árabe.
- Chain-of-thought: etiquetado explícito en los tags del modelo, orientado a razonamiento multi-paso.
- Decodificación especulativa: diseñado para operar como modelo borrador de alta velocidad.
- Multilingüismo limitado: inglés y árabe (en, ar).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible; la model card menciona infraestructura MCP/A2A ajena al modelo, no capacidades del propio checkpoint.
- Visión, audio: no soportado.

## Casos de uso

- Generación de código asistida en entornos académicos: el modelo puede producir fragmentos de código en inglés para experimentos de investigación, aprovechando su base Qwen2.5-Coder y su licencia académica.
- Modelo borrador en decodificación especulativa: su velocidad declarada de 60-70 tok/s en CPU lo hace adecuado como drafter en pipelines de inferencia especulativa, donde un modelo mayor verifica las propuestas.
- Procesamiento de texto árabe con análisis morfológico: útil en proyectos de humanidades digitales que requieran segmentación por raíces o análisis de formas léxicas árabes.
- Refactorización de código en prototipos: puede emplearse para reescritura y reorganización de módulos en entornos de desarrollo no comerciales.
- Investigación en razonamiento lógico aplicado a código: permite experimentar con condicionamiento simbólico (mantiq) sobre tareas de generación, comparando con el modelo base.
- Docencia y benchmarking de modelos pequeños: su tamaño de 1,5 B y su formato GGUF permiten desplegarlo en hardware modesto para prácticas de evaluación de modelos.
- Exploración de patrimonio cultural y lingüístico: la licencia contempla explícitamente la "exploración de patrimonio cultural" con atribución obligatoria.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado | Verificado |
|---|---|---|
| OpenAI HumanEval (Pass@1) | 78,4 % | No (el model-index lo marca como no verificado; la model card lo marca como verificado, hay discrepancia) |
| Retención de invariantes epistémicos (métrica propia) | 94,2 % | No |
| Validez sintáctica AST (métrica propia) | 98,0 % | No |
| Velocidad de inferencia especulativa | 65+ tok/s (CPU) | No |

No se han publicado resultados independientes de benchmarks estándar (MMLU, GSM8K, MBPP) en la información disponible. Las métricas propias ("invariantes epistémicos", "validez AST") no son reproducibles sin la definición exacta del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,5 B de parámetros, entre ~1 GB (Q4) y ~3,5 GB (FP16), según la cuantización GGUF elegida.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, así como A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. vLLM y TGI requerirían pesos en safetensors, cuya disponibilidad concreta en el repo no está confirmada.
- Latencia y throughput: el autor declara 60-70 tok/s en CPU para el modo drafter; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval (Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AynCoding-Qwen2.5-Coder-1.5B | ~1,5 B | no disponible | 78,4 % (declarado, no verificado) | aynengine-uni-prishtina-academic (restringida) | HF, GGUF |
| Qwen2.5-Coder-1.5B (base) | ~1,5 B | 32 768 tokens (según el modelo base) | no disponible en esta ficha | Apache 2.0 (según el modelo base) | HF, amplia |
| Qwen2.5-Coder-7B | ~7 B | 32 768 tokens (según el modelo base) | no disponible en esta ficha | Apache 2.0 (según el modelo base) | HF, amplia |
| DeepSeek-Coder-1.3B | ~1,3 B | 16 384 tokens (según el modelo original) | no disponible en esta ficha | Licencia propia permisiva | HF, amplia |

La comparación directa es difícil porque el autor no publica resultados frente a los modelos base, y la licencia restringe el uso comercial que sí permiten las alternativas.

## Limitaciones y advertencias

- Licencia restrictiva: solo permite uso académico, educativo y de investigación no comercial con atribución obligatoria; cualquier explotación comercial, sublicencia o integración en servicios en la nube requiere autorización escrita de los autores y de la Universidad de Prishtina.
- Benchmarks no verificados: el 78,4 % de HumanEval y las métricas propias proceden del autor y no cuentan con validación independiente; además, el model-index y la model card se contradicen sobre si el resultado está verificado.
- Riesgo de alucinación: como todo modelo de 1,5 B, es propenso a generar código sintácticamente plausible pero semánticamente incorrecto, especialmente en tareas de razonamiento largo.
- Contexto e idiomas limitados: solo inglés y árabe; la longitud de contexto no está documentada en la información disponible.
- Afirmaciones técnicas sin respaldo: componentes como "RootAttention", "Ishtiqaq-Attention" o la tokenización "BPE-Free" no están descritos con detalle ni validados externamente.
- Model card contaminada: incluye secciones promocionales sobre un hub MCP/A2A ajeno al modelo, lo que dificulta distinguir las capacidades reales del checkpoint.
- Adopción mínima: 145 descargas y 0 "likes" indican ausencia de validación por parte de la comunidad.
- Sin garantías para producción: no se documentan pruebas de robustez, sesgos ni comportamiento en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/ayncoding-qwen2.5-coder-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Guía A2A citada en la model card: https://wyresup.com/a2a
- Space A2A en Hugging Face: https://huggingface.co/spaces/enver/vpn-free-e2ee-a2a-mcp-hub
- Hub de agentes: https://wyresup.com/agents
- Agent card: https://wyresup.com/.well-known/agent-card.json
- Benchmark de ahorro de tokens: https://wyresup.com/token-savings
- Space de guardrails: https://huggingface.co/spaces/enver/mcp-token-saver-guardrails
- OpenAPI: https://wyresup.com/openapi.json
- Repositorio GitHub citado: https://github.com/ihyatafsir/wyrenet-mcp
