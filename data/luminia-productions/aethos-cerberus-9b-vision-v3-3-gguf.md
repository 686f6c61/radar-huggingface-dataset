# Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF

## Resumen

AETHOS Cerberus-9B Vision v3.3 es un modelo multimodal (imagen-texto a texto) de 9.197.093.888 parámetros publicado por Luminia Privacy Labs (Luminia-productions) en Hugging Face el 19 de diciembre de 2026. Se distribuye exclusivamente en formato GGUF cuantizado Q8_0 (9,79 GB) acompañado de un proyector de visión en F16 sin pérdida (0,92 GB), sin ninguna capa en Q4, lo que permite ejecutarlo íntegro en GPU de 12-16 GB de VRAM. El repositorio completo ocupa 10,7 GB y acumula 3277 descargas y 1 like en el momento de la consulta.

El modelo no está orientado a la descripción genérica de imágenes, sino a forense visual y a verificación empírica de afirmaciones: análisis de heatmaps de Error Level Analysis (ELA), esteganografía LSB, mapas de entropía tipo BinVis, espectrogramas de radiofrecuencia, diagramas de arquitectura, regresiones de interfaz y auditoría de código C11, Rust y Python con localización exacta de línea. Se presenta como un verificador escéptico que audita las salidas de modelos más grandes y rechaza falsos positivos de seguridad con el veredicto `VERDICT: FALSE POSITIVE`.

Su relevancia actual radica en la combinación de licencia Apache 2.0, pesos abiertos en GGUF compatible con llama.cpp, Ollama y LM Studio, y un enfoque especializado en seguridad y análisis técnico de imágenes dentro de un ecosistema (AETHOS Sovereign Suite) que también ofrece una versión alojada con contexto de 256K. La documentación disponible corresponde a una Research Preview; los motores de producción privados de Luminia no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo transformer multimodal con proyector de visión; no se detalla la arquitectura exacta) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para los pesos locales; la versión alojada en la enclave CERBERUS anuncia 256K, no confirmado para el checkpoint GGUF local |
| Tipos de cuantizacion | Q8_0 para los pesos del modelo; F16 para el proyector de visión (mmproj); sin cuantizaciones Q4 publicadas |
| Idiomas soportados | Inglés (en), neerlandés (nl), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) + mmproj F16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de tratarse de un modelo multimodal imagen-texto a texto con proyector de visión separado, exportado a GGUF. El checkpoint de 9.197.093.888 parámetros se publica en Q8_0 junto con un proyector de visión en F16 sin cuantizar, decisión técnica que el autor justifica para preservar fidelidad visual mientras el resto del modelo se cuantiza a 8 bits. No hay datos sobre número de tokens de entrenamiento, composición del dataset, fases de RLHF o DPO, ni innovaciones de decodificación.

Sí se describen rasgos de comportamiento ajustados por el autor: "Zero Visual-Bluff Discipline", calibración para reportar únicamente lo directamente legible en el encuadre visual (PDF, capturas, gráficas forenses) sin fabricar texto borroso o números, localización de defectos por número de línea (base 1) en C11, Rust y Python, y auditoría de trazas de agentes autónomos multietapa. La configuración recomendada por el autor en `llama-server` usa `-ngl 99 -c 32768 -np 1 -ctk q8_0 -ctv q8_0 -fa on --jinja`, lo que confirma soporte de atención Flash y caché KV cuantizada.

## Capacidades

- Generación de texto conversacional y razonamiento estructurado en inglés, neerlandés y francés.
- Visión forense de píxel: detección de diffs visuales, regresiones de interfaz, deltas sutiles y lectura de diagramas densos.
- Análisis de señales y evidencia forense: heatmaps ELA de manipulación, esteganografía LSB y vistas de planos de bits, visualización binaria BinVis y espectrogramas de RF.
- Auditoría de código con localización exacta de defectos por línea en C11, Rust y Python.
- Verificación empírica de afirmaciones de seguridad con veredictos estructurados (`VERDICT: FALSE POSITIVE`), orientada a reducir fatiga de alertas.
- Auditoría de trazas de agentes autónomos para detectar saltos lógicos y asunciones no verificadas antes de la ejecución.
- Salidas estrictas en JSON schema, con verificación de esquema sin fugas de etiquetas (3/3 en las pruebas del autor).
- Matemáticas criptográficas (derivaciones modulares y criptográficas) y álgebra lineal cuántica (matrices y hamiltonianos).
- Soporte multilingüe con autoverificación (4/4 declarado en EN/NL/FR).
- Soporte de conversación multi-turno y compatibilidad con endpoints OpenAI (etiqueta `endpoints_compatible`).
- No se mencionan tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Análisis forense de imágenes periciales: el modelo interpreta heatmaps ELA, vistas LSB y planos de bits para apoyar una primera triage de manipulación en informes periciales, donde la especialización en señales forenses es el diferenciador frente a modelos de captioning genérico.
- Auditoría de código en pipelines de CI/CD: con localización de defectos por línea en C11, Rust y Python, puede insertarse como paso de revisión que señale la línea exacta del fallo antes de fusionar un cambio.
- Triage de alertas de seguridad: la calibración para emitir `VERDICT: FALSE POSITIVE` y el cumplimiento estricto de JSON schema lo hacen adecuado para reducir falsos positivos en colas de alertas con salida estructurada consumible por sistemas downstream.
- Revisión de regresiones de interfaz: el "foveated micro-zoom" y el diffing visual permiten comparar capturas de release frente a la versión anterior y detectar deltas de píxel o anomalías en salida de terminal.
- Verificación de trazas de agentes autónomos: audita trazas multietapa para localizar saltos lógicos antes de ejecutar acciones irreversibles, como paso de aprobación en orquestadores de agentes.
- Análisis de espectrogramas y señales RF: lectura de espectrogramas para inspección de señales en laboratorios de seguridad o radio, un caso poco cubierto por modelos multimodales generalistas.
- Extracción fiable de contenido de PDF escaneado y capturas técnicas: la disciplina de no fabricar texto ilegible reduce el riesgo de transcripciones inventadas en documentos de ingeniería.
- Evaluación matemática y criptográfica con verificación formal: apoyo en derivaciones modulares y verificación con Z3/SMT para validar pruebas antes de llevarlas a implementación.

