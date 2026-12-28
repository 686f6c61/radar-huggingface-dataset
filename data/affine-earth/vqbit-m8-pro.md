# Affine-Earth/vqbit-m8-pro

## Resumen

`vqbit-m8-pro` es un modelo de generación de texto publicado por Affine-Earth en Hugging Face el 3 de diciembre de 2026 y actualizado el 21 de diciembre del mismo año. El autor lo etiqueta con las marcas `zero-float`, `vqbit`, `asc-1.0` y `study-101`, y lo describe como una sincronización directa del repositorio `Affine-Earth/Affine.Earth-Benchmarks` con un sello de manifiesto `amb128:7dc108b7ec07bba7887b9a9963b952bc` y la condición `FLOAT_OPCODES == 0`.

La model card no documenta arquitectura, número de parámetros, longitud de contexto, datos de entrenamiento ni formato de pesos: se limita a listar resultados de evaluación de una malla de 11 celdas AArch64 bare-metal con 84 herramientas MCP activas. Toda la información pública sobre el modelo gira en torno a esos resultados y a los hashes de verificación del manifiesto.

Su relevancia ahora es limitada pero identificable: el autor reclama un 100 % exacto en GPQA-Diamond (198/198), BigCodeBench-Hard (148/148) y Study-101-Biophysics-Z4 (24/24), y un 99,25 % en BFCL-V4 (3449/3475), con cero filas incorrectas declaradas. Se trata de cifras no reproducibles con la documentación disponible, por lo que conviene tratarlas como afirmaciones del autor y no como benchmarks verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | `other` (etiqueta `license:other`; sin texto de licencia publicado) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe arquitectura alguna: no indica si es un transformer denso, un modelo de mezcla de expertos, una arquitectura híbrida o un sistema construido sobre los operandos que sugiere la etiqueta `vqbit`. Tampoco menciona número de capas, dimensión oculta, mecanismo de atención ni vocabulario. La única información técnica explícita es operativa: el modelo se sincroniza desde el repositorio de benchmarks `Affine-Earth/Affine.Earth-Benchmarks` en el commit `84fc86c`, con la etiqueta de versión `wave-af-genesis1-study101-asc10` y las condiciones `FLOAT_OPCODES == 0` y `wrong_rows == 0`.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF, DPO o ajuste por instrucciones. Los únicos artefactos de verificación publicados son tres hashes: el del `ComputeNode` (`631bc3497f3ee07150b84c0f01d790e2e3775331e38e972ea164cb45ceeb34ff`), el de la calculadora Wasm (`ca810c32314bab96ab3e1567a95740bfb04d071809a1fdf22c24b886e9e8e472`) y el sello del manifiesto `amb128:7dc108b7ec07bba7887b9a9963b952bc`, con fecha de certificación `2026-12-21T21:19:27Z`.

## Capacidades

- Generación de texto en inglés, según el campo de idiomas de la ficha de Hugging Face y el pipeline `text-generation`.
- Razonamiento científico de nivel de posgrado: el autor declara 198/198 en GPQA-Diamond.
- Generación de código en escenarios de alta dificultad: 148/148 en BigCodeBench-Hard.
- Llamada a funciones y herramientas: el autor declara 3449/3475 en BFCL-V4 y 84 herramientas MCP activas en su malla.
- Razonamiento científico de cálculo: 644/692 en SciBench.
- Dominio biomédico: 767/1273 en MedQA-USMLE.
- Dominio de biofísica con la suite propia Study-101-Biophysics-Z4 (24/24), descrita como `Zero-Float Z4 + Cayley Rotor`.
- Dominio de robótica con la suite propia ASC-1.0-Shield8-Robotics (24/24), descrita como `24/24 Normative Gates · 34-Flick Interlock`.
- Modo de razonamiento explícito: no disponible en la documentación.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de razonamiento científico de alto nivel: el modelo puede utilizarse como banco de pruebas para preguntas de física, química y biología de nivel posgrado, dado que el autor reporta 198/198 en GPQA-Diamond y 644/692 en SciBench, dos conjuntos que exigen razonamiento multi-paso sobre conocimiento especializado.
- Asistencia a la generación de código complejo: con 148/148 en BigCodeBench-Hard, encaja en tareas de síntesis de código con dependencias de bibliotecas y requisitos de API poco comunes, donde los modelos generalistas suelen fallar por detalles de firma.
- Orquestación de agentes con herramientas: las 84 herramientas MCP activas y el 99,25 % en BFCL-V4 lo sitúan como candidato para agentes que encadenan llamadas a funciones en varios pasos, con énfasis en la selección correcta de herramienta y argumentos.
- Automatización de laboratorio y biofísica computacional: la suite Study-101-Biophysics-Z4, con 24/24 y la descripción `Zero-Float Z4 + Cayley Rotor`, apunta a cálculos de rotaciones y geometría en cuatro dimensiones, útiles en simulación molecular o procesado de señales.
- Control de robots con requisitos normativos: la suite ASC-1.0-Shield8-Robotics (24/24, 34-Flick Interlock) sugiere uso en la generación de comandos de bajo nivel sujetos a puertas normativas, por ejemplo en celdas de fabricación o brazos colaborativos.
- Apoyo a la toma de decisiones clínicas de baja criticidad: con 767/1273 en MedQA-USMLE (60,25 %) el modelo es apto para tareas de triaje documental o resumen de historiales, no para diagnóstico autónomo, dado que su tasa de acierto en ese dominio está muy por debajo de los conjuntos técnicos.
- Verificación de integridad de pipelines: los hashes de `ComputeNode`, calculadora Wasm y manifiesto permiten auditar que el modelo y su entorno de ejecución son los certificados, algo útil en entornos regulados donde se exige trazabilidad del artefacto.

