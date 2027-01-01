# gioeleslfierro/qwen4-35b-a3b-asterism

## Resumen
Conversión de solo texto del modelo Qwen/Qwen4-35B-A3B-FP8 para el motor de inferencia Asterism, publicada por el usuario gioeleslfierro. Se trata de un modelo de arquitectura MoE (expertos mezclados) de 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, del que esta variante redistribuye los pesos en un único GGUF de 42,3 GB con cuantizaciones calibradas propias.

El objetivo de la conversión es reducir los requisitos de almacenamiento e inferencia respecto al checkpoint original en FP8, incorporando además la capa de predicción multi-token (multi-token prediction) del modelo original. El directorio se creó el 31 de diciembre de 2026 y no registra descargas ni valoraciones en el momento de redactar esta ficha.

Es relevante porque ilustra el patrón de cuantización especializada por motor (tipos de tensor personalizados) y porque exige un worker nativo concreto (`asterism-qwen4`) y un binario x86-64 de Asterism, lo que condiciona su despliegue frente a formatos GGUF estándar utilizables con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (expertos mezclados), transformador con capa de predicción multi-token; texto únicamente (sin codificador de visión) |
| Parametros totales | 35B (según denominación del modelo base; cifra exacta no disponible) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos enrutados Q4L calibrados; pesos densos y compartidos Q8G; embeddings y routers F16; tablas n-gram originales en FP8 (en el checkpoint base); cabeza de salida con cribado de candidatos Q4L y re-puntuación F16 |
| Idiomas soportados | No disponibles (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con tipos de tensor personalizados de Asterism (`qwen4-35b-a3b-q4q8.asterism.gguf`, 42.342.051.840 bytes) |

## Arquitectura y entrenamiento
El modelo deriva de Qwen/Qwen4-35B-A3B-FP8, un MoE de 35B parámetros con unos 3B activos por token. Esta conversión no reentrena el modelo: cambia el almacenamiento de los pesos y aplica una cuantización por bloques heterogénea según el papel de cada tensor, manteniendo la capa de predicción multi-token. Los expertos enrutados se almacenan en Q4L calibrado, los pesos densos y compartidos en Q8G, y los embeddings y routers permanecen en F16. La cabeza de salida usa un cribado de candidatos en Q4L seguido de re-puntuación en F16, una técnica que reduce el coste del softmax final sin degradar la selección del token.

No se dispone de información sobre el dataset de entrenamiento, número de tokens vistos, composición de los datos ni sobre si se aplicaron etapas de RLHF, DPO o cualquier otro ajuste por preferencias. Tampoco se documentan innovaciones adicionales más allá de la capa de predicción multi-token heredada y del esquema de cuantización calibrada descrito.

## Capacidades
- Generación de texto en modo solo texto; no incluye codificador de visión, por lo que no hay capacidades de imagen.
- Razonamiento y generación de código heredados del modelo base Qwen4, si bien la model card no detalla resultados concretos.
- Predicción multi-token integrada en los pesos (capa MTP), aprovechable por el motor para decodificar más de un token por paso.
- Control de esfuerzo de inferencia mediante el parámetro `--effort` del binario Asterism (por ejemplo, `--effort low`).
- Soporte de tool calling y agentes: no disponible en la documentación proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, audio, visión): no disponibles; explícitamente sin visión.

## Casos de uso
- Ejecución local en CPU x86-64: el formato está pensado para el worker nativo de Asterism en CPU, con unos 32 GiB de RAM y 45 GB de disco libres; encaja en estaciones de trabajo sin GPU dedicada.
- Despliegue en portátiles o servidores sin CUDA: al no requerir GPU, permite servir el modelo en entornos donde las cuantizaciones GGUF estándar para llama.cpp no están integradas.
- Prototipado de aplicaciones de texto de propósito general: la combinación Q4L/Q8G reduce el peso a 42,3 GB frente al checkpoint FP8 original, facilitando pruebas en un solo equipo.
- Investigación sobre cuantización heterogénea por tipo de tensor: el repo documenta un esquema calibrado Q4L para expertos con re-puntuación F16 en la cabeza, útil como referencia metodológica.
- Evaluación de decodificación multi-token: al conservar la capa MTP, sirve para medir el impacto de la predicción especulativa en un MoE de 35B/3B activos.
- Reproducibilidad con integridad verificable: dispone de SHA256SUMS, lo que permite auditar la descarga en entornos con requisitos de trazabilidad.
- No es adecuado para tareas que requieran entrada de imagen ni para despliegues con vLLM, TGI u Ollama, porque el formato usa tipos de tensor propietarios no estándar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- RAM: aproximadamente 32 GiB (según la model card), coherente con un GGUF de 42,3 GB cuantizado que se carga mapeado en memoria.
- Disco: unos 45 GB libres para la descarga y la ejecución.
- CPU: binario Linux x86-64 de Asterism con el worker nativo `asterism-qwen4-35b-a3b`; debe colocarse junto al ejecutable principal.
- GPU: no se documenta uso de aceleración GPU; el worker descrito es de CPU.
- Despliegue: exclusivamente mediante Asterism (`./asterism download -m qwen4-35b-a3b` y `./asterism run -m qwen4-35b-a3b --effort low -p ...`) o descarga manual con `hf download` y ruta local al GGUF. No hay soporte declarado para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| gioeleslfierro/qwen4-35b-a3b-asterism | ~35B totales, ~3B activos | no disponible | GGUF con tipos propietarios de Asterism | Apache 2.0 | Solo Asterism (worker CPU x86-64) |
| Qwen/Qwen4-35B-A3B-FP8 | ~35B totales, ~3B activos | no disponible | FP8 (safetensors) | Apache 2.0 | Motores con soporte FP8 / GPU |
| Qwen/Qwen4-35B-A3B (checkpoint completo) | ~35B totales, ~3B activos | no disponible | safetensors | Apache 2.0 | Amplia variedad de motores |

Las cifras de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- La model card no identifica sesgos, idiomas ni limitaciones específicas; la ausencia de datos de evaluación impide calcular el riesgo de alucinación en esta conversión.
- No incluye codificador de visión: el modelo es solo texto, aunque el original Qwen4 pueda contemplar multimodalidad en otras variantes.
- Los tipos de tensor personalizados rompen la portabilidad: el GGUF no es cargable con herramientas GGUF estándar (llama.cpp, Ollama) y exige el worker `asterism-qwen4`, que debe residir junto al ejecutable.
- Requisitos de plataforma estrictos: Linux x86-64; no se documenta soporte para Windows o ARM.
- La cuantización puede introducir degradación respecto al FP8 base; no hay mediciones publicadas que la cuantifiquen.
- Repositorio con 0 descargas y 0 valoraciones: no hay evidencia práctica de uso ni validación independiente.
- Uso comercial permitido por la licencia Apache 2.0, con la obligación de conservar avisos y la licencia original al redistribuir.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gioeleslfierro/qwen4-35b-a3b-asterism
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revisión del modelo base enlazada: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/96ea0a8503cae69ab63ba4710bce595e50d2998e
- Repositorio Asterism: https://github.com/gslf/asterism
