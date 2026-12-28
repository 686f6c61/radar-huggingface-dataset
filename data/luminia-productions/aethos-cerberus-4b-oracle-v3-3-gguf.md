# Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF

## Resumen

AETHOS-Cerberus-4B-Oracle-v3.3-GGUF es un modelo de generación de texto de 4.205.751.296 parámetros (~4,2 mil millones) desarrollado por Luminia Privacy Labs (Luminia-productions) y publicado en formato GGUF cuantizado en Q8_0 (4,48 GB en cuantización pura, según la model card). Su función declarada es la de un sidecar de baja latencia para triaje auxiliar, compresión de trazas y enrutado de herramientas, pensado para ejecutarse en paralelo a un modelo de razonamiento principal (por ejemplo, los Shogun-20B-Apex o Shogun-35B de la misma suite AETHOS).

El modelo está orientado a casos de seguridad, análisis de logs, detección de bucles en trazas multi-paso de agentes y enrutado canónico de llamadas a herramientas, con soporte declarado de 16K de contexto en la invocación de ejemplo. Se distribuye bajo licencia Apache-2.0 y con etiquetas de Ollama, LM Studio y llama.cpp, lo que facilita su despliegue en entornos locales con poca VRAM.

Su relevancia actual radica en que propone un patrón de arquitectura de inferencia en dos niveles (sidecar pequeño + modelo principal) para pipelines agénticos, con énfasis en higiene frente a inyección de prompts y en la reducción del contexto antes de pasarlo a modelos más grandes. La información pública disponible es escasa en cuanto a detalles de entrenamiento y benchmarks verificables externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer, no confirmado en la model card) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica MoE) |
| Longitud de contexto | 16.384 tokens en la invocación de ejemplo (`-c 16384`); el enclave alojado anuncia 256K para el stack completo, no por este checkpoint |
| Tipos de cuantizacion | Q8_0 (repo de 4,5 GB; 4,48 GB según la model card) |
| Idiomas soportados | en, nl, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

No hay información pública detallada sobre la arquitectura interna del modelo: la model card no especifica si emplea un transformer estándar, atención con ventana deslizante, atención lineal ni ningún mecanismo híbrido. Tampoco se detalla el número de capas, dimensiones del estado oculto, número de cabezas de atención ni si se aplicó destilación, poda o cualquier técnica de reducción de parámetros.

Respecto al entrenamiento, la model card no proporciona datos sobre corpus, millones de tokens de entrenamiento, composición del dataset ni uso de RLHF, DPO o RLAIF. Se mencionan capacidades específicas (detección de bucles, compresión de logs, higiene frente a prompt injection) que sugieren un entrenamiento orientado a tareas de razonamiento sobre trazas y seguridad, pero no hay documentación técnica verificable. El SHA-256 del archivo Q8_0 se publica (`a26675a6f549a989515f3cfcf617a9b16a5c1f1f3bf34c90d835500feeb90362`), y existe un harness de evaluación determinista del autor (`aethos-eval-harness`) que permite reproducir los resultados autoinformados.

## Capacidades

- Generación de texto conversacional en inglés, neerlandés y francés.
- Detección autónoma de bucles en trazas multi-paso de agentes y marcado de "fronteras no exploradas" (archivos, endpoints o hipótesis no cubiertas).
- Compresión de logs y dumps de depuración en "handoffs" estructurados con anclaje por hash.
- Higiene frente a prompt injection y enrutado canónico de herramientas hacia esquemas de tool calling.
- Triaje ejecutivo y resúmenes de salida para pipelines de CI/CD.
- Razonamiento matemático y criptográfico en tareas de laboratorio (según autoinforme: 80 % en matemática criptográfica y 60 % en álgebra lineal cuántica).
- Verificación con Z3/SMT en tareas criptográficas (67 %, autoinformado).
- Cumplimiento estricto de esquemas JSON de seguridad (100 %, autoinformado, 3/3).
- Modo `temp=0.0` verificado para comportamiento determinista en el domino evaluado.
- Compatibilidad con Ollama, LM Studio, llama.cpp y endpoints compatibles con OpenAI según las etiquetas del repositorio.

## Casos de uso

- **Sidecar de monitorización de agentes:** se ejecuta en paralelo a un modelo principal (Shogun-20B-Apex o similar) con `-c 16384` para inspeccionar trazas de tool calling y emitir señales de redirección cuando detecta bucles o hipótesis estancadas. Su tamaño (~4,2B) permite coexistir con el modelo principal en una GPU de 6 GB.
- **Compresión de logs en pipelines de CI/CD:** se le entregan logs de compilación y salidas de testers (a menudo de cientos de KB) para producir un resumen estructurado y anclado por hash que el modelo principal consume en lugar del log completo, reduciendo el consumo de contexto.
- **Filtro anti prompt injection en logs no confiables:** se pasa por el modelo el contenido de diffs, issues o logs de usuario antes de exponerlos a un agente principal, aprovechando su entrenamiento declarado en higiene de inyección.
- **Enrutado de herramientas en asistentes:** mapeo de peticiones ambiguas a esquemas de tools canónicos con salida JSON estricta, apropiado cuando se necesita robustez de esquema por encima de la generación libre.
- **Evaluación local en entornos de borde:** despliegue en portátiles con GPU de 6 GB (la model card cita >100 tok/s en una RTX 3060 Laptop) para tareas de triaje sin depender de la nube.
- **Asistencia en auditoría de seguridad con poca latencia:** resúmenes ejecutivos y clasificación de hallazgos en pipelines de auditoría, con la advertencia de que el modelo es un "Research Preview" y no sustituye a un analista humano.
- **Traducción y resumen multilingüe limitado:** generación de texto y resúmenes en inglés, neerlandés y francés (únicamente estos tres idiomas declarados).

