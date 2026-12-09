# m123yt/Attestor-6.3

## Resumen

Attestor 6.3 es un ajuste fino mediante LoRA de Qwen3.5-4B, un modelo de lenguaje de 4.205.751.296 parámetros orientado a ciberseguridad ofensiva. Lo desarrolla el usuario m123yt y se publica bajo licencia Apache 2.0. Su propuesta diferencial es incorporar tres modos de razonamiento (low, medium, high) controlables mediante una etiqueta en el system prompt, una capacidad poco habitual en modelos por debajo de los 9.000 millones de parámetros.

El modelo parte de Attestor 6.2 (a su vez Qwen3.5-4B) y se entrena con QLoRA sobre código ofensivo real procedente de ExploitDB, shellcode NASM IA-32, módulos de Metasploit mapeados a CVE y datasets de shellcode en hexadecimal. La arquitectura subyacente es un transformer híbrido con capas de atención lineal GatedDeltaNet, lo que reduce el coste computacional del contexto largo respecto a la atención cuadrática clásica.

Es relevante para equipos de red team y research que necesitan un modelo pequeño, desplegable en hardware modesto (se entrenó en una Kaggle T4), capaz de generar payloads, módulos de explotación y shellcode con un nivel de detalle ajustable según la tarea. No obstante, el autor reporta cero descargas y cero likes en el momento de la ficha, y el ajuste es de una sola época sobre 10.000 ejemplos, lo que limita su madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal GatedDeltaNet (Qwen3.5) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (entrenamiento con secuencias de 512 tokens) |
| Tipos de cuantizacion | QLoRA NF4 con doble cuantización durante el entrenamiento; pesos finales en fp16. No se documentan otras cuantizaciones publicadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16, pesos fusionados sin adaptadores) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer que combina capas de atención estándar con capas de atención lineal GatedDeltaNet. Según las notas técnicas del autor, las capas de atención lineal emplean kernels Triton en forward con límites de tile BV para compatibilidad con T4; el kernel backward requiere 69 KB de memoria compartida, por encima del límite de 64 KB de la T4, de modo que las salidas de atención lineal se desconectan del grafo durante el entrenamiento y los gradientes fluyen únicamente por las conexiones residuales y el MLP. Esta decisión condiciona el ajuste: solo se actualizan parcialmente las capas de atención.

El ajuste se realizó con QLoRA (NF4, doble cuantización), rango 16, alpha 32, sobre las capas 16-31 (último 50 % de la red) y los módulos MLP (gate_proj, up_proj) más las proyecciones de atención estándar (q/k/v/o_proj). Se usaron 10.000 ejemplos durante una época, con longitud de secuencia 512, batch efectivo de 16 (4 × 4 de acumulación de gradiente), learning rate 2e-4 con decaimiento coseno y una pérdida final de 3,33. El entrenamiento duró aproximadamente 2,5 horas en una Kaggle T4. Los datos provienen de cinco fuentes: PoC de ExploitDB, shellcode NASM IA-32, módulos de Metasploit mapeados a CVE, mirrors de código crudo de ExploitDB (C, Python, PHP, Bash, PowerShell) y datasets de shellcode hexadecimal con mapeo a CVE. Cada ejemplo se generó en los tres niveles de razonamiento.

## Capacidades

