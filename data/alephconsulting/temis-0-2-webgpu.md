# alephconsulting/temis-0.2-webgpu

## Resumen

Temis 0.2 WebGPU es una conversión a fp16 del modelo de clasificación de texto Temis 0.2, publicada por alephconsulting para ejecutarse en el navegador mediante WebGPU y onnxruntime-web. No es un modelo nuevo ni un reentrenamiento: mantiene exactamente los mismos pesos que la versión int8 publicada por imontes, pero deshace la cuantización dinámica y los almacena en coma flotante de 16 bits para que las operaciones `MatMul` puedan ejecutarse en GPU vía WebGPU en lugar de caer a la CPU.

El modelo subyacente, Temis 0.2, es un clasificador de texto basado en ModernBERT (concretamente en BSC-LT/MrBERT-es) especializado en "typed decisions": clasificación estructurada orientada a tareas de verificación de afirmaciones y detección de entidades. Su relevancia radica en que permite desplegar un clasificador de calidad en el cliente (navegador) sin servidor, con latencias de decenas de milisegundos en GPU y sin exponer datos a infraestructura externa.

El repositorio ocupa 0,3 GB y contiene un único archivo ONNX fp16 de 265 MB. La licencia es MIT y el modelo soporta español e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), basada en BSC-LT/MrBERT-es |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (conversion desde int8 dinamico del original) |
| Idiomas soportados | es, en |
| Licencia | MIT |
| Formato de pesos | ONNX (decisor.fp16.onnx, 265 MB) |

## Arquitectura y entrenamiento

La arquitectura es ModernBERT, un encoder transformer con atención de contexto largo y mejoras de eficiencia respecto a BERT clásico, heredada del modelo base BSC-LT/MrBERT-es (Apache-2.0). Temis 0.2 se construye sobre ese backbone y se especializa en "typed decisions", es decir, clasificación de texto con salidas tipadas orientadas a tareas de verificación de afirmaciones y extracción de entidades.

Esta publicación concreta no entrena nada: parte de `imontes/temis@23fd289bc372ca24d676257194d1924013a2809a` (`decisor.int8.onnx`), deshace la cuantización dinámica (`DynamicQuantizeLinear` → `MatMulInteger`) reconstruyendo cada peso como `W = (Wq − Wzp) · W_scale` y guarda el resultado en fp16. El objetivo es evitar que onnxruntime-web envíe esas operaciones a la CPU en WebGPU, donde cada decisión tardaba unos 5 s. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Clasificación de texto con salidas tipadas ("typed decisions") orientada a verificación de afirmaciones y detección de entidades.
- Ejecución en navegador mediante WebGPU (onnxruntime-web) con fp16.
- Soporte multilingüe limitado a español e inglés.
- Compatible con el codificador de Temis (i-montes/temis) o puertos equivalentes.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso.
- No dispone de modo visión, audio ni etiquetas think.

## Casos de uso

- Verificación de afirmaciones en el navegador: el modelo clasifica afirmaciones y extrae entidades dentro de una extensión de Chrome (caso real del Verificador de La Silla Vacía), sin enviar datos a un servidor y con latencias de 0,04 s en GPU dedicada.
- Herramientas periodísticas de fact-checking: permite a redactores analizar posts y notas de contexto largas (hasta 8 párrafos) en local, con 0,25 s en RTX 5060 Laptop o 1,4 s en GPU integrada Radeon 780M.
- Clasificación de texto sensible a privacidad: al ejecutarse en el cliente, es adecuado para documentos que no deben salir del dispositivo del usuario.
- Moderación o etiquetado de contenido en aplicaciones web: clasificación estructurada de publicaciones y comentarios en español e inglés sin backend.
- Análisis de documentos en portátiles sin GPU dedicada: la variante WASM int8 con 4 hilos procesa un post corto en 0,8 s y un post con nota larga en 9,2 s, lo que permite funcionar en equipos sin WebGPU.
- Integración en pipelines de verificación existentes: al mantener el mismo tokenizador y `config.json` del repositorio original, sustituye a `decisor.int8.onnx` cambiando únicamente el archivo y el execution provider a `webgpu`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas de fidelidad y velocidad:

