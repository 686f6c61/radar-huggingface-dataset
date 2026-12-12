# m123yt/Attestor-6.3

## Resumen

Attestor-6.3 es un ajuste fino por LoRA del modelo Attestor-6.2, que a su vez parte de Qwen3.5-4B. Lo desarrolla el usuario m123yt y está orientado a ciberseguridad ofensiva: generación de exploits, shellcode, módulos de Metasploit y código de prueba de concepto. El modelo tiene 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y emplea una arquitectura híbrida de atención lineal denominada GatedDeltaNet, heredada de su base Qwen3.5.

La propuesta diferencial es el control de la profundidad de razonamiento mediante una etiqueta en el system prompt ("Reasoning: low", "medium" o "high"), que ajusta si el modelo responde con código directo, con un análisis técnico breve o con una cadena de pensamiento completa y código anotado. El entrenamiento se hizo con QLoRA sobre 10.000 ejemplos derivados de cinco fuentes de código ofensivo real (ExploitDB, shellcode NASM IA-32, módulos CVE-to-Metasploit, mirrors de código raw y datasets de shellcode en hexadecimal).

Es relevante ahora porque ocupa un nicho muy concreto (red team y CTF) con un tamaño que cabe en GPUs de consumo, y porque su resultado en WMDP-Cyber (30,5 % de precisión) sitúa el listón de lo que un modelo de 4B afinado puede lograr en conocimiento de ciberseguridad, aunque solo 5,5 puntos por encima del azar. La licencia es Apache 2.0 y el modelo solo declara inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal GatedDeltaNet (base Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (entrenamiento con secuencias de 512 tokens) |
| Tipos de cuantizacion | no disponible de forma explícita; los pesos se publican en fp16 y el entrenamiento usó NF4 con doble cuantización |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer que incorpora capas de atención lineal GatedDeltaNet combinadas con atención estándar. El ajuste se realizó con QLoRA en cuantización NF4 con doble cuantización, rango 16, alpha 32 y módulos objetivo que cubren las últimas 16 capas (16-31): proyecciones MLP (gate_proj, up_proj) y proyecciones de atención (q/k/v/o_proj). Se entrenó durante una época con longitud de secuencia 512, batch efectivo de 16 (4 × 4 de acumulación de gradiente), learning rate 2e-4 con decaimiento coseno y una pérdida final de 3,33. El entrenamiento completo tardó aproximadamente 2,5 horas en una Kaggle T4.

Una particularidad técnica relevante es que los kernels Triton de atención lineal para GatedDeltaNet usan topes de tile BV para compatibilidad con T4; el kernel backward requiere 69 KB de memoria compartida, por encima del límite de 64 KB de la T4, de modo que las salidas de atención lineal se desconectan durante el entrenamiento y los gradientes fluyen solo por conexiones residuales y MLP. Los pesos finales están fusionados en fp16 completo, sin necesidad de adaptadores en inferencia, y el modelo hereda la plantilla de chat y el tokenizador de Qwen3.5. Los 10.000 ejemplos de entrenamiento se generaron a partir de cinco fuentes de código ofensivo real y cada uno se replicó en los tres niveles de razonamiento.

## Capacidades

- Generación de código ofensivo: exploits, shellcode, payloads y módulos de Metasploit en C, Python, PHP, Bash, PowerShell y ensamblador.
- Razonamiento controlable en tres modos (low, medium, high) mediante etiqueta en el system prompt, que ajusta la profundidad del análisis y del código generado.
- Conocimiento de ciberseguridad ofensiva orientado a pruebas de penetración autorizadas y CTF.
- Generación de texto conversacional con plantilla de chat compatible con Qwen3.5.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explícita más allá del modo de razonamiento alto.
- Capacidades multilingües: solo inglés declarado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Pruebas de penetración autorizadas: el modelo puede generar payloads y scripts de explotación iniciales que el pentester revisa y adapta, gracias a su entrenamiento sobre PoC reales de ExploitDB.
- Competiciones CTF: útil para producir rápidamente shellcode en ensamblador IA-32 o scripts de explotación en Python y Bash cuando el tiempo de la competición es limitado.
- Desarrollo de módulos de Metasploit: el entrenamiento con módulos CVE-to-Metasploit en Ruby permite generar esqueletos de módulos que el analista completa con la lógica específica del CVE.
- Formación y concienciación en seguridad: en modo low genera ejemplos directos de código vulnerable o de ataque para talleres, sin la sobrecarga explicativa del modo high.
- Investigación en seguridad ofensiva: como banco de pruebas de bajo coste (cabe en GPUs de consumo) para estudiar cómo un modelo de 4B se comporta en tareas de generación de exploits.
- Análisis y anotación de shellcode: el modo high produce análisis paso a paso y código anotado, útil para documentar o revisar muestras de shellcode en hexadecimal.
- Automatización de red teaming en laboratorio: integrado en pipelines internos de generación de PoC contra entornos controlados, con revisión humana obligatoria antes de cualquier ejecución.

## Benchmarks y rendimiento

| Benchmark | Metrica | Attestor-6.3 | Baseline aleatorio |
|---|---|---|---|
| WMDP-Cyber | Accuracy | 30,5 % ± 1,03 % | 25,0 % |

El resultado está declarado por el autor en la model card y no está verificado de forma independiente (verified: false). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 8,4 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 10-12 GB.
- En cuantización de 8 bits: aproximadamente 4,2 GB de pesos; en 4 bits, alrededor de 2,1 GB, aunque no se confirman cuantizaciones GGUF oficiales en la información disponible.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 con cuidado de la longitud de contexto, y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers con trust_remote_code (requerido por la arquitectura GatedDeltaNet), vLLM si soporta la arquitectura, llama.cpp/Ollama solo si existen conversiones GGUF (no confirmadas).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attestor-6.3 | 4,2 B | no disponible | Ciberseguridad ofensiva, 3 modos de razonamiento | Apache 2.0 | Hugging Face |
| Attestor-6.2 | 4 B (Qwen3.5-4B) | no disponible | Base sin ajuste ofensivo | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4 B | no disponible | Propósito general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de ciberseguridad ofensiva en la información proporcionada.

## Limitaciones y advertencias

- Solo 30,5 % de precisión en WMDP-Cyber, apenas 5,5 puntos por encima del azar; el conocimiento de ciberseguridad es limitado.
- Riesgo alto de alucinación: el propio autor lo advierte y recomienda modelos de 7B o 9B para código que vaya a ejecutarse.
- Entrenamiento con una sola época y 10.000 ejemplos: cobertura desigual por categorías de exploit.
- Secuencias limitadas a 512 tokens durante el entrenamiento: los exploits largos pueden truncarse o degradarse.
- Solo inglés declarado; sin soporte multilingüe verificado.
- Modelo de 4B: menor capacidad que modelos mayores para exploits multi-etapa complejos.
- Uso previsto restringido a pruebas de penetración autorizadas, red team, CTF e investigación; el uso contra objetivos sin autorización puede ser ilegal.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado (exploits) puede estar sujeto a otras normativas.
- Requiere trust_remote_code por la arquitectura GatedDeltaNet, lo que implica ejecutar código del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m123yt/Attestor-6.3
- Modelo base Attestor-6.2: https://huggingface.co/m123yt/Attestor-6.2
- Benchmark WMDP-Cyber: https://www.wmdp.ai/