## Benchmarks y rendimiento

La model card publica resultados deterministas a `temp=0.0`, en su mayoría en dominios muy acotados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) comparables con otros modelos en la información disponible.

| Prueba (autoinformado, `temp=0.0`) | Resultado |
|---|---|
| Exactitud de esquema JSON de seguridad | 100 % (3/3) |
| Matemática criptográfica | 80 % (4/5) |
| Verificación Z3 / SMT cripto | 67 % (2/3) |
| Álgebra lineal cuántica | 60 % (6/10) |
| Salidas vacías o con fugas (40 tareas) | 0 |

## Requisitos de hardware

- **VRAM estimada:** el checkpoint Q8_0 ocupa ~4,48 GB en disco; con overhead de contexto KV (q8_0, 16K) se recomienda reservar entre 5 y 6 GB de VRAM.
- **GPUs recomendadas:** la model card cita explícitamente una RTX 3060 Laptop con 6 GB como plataforma de referencia (>100 tok/s). Cualquier GPU con ≥6 GB (RTX 3060/4060/4070, etc.) es suficiente; A100/H100 quedan sobredimensionados para el modelo.
- **Consumer GPU:** sí, cabe en GPUs de 6 GB. En 4 GB exigiría cuantizaciones menores (no publicadas en este repo).
- **Opciones de despliegue:** llama.cpp (`llama-server` con `-ngl 99 -c 16384 -ctk q8_0 -ctv q8_0 -fa on --jinja`), Ollama y LM Studio (etiquetas del repo). También es compatible con endpoints OpenAI vía la API hospedada del autor.
- **Latencia y throughput:** >100 tok/s en RTX 3060 Laptop según la model card; no hay cifras publicadas en A100/H100 ni latencias p95. El store anuncia el enclave alojado con 0 VRAM local.

## Comparativa con modelos similares

Comparativa a nivel de tamaño con modelos de ~4B ampliamente disponibles (datos de contexto y licencia; benchmarks no directamente comparables con los del modelo analizado).

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| AETHOS-Cerberus-4B-Oracle-v3.3 | ~4,2B | 16K en ejemplo (256K en stack alojado) | Apache-2.0 | Sidecar de seguridad, routing y compresión de trazas |
| Qwen 2.5-3B / 7B | 3B / 7B | 32K / 128K | Apache-2.0 / otras | Propósito general |
| Llama 3.2-3B | 3,2B | 128K | Llama Community | Propósito general multilingüe |
| Phi-3.5-mini | 3,8B | 128K | MIT | Razonamiento y código |

La ventaja diferencial de Cerberus-4B-Oracle es su especialización declarada en routing, compresión de logs y filtrado de inyección, así como la existencia de un harness determinista reproductible. Sus desventajas frente a los comparables son la ausencia de benchmarks estándar verificables, un contexto declarado menor en la invocación de ejemplo (16K frente a 128K) y un soporte lingüístico limitado a tres idiomas frente a los comparables que cubren decenas.

## Limitaciones y advertencias

- No hay datos públicos sobre el corpus de entrenamiento, por lo que no es posible evaluar sesgos sistemáticos.
- El riesgo de alucinación no está medido con benchmarks estándar; los porcentajes publicados (60-100 %) proceden de conjuntos de evaluación muy pequeños (2-10 tareas) y autoinformados.
- Contexto real limitado a 16K en el exemplo de despliegue; no confirmado si el modelo soporta más sin degradación.
- Idiomas soportados solo en, nl y fr; el español no está declarado.
- La model card indica que se trata de un "Research Preview" y que los motores de producción de Luminia (PALAMEDES) no están liberados públicamente, por lo que el checkpoint abierto puede divergir del servicio comercial.
- La licencia Apache-2.0 permite uso comercial, pero la model card remite a servicios de pago para el stack de producción; conviene leer los términos del repositorio antes de integrarlo en producto.
- Las afirmaciones de "100+ tok/s" y del rendimiento del enclave alojado no han sido verificadas de forma independiente.
- El modelo está diseñado como componente auxiliar, no como sistema de decisión de seguridad autónomo; en tareas críticas requiere validación humana.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF
- Plataforma AETHOS (enclave alojado): https://platform.luminiaproductions.com/
- Benchmarks (24/24 Gauntlet): https://platform.luminiaproductions.com/benchmarks/
- Tienda y hardware: https://luminiaproductions.com/store/
- Web del autor: https://luminiaproductions.com
- SDK Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Harness de evaluación: https://github.com/luminiaproductions-ai/aethos-eval-harness
- Modelo hermano (Shogun-20B-Apex): https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- Modelo hermano (Shogun-35B): https://huggingface.co/Luminia-productions/AETHOS-Shogun-35B-v3.3-GGUF
- CLI: `curl -fsSL https://platform.luminiaproductions.com/downloads/luminia-cli-latest.tar.gz`
