# eason661/net-diver-v3

## Resumen

Net Diver v3 es un modelo de lenguaje especializado en configuración y resolución de problemas de redes con eNSP (VRP) de Huawei, desarrollado por el usuario eason661 como un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-4B-Instruct-2507. Su propósito es servir como asistente técnico que genera comandos VRP de Huawei, diagnostica configuraciones y corrige errores, evitando el uso de comandos de Cisco en las respuestas.

El modelo se distribuye en formato GGUF con cuantización Q4_K_M, lo que permite ejecutarlo de forma completamente local y sin conexión en equipos modestos, como un portátil con GPU RTX 5060 de 8 GB de VRAM. Con 4.022 millones de parámetros, una ventana de contexto de 4096 tokens (configurada en el ejemplo de uso) y soporte exclusivo para chino (zh), está orientado a estudiantes y operadores de laboratorios de redes que trabajan con dispositivos emulados de Huawei.

El ajuste se realizó mediante QLoRA sobre 2210 muestras de instrucciones derivadas de un manual de laboratorio de redes, con resultados autoevaluados que mejoran sustancialmente los del modelo base sin ajustar (16.0/18 frente a 8.0/18 en un conjunto de 18 preguntas cerradas). Su relevancia actual radica en que demuestra que un modelo de 4B cuantizado puede ejecutarse en hardware de consumo y ofrecer asistencia técnica especializada y consistente en un dominio vertical.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), ajuste QLoRA sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 (~4.02B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de despliegue) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.02 mil millones de parámetros. El ajuste se realizó mediante QLoRA con r=16, alpha=32, capas all-linear, durante 3 épocas con una tasa de aprendizaje de 6e-5 y pérdida centrada en las respuestas del asistente (assistant-only loss). El entrenamiento se llevó a cabo en una GPU RTX 5060 Laptop con 8 GB de VRAM, con una duración aproximada de 3 horas.

Los datos de entrenamiento consisten en 2210 muestras de instrucciones construidas a partir de variantes reescritas de un manual de laboratorio de «网络系统建设与运维（中级）» y sus preguntas simuladas, muestras generadas paramétricamente y ejemplos de corrección de errores por contraste entre comandos de Cisco y de Huawei. La información indica que el texto original del manual no se introdujo directamente en el entrenamiento. No se detallan en la información disponible métodos de alineación adicionales como RLHF o DPO, ni innovaciones técnicas específicas del ajuste más allá del procedimiento QLoRA descrito.

## Capacidades

- Generación de configuración de red en comandos VRP de Huawei para los dispositivos emulados en eNSP (S3700/S5700, AR1220/AR2220).
- Generación de bloques de comandos listos para pegar, seguidos de comandos de verificación `display` y una breve explicación de hasta 3 líneas.
- Resolución de problemas de configuración de red (troubleshooting), con corrección de errores entre comandos de Cisco y Huawei.
- Estructuración consistente de respuestas según el formato aprendido (bloque de comandos, verificación y explicación).
- Cumplimiento de restricciones explícitas: uso exclusivo de comandos Huawei, respeto a la sensibilidad de mayúsculas de `sysname` y a la numeración de interfaces, y expansión puerto a puerto de configuraciones Trunk/Access.
- Inclusión completa de esqueletos de configuración (`system-view`, `return`, `save`).
- Capacidades multilingües limitadas al chino; no se indica soporte para otros idiomas.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- **Generación de configuración de switches y routers en laboratorios de red**: el modelo produce bloques de comandos VRP listos para pegar en dispositivos eNSP, reduciendo la necesidad de consultar la documentación y aplicando la restricción de comandos exclusivamente Huawei.
- **Corrección de configuraciones con comandos de Cisco**: las muestras de entrenamiento incluyen pares de corrección Cisco/Huawei, por lo que el modelo puede transformar configuraciones erróneas o incorrectamente interpoladas a sintaxis VRP válida.
- **Asistente dentro de una aplicación de estudio de exámenes de redes**: la aplicación NetDiver (repositorio GitHub eason661/NetDiver-) importa archivos `.paper`, analiza configuraciones y copia comandos puros, integrándose con el modelo para generar respuestas a preguntas de examen.
- **Verificación automatizada de configuraciones**: el modelo estructura sus respuestas con comandos `display` de verificación, lo que facilita la creación de flujos de validación junto con comprobaciones estáticas (lint) en entornos docentes.
- **Soporte técnico de primer nivel en entornos aislados**: al ejecutarse en formato GGUF con llama.cpp u Ollama y sin conexión, puede desplegarse en aulas o laboratorios sin acceso a internet para asistir a estudiantes con comandos VRP.
- **Formación de administradores de red en dispositivos VRP5**: el modelo está especializado en el conjunto de comandos VRP5 de dispositivos antiguos (S3700/S5700, AR1220/AR2220), adecuado para itinerarios formativos centrados en estos equipos.
- **Benchmarking y evaluación de modelos especializados**: por su tamaño reducido y cuantización Q4_K_M, puede emplearse como referencia en proyectos de evaluación de modelos verticales de código de red en hardware de consumo.