| Comparación (71 casos, 289 preguntas, Chrome con WebGPU) | Etiquetas iguales |
|---|---|
| Temis 0.2 descuantizado en fp32 | 287/289 (99,3 %) |
| Temis 0.2 int8 en Python (publicado) | 278/289 (96,2 %) |
| Referencia: int8 en Python contra fp32 | 278/289 (96,2 %) |

| Velocidad (consulta de 3 preguntas, Chrome, mediana de 5) | Post corto | Post + nota de 8 párrafos |
|---|---|---|
| WASM int8, 4 hilos (CPU, Ryzen 9 270) | 0,8 s | 9,2 s |
| WebGPU fp16, RTX 5060 Laptop | 0,04 s | 0,25 s |
| WebGPU fp16, Radeon 780M (integrada) | 0,12 s | 1,4 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo fp16 pesa 265 MB, por lo que la huella en GPU es del orden de cientos de MB.
- GPU recomendadas: cualquier GPU con soporte WebGPU; se han medido RTX 5060 Laptop y Radeon 780M integrada.
- Cabe en GPU consumer: sí, en GPUs integradas y dedicadas con WebGPU; también funciona en CPU vía WASM int8 (Ryzen 9 270 con 4 hilos).
- Opciones de despliegue: onnxruntime-web con `executionProviders: ["webgpu"]` en navegador; en Python, el archivo ONNX puede cargarse con onnxruntime, aunque la model card indica usar el tokenizador y `config.json` del repositorio original.
- Latencia y throughput: 0,04 s (post corto) y 0,25 s (contexto largo) en RTX 5060 Laptop; 0,12 s y 1,4 s en Radeon 780M; 0,8 s y 9,2 s en WASM int8 con CPU de 4 hilos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Temis 0.2 WebGPU (este) | ModernBERT (MrBERT-es) | no disponible | MIT | ONNX fp16 | Hugging Face |
| Temis 0.2 (imontes/temis) | ModernBERT (MrBERT-es) | no disponible | MIT | ONNX int8 | Hugging Face |
| BSC-LT/MrBERT-es | ModernBERT | no disponible | Apache-2.0 | safetensors / transformers | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros clasificadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitación del Temis 0.2 original (sesgos del dataset, riesgo de alucinación en clasificación, cobertura limitada a español e inglés) se hereda íntegramente.
- El modelo está especializado en "typed decisions" y verificación de afirmaciones; no debe usarse como generador de texto ni como asistente conversacional.
- La longitud de contexto no está documentada en la información disponible; los ejemplos de la model card usan notas de 8 párrafos, pero no se especifica el límite formal.
- Requiere WebGPU para el rendimiento anunciado; sin él, cae a WASM int8 con latencias hasta 10 veces mayores en contextos largos.
- La licencia MIT permite uso comercial, pero el modelo base BSC-LT/MrBERT-es es Apache-2.0 y conviene verificar el cumplimiento de ambas.
- La conversión la publica un tercero (alephconsulting / La Silla Vacía); para producción conviene validar el hash sha256 del archivo (`f7f5d411410328cadf2ab0265c1167a789d1b71a3cc9d3bae5c074ff4ee4de69`).
- El tokenizador y `config.json` no están incluidos en este repositorio: deben tomarse del repositorio original de Temis.

## Enlaces

- Hugging Face: https://huggingface.co/alephconsulting/temis-0.2-webgpu
- Modelo original Temis: https://huggingface.co/imontes/temis
- Repositorio GitHub de Temis: https://github.com/i-montes/temis
- Modelo base MrBERT-es: https://huggingface.co/BSC-LT/MrBERT-es
- La Silla Vacía: https://www.lasillavacia.com