- Generación de texto técnico especializado en seguridad ofensiva: payloads, exploits, shellcode y módulos de Metasploit.
- Tres modos de razonamiento controlables por system prompt: low (respuesta directa con código), medium (análisis técnico breve y código) y high (cadena de pensamiento completa, código anotado y notas operativas).
- Generación de código en múltiples lenguajes relevantes para explotación: Python, C, Ruby (Metasploit), Bash, PowerShell y ensamblador x86 (NASM).
- Conversación multi-turno mediante la plantilla de chat y el tokenizador heredados de Qwen3.5.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Pruebas de penetración autorizadas: el modelo genera payloads y módulos de explotación a partir de una descripción de la vulnerabilidad, con el modo high para obtener análisis paso a paso y notas operativas antes de ejecutar nada.
- Competiciones CTF: generación rápida de scripts de explotación en Python o C para retos de pwn y web, usando el modo low para obtener código funcional sin explicaciones y ahorrar tiempo.
- Desarrollo de módulos de Metasploit: el entrenamiento con módulos Ruby mapeados a CVE permite redactar esqueletos de módulos a partir de un identificador CVE y una descripción técnica.
- Investigación de shellcode: generación de shellcode x86 en ensamblador NASM y su representación hexadecimal, útil para laboratorios de análisis de malware y desarrollo de pruebas de concepto.
- Formación en seguridad ofensiva: en modo high el modelo produce explicaciones anotadas que sirven como material didáctico en cursos de red team, siempre en entornos controlados.
- Automatización de informes de red team: a partir de una lista de hallazgos, el modelo puede redactar descripciones técnicas y recomendaciones de mitigación en inglés.
- Prototipado rápido en laboratorio: al ser un modelo de 4,2 B en fp16 (unos 8,4 GB), se puede desplegar en una GPU de consumo para iterar sobre ideas de explotación sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 10-12 GB.
- Cuantización a 8 bits: alrededor de 4,5 GB de pesos, viable en GPUs de 8 GB.
- Cuantización a 4 bits: alrededor de 2,5 GB de pesos, viable en GPUs de 6-8 GB.
- GPU recomendadas: A100 o H100 para producción con concurrencia; RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090 (24 GB) equivalente; RTX 4070 Ti o 4080 (12-16 GB) para fp16 ajustado o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB (8 bits), RTX 4060 Ti 16 GB (fp16) y GPUs de 8 GB con cuantización 4 bits.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por la arquitectura GatedDeltaNet), vLLM si soporta la arquitectura Qwen3.5 con kernels Triton, llama.cpp u Ollama solo si existe conversión GGUF publicada (no documentada). TGI no está confirmado para esta arquitectura.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (2,5 horas en T4), no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attestor 6.3 | 4,2 B | No disponible | Ciberseguridad ofensiva, 3 modos de razonamiento | Apache 2.0 | Hugging Face, 0 descargas |
| Attestor 6.2 (base) | 4,2 B | No disponible | Modelo base Qwen3.5-4B sin ajuste ofensivo | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (upstream) | 4,2 B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Modelos generalistas de 7-8 B (p. ej. Llama 3.1 8B) | 8 B | 128 K en Llama 3.1 | Uso general, no especializado en seguridad | Licencia comunitaria | Amplia |

No se dispone de benchmarks comparativos publicados para Attestor 6.3 frente a estas alternativas. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de 4,2 B: el propio autor advierte menor capacidad que modelos mayores para exploits multi-etapa complejos.
- Entrenado solo con exploits públicos: probable falta de cobertura de técnicas zero-day.
- Una sola época de entrenamiento: algunas categorías de exploit pueden tener cobertura limitada y el riesgo de sobreajuste o infraajuste es real.
- Secuencias limitadas a 512 tokens durante el entrenamiento: los exploits largos pueden truncarse o degradarse.
- Solo inglés: no hay soporte documentado de castellano ni otros idiomas.
- Riesgo de alucinación: puede generar código de exploit plausible pero incorrecto o no funcional; requiere validación manual en laboratorio.
- Uso dual: la licencia Apache 2.0 permite uso comercial, pero el modelo está diseñado para seguridad ofensiva; su uso contra sistemas sin autorización explícita puede ser ilegal en muchas jurisdicciones.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar antes de desplegar en producción.
- El ajuste desconecta las capas de atención lineal del grafo de gradientes, lo que puede limitar la calidad del ajuste en tareas que dependan de atención de largo alcance.
- Sin descargas ni validación comunitaria: no hay evidencia externa de calidad ni de robustez.
- No se documentan sesgos específicos, pero al entrenarse solo con datos de explotación pública puede reproducir patrones y técnicas obsoletas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m123yt/Attestor-6.3
- Modelo base Attestor 6.2: https://huggingface.co/m123yt/Attestor-6.2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
