# mradermacher/TinyRTL-1.5B-GGUF

## Resumen

TinyRTL-1.5B es un modelo de lenguaje especializado en la generación de código de descripción de hardware, concretamente Verilog y RTL (register-transfer level), desarrollado originalmente por liangtaodai03 y distribuido en formato GGUF por mradermacher. El modelo parte de una base de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) y está afinado mediante GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, para tareas de diseño y generación de circuitos digitales.

La relevancia de este modelo radica en su especialización vertical: frente a modelos generalistas de mayor tamaño, TinyRTL-1.5B está orientado a un dominio técnico concreto como es el diseño de hardware, lo que permite desplegarlo en entornos con recursos limitados. Su licencia Apache 2.0 facilita el uso comercial y la integración en herramientas de EDA (electronic design automation).

Esta ficha documenta la versión cuantizada en GGUF publicada por mradermacher, que ofrece múltiples niveles de cuantización (desde Q2_K hasta f16) para adaptarse a distintos presupuestos de memoria. El modelo está etiquetado únicamente para inglés y su pipeline no está especificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, inferido por el formato transformers/GGUF) |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención, etc.). Por el formato de publicación (transformers y GGUF) y el tamaño de parámetros, se trata de un transformer decoder-only de aproximadamente 1,5 mil millones de parámetros. El tag `grpo` en la model card indica que el modelo fue afinado mediante Group Relative Policy Optimization, una variante de aprendizaje por refuerzo con preferencias que optimiza directamente recompensas verificables, adecuada para tareas con corrección objetiva como la generación de código de hardware.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO más allá del GRPO mencionado. El modelo está especializado en Verilog y RTL, según los tags `verilog`, `rtl`, `hardware` y `code`. La versión documentada aquí es una cuantización estática (static quants) generada por mradermacher; el autor indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicación.

## Capacidades

- Generación de código Verilog y descripciones RTL para diseño de circuitos digitales.
- Razonamiento técnico orientado a tareas de hardware y electrónica digital.
- Generación de código en el dominio de EDA (electronic design automation).
- Capacidad conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte multilingüe limitado al inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Generación asistida de módulos Verilog: el modelo puede producir descripciones RTL a partir de especificaciones en lenguaje natural, útil en flujos de diseño de FPGA y ASIC donde se parte de requisitos funcionales.
- Autocompletado de código en editores de HDL: integrado vía llama.cpp u Ollama, puede sugerir bloques always, asignaciones y máquinas de estados mientras el ingeniero escribe.
- Generación de testbenches: el modelo puede redactar bancos de pruebas en Verilog para validar módulos, reduciendo el trabajo manual de verificación.
- Documentación de bloques RTL: dado un fragmento de código Verilog, puede generar comentarios y descripciones textuales del comportamiento del circuito.
- Prototipado rápido en entornos educativos: al caber en GPUs de consumo con cuantizaciones Q4, es viable en laboratorios docentes para prácticas de diseño digital.
- Integración en pipelines de CI para HDL: puede usarse como paso de generación o revisión de código en flujos automatizados, con las cautelas propias de un modelo pequeño.
- Exploración de variantes de diseño: permite generar alternativas de implementación de un mismo módulo para comparar enfoques arquitectónicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización):
  - Q2_K: ~0,8 GB de pesos.
  - Q4_K_M: ~1,1 GB de pesos.
  - Q5_K_M: ~1,2 GB de pesos.
  - Q8_0: ~1,7 GB de pesos.
  - f16: ~3,2 GB de pesos.
  - Añadir overhead de contexto KV cache según la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo (incluso integradas con suficiente memoria compartida para Q2/Q4).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia categórica, se trata de un modelo especializado en Verilog/RTL de ~1,5 B de parámetros, una categoría poco poblada; no se aportan datos de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| TinyRTL-1.5B | ~1,5 B | no disponible | apache-2.0 | Verilog / RTL |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de tamaño reducido (~1,5 B): la calidad en tareas complejas de generación de código HDL puede ser inferior a la de modelos generalistas de mayor tamaño.
- Riesgo de alucinación: puede generar sintaxis Verilog inválida o construcciones no sintetizables; se recomienda validación con herramientas EDA antes de usar el código en producción.
- Idiomas: solo se declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no documentada; secuencias largas de código pueden degradar la coherencia.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S/Q4_K_M como equilibrio y Q8_0 para máxima calidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- No se documentan sesgos específicos; al ser un modelo de dominio técnico, los sesgos relevantes serían los del corpus de código de entrenamiento (no disponible).

## Enlaces

- [Modelo cuantizado en Hugging Face (mradermacher/TinyRTL-1.5B-GGUF)](https://huggingface.co/mradermacher/TinyRTL-1.5B-GGUF)
- [Modelo base (liangtaodai03/TinyRTL-1.5B)](https://huggingface.co/liangtaodai03/TinyRTL-1.5B)
- [Página de descargas del autor para este modelo](https://hf.tst.eu/model#TinyRTL-1.5B-GGUF)
- [FAQ y solicitudes de cuantización de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [README de referencia de TheBloke sobre uso de GGUF](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Notas de Artefact2 sobre cuantizaciones](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
