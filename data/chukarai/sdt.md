# ChukarAI/SDT

## Resumen

SDT (Surgical Dual-Ternary) es un método de cuantización post-entrenamiento (PTQ) desarrollado por ChukarAI para modelos de lenguaje pequeños, sin necesidad de reentrenar el modelo original. La propuesta mantiene la mayor parte de los pesos en un plano ternario de 1,58 bits y añade un segundo plano ternario de forma quirúrgica únicamente en las capas donde la sensibilidad lo exige, de modo que la inferencia prescinde de multiplicaciones (solo sumas y restas).

El repositorio documenta el progreso experimental del método sobre la familia Qwen3 (1,7B y 4B), con métricas de divergencia KL (KLD) y bits por peso totales (bpw), así como una cronología de hitos entre el 6 y el 24 de diciembre de 2026. El autor indica explícitamente que todavía no se libera ningún modelo utilizable: el umbral de KLD < 0,3 no se alcanzó en Qwen3-1,7B ni con cuantización consciente de cuantización (QAT) ligera o media, y Qwen3-4B lo cruzó en el punto ancla (0,25406) pero sin confirmación de perplejidad, benchmarks ni exportación.

Es relevante ahora porque explora una ruta de compresión extrema que mantiene la inferencia libre de multiplicaciones, orientada al despliegue en dispositivo (on-device), y porque publica también los caminos descartados con números (corrección de sesgo, modulación CAT-Q, rotaciones, KL dinámico, STE en Stage B, calibración AYOT, Hessiano de deriva, GPTAQ y Qronos one-shot). El repositorio ocupa 0,0 GB y no contiene pesos exportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo base sino un método de cuantizacion PTQ aplicado sobre modelos Qwen3 (transformer denso) |
| Parametros totales | No disponible (los experimentos se realizan sobre Qwen3-1.7B y Qwen3-4B; el repositorio no publica un modelo propio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria dual (1,58-bit en el plano principal mas segundo plano ternario quirurgico); vocabulario a 4 bits y a 6 bits; escalas logaritmicas de 8 bits; codificacion entropica |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible: el repositorio solo contiene la model card, figuras y borrador del articulo; no se incluyen pesos exportados |

## Arquitectura y entrenamiento

SDT parte de un modelo ya entrenado (en la documentacion, Qwen3-1.7B y Qwen3-4B) y lo cuantiza sin reentrenar el modelo base. Los pesos se reparten entre un plano ternario de 1,58 bits y un segundo plano ternario que se activa selectivamente en tramos sensibles, de forma que la mayor parte de los parámetros permanecen en el plano principal. La inferencia resultante sustituye las multiplicaciones por sumas y restas, lo que reduce el coste aritmético por token en hardware sin unidades matriciales aceleradas.

Sobre el método se exploran varias técnicas complementarias: entrenamiento ligero y medio de escalas y normalizaciones con conciencia de cuantización (QAT en línea de política), GPTAQ secuencial y GSQ (Greedy Sequential Quantization) sobre los 28 bloques de Qwen3-1.7B. La selección de checkpoint se hace siempre con datos reservados (held-out), y el artículo indica que la corrección del punto de operación —cobertura completa del segundo plano con vocabulario comprimido en lugar de cobertura parcial con cabeza fp16— resultó clave. En la auditoría de código y escalas se mide un ahorro de tamaño de fichero de 0,20617 bpw totales (0,10378 por codificación entrópica y 0,10238 por escalas log de 8 bits con transcodificación al cargar), aunque el coste en KLD del redondeo de escalas aún no se ha medido.

## Capacidades

- El repositorio no publica un modelo listo para uso: las capacidades que se listan son las del modelo base Qwen3 que se pretende cuantizar más que las de un artefacto descargable.
- Generación de texto, razonamiento, código y matemáticas en la medida en que lo permitan los modelos Qwen3-1.7B y Qwen3-4B (no verificadas en la versión cuantizada; faltan perplejidad y benchmarks).
- Inferencia sin multiplicaciones (solo sumas y restas) como propiedad del formato ternario dual.
- Despliegue orientado a on-device (etiqueta `on-device`), con la reducción de bpw como objetivo de diseño.
- Soporte multilingüe no confirmado: la ficha declara únicamente inglés (`en`).
- Tool calling, modo de razonamiento, visión o audio: no se documenta en la información disponible (el propio autor registra una rama de generación de imágenes como trabajo futuro).

## Casos de uso

- Inferencia en dispositivo (on-device) en móviles o equipos de borde: la propuesta reduce el peso del modelo a ~3,95 bpw totales en los puntos con vocabulario de 6 bits y elimina las multiplicaciones, lo que encaja en GPUs integradas y CPU sin acelerador matricial dedicado; aplicable cuando el modelo Qwen3 base se cuantiza en un punto de operación estable.
- Investigación sobre cuantización PTQ extrema: el repositorio sirve como referencia reproducible de qué técnicas de recuperación de calidad funcionan y cuáles no (bias correction, CAT-Q, rotaciones, KL dinámico, STE, calibración AYOT, Hessiano de deriva, GPTAQ y Qronos one-shot), útil a equipos que diseñen pipelines de compresión alternativos.
- Diseño de kernels e infraestructura de inferencia libre de multiplicaciones: el formato ternario dual permite implementar kernels que sustituyan operaciones FMA por sumas, relevante para FPGA, DSP o cores sin tensor units.
- Reproducción de métricas de compresión en modelos de 1,7B a 4B: los puntos documentados con KLD y bpw permiten a equipos de evaluación calibrar su propio modelo interno contra un punto de operación público y trazable.
- Evaluación de puntos de operación con vocabulario comprimido: el hallazgo de que un plano ternario con vocabulario de 4 o 6 bits supera en calidad/tamaño a un segundo plano parcial con cabeza fp16 es directamente transferible a cualquier esquema que cuantice con cabezales de salida grandes (tareas de generación de texto con vocabularios de decenas de miles de tokens).
- Prueba de aceleración de GSQ bloque a bloque: el procedimiento secuencial sobre 28 bloques (p. ej. 531 minutos hasta la mejor instantánea tras el bloque 18) sirve de plantilla para pipelines de calibración por bloques en entornos con presupuesto de tiempo acotado.
- Plataforma de seguimiento y auditoría de experimentos: la cronología y las figuras permiten reutilizar el esquema de registro (KLD, bpw, tiempo, control de reffit) como plantilla de cuaderno de experimentos en proyectos de compresión.

## Benchmarks y rendimiento

Los únicos datos publicados son los puntos de operación del método, medidos en KLD (divergencia KL respecto al modelo de referencia) y bpw totales:

| Punto | KLD | Total bpw |
|---|---:|---:|
| 75% segundo plano, vocabulario fp16 | 0,69633 | 5,3779 |
| 100% segundo plano, vocabulario 4 bits | 0,43345 | 3,5627 |
| 100% segundo plano, vocabulario 6 bits | 0,40526 | 3,9470 |
| Mejor punto honesto 1,7B, seleccion held-out | 0,38282 | 3,9470 |
| QAT ligero de escalas y normas, 1,7B | 0,38144 | 3,9619 |
| GPTAQ secuencial + QAT medio, 1,7B | 0,35844 | 3,9620 |
| Piloto GSQ, 4 de 28 bloques, escala limitada | 0,33130 | 3,9620 |
| GSQ secuencial completo, 28 bloques, mejor tras bloque 18 | 0,32450 | 3,9619 |
| Ancla Qwen3-4B, vocabulario 6 bits, sin entrenamiento | 0,25406 | 3,7130 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros): el autor indica que faltan perplejidad, benchmarks y confirmación de exportación. El umbral de liberación KLD < 0,3 no se alcanzó en Qwen3-1,7B; la sesión completa de GSQ obtuvo 0,32450 frente a la base de la misma sesión 0,35346 (mejora de 0,02896; fp_act 0,32062; 531 minutos).

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no contiene pesos ni scripts de despliegue; los puntos publicados (3,56 a 5,38 bpw totales) permitirian, en teoria, un 1,7B de ~0,75-1,1 GB de pesos, pero no hay medicion publicada en GPU.
- GPU recomendadas: no disponibles (no se documenta ningún entorno de ejecución).
- Cabe en GPU de consumo: no confirmado, aunque el diseño está etiquetado como on-device.
- Opciones de despliegue: no disponible; no se publican formatos (GGUF, safetensors, etc.) ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. Se menciona que la inferencia es libre de multiplicaciones (sumas y restas), pero sin cifras de rendimiento.
- Tiempo de calibración: la sesión de GSQ secuencial completa sobre 28 bloques de Qwen3-1.7B requiere 531 minutos; es un dato relevante para el presupuesto de cómputo del propio pipeline de compresión.

