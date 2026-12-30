# 9x25dillon/kgirl

## Resumen

kgirl no es un modelo de pesos publicado, sino una plataforma local-first de codificación autónoma, consolidación de memoria, evolución de modelos y verificación matemática desarrollada por el usuario 9x25dillon en el marco del proyecto kgirl (2026). El repositorio de Hugging Face ocupa 0,0 GB y no contiene artefactos de modelo descargables: la model card describe un sistema de doble mente («dual-mind») que acopla dos componentes en un único equipo de sobremesa (RTX 2080 SUPER de 8 GB, i9-9900K, 62 GB de RAM) sin dependencias obligatorias de la nube.

La Mente A (aprendiz en evolución) combina una línea propia de modelos causales byte-BPE denominada TA-ULS, adaptadores LoRA sobre Qwen2.5-Coder-1.5B y un especialista de malla «tauls_qwen4» de 43,7M de parámetros con hash fijado. La Mente B (arnés agéntico recursivo) dirige y valida la evolución de la Mente A mediante compuertas de evidencia emparejada (TEMPER G0-G4), un juez Qwen4-35B-A3B y promoción atómica con reversión automática.

Su relevancia actual radica en la propuesta metodológica: tratar hábitos aprendidos, rutinas de razonamiento y actualizaciones de pesos como máquinas de estado auditables, con promoción solo tras superar umbrales estadísticos predefinidos y registro encadenado por hash en SQLite. No obstante, el propio autor advierte de que las ganancias de capacidad a escala no están medidas y que el adaptador LoRA de prueba sobreajusta 15 filas verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de doble mente: modelo causal byte-BPE TA-ULS (línea propia) + adaptadores LoRA sobre Qwen2.5-Coder-1.5B + malla especialista tauls_qwen4 de 43,7M; arnés agéntico con juez Qwen4-35B-A3B |
| Parametros totales | No disponible (repositorio de 0,0 GB sin pesos publicados; componentes citados: 43,7M en la malla, 1,5B de Qwen2.5-Coder en la base LoRA, 35B-A3B en el juez) |
| Parametros activos | No disponible (el juez Qwen4-35B-A3B es MoE; número de activos no desglosado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización por matriz dentro del ciclo de evolución; peso del juez aprox. 7227 MB en perfil Vulkan; LoRA en fp32 para entrenamiento (fp16 en Turing produce NaN). Formatos concretos no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (código: MIT). Bases: Qwen2.5-Coder-1.5B (Apache-2.0) y Qwen4-35B-A3B (licencia upstream) |
| Formato de pesos | No disponible (se mencionan adaptadores GGUF para el coder y pesos cargados por Ollama; sin artefactos en el repo) |

## Arquitectura y entrenamiento

La plataforma se organiza en dos mentes supervisadas. La Mente A es la aprendiz: parte de una línea TA-ULS propia con tokenización byte-BPE, un ciclo `session_evolve` (SFT, destilación HoloMemory, morfología de capacidad, cuantización por matriz, promoción atómica y servicio en caliente), adaptadores LoRA sobre Qwen2.5-Coder-1.5B y la malla `tauls_qwen4` (v1-mesh-s, 43,7M parámetros con hash fijado). La Mente B es el arnés agéntico: incluye módulos Mind, Jev, intuición y HELIX, con piloto automático supervisado que evalúa evidencia emparejada TEMPER G0–G4, pantalla anti-fugas por contención de shingles, conjunción de promoción fail-closed y reversión atómica automática.

El entrenamiento sigue un ciclo cerrado con compuertas monótonas: destilación con aceptar-o-restaurar, validación de morfología en mitad B y cota de NLL tras cuantizar, seguidas de compuertas externas de evidencia emparejada. Los LoRA se configuran con rango 16, alfa 32, en las últimas 6 bloques de proyecciones q/v/o/gate/down, AdamW con tasa 2e-4 y decaimiento coseno, cálculo en fp32 puro (los pesos cargados en fp16 desbordan a NaN en Turing, verificado por sonda), checkpoints atómicos cada 25 pasos y SHA-256 de la base fijado antes y después. Los datos provienen de exportaciones SFT del arnés verificado, soluciones de ejercicios revaloradas por el juez y el corpus de código del propio proyecto. La evaluación usa TEMPER G0 (poder de ítem), G1 (margen de validez), G2 (mejora exacta de McNemar), G3 (no regresión por familia) y G4 (presupuesto de decisiones en sombra) más el veredicto del juez Qwen4-35B. La aleatoriedad de los módulos nuevos usa un generador logístico determinista (ChaosRNG, mapa logístico con r = 4 conjugado en arcoseno), con excepción documentada en `kgirl.life.triage` y en los fixtures de `data_analyzer`.

## Capacidades

- Codificación autónoma local con edición de espacios de trabajo: cada cambio pasa por ocultación de secretos, coordinación de propiedad de ficheros, comprobación de riesgo AST y diario de deshacer en SQLite.
- Aprendizaje continuo a partir de sesiones verificadas: SFT, destilación de memoria y adaptación LoRA con promoción condicionada a evidencia.
- Consolidación de memoria (HoloMemory) y morfología de capacidad del modelo propietario TA-ULS.
- Arnés agéntico recursivo con piloto automático supervisado y rutinas de intuición System-1 aprendidas.
- Evaluación estadística integrada: pruebas de McNemar emparejadas, márgenes de validez y presupuesto de decisiones en sombra.
- Razonamiento matemático con verificación científica declarada como objetivo de la plataforma; la aplicación formal de invariantes Dafny/SMT (ECSE) está marcada como trabajo futuro.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evolución controlada de modelos locales: el ciclo `session_evolve` y las compuertas TEMPER permiten entrenar y promover adaptadores en un equipo con GPU de 8 GB, revirtiendo automáticamente cualquier candidato que no supere el umbral (por ejemplo, el ciclo registrado rechazó por NLL 1,7682 frente a 1,7660 con ítems insuficientes).
- Auditoría reproducible de decisiones: el libro encadenado por hash (MatrixDB) registra cada promoción y reversión, adecuado para entornos donde se exige trazabilidad bit a bit de simulaciones, particiones y linajes evolutivos gracias a ChaosRNG.
- Corrección autónoma de código en remoto o sin red: la combinación de LoRA sobre Qwen2.5-Coder-1.5B y el arnés de edición con diario de deshacer permite trabajar sobre repositorios sin claves de API ni servicios en la nube.
- Evaluación por pares con juez local: el juez Qwen4-35B-A3B (30,1 tok/s y 7227 MB en el perfil Vulkan `np1_dist_15_23_39_mtp`, con respaldo en CPU) sirve para verificar soluciones y arbitrar mejoras; la prueba de humo registrada dio 3/3 correctas.
- Validación de tuberías de entrenamiento LoRA: el adaptador de humo (pérdida de 0,0011 a 0,0004 en fp32), el intercambio en caliente y el simulacro de reversión sirven como plantilla de CI para comprobar pipelines antes de escalar.
- Investigación en auto-mejora con evidencia: el diseño fail-closed con pantalla anti-fugas por contención de shingles frente al conjunto retenido TEMPER Stage-2 es un marco reutilizable para estudios de mejora continua sin contaminación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los datos de evaluación citados en la model card son internos de la plataforma: suites offline con recuento de pruebas superadas (harness 1086, dual 62, tauls 54, temper 34, fboy 20), prueba de humo del juez 3/3, ciclo emparejado rechazado por NLL y pérdida LoRA de 0,0011 a 0,0004. No se informan métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Equipo de referencia del autor: RTX 2080 SUPER (8 GB de VRAM, arquitectura Turing), Intel i9-9900K y 62 GB de RAM; funciona con GPU de consumo y respaldo en CPU.
- Juez Qwen4-35B-A3B: 7227 MB de VRAM en el perfil Vulkan `np1_dist_15_23_39_mtp`; si no cabe, hay respaldo en CPU.
- Entrenamiento LoRA: cálculo en fp32 puro obligatorio en Turing; los pesos cargados en fp16 desbordan a NaN (verificado por sonda).
- Servidor de codificación: Ollama con `qwen2.5-coder:7b` como base de volumen de código, más el adaptador GGUF cargado en `kgirl-dual coder start`.
- Despliegue: Ollama, inferencia local TA-ULS y el CLI `kgirl-dual`; no se mencionan vLLM, TGI ni llama.cpp.
- Rendimiento declarado: 30,1 tok/s para el juez en el perfil Vulkan mencionado. Latencia y throughput del resto de componentes: no disponibles.

## Comparativa con modelos similares

| Aspecto | kgirl (plataforma) | Qwen2.5-Coder-1.5B (base LoRA) | Qwen4-35B-A3B (juez) |
|---|---|---|---|
| Tipo | Sistema de doble mente + arnés agéntico | Modelo de código denso | Modelo MoE |
| Parámetros | No disponible (malla 43,7M + LoRA) | 1,5B | 35B totales (activos no disponibles) |
| Contexto | No disponible | No disponible en la ficha | No disponible en la ficha |
| Rendimiento | Sin benchmarks estándar publicados | No disponible en la ficha | No disponible en la ficha |
| Licencia | Apache-2.0 (código MIT) | Apache-2.0 | Licencia upstream |
| Disponibilidad | Repo de 0,0 GB sin pesos; código en el proyecto kgirl | Público en Hugging Face | Público en Hugging Face |

Como sistema agéntico local comparable no se dispone de referencias en la información proporcionada; indíquese «no disponible».

## Limitaciones y advertencias

- Las ganancias de capacidad a escala no están medidas: las primeras generaciones se mantienen en estado provisional hasta acumular evidencia emparejada.
- El adaptador LoRA de humo sobreajusta 15 filas verificadas y solo valida la tubería, no constituye una afirmación de capacidad.
- Los pesos del núcleo Flash-1214 de 763B están ausentes (carril en espera, HOLD).
- La aplicación formal de invariantes Dafny/SMT (ECSE) es trabajo futuro; la compuerta operativa es la conjunción fail-closed explícita.
- El repositorio no contiene artefactos de modelo (0,0 GB): no es un modelo descargable y ejecutable directamente.
- En Turing es obligatorio el cálculo fp32 para LoRA; cargar pesos en fp16 produce NaN.
- Excepción a ChaosRNG en `src/kgirl/life/__main__.py:74-78` y en los fixtures de `data_analyzer`, que usan `np.random`.
- Licencia: Apache-2.0 para el modelo y MIT para el código; las bases Qwen2.5-Coder-1.5B y Qwen4-35B-A3B conservan sus licencias upstream, a revisar antes de uso comercial del juez.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/9x25dillon/kgirl
- Ollama: https://ollama.com
- Python: https://www.python.org/
- Línea base Qwen2.5-Coder-1.5B (Apache-2.0): no disponible (referenciada en la model card)
- Documentación interna citada en la model card, sin enlaces: `ARCHITECTURE.md`, `docs/dual/README.md`, `docs/evolve/README.md`, `HANDOFF.md`, `CHANGELOG.md`
