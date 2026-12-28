# Blackfrost-AI/CYBER-FROST-3.8-122726

## Resumen
CYBER-FROST-3.8-122726 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Blackfrost-AI como ajuste fino del modelo base Qwen/Qwen3.8-Flash-Next. La arquitectura es Qwen4ExpForConditionalGeneration, con 48 capas (36 de atención lineal y 12 de atención completa), 512 expertos enrutados con top-10 activos más un experto compartido, y tablas PLE descargadas a CPU. El checkpoint tiene aproximadamente 180.000 millones de parámetros y se distribuye en BF16 nativo en 131 shards de SafeTensors, con una longitud de contexto nativa de 262.144 tokens.

El modelo está especializado en seguridad informática y trabajos técnicos de frontera: análisis de binarios, ingeniería inversa, investigación de vulnerabilidades, validación de exploits, respuesta a incidentes y uso de herramientas estructurado, siempre orientado a workflows autorizados. Blackfrost-AI lo presenta como el sucesor directo de su release NVFP4-V2 y como el modelo que alimenta la API Cyber-Frost-3.8 en precisión BF16.

Su relevancia actual radica en que ofrece capacidades de razonamiento de seguridad y análisis binario de alto rendimiento, incluida decodificación especulativa mediante una capa MTP nativa y un codificador de visión multimodal intacto, todo sobre una base Qwen de última generación con contexto de 256K tokens.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration; MoE con 48 capas (36 de atención lineal, 12 de atención completa), 512 expertos enrutados (top-10 activos) más 1 experto compartido, PLE descargado a CPU |
| Parametros totales | 179.999.981.459 (aprox. 180B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (presupuesto máximo de salida: 65.536 tokens) |
| Tipos de cuantizacion | BF16 nativo; no se indican otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | SafeTensors (131 shards, 335,30 GiB) |

## Arquitectura y entrenamiento
El modelo se basa en Qwen/Qwen3.8-Flash-Next y conserva su estructura MoE: 48 capas en total, de las cuales 36 utilizan atención lineal y 12 atención completa, con 512 expertos enrutados por capa (top-10 activos) más un experto compartido y tablas de embeddings posicionales (PLE) descargadas a CPU. También preserva una torre de visión multimodal nativa con 333 tensores y una capa MTP de decodificación especulativa con 31 tensores (esquema EAGLE 3/1/4). Los pesos se distribuyen en precisión BF16 completa.

El post-entrenamiento consta de dos etapas. En la primera se realizó adaptación supervisada en dominio de seguridad en BF16, cubriendo razonamiento ofensivo, defensivo y purple-team, respuesta a incidentes, análisis de binarios, validación de exploits, ingeniería de detección, triaje de malware y uso estructurado de herramientas. La segunda etapa consistió en aprendizaje por refuerzo on-policy multi-dominio con un currículo equilibrado de cuatro pilares al 25% cada uno: ingeniería inversa (análisis de binarios con optimizaciones -O2 y -O3, recuperación de flujo de control, criptografía y protocolos personalizados), ciberseguridad y reparación de vulnerabilidades (análisis de vulnerabilidades en C/C++ reales de 53 proyectos de código abierto, más seguridad web y de APIs), ingeniería de software y programación competitiva (corrección de bugs multifichero en Python con verificación de tests, problemas algorítmicos de nivel Codeforces 1800-2600) y STEM de frontera (matemáticas de nivel DAPO-Math-17k y razonamiento científico de WebInstruct). El entrenamiento se detuvo dentro de la primera época (600 prompts únicos, sin repetición), y se aplicó un firewall de contaminación con 0 solapamientos de shingles de 12 palabras sobre 3.478 prompts de evaluación congelados.

## Capacidades
- Generación de texto y razonamiento de alto nivel en dominios STEM, matemáticas y programación competitiva.
- Capacidades de ciberseguridad: razonamiento ofensivo (red-team), defensivo (blue-team) y purple-team, respuesta a incidentes y triaje de malware.
- Ingeniería inversa: análisis de binarios eliminados y optimizados con -O2 y -O3, recuperación de flujo de control, reconstrucción de lógica ofuscada y descompilación razonada.
- Investigación de vulnerabilidades: análisis de vulnerabilidades en C/C++, verificación de causas raíz, razonamiento sobre parches y seguridad de aplicaciones web y de API.
- Uso de herramientas y function calling estructurado, orientado a agentes LLM con razonamiento multi-paso.
- Capacidades multimodales de visión (entrada de texto e imagen) mediante torre de visión nativa.
- Modo de razonamiento (thinking) mencionado en los ajustes de evaluación del model card.
- Decodificación especulativa con capa MTP nativa para acelerar la inferencia.
- Ingeniería de software: corrección de bugs multifichero en Python con verificación automática de tests.
- Idiomas adicionales: no disponible.

## Casos de uso
- Atención a analistas de seguridad: el modelo puede gestionar conversaciones multi-turno con un contexto de 262.144 tokens, suficiente para incorporar informes de incidentes, volcados de trazas y registros extensos en una misma sesión de análisis.
- Asistencia en ingeniería inversa de binarios: el modelo analiza binarios eliminados o compilados con -O2/-O3, reconstruye flujos de control y razona sobre lógica ofuscada, lo que acelera el triaje de muestras en laboratorios de análisis.
- Triaje y respuesta a incidentes: con su entrenamiento en defensa y respuesta, puede correlacionar indicadores, generar hipótesis de causa raíz y proponer pasos de contención en pipelines de operaciones de seguridad.
- Ingeniería de detección y reparación de vulnerabilidades: el modelo ha sido entrenado sobre 53 proyectos C/C++ reales y seguridad de APIs, por lo que resulta adecuado para revisar causas raíz y proponer parches verificables.
- Automatización de pipelines de revisión de código: soporta uso de herramientas y agentes multi-paso, lo que permite integrarlo en CI/CD para corregir bugs multifichero en Python con verificación de tests.
- Validación de exploits en entornos autorizados: su calibración para workflows legítimos de seguridad reduce refusals falsos en pruebas de penetración y programas de bug bounty con autorización expresa.
- Razonamiento algorítmico y asistencia técnica de frontera: su entrenamiento competitivo (Codeforces 1800-2600) y STEM le permiten resolver problemas complejos de optimización y matemáticas aplicadas.
- Análisis multimodal de capturas y diagramas: la torre de visión conserva su capacidad nativa para interpretar imágenes junto con texto, útil en documentación técnica o revisión de interfaces de aplicaciones.

## Benchmarks y rendimiento
El model card menciona una comparativa en curso frente a la API original NVFP4-V2 y la línea base BF16 pre-RL bajo ajustes coincidentes (temperature=1.0, top_p=0.95, top_k=20, thinking activado y juicio ciego doble en sondas de rechazo y operacionales). Sin embargo, en la información disponible no se han publicado los valores numéricos completos de esa tabla.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El checkpoint completo en BF16 ocupa 335,30 GiB en disco (repo de 360 GB), por lo que la inferencia en BF16 requiere múltiples GPU de alta capacidad de memoria, como H100 80 GB en configuración de 4 a 8 unidades, o A100 80 GB en número similar.
- No cabe en GPU de consumo en BF16; las tarjetas como RTX 4090 (24 GB) no podrían alojar los pesos completos sin cuantización agresiva, y no se documentan formatos cuantizados alternativos.
- Opciones de despliegue: la librería es transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- La arquitectura MoE con top-10 activos y PLE descargado a CPU reduce el coste de activación frente a un modelo denso equivalente, aunque no se publican cifras de latencia o throughput.
- La decodificación especulativa con una capa MTP nativa está diseñada para mejorar la velocidad de generación en comparación con la decodificación autoregresiva estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CYBER-FROST-3.8-122726 | ~180B (MoE) | 262.144 tokens | BF16 | Qwen Community License 1.0 | Hugging Face, API Blackfrost |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | Qwen Community License | Hugging Face |
| Cyber-Frost-3.8 NVFP4-V2 (release anterior) | no disponible | no disponible | NVFP4 | no disponible | API Blackfrost (modelo original) |

No se dispone de datos suficientes para comparar rendimiento numérico frente a modelos alternativos de la misma categoría.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: el modelo está orientado a dominios técnicos de seguridad, donde las afirmaciones sobre vulnerabilidades o exploits deben validarse empíricamente antes de tomar decisiones.
- La información sobre idiomas no está publicada, por lo que no se garantiza cobertura multilingüe fuera del inglés.
- La licencia Qwen Community License 1.0 impone restricciones para uso comercial; conviene revisar sus cláusulas antes de desplegarlo en producción.
- Aunque el modelo está calibrado para minimizar rechazos en flujos de seguridad autorizados, las aplicaciones de seguridad ofensiva requieren autorización explícita y cumplimiento legal.
- Los detalles internos de ajuste de comportamiento y entornos propietarios no se distribuyen, lo que limita la reproducibilidad completa del post-entrenamiento.
- El tamaño del checkpoint (335 GiB en BF16) exige infraestructura de múltiples GPU, lo que restringe su uso a entornos con recursos significativos.
- No se documentan formatos cuantizados (GGUF, AWQ, GPTQ) que faciliten el despliegue en hardware de consumo.

## Enlaces
- Hugging Face: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-122726
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: LICENSE (incluida en el repositorio del modelo)