## Comparativa con modelos similares

No se han publicado comparativas de rendimiento (perplejidad, MMLU, HumanEval) contra otros esquemas de cuantización ternaria como BitNet, 1.58-bit ternarias o variantes de PTQ de la familia llama.cpp, por lo que no es posible construir una tabla de rendimiento homogénea.

| Aspecto | SDT (ChukarAI) | Modelo ternario nativo tipo BitNet | Cuantizacion 4/8 bits habitual (PTQ) |
|---|---|---|---|
| Tipo | Metodo PTQ sobre Qwen3 | Arquitectura entrenada de origen | Metodo PTQ generico |
| Precisión de pesos | Ternaria dual (1,58 bits + segundo plano) | Ternaria | 4 u 8 bits |
| Inferencia sin multiplicaciones | Si | Si | No |
| Estado de liberación | Sin pesos liberados; umbral KLD < 0,3 no alcanzado | Modelos publicados | Modelos publicados |
| Licencia | Apache 2.0 | Segun el proyecto | Segun el proyecto |
| Idiomas | Ingles declarado | Segun el modelo | Segun el modelo |

No disponible: comparativa cuantitativa (KLD, perplejidad, benchmarks) frente a alternativas, porque el repositorio no publica resultados de benchmarks ni perplejidad.

