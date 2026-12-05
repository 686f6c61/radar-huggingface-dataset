# DeathSurfing/clauseguard-laya-base-onnx

## Resumen

ClauseGuard Laya base (ONNX) es una exportación al formato ONNX del checkpoint base del modelo Laya, un modelo multilingüe desarrollado por Convai Innovations. Esta exportación la publica el usuario DeathSurfing bajo el identificador `clauseguard-laya-base-onnx` y está pensada para su uso dentro de ClauseGuard, una herramienta de revisión local de contratos. Se trata, por tanto, de un artefacto derivado orientado al despliegue en inferencia local más que de un modelo entrenado específicamente para tareas legales.

El propio autor advierte en la model card que se trata del modelo base, no ajustado para el dominio legal, y que su salida de "riesgo" no constituye una declaración de derecho indio. El modelo expone tres tipos de consulta estructurada: `decision` (accept / redline / escalate), `risk` (low / medium / high / critical) y `review` (yes/no), lo que sugiere un uso como clasificador de cláusulas contractuales dentro de un pipeline mayor.

La relevancia de esta ficha es acotada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, la licencia no está declarada en los metadatos de Hugging Face (aunque el modelo upstream es Apache-2.0) y la información técnica disponible es mínima. El contexto declarado es de 1.024 tokens y el repositorio ocupa 1,3 GB, coherente con un modelo transformer de tamaño pequeño o mediano exportado con pesos fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Laya, exportado a ONNX; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (exportación ONNX con pesos fusionados en `model.onnx.data`) |
| Idiomas soportados | multilingüe (checkpoint `multilingual`; lista concreta de idiomas no disponible) |
| Licencia | no disponible en los metadatos de HF; el modelo upstream es Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), tokenizer en formato JSON |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo Laya más allá de que se trata de un transformer multilingüe. El artefacto publicado es una exportación ONNX con pesos fusionados (fused export), generada con la herramienta `laya-rust/tools/export_onnx.py` del repositorio del proyecto Laya en GitHub. No se dispone de datos sobre el número de parámetros, el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

El repositorio incluye un fichero `rl_agent_config.json`, lo que sugiere que el modelo se integra en un agente con lógica de decisión, aunque no se especifica su contenido ni si el propio checkpoint base fue entrenado con refuerzo. La exportación mantiene el tokenizer separado en `tokenizer/tokenizer.json` y `tokenizer/tokenizer_config.json`, y requiere el fichero `model.onnx.data` para cargar los pesos.

## Capacidades

- Generación y clasificación de texto multilingüe como modelo base.
- Salida estructurada para tres preguntas: `decision` (accept / redline / escalate), `risk` (low / medium / high / critical) y `review` (yes/no).
- Uso previsto en revisión de cláusulas contractuales dentro de ClauseGuard.
- Inferencia local mediante ONNX Runtime (no requiere GPU para modelos de este tamaño, aunque no se confirma).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita (existe `rl_agent_config.json`, pero sin documentación).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Revisión local de contratos: el modelo se carga en ONNX Runtime y clasifica cláusulas con las etiquetas `decision`, `risk` y `review`, permitiendo procesar documentos sin enviar datos a la nube.
- Triaje de cláusulas en pipelines de compliance: cada cláusula se evalúa con `risk` (low/medium/high/critical) para priorizar la revisión humana de las de mayor riesgo.
- Prefiltrado en herramientas de e-discovery legal: el modelo descarta cláusulas con `review=no` antes de pasarlas a un revisor o a un modelo mayor.
- Integración en aplicaciones de escritorio o edge: el formato ONNX y los 1,3 GB permiten empaquetar el modelo en herramientas locales de gestión documental.
- Prototipado de asistentes legales multilingües: al ser un checkpoint multilingüe, sirve como base para experimentar con contratos en varios idiomas antes de un ajuste fino específico.
- Generación de señales para un agente RL: el fichero `rl_agent_config.json` sugiere su uso como política o evaluador dentro de un agente que decide aceptar, redactar de nuevo o escalar una cláusula.
- Evaluación comparativa de exportaciones ONNX: útil para medir latencia y tamaño frente al checkpoint original en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; con un repositorio de 1,3 GB en FP32/FP16 fusionado, la inferencia en CPU es viable para contextos de 1.024 tokens.
- GPU recomendadas: no disponibles; por tamaño, cabría en GPUs consumer (RTX 3060, RTX 4090) si se ejecuta con ONNX Runtime con proveedor CUDA.
- Cabe en GPU consumer: probablemente sí, aunque el dato no está confirmado.
- Opciones de despliegue: ONNX Runtime (principal), potencialmente con `onnxruntime-genai`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ClauseGuard Laya base (ONNX) | no disponible | 1.024 | no disponible (upstream Apache-2.0) | ONNX | HF, 0 descargas |
| Laya base (upstream, Convai Innovations) | no disponible | no disponible | Apache-2.0 | PyTorch (safetensors presumiblemente) | HF |
| Otros clasificadores legales ONNX | no disponible | no disponible | variable | ONNX | variable |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es el modelo base, no ajustado al dominio legal: el autor lo indica explícitamente.
- La salida de `risk` no constituye asesoramiento legal ni una declaración de derecho indio.
- Contexto muy limitado (1.024 tokens), insuficiente para contratos completos; obliga a trocear por cláusulas.
- Licencia no declarada en los metadatos de HF; para uso comercial conviene verificar la licencia del modelo upstream (Apache-2.0) y la del artefacto ONNX.
- Riesgo de alucinación y de clasificaciones erróneas en cláusulas ambiguas o en idiomas no cubiertos por el checkpoint multilingüe.
- Repositorio sin descargas ni likes: no hay evidencia de uso en producción ni de validación por terceros.
- Dependencia del fichero `model.onnx.data`: si falta, el modelo no carga.
- No se documentan sesgos conocidos ni evaluación de robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DeathSurfing/clauseguard-laya-base-onnx
- Modelo upstream (Laya, Convai Innovations): https://huggingface.co/convaiinnovations/laya
- Repositorio GitHub del proyecto Laya: https://github.com/NandhaKishorM/laya
