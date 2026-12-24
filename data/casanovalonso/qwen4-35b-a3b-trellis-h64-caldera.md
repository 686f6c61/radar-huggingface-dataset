# casanovalonso/Qwen4-35B-A3B-Trellis-H64-Caldera

## Resumen

Qwen4-35B-A3B-Trellis-H64-Caldera es un empaquetado cuantizado del modelo MoE Qwen4-35B-A3B (Qwen/Qwen4-35B-A3B) publicado por el usuario casanovalonso. El paquete aplica cuantización Trellis H64 con calibración por activación (LDLQ) sobre los 10.240 expertos enrutados del modelo base, reduciendo cada grupo de 64 pesos a 18 bytes (incluida la escala), lo que equivale a 2,25 bits por peso en el banco de expertos.

El formato resultante es un fichero `.basalt` propietario de 25.322.475.195 bytes, legible únicamente por la bifurcación de Caldera (rama `e1006451ddb354cc41343a1db717cb2c56a36f1b`) con backend HIP para GPU AMD. Ni Caldera estándar, ni llama.cpp, ni Transformers pueden cargar este fichero, lo que lo restringe a un nicho muy concreto: despliegue de Qwen4 en GPUs Radeon de gama consumidor (por ejemplo, RX 9070 XT de 16 GiB) bajo Windows con HIP SDK 6.4.