## Benchmarks y rendimiento

| Evaluación | Net Diver v3 | Modelo base (Qwen3-4B-Instruct-2507 sin ajuste) | Net Diver v2 |
|---|---|---|---|
| Conjunto cerrado de 18 preguntas | 16.0/18 | 8.0/18 | No disponible |
| Conjunto complex_20 (multiatributo) | 15.5/20 | No disponible | 9.0/20 |
| Completitud de esqueleto de configuración (system-view / return / save) | 100 % | No disponible | No disponible |
| Uso de comandos de Cisco | 0 | No disponible | No disponible |

Los resultados proceden de evaluaciones propias del autor sobre un conjunto de preguntas congelado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con cuantización GGUF Q4_K_M, el archivo ocupa aproximadamente 2.5 GB (tamaño del repositorio), por lo que el modelo cabe en GPUs con 3-4 GB de VRAM disponibles.
- **GPU recomendadas**: por su tamaño, cualquier GPU con al menos 4 GB de VRAM es suficiente; el autor entrenó el ajuste en una RTX 5060 Laptop con 8 GB. No se requieren A100, H100 ni tarjetas de centro de datos.
- **Compatibilidad con GPU de consumo**: sí, cabe en GPUs de consumo modestas, incluida la RTX 5060 Laptop de 8 GB usada en el entrenamiento.
- **Opciones de despliegue**: `llama.cpp` mediante `llama-server -m netdiver-v3-Q4_K_M.gguf -c 4096 --temp 0.15`; Ollama mediante el archivo `Modelfile.v3` incluido en el repositorio; y aplicación NetDiver (Release del repositorio GitHub) colocando el archivo del modelo en el directorio `models`.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Net Diver v3 | ~4.02B | 4096 (ejemplo) | Configuración de red eNSP/VRP de Huawei | Apache-2.0 | Hugging Face (GGUF) |
| Qwen3-4B-Instruct-2507 (base) | ~4.02B | No disponible en la ficha | Modelo generalista | Apache-2.0 | Hugging Face |
| Net Diver v2 | No disponible | No disponible | Configuración eNSP/VRP de Huawei | No disponible | No disponible en esta búsqueda |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada más allá del modelo base y la versión previa v2 del mismo proyecto.

## Limitaciones y advertencias

- El modelo está entrenado únicamente con datos en chino y su comunidad de origen es china; el uso en castellano u otros idiomas no está soportado explícitamente.
- Las pruebas de entrenamiento y evaluación se realizaron sobre conjuntos propios del autor; no hay validación externa independiente.
- En configuraciones con 5 a 7 características superpuestas en un mismo dispositivo pueden producirse omisiones; se recomienda complementar con comprobaciones estáticas (lint).
- Existen errores ocasionales en detalles como la máscara inversa de ACL y la mezcla de modos DHCP; los comandos deben revisarse antes de pegarse.
- El modelo está especializado exclusivamente en el conjunto de comandos VRP5 de dispositivos eNSP antiguos (S3700/S5700, AR1220/AR2220), no en versiones más recientes de VRP ni en otros fabricantes.
- Aunque la licencia declarada es Apache-2.0, la model card indica que el modelo es un producto de ajuste personal para fines de aprendizaje y que los datos de entrenamiento son variantes reescritas de material de manual, por lo que se indica explícitamente que no se utilice con fines comerciales.
- Como todo modelo generativo de lenguaje, existe riesgo de alucinación en comandos y parámetros; la temperatura recomendada (0.15) reduce la variabilidad, pero no elimina el riesgo.
- El prompt del sistema debe coincidir exactamente con el usado en entrenamiento para obtener el comportamiento esperado.
- El número de descargas y me gusta en Hugging Face es cero, por lo que no existen indicios externos de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eason661/net-diver-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio GitHub de la aplicación NetDiver: eason661/NetDiver- (la URL completa no se ha proporcionado en la información disponible)
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, demos) adicionales.