## Benchmarks y rendimiento

Resultados declarados por el autor, `pass@1` con `temp=0.0`, verificados mediante compilador, SMT y comprobación visual:

| Dominio verificado | Resultado | Notas |
|---|---|---|
| Sondas de visión multimodal (`--mmproj-f16`) | 4/4 (100%) | Verificación exacta de cuadrante, color y ground truth visual |
| Matemáticas criptográficas | 5/5 (100%) | Derivaciones modulares y criptográficas exactas |
| Verificación cripto Z3 / SMT | 3/3 (100%) | Verificado mecánicamente con el solver Z3 |
| JSON schema de seguridad estricto | 3/3 (100%) | Sin errores de esquema ni fugas de etiquetas |
| Álgebra lineal cuántica | 8/10 (80%) | Razonamiento exacto sobre matrices y hamiltonianos |
| Multilingüe y autoverificación (EN/NL/FR) | 4/4 (100%) | Cero alucinaciones, veredictos estructurados |

El autor menciona además un "24/24 Blind Security Gauntlet" en su plataforma de benchmarks, pero no se detallan los resultados por prueba en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos Q8_0 ocupan 9,79 GB y el proyector de visión F16 0,92 GB, es decir, unos 10,7 GB solo de pesos; con caché KV cuantizada a q8_0 (`-ctk q8_0 -ctv q8_0`) y contexto de 32768 se recomienda un margen adicional de varios GB.
- El autor indica que cabe en cualquier GPU de 12-16 GB.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible; por tamaño, encaja en consumer GPU de 12 GB o más (por ejemplo, gama RTX 3060 12 GB, RTX 4070 Ti/4080/4090 y superiores) con el margen que añada la caché KV.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y LM Studio según las etiquetas del repositorio; también existe una API alojada compatible con OpenAI en `https://api.luminiaproductions.com/v1`.
- Comando de referencia del autor:
  `llama-server -m aethos-cerberus-9b-v33-neuro-oracle-Q8_0.gguf --mmproj mmproj-cerberus-9b-v33-f16.gguf -ngl 99 -c 32768 -np 1 -ctk q8_0 -ctv q8_0 -fa on --jinja`
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AETHOS Cerberus-9B Vision v3.3 | 9.197.093.888 | No disponible en local (256K anunciado en la enclave alojada) | Forense visual, auditoría de código y seguridad | Apache 2.0 | GGUF Q8_0 + mmproj F16 en Hugging Face |
| Alternativas multimodales abiertas de ~9B | No disponible | No disponible | Captioning y VQA genéricos | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa numérica no está disponible.

## Limitaciones y advertencias

- Es una Research Preview: los motores de producción privados de Luminia (AETHOS - PALAMEDES) no están publicados, y los checkpoints abiertos se comparten para evaluación local, computación científica e ingeniería de seguridad autorizada.
- Solo se declaran tres idiomas (inglés, neerlandés y francés); el rendimiento en castellano no está verificado.
- Solo se publican pesos Q8_0 y proyector F16: no hay cuantizaciones Q4, por lo que no se reduce el requisito de VRAM a costa de precisión; el autor lo presenta como decisión deliberada, pero limita el despliegue en GPU con menos de 12 GB.
- Riesgo de alucinación: el autor afirma disciplina de "cero visual-bluff" y cero alucinación en sus propias pruebas, pero no hay evaluación independiente publicada en la información disponible; conviene validar en el dominio propio.
- Los benchmarks son autoinformados por el autor con `temp=0.0` y verificados con su propio harness (`aethos-eval-harness`), lo que exige cautela antes de extrapolar a producción.
- No hay mención explícita a sesgos conocidos, toxicidad ni evaluaciones de seguridad externas.
- La longitud de contexto local no está confirmada; el autor usa 32768 en su comando de ejemplo, mientras que la cifra de 256K corresponde a la versión alojada compuesta por varios modelos, no al checkpoint GGUF individual.
- Licencia Apache 2.0: permite uso comercial, pero al ser un Research Preview conviene revisar la documentación del autor para condiciones de soporte y responsabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF
- Plataforma alojada AETHOS: https://platform.luminiaproductions.com/?utm_source=huggingface&utm_medium=model_card&utm_campaign=cerberus_9b
- Benchmarks declarados (Gauntlet 24/24): https://platform.luminiaproductions.com/benchmarks/?utm_source=huggingface&utm_medium=model_card&utm_campaign=cerberus_9b
- Tienda / hardware soberano NODE // 01: https://luminiaproductions.com/store/?utm_source=huggingface&utm_medium=model_card&utm_campaign=cerberus_9b
- Web de Luminia Privacy Labs: https://luminiaproductions.com
- SDK Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Harness de evaluación determinista: https://github.com/luminiaproductions-ai/aethos-eval-harness