## Limitaciones y advertencias

- No hay modelo utilizable en el repositorio: el autor declara explícitamente que no se libera ningún modelo mientras KLD >= 0,3; los puntos de Qwen3-1.7B llegan a 0,32450 y el de Qwen3-4B (0,25406) carece de perplejidad, benchmarks y exportación confirmados.
- Brecha de calidad: la divergencia KL respecto al modelo original no está cerrada; el propio autor indica que está 0,02450 por encima del umbral en el mejor punto de 1,7B.
- Sesgos conocidos: no se reportan estudios de sesgo, toxicidad ni evaluación de seguridad; el modelo base Qwen3 hereda los suyos y la cuantización puede amplificarlos.
- Riesgo de alucinación: no medido; sin perplejidad ni benchmarks, no hay cuantificación del deterioro en tareas de generación factual.
- Idioma: la ficha declara únicamente inglés, lo que puede limitar el uso en castellano u otros idiomas.
- Contexto: no disponible; no se documenta la longitud de contexto soportada tras la cuantización.
- Licencia: Apache 2.0 permite uso comercial, pero el artefacto distribuido no es un modelo funcional, sino documentación; verificar la licencia del modelo base (Qwen3) antes de cualquier integración.
- Costes ocultos del esquema: la codificación entrópica y las escalas de 8 bits requieren transcodificación al cargar, y el coste en KLD del redondeo de escalas no se ha medido aún (0,20617 bpw de ahorro de tamaño con impacto de calidad por verificar).
- Repositorio vacío en cuanto a pesos (tamaño 0,0 GB, 0 descargas, 1 like): no dispone de pipeline ni de ejemplos de uso reproducibles de extremo a extremo.
- Fechas y contexto: la cronología sitúa el proyecto en diciembre de 2026; se trata de material de investigación en curso, sujeto a cambios sin aviso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ChukarAI/SDT
- Código y resultados completos: https://github.com/ChukarAI/SDT
- Borrador del artículo: `sdt-paper-draft.md` en el propio repositorio de Hugging Face
- Figuras incrustadas en la model card: `fig1_kld_progression.png`, `fig2_vocab_sweep.png`, `fig3_closed_paths.png`, `fig4_phase1_pareto.png`, `fig5_gptaq_medqat.png`, `fig6_entropy_saving.png`, `fig7_gsq_pilot.png`, `fig8_gsq_full.png`
- Autoría: Nikan Wystāf, ChukarAI
- Paper, demo o publicación independiente: no disponible en la información proporcionada
