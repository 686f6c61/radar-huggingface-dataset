# Denisijcu/vertex-attention-2b-gguf

## Resumen

Vertex Attention 2B (GGUF) es un ajuste fino del modelo base google/gemma-2-2b-it, desarrollado por Denis Sanchez Leyva (Vertex Coders LLC). Está especializado en analítica de atención en retail físico y concesionarios de automoción: recibe telemetría numérica agregada de tráfico y tiempo de permanencia por zonas y la transforma en informes ejecutivos estructurados en JSON. Se distribuye como archivo GGUF cuantizado en Q4_K_M (1,59 GB) para inferencia local.

El modelo no procesa vídeo ni imágenes directamente: trabaja únicamente sobre JSON numérico agregado (visitas, engagement, segundos medios y máximos, atención total), lo que elimina el tratamiento de píxeles y datos personales. Su función es actuar como núcleo de inferencia local dentro de Vertex Vision MCP, ejecutándose en paralelo con pipelines de visión por computador (YOLO) en GPUs de consumo.

Con 2.614.341.888 parámetros totales y una ventana de contexto entrenada de 2048 tokens (4096 recomendados en tiempo de ejecución), el modelo está pensado para despliegues en el borde con requisitos de privacidad estrictos. La relevancia actual reside en su huella reducida (~1,8 GB de VRAM en la práctica) y en su salida JSON estricta, que lo hace apto para integrarse en pipelines automatizados sin post-procesado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), ajuste fino QLoRA |
| Parámetros totales | 2.614.341.888 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 entrenada / 4096 recomendada en ejecución |
| Tipos de cuantización | Q4_K_M (GGUF); el modelo base admite otros formatos GGUF no publicados en este repo |
| Idiomas soportados | Español (es) |
| Licencia | Gemma (términos de uso de Google) |
| Formato de pesos | GGUF (`vertex-attention-2b.Q4_K_M.gguf`, 1,59 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-2-2b-it (vía unsloth/gemma-2-2b-it-bnb-4bit) y se ajusta mediante QLoRA supervisado (SFT) con Unsloth y TRL. La configuración declarada es r=16, alpha=16, 3 épocas, learning rate 2e-4 y schedule coseno, sobre cuantización de 4 bits. La arquitectura subyacente es la de Gemma 2, un transformer decoder-only con atención por ventanas alternada y atención global, aunque la model card no detalla modificaciones estructurales adicionales.

El dataset de entrenamiento consta de 358 ejemplos curados: trazas reales de producción en DuckDB destiladas desde google/gemma-4-12b-qat, más 350 escenarios equilibrados de retail y concesionarios multi-zona. No se menciona entrenamiento con RLHF ni DPO. La innovación principal no es arquitectónica sino de contrato de salida: el modelo emite JSON crudo sin envoltorios Markdown, con un esquema fijo de cinco claves (`resumen`, `ranking`, `oportunidades`, `alertas`, `recomendaciones`) y guardarraíles estadísticos que marcan muestras insuficientes cuando `total_visits < 15`.

## Capacidades

- Generación de informes ejecutivos en JSON estricto y parseable, sin texto adicional ni bloques de código Markdown.
- Análisis de telemetría agregada multi-zona: visitas, engagement, tiempos medios y máximos, atención total por zona.
- Ranking de zonas por rendimiento y detección de zonas frías o de baja retención.
- Generación de oportunidades comerciales y recomendaciones operativas a partir de patrones cuantitativos.
- Guardarraíles estadísticos: aviso automático ante tamaños de muestra insuficientes.
- Modo JSON estricto (json-mode) orientado a integración programática.
- Capacidad conversacional heredada del modelo base, limitada al dominio de analítica de retail.
- No soporta tool calling nativo, agentes multi-paso, visión ni audio de forma declarada.
- Multilingüe limitado: entrenado y orientado a español.

## Casos de uso

- Analítica de atención en concesionarios: el modelo recibe la telemetría por zona (por ejemplo, Carro A, Carro B, Carro C) y devuelve un ranking con lectura cuantitativa, identificando qué vehículos retienen más atención y cuáles generan tráfico sin conversión.
- Retail físico multi-zona: a partir de datos agregados de dwell-time, el modelo genera recomendaciones de señalización, disposición de suelo y acciones de asesores comerciales, con alertas ante anomalías.
- Despliegue en el borde con privacidad estricta: al operar solo sobre JSON numérico y no sobre píxeles, permite cumplir requisitos de cero PII en entornos donde no se pueden enviar datos a la nube.
- Ejecución concurrente con visión por computador: con ~1,8 GB de VRAM en Q4_K_M, deja más de 4 GB libres en GPUs de 6 GB para ejecutar en paralelo YOLO u otros pipelines de tracking.
- Informes periódicos automatizados: integrado en un servidor local compatible con la API de OpenAI (LM Studio en el puerto 1234), puede alimentar dashboards o sistemas de reporting con salida JSON lista para parsear.
- Prototipado rápido de asistentes analíticos de dominio: su contrato de salida fijo y su temperatura baja recomendada (0,1) facilitan pruebas de integración en pipelines de datos sin necesidad de post-procesado.
- Sustitución de modelos mayores en producción: según el benchmark local del autor, ofrece una latencia de 7,4 s frente a 71,8 s del modelo profesor en una GTX 1660 Ti, lo que lo hace viable para ciclos de análisis casi en tiempo real en hardware de consumo.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados (`results: []`). La model card incluye un benchmark local de latencia y huella de memoria, no de calidad:

| Métrica | Profesor (google/gemma-4-12b-qat) | Alumno (vertex-attention-2b.Q4_K_M) |
|---|---|---|
| Latencia extremo a extremo | 71.820 ms (71,8 s) | 7.458 ms (7,4 s) |
| Aceleración | 1,0x (base) | 9,6x más rápido |
| Huella de VRAM | Desbordamiento a CPU (>6 GB) | ~1,8 GB de VRAM |
| Formato de salida | Envuelto en bloque de código json | JSON válido crudo |

Condiciones del benchmark: Windows 11, NVIDIA GeForce GTX 1660 Ti (6 GB VRAM), LM Studio, temperature=0,1, max_tokens=512, offload 100% a GPU. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,8 GB en Q4_K_M según la medición del autor; ~1,6 GB según la model card.
- GPU recomendadas: cualquier GPU de consumo con al menos 6 GB de VRAM para ejecución concurrente con visión (el autor cita GTX 1660 Ti); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB o más (GTX 1660 Ti, RTX 2060, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: LM Studio (recomendado por el autor, servidor local en el puerto 1234 compatible con la API de OpenAI), Ollama, llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput: 7,4 s de latencia extremo a extremo con max_tokens=512 y temperature=0,1 en GTX 1660 Ti; no se publican cifras de throughput (tokens/s).
- Nota de plantilla: Gemma 2 no soporta rol `system` nativo; las instrucciones de sistema deben anteponerse al primer mensaje `user`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vertex-attention-2b-gguf | 2,61 B | 2048 / 4096 | Analítica de retail, JSON estricto, español | Gemma | GGUF en Hugging Face |
| google/gemma-2-2b-it | 2,61 B | 8192 (modelo base) | Propósito general, instrucciones | Gemma | Safetensors y GGUF en Hugging Face |
| google/gemma-4-12b-qat | ~12 B (no confirmado) | no disponible | Profesor de destilación citado por el autor | no disponible | no disponible |

La comparación con el modelo base es la más directa: vertex-attention-2b reduce el contexto efectivo (2048 entrenados frente a los 8192 del Gemma 2 2B original) y restringe el dominio y el idioma, a cambio de una salida JSON estricta y guardarraíles estadísticos específicos. No se dispone de datos de benchmarks que permitan comparar calidad frente a alternativas.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente para analítica de atención en retail y concesionarios; su rendimiento fuera de ese dominio no está validado.
- Contexto limitado: 2048 tokens entrenados, lo que restringe el volumen de telemetría procesable en una sola llamada.
- Idioma: solo español; no se declara soporte multilingüe.
- Dataset pequeño: 358 ejemplos de entrenamiento, lo que aumenta el riesgo de sobreajuste al esquema y a los patrones concretos del dataset.
- Riesgo de alucinación: aunque las instrucciones exigen usar solo cifras presentes en el JSON de entrada, no hay garantía técnica de que el modelo no invente datos; se recomienda validación programática de la salida.
- Sin benchmarks de calidad publicados: no hay evidencia de rendimiento en MMLU, HumanEval u otras pruebas estándar.
- Licencia Gemma: el uso comercial está sujeto a los términos de uso de Google para la familia Gemma, que incluyen restricciones y obligaciones de atribución.
- Dependencia del prompt: el comportamiento correcto depende de anteponer las instrucciones de sistema al primer mensaje `user` (Gemma 2 no tiene rol `system` nativo).
- Sin soporte declarado de tool calling, agentes multi-paso, visión ni audio.
- Advertencia de producción: la temperatura baja (0,1) es necesaria para mantener la salida JSON estricta; temperaturas altas pueden romper el contrato de formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Denisijcu/vertex-attention-2b-gguf
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Modelo base cuantizado usado en entrenamiento: https://huggingface.co/unsloth/gemma-2-2b-it-bnb-4bit
- Vertex Coders LLC: https://vertexcoders.com
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