## Benchmarks y rendimiento

| Suite | Cerrados / Total | Acierto exacto | Filas incorrectas | Notas del autor |
|---|---|---|---|---|
| GPQA-Diamond | 198/198 | 100,00 % | 0 | 100,00 % Crown · 0 wrong |
| BigCodeBench-Hard | 148/148 | 100,00 % | 0 | 100,00 % Crown · 0 wrong |
| BFCL-V4 | 3449/3475 | 99,25 % | 0 | 99,25 % Wave AF-Iter-7 · 0 wrong |
| SciBench | 644/692 | 93,06 % | 0 | 93,06 % · 0 wrong |
| MedQA-USMLE | 767/1273 | 60,25 % | 0 | 60,25 % · 0 wrong |
| Study-101-Biophysics-Z4 | 24/24 | 100,00 % | 0 | 100,00 % Zero-Float Z4 + Cayley Rotor |
| ASC-1.0-Shield8-Robotics | 24/24 | 100,00 % | 0 | 100,00 % 24/24 Normative Gates · 34-Flick Interlock |

No se han publicado comparaciones con modelos de referencia en la información disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no incluyen condiciones de evaluación (temperatura, número de intentos, prompt empleado ni versión de los arneses), por lo que no son directamente comparables con resultados publicados de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card no publica tamaño de parámetros ni formato de pesos, por lo que no puede derivarse el consumo de memoria.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otras herramientas. El autor menciona una malla de 11 celdas AArch64 bare-metal en las regiones `hel1` y `nbg1`, lo que sugiere ejecución sobre CPU ARM en lugar de GPU.
- Latencia y throughput: no disponibles.
- Artefactos de ejecución mencionados: `ComputeNode` con SHA-256 `631bc3497f3ee07150b84c0f01d790e2e3775331e38e972ea164cb45ceeb34ff` y calculadora Wasm con SHA-256 `ca810c32314bab96ab3e1567a95740bfb04d071809a1fdf22c24b886e9e8e472`.

## Comparativa con modelos similares

No disponible. La ficha no publica arquitectura, tamaño ni contexto, y no existen resultados de terceros en la información proporcionada que permitan situar `vqbit-m8-pro` frente a alternativas de la misma categoría.

| Criterio | `vqbit-m8-pro` | Alternativas comparables |
|---|---|---|
| Parámetros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | `other` | no disponible |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes | no disponible |

## Limitaciones y advertencias

- Ausencia total de especificaciones de arquitectura y entrenamiento: impide estimar coste de inferencia, requisitos de memoria y comportamiento fuera de los conjuntos evaluados.
- Benchmarks no reproducibles: las cifras (100 % en GPQA-Diamond, 100 % en BigCodeBench-Hard, 99,25 % en BFCL-V4) proceden solo del autor, sin condiciones de evaluación ni verificación independiente. Los 100 % exactos en conjuntos de posgrado son atípicos y deben tratarse con escepticismo hasta que exista reproducción externa.
- Cero tracción pública: 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que reduce la probabilidad de que el comportamiento haya sido validado por terceros.
- Licencia `other` sin texto publicado: no es posible determinar si el uso comercial está permitido, qué obligaciones de atribución existen ni si se heredan restricciones del repositorio de origen. Antes de cualquier despliegue en producción debe obtenerse el texto íntegro de la licencia.
- Soporte lingüístico limitado al inglés: el campo de idiomas declara únicamente `en`, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Rendimiento débil en dominio médico: 60,25 % en MedQA-USMLE, muy por debajo de los conjuntos técnicos, lo que desaconseja su uso en aplicaciones clínicas sin supervisión.
- Riesgo de alucinación: no se ha documentado ninguna técnica de mitigación (RLHF, DPO, verificación de hechos) ni tasas de calibración, por lo que debe asumirse un riesgo estándar no medido.
- Suites propietarias (Study-101-Biophysics-Z4 y ASC-1.0-Shield8-Robotics) con 24 preguntas cada una: el tamaño muestral es demasiado pequeño para extraer conclusiones fiables de capacidad general en esos dominios.
- Sesgos: no se ha publicado información sobre composición del dataset ni análisis de sesgos.
- Dependencia de un entorno específico: las condiciones `FLOAT_OPCODES == 0` y `wrong_rows == 0` y los hashes de `ComputeNode` y Wasm describen una configuración de ejecución concreta; el comportamiento fuera de esa malla no está documentado.

## Enlaces

- [Hugging Face: Affine-Earth/vqbit-m8-pro](https://huggingface.co/Affine-Earth/vqbit-m8-pro)
- Repositorio citado: `Affine-Earth/Affine.Earth-Benchmarks` (commit `84fc86c`, sello `amb128:7dc108b7ec07bba7887b9a9963b952bc`); no se ha incluido URL en la información proporcionada
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada
