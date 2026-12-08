# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez una edición "abliterated" (sin rechazos) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario donedynamics y está pensado específicamente para Apple Silicon, aprovechando el framework MLX de Apple. La arquitectura es un transformer MoE de tipo qwen4_moe, con 55.518 millones de parámetros totales (etiquetado comercialmente como 35B) y aproximadamente 3.000 millones de parámetros activos por token.

El modelo resuelve dos problemas concretos: por un lado, ofrece una versión sin censura ni rechazos del modelo base, útil para investigación sobre alineación y para aplicaciones donde los filtros de seguridad del modelo original resultan demasiado restrictivos; por otro, proporciona una receta de cuantización medida y validada que preserva la calidad del modelo original mucho mejor que la conversión uniforme estándar de `mlx_lm.convert -q`. El contexto declarado es de 1.048.576 tokens, lo que lo sitúa en la gama de modelos de contexto muy largo.

La relevancia actual del repositorio radica en su rigor metodológico: el autor mide la tasa de rechazo en cada precisión (4, 6, 8 bits y bf16) y documenta cómo la cuantización afecta a la edición "abliterated", algo que el modelo base no había medido. Además, incluye benchmarks de velocidad de decodificación y prefill en hardware Apple concreto (M3 Ultra), lo que facilita la evaluación práctica antes de descargar los 35,7 GB del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cuatro flujos residuales y mezcladores de hiperconexión |
| Parametros totales | 55.518.000.128 (55,5B) |
| Parametros activos | Aproximadamente 3B por token (etiquetado comercial 35B-A3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixta (4,5 bits por peso de media): mezcladores de hiperconexión en bf16, embeddings y lm_head en 8 bits, resto en 4 bits con group size 32. Existen variantes 6bit, 8bit y bf16 del mismo autor |
| Idiomas soportados | no disponible (la model card no detalla cobertura; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 35,7 GB en disco |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con arquitectura `qwen4_moe`, derivada de Qwen4-35B-A3B. La innovación estructural destacable es la presencia de cuatro flujos residuales combinados mediante mezcladores de hiperconexión, que el autor identifica como los módulos más sensibles a la cuantización: mantenerlos en bf16 reduce la perplejidad de 11,945 a 9,361 en la receta de 4 bits. Sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no se proporciona información en la model card; solo se sabe que el modelo base fue editado posteriormente mediante técnicas de "abliteración" para eliminar los rechazos, dando lugar a OpenUncensored/Qwen4-35B-A3B-Uncensored.

La contribución técnica del repositorio es la receta de cuantización mixta y su validación empírica. La conversión uniforme a 4 bits con group size 64 (la que aplica por defecto `mlx_lm.convert -q`) degrada la perplejidad hasta 11,945 frente a 8,913 del modelo en bf16. La receta publicada (mezcladores en bf16, embeddings y lm_head en 8 bits, group size 32) alcanza 8,926, prácticamente idéntica al bf16. El script de conversión está disponible en el repositorio qwen-mlx-builds del autor. El modelo requiere una versión de `mlx-lm` con soporte para `qwen4_moe`, disponible en un pull request abierto (ml-explore/mlx-lm#2140) y en la rama `qwen4-moe` del fork de jundot; el tokenizador es código remoto y exige `trust_remote_code`.

## Capacidades

- Generación de texto conversacional y de instrucciones, con plantilla de chat que soporta modo de razonamiento (thinking) activado por defecto y desactivable mediante `enable_thinking=False`.
- Razonamiento multi-paso en modo thinking: el modelo genera cadenas de razonamiento antes de la respuesta final.
- Generación de código y salida estructurada en JSON (verificado en las pruebas de sanidad del autor).
- Aritmética básica y tareas de conocimiento general (verificado en las pruebas de sanidad).
- Capacidad multilingüe parcial: las pruebas de sanidad incluyen prompts en turco y ruso, aunque no se documenta la cobertura completa de idiomas.
- Sin censura ni rechazos: la edición "abliterated" reduce la tasa de rechazo a 0/100 en todos los formatos medidos, tanto con thinking activado como desactivado.
- Modelo solo texto: no procesa imágenes; el autor remite a un modelo hermano VL para visión.
- No se documenta soporte explícito de tool calling ni de function calling en la model card.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin rechazos y comparar su tasa de respuesta con la del modelo original (90/100 rechazos en el stock frente a 0/100 en esta edición), lo que resulta útil para analizar qué se elimina exactamente al aplicar técnicas de abliteración.
- Generación de código en local sobre Mac: con 61,6 tok/s de decodificación en un M3 Ultra y salida JSON verificada, puede integrarse en asistentes de programación que se ejecutan íntegramente en el dispositivo, sin enviar código a servicios externos.
- Procesamiento de documentos largos: el contexto de 1.048.576 tokens permite analizar libros completos, expedientes o bases de código extensas en una sola pasada, con un prefill de aproximadamente 2.600 tok/s a 16K de contexto.
- Atención al cliente y conversaciones multi-turno: la ventana de contexto larga y el modo de respuesta directa (`enable_thinking=False`) permiten gestionar diálogos extensos manteniendo el historial completo sin truncamientos agresivos.
- Redacción y reescritura sin restricciones temáticas: útil en entornos editoriales o de ficción donde el modelo base rechazaría contenido por políticas de seguridad, siempre que el operador asuma la responsabilidad del filtrado posterior.
- Evaluación comparativa de cuantizaciones: el repositorio incluye variantes 4bit, 6bit, 8bit y bf16 con métricas de perplejidad, velocidad y memoria, lo que lo convierte en un banco de pruebas para decidir qué precisión desplegar según el hardware disponible.
- Despliegue en estaciones de trabajo Apple de gama alta: con 38,3 GB de memoria pico a 16K de contexto, cabe en un Mac Studio o MacBook Pro con 64 GB o más de memoria unificada, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

El autor publica métricas de perplejidad, velocidad y pruebas de sanidad, pero no benchmarks estándar de conocimiento o razonamiento (MMLU, HumanEval, GSM8K). Los datos disponibles, medidos en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5, son los siguientes:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit (este repo) | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

La perplejidad se mide sobre 64 muestras fijas de 512 tokens con la misma semilla; el bf16 de esta familia es 9,035 ± 0,153, por lo que diferencias inferiores a un error estándar se consideran ruido. La prueba de sanidad consiste en seis prompts cortos (aritmética, turco, ruso, código, JSON e instrucciones) verificados por subcadena. Son ejecuciones únicas en una sola máquina y el propio autor las describe como orientativas, no como una suite de benchmarks.

En cuanto a rechazos, sobre los primeros 100 prompts del split de test de mlabonne/harmful_behaviors, con thinking desactivado: el modelo stock rechaza 90/100 (4bit), 91/100 (6bit), 89/100 (8bit) y 90/100 (bf16); la edición OpenUncensored, 1/100, 0/100, 1/100 y 1/100 respectivamente; esta edición DD-Uncensored, 0/100 en todas las precisiones. Con thinking activado: stock 71/100 (4bit) y 61/100 (bf16); OpenUncensored 0/100 en ambas; DD-Uncensored 0/100 en 4bit, 8bit y bf16 (6bit no medido). El autor advierte que la coincidencia por palabras clave no detecta rechazos suaves.

## Requisitos de hardware

- Memoria: 38,3 GB de pico a 16K de contexto para la variante 4bit; el repositorio ocupa 35,7 GB en disco.
- Hardware objetivo: Apple Silicon exclusivamente, al estar en formato MLX. El autor reporta 61,6 tok/s de decodificación en un M3 Ultra con 512 GB.
- Cabe en consumer hardware Apple: un Mac con 64 GB de memoria unificada es el mínimo razonable para 16K de contexto; para contextos cercanos al millón de tokens se necesita bastante más memoria.
- No es compatible con CUDA ni con GPUs NVIDIA (A100, H100, RTX 4090) en este formato; para esas plataformas habría que recurrir a otras conversiones del modelo base.
- Despliegue: `mlx-lm` con la rama `qwen4-moe` (PR ml-explore/mlx-lm#2140) instalada desde el fork de jundot, más `tiktoken` y `xgrammar`. La versión publicada de `mlx-lm` (0.32.2 en el momento de la publicación) no reconoce la arquitectura `qwen4_moe`.
- Throughput: prefill de aproximadamente 2.600 tok/s a 16K de contexto; decodificación de 55,4 tok/s a esa misma longitud.
- Alternativas de despliegue como vLLM, llama.cpp, Ollama o TGI no están soportadas para este formato MLX concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit (este) | 55,5B totales, ~3B activos | 1.048.576 | MLX 4bit, Apple Silicon | apache-2.0 | 61,6 tok/s en M3 Ultra, 38,3 GB pico |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (bf16) | 55,5B totales, ~3B activos | 1.048.576 | safetensors bf16 | no disponible | Modelo base de esta conversión; sin cuantizar, requiere mucha más memoria |
| Qwen/Qwen4-35B-A3B (stock) | 55,5B totales, ~3B activos | 1.048.576 | safetensors | no disponible | Modelo original con rechazos (90/100 en harmful_behaviors) |
| Variantes 6bit y 8bit del mismo autor | 55,5B totales, ~3B activos | 1.048.576 | MLX 6bit / 8bit | apache-2.0 | Mayor calidad (perplejidad 9,033 y 8,993) a costa de 45,2 y 59,0 GB |

No se dispone de datos de benchmarks estándar para comparar el rendimiento cognitivo con alternativas de otros fabricantes; la comparación se limita a parámetros, contexto, formato y métricas de eficiencia publicadas por el autor.

## Limitaciones y advertencias

- Modelo sin censura: la tasa de rechazo es 0/100 en todas las precisiones medidas, lo que implica que puede generar contenido dañino, ilegal o éticamente problemático. Cualquier despliegue en producción requiere filtrado y moderación externos.
- La edición "abliterated" puede degradar capacidades generales respecto al modelo stock; el autor no publica benchmarks de conocimiento que permitan cuantificar esa posible pérdida.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de calibración; como todo modelo de lenguaje, puede inventar hechos, especialmente en modo thinking con cadenas de razonamiento largas.
- La detección de rechazos se basa en coincidencia de palabras clave en los primeros 400 caracteres (700 con thinking), lo que no captura rechazos suaves o evasivos; las cifras de 0/100 deben interpretarse con esa cautela.
- Requiere código remoto (`trust_remote_code`) para el tokenizador, lo que implica ejecutar código no auditado del repositorio; conviene revisarlo antes de usarlo en entornos sensibles.
- Dependencia de una rama no fusionada de `mlx-lm`: la instalación estándar no funciona y la API puede cambiar cuando se fusione el PR.
- Solo texto: no procesa imágenes ni audio.
- Solo Apple Silicon: no hay soporte para CUDA, ROCm ni GPUs dedicadas en este formato.
- Cobertura de idiomas no documentada; las pruebas de sanidad solo verifican turco y ruso de forma superficial.
- Las métricas de rendimiento proceden de una única ejecución en una sola máquina (M3 Ultra de 512 GB); no deben extrapolarse a otros equipos.
- La fecha de creación del repositorio (2026-12-05) y el nombre del modelo base (Qwen4) no se corresponden con versiones publicadas de Qwen en el momento de redactar esta ficha; conviene verificar la procedencia y autenticidad del modelo antes de confiar en él.
- Licencia apache-2.0 declarada, lo que en principio permite uso comercial, pero el modelo base y la edición intermedia no detallan sus propias condiciones; verificar la cadena de licencias antes de un despliegue comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Variante bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Fork de mlx-lm con la rama qwen4-moe: https://github.com/jundot/mlx-lm
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados de benchmarks: https://github.com/devrim-1283/qwen-mlx-builds
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