La relevancia del paquete es principalmente técnica y experimental: demuestra que un modelo MoE de 35.000 millones de parámetros con 3.000 millones activos puede ejecutarse a unos 67 tokens/s en una RX 9070 XT con pérdidas modestas respecto a la cuantización STQ de referencia (MMLU 80,92% frente a 81,80% en el panel de desarrollo del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de Qwen4-35B-A3B (10.240 expertos enrutados) |
| Parametros totales | 35.000 millones (según nombre del modelo base) |
| Parametros activos | 3.000 millones (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis H64 con LDLQ calibrado por activación (2,25 bpw en expertos enrutados; 18 bytes por grupo de 64 pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propio de Caldera); 25.322.475.195 bytes |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) que activa 3.000 millones de parámetros de un total de 35.000 millones por token. La capa de expertos incluye 10.240 expertos enrutados; el paquete cuantiza exclusivamente ese banco de expertos con Trellis H64, una cuantización vectorial de tipo trellis con escalas por grupo de 64 pesos. Las 17 secciones de contenido restantes (pesos compartidos, tokenizador, PLE y cabeza de salida) se copian sin cambios del paquete Caldera STQ 3.000 bpw de 16 GB, por lo que este derivado solo modifica el banco de expertos, el diseño del fichero y los metadatos.

El proceso de codificación lo realiza la herramienta `quantizame-esta`, aplicando LDLQ calibrado por activación sobre el modelo Qwen BF16. No se documenta en la información disponible que el autor haya entrenado ni ajustado el modelo; se trata exclusivamente de un proceso de cuantización post-entrenamiento. Según las mediciones del autor sobre 1.472 ventanas, la perplejidad BF16 es 4,9980, STQ 5,0526 y H64 5,0945; la divergencia KL media frente a BF16 es de 0,08205 nats para STQ y 0,16855 para H64.

## Capacidades

No hay documentación explícita de capacidades del paquete más allá de las heredadas del modelo base Qwen4-35B-A3B. La model card se centra exclusivamente en el formato, la compilación y las mediciones. Se puede afirmar lo siguiente:

- Generación de texto: probada mediante protocolo de tokens del motor Caldera (continuaciones codiciosas de hasta 64 tokens).
- Razonamiento y respuesta a preguntas de opción múltiple: evaluado en subconjuntos de desarrollo de MMLU y ARC-Challenge.
- Cuantización de la mezcla de expertos: pensada para inferencia de un MoE de 35B en GPUs de 16 GiB.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking o etiquetas especiales: no disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en GPU AMD Radeon: el paquete permite ejecutar un modelo de esta escala en 16 GiB de VRAM con HIP en Windows, a unos 67 tokens/s según las mediciones del autor, lo que lo hace adecuado para prototipos y pruebas en estaciones AMD.
- Investigación en cuantización trellis: como referencia reproducible para estudiar el impacto de Trellis H64 frente a STQ en calidad (MMLU, ARC) y perplejidad, con datos intermedios y finales publicados en el repositorio `quantizame-esta`.
- Evaluación de motores de inferencia propios: útil para comparar el lector original frente al lector fusionado de Caldera, midiendo hasta qué punto el redondeo altera el texto generado.
- Desarrollo de herramientas de compilación con HIP: el flujo documentado ejercita CMake, Ninja, clang/HIP para `gfx1201` y validación de hash del fichero, lo que sirve como caso práctico de build reproducible.
- Benchmark local de hardware AMD: el paquete incluye comandos y parámetros de referencia para medir tokens/s en una RX 9070 XT, útil para pruebas de regresión de drivers o versiones de HIP.
- Explotación experimental de arquitecturas MoE cuantizadas: como entrada para comparar estrategias de cuantización del banco de expertos (H64 frente a Q4_K en la mezcla H64+Q4_K) repitiendo los paneles de 178 y 712 preguntas.

## Benchmarks y rendimiento

| Paquete | MMLU (panel 712) | ARC-Challenge (panel 712) | Tokens/s (greedy) |
|---|---:|---:|---:|
| Caldera STQ | 373/456 (81,80%) | 243/256 (94,92%) | 67,71 |
| H64 (este release) | 369/456 (80,92%) | 243/256 (94,92%) | 67,61 |
| H64 + Q4_K | 368/456 (80,70%) | 243/256 (94,92%) | 70,61 |

Advertencias del propio autor: el panel contiene 712 preguntas (8 por asignatura de MMLU y 256 de ARC de cuatro opciones), es de desarrollo y no equivale a benchmarks oficiales; las diferencias emparejadas son exploratorias. La velocidad mide cuatro continuaciones codiciosas de 64 tokens tras prefijos de 128 tokens y excluye carga y preprocesado. En el punto de control anterior (178 preguntas) los resultados fueron 89,80 tokens/s para H64, 68,85 para STQ y 69,67 para el paquete mixto. En perplejidad (1.472 ventanas, 186.944 predicciones): BF16 4,9980, STQ 5,0526, H64 5,0945. La diferencia de MMLU entre H64 y STQ es de −0,88 puntos porcentuales (intervalo bootstrap al 95%: −3,73 a +1,76) y no establece equivalencia. El fichero H64 es un 11,19% más pequeño que el STQ.

## Requisitos de hardware

- VRAM estimada: el modelo se ha probado en una Radeon RX 9070 XT con 16 GiB de VRAM.
- Hardware de referencia: GPU AMD RX 9070 XT (gfx1201), Windows x64, 32 GiB de RAM del sistema y SSD.
- GPU recomendadas: arquitecturas AMD de 16 GiB o más compatibles con ROCm/HIP 6.4 (el autor compila con `BASALT_HIP_ARCHES=gfx1201`).
- Cabe en GPU de consumidor: sí, al menos en RX 9070 XT de 16 GiB.
- Opciones de despliegue: exclusivamente la bifurcación de Caldera (`casanovaalonso/caldera`, commit `e1006451ddb354cc41343a1db717cb2c56a36f1b`) con backend HIP. Caldera estándar, llama.cpp y Transformers no son compatibles.
- Herramientas de compilación: CMake, Ninja, Visual Studio (PowerShell de desarrollador x64), Python 3.12, NumPy, CLI de Hugging Face y AMD HIP SDK 6.4.
- Rendimiento estimado: 67,61 tokens/s en modo greedy con el lector fusionado sobre RX 9070 XT, según las mediciones del autor; la medición excluye carga y preprocesado y es sensible a la carga de fondo de la máquina.
- Verificación de integridad: el fichero debe coincidir con el hash SHA-256 `26538914d9144684534b92e4fcd90d4316690e596d0ac90277bbbb3e4eb734f3`.

## Comparativa con modelos similares

| Caracteristica | H64 (este release) | Caldera STQ (3.000 bpw) | H64 + Q4_K |
|---|---|---|---|
| Modelo base | Qwen4-35B-A3B | Qwen4-35B-A3B | Qwen4-35B-A3B |
| Tipo de cuantizacion | Trellis H64 + LDLQ en expertos (2,25 bpw) | STQ 3.000 bpw | H64 en expertos + Q4_K en resto |
| Tamano relativo | 11,19% menor que STQ | 16 GB | no disponible |
| MMLU (panel 712) | 369/456 (80,92%) | 373/456 (81,80%) | 368/456 (80,70%) |
| ARC-Challenge (panel 712) | 243/256 (94,92%) | 243/256 (94,92%) | 243/256 (94,92%) |
| Perplejidad BF16 | 5,0945 | 5,0526 | no disponible |
| KL frente a BF16 | 0,16855 nats | 0,08205 nats | no disponible |
| Tokens/s | 67,61 | 67,71 | 70,61 |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Formato legible por | Caldera bifurcada (HIP) | Caldera bifurcada (HIP) | Caldera bifurcada (HIP) |

No hay comparativa publicada frente a otros modelos de la misma categoría (por ejemplo, el propio Qwen4-35B-A3B en BF16 o en GGUF) dentro de la información disponible.

## Limitaciones y advertencias

- Compatibilidad muy restringida: el fichero `.basalt` solo se lee en la bifurcación concreta de Caldera citada; Caldera estándar, llama.cpp y Transformers no pueden cargarlo.
- Dependencia de plataforma: probado solo en Windows x64 con HIP SDK 6.4 y target `gfx1201`; no hay evidencia de funcionamiento en otras GPUs, Linux o ROCm genérico.
- Sesgos: no se documentan sesgos específicos del paquete; los del modelo base Qwen4-35B-A3B no aparecen en la información disponible.
- Riesgo de alucinación: no se han publicado tasas de alucinación. La perplejidad de H64 es más alta que la de STQ (5,0945 frente a 5,0526) y su divergencia KL frente a BF16 casi duplica la de STQ.
- Rendimiento sin ventaja demostrada: el autor indica explícitamente que no se ha establecido ventaja general de calidad; la pérdida de 0,88 puntos de MMLU frente a STQ tiene un intervalo compatible con ganancias y pérdidas, y la aparente ventaja de velocidad en 178 preguntas no se reprodujo en 712.
- Metodología no oficial: los resultados provienen de paneles de desarrollo propios (712 preguntas, algunos de ARC ya usados en estudios previos), no de benchmarks oficiales completos.
- Reproducibilidad: la velocidad depende de la carga de fondo de la máquina; el propio autor señala que la ejecución final de H64 se solapó con una subida del modelo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` y `THIRD_PARTY_NOTICES.md` del repositorio por obligaciones de atribución heredadas del modelo base y de las secciones copiadas del paquete Caldera STQ.
- Idiomas y contexto: no disponibles; no se puede asumir el comportamiento multilingüe ni la ventana de contexto del modelo base sin consultar su model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/casanovalonso/Qwen4-35B-A3B-Trellis-H64-Caldera
- Modelo base Qwen4-35B-A3B (revisión citada): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Bifurcación de Caldera: https://github.com/casanovaalonso/caldera/tree/e1006451ddb354cc41343a1db717cb2c56a36f1b
- Guía de lectura del formato Trellis H64: https://github.com/casanovaalonso/caldera/blob/e1006451ddb354cc41343a1db717cb2c56a36f1b/docs/model-file/trellis-h64.md
- Herramienta de cuantización Quantizame Esta: https://github.com/casanovaalonso/quantizame-esta
- Mediciones intermedias (panel de 178 preguntas): https://github.com/casanovaalonso/quantizame-esta/blob/main/results/qwen4-caldera/panel-178.json
- Mediciones finales (panel de 712 preguntas): https://github.com/casanovaalonso/quantizame-esta/blob/main/results/qwen4-caldera/panel-712.json
