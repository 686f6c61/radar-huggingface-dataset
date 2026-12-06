# HilbertRaum/Qwen3.5-9B-UD-Q4_K_XL-GGUF

## Resumen

Este repositorio contiene una copia sin modificaciones del archivo GGUF `Qwen3.5-9B-UD-Q4_K_XL.gguf`, una cuantización de 4 bits (Q4_K_XL, variante "Unsloth Dynamic") del modelo base Qwen3.5-9B de Alibaba Qwen. El archivo original fue producido por Unsloth en su repositorio `unsloth/Qwen3.5-9B-GGUF` y redistribuido por HilbertRaum para garantizar la disponibilidad de la versión exacta que su aplicación de escritorio ha validado y selecciona automáticamente para equipos con 16-23 GB de memoria RAM y GPUs de 8 GB.

El modelo base cuenta con 8.953.803.264 parámetros (aproximadamente 9 mil millones) y está orientado a generación de texto conversacional. Esta ficha describe la cuantización concreta publicada en este repositorio, no el modelo base original, del cual no se dispone de especificaciones detalladas de arquitectura, contexto o datos de entrenamiento en la información proporcionada.

La relevancia de este artefacto es práctica: permite ejecutar un modelo de 9B parámetros en hardware de consumo mediante llama.cpp, con un tamaño de archivo de 6,0 GB y requisitos declarados de 12 GB de RAM mínimos (16 GB recomendados) o una GPU de 8 GB. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; la model card no detalla la arquitectura interna) |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso con llama.cpp emplea `-c 8192` |
| Tipos de cuantizacion | GGUF Q4_K_XL (Unsloth Dynamic), un único archivo en el repo |
| Idiomas soportados | no disponible oficialmente; el benchmark de HilbertRaum evalúa tareas en alemán e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |
| Tamano del archivo | 6,0 GB (`Qwen3.5-9B-UD-Q4_K_XL.gguf`) |
| SHA-256 | `6f5d30666c2d8ae16a306e616d95341dcf3cc46810df84d7e6f5a7d1e4c1b293` |
| Revision de origen | `3885219b68` (repo `unsloth/Qwen3.5-9B-GGUF`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.5-9B en la documentación proporcionada: la model card de este repositorio se limita a describir la cuantización y su papel dentro de la aplicación HilbertRaum. No se indican datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación.

La innovación técnica documentada en este repositorio es la cuantización en sí: se trata de una variante Q4_K_XL de Unsloth Dynamic, generada con imatrix (según los tags del repositorio), que aplica presupuestos de bits diferenciados por capa para preservar la calidad en las partes más sensibles del modelo. El resultado es un archivo de 6,0 GB que, según el benchmark del redistribuidor, mantiene una calidad de respuesta de 86,1 sobre 100 en su prueba interna, frente a otros 28 archivos de modelo evaluados con el mismo protocolo.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecución local íntegra mediante llama.cpp, sin conexión a servicios externos.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite exponer el modelo a través de una API compatible con OpenAI mediante `llama-server`.
- Soporte de plantillas de chat Jinja (`--jinja` en el ejemplo de invocación).
- Capacidades multilingües: el benchmark del redistribuidor mide tareas en alemán (84,6/100) e inglés (89,0/100); no se documentan otros idiomas.
- Tool calling, function calling, modo de razonamiento extendido, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional de escritorio totalmente offline: la aplicación HilbertRaum descarga y verifica este archivo por SHA-256 y lo ejecuta en local, de modo que conversaciones multi-turno se procesan sin enviar datos a terceros; adecuado para usuarios con requisitos de privacidad.
- Despliegue en estaciones de trabajo con GPU de 8 GB: el archivo cabe íntegramente en una tarjeta de 8 GB con la configuración de arranque de la app, lo que permite servir un modelo de 9B en equipos de gama media sin cuantizaciones más agresivas.
- Servicio de API local para desarrollo: mediante `llama-server -m Qwen3.5-9B-UD-Q4_K_XL.gguf --jinja -c 8192` se puede exponer un endpoint compatible con clientes que hablan el protocolo de OpenAI, útil para prototipar aplicaciones antes de migrar a infraestructura mayor.
- Procesamiento por lotes de textos en inglés y alemán: el benchmark interno reporta buena calidad en ambas lenguas, por lo que resulta razonable para tareas de resumen, clasificación o reescritura en esos idiomas en entornos con recursos limitados.
- Evaluación comparativa de cuantizaciones: al ser una copia verificable de un archivo concreto de Unsloth, sirve como referencia reproducible para comparar Q4_K_XL frente a otras cuantizaciones del mismo modelo base.
- Integración en pipelines de CI para pruebas de regresión de prompts: un modelo de 9B en 6 GB puede ejecutarse en runners con 16 GB de RAM para validar cambios en plantillas o system prompts sin depender de APIs externas.

## Benchmarks y rendimiento

El único benchmark disponible es el interno de HilbertRaum, que evalúa calidad de respuesta (no velocidad) con siete tareas en alemán e inglés, 5.700 peticiones por modelo, ejecutado con llama.cpp. La tabla siguiente reproduce los datos publicados para este archivo:

| Metrica | Resultado |
|---|---|
| Calidad global (0-100) | 86,1 |
| Aleman | 84,6 |
| Ingles | 89,0 |
| Ranking entre 29 archivos | 14 |

El propio autor advierte que se trata de una sola ejecución por modelo y que diferencias de uno o dos puntos no constituyen una clasificación fiable. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB para ejecución completa en GPU según la model card; el archivo pesa 6,0 GB.
- RAM: 12 GB mínimo, 16 GB recomendado para ejecución en CPU o con offload parcial.
- GPU recomendadas: cualquier tarjeta con 8 GB o más de VRAM (el autor cita "8 GB graphics card" sin modelo concreto); no se especifican A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores.
- Opciones de despliegue: llama.cpp (`llama-server`), aplicación HilbertRaum; compatibilidad con endpoints. No se confirma soporte de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; el benchmark mide calidad, no velocidad.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos comparables (parámetros, contexto, rendimiento o licencia) más allá de la mención de que 29 archivos participaron en el benchmark interno de HilbertRaum, sin detallar cuáles ni sus resultados.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; deben asumirse los riesgos habituales de los modelos de lenguaje entrenados con datos web.
- Riesgo de alucinación no cuantificado en la información disponible; el benchmark mide calidad de respuesta, no veracidad factual.
- Longitud de contexto no especificada; el ejemplo de uso fija 8.192 tokens, pero no se confirma que sea el máximo soportado por el modelo base.
- Idiomas: solo se han evaluado alemán e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Este repositorio es una copia de reserva: el autor indica que la aplicación descarga actualmente desde la fuente original (Unsloth) y que esta copia se mantiene para garantizar disponibilidad; conviene verificar el SHA-256 antes de usarla.
- La cuantización Q4_K_XL introduce pérdida de precisión respecto al modelo en FP16; la calidad medida (86,1/100) corresponde a esta variante, no al modelo original.
- Licencia Apache 2.0: permite uso comercial, pero el crédito del modelo corresponde a sus creadores (Qwen) y el de la cuantización a Unsloth, no al redistribuidor.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/HilbertRaum/Qwen3.5-9B-UD-Q4_K_XL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio original de la cuantización (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Benchmark y metodología de HilbertRaum: https://hilbertraum.ai/en/benchmark/
- Sitio de HilbertRaum: https://hilbertraum.ai
