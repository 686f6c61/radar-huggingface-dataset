# LingweiGu/K2-Horizon-0.9B-v17c-e01

## Resumen

K2-Horizon-0.9B-v17c-e01 es un ajuste fino supervisado (SFT) del modelo base IFM/K2-Horizon-0.9B, publicado por el usuario LingweiGu. Se trata de un checkpoint de inferencia obtenido tras una época de entrenamiento sobre una mezcla de trayectorias de código denominada "v17c", que finalizó en el paso de optimizador 1323. El modelo conserva la arquitectura del modelo base y se distribuye con los pesos en safetensors, la configuración, el tokenizador y la plantilla de chat correspondientes al checkpoint de fin de época.

Con 1.078.285.824 parámetros totales (aproximadamente 1,08 mil millones), se sitúa en la categoría de modelos pequeños, adecuados para despliegue en hardware modesto o en entornos con requisitos de latencia ajustados. La licencia Apache 2.0 facilita su uso comercial y su integración en productos derivados.

La relevancia de esta ficha radica en que se trata de un modelo de nicho, con muy poca documentación pública (254 descargas y ningún "like" en el momento de la consulta), orientado aparentemente al dominio del código mediante SFT sobre trayectorias. No se dispone de información sobre idiomas soportados, datos de entrenamiento detallados ni resultados de benchmarks, por lo que las evaluaciones deben realizarse de forma empírica antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (implementación upstream de Transformers, requiere `trust_remote_code=True`) |
| Parametros totales | 1.078.285.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura del modelo base IFM/K2-Horizon-0.9B, implementada a través del código personalizado de Transformers (`trust_remote_code=True`), lo que implica que la clase de modelo y posibles módulos específicos se cargan desde el repositorio y no desde la librería estándar. No se detalla en la información disponible si se trata de un transformer denso convencional, un MoE o una variante híbrida; el recuento de parámetros (1,08 B) y la ausencia de mención a parámetros activos apuntan a un modelo denso, pero no puede confirmarse.

El entrenamiento consistió en una época de SFT sobre la mezcla "v17c coding trajectory mix", partiendo del checkpoint del modelo base en la revisión `6b4f28e81b8a77c8b44465a93a452eea198d4ceb` y finalizando en el paso de optimizador 1323. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas posteriores de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional: la model card incluye una plantilla de chat, lo que indica soporte para diálogo multi-turno en formato instruct.
- Especialización en código: el ajuste se realizó sobre una mezcla de trayectorias de código, por lo que cabe esperar competencia en generación y edición de código, aunque no se aportan métricas que lo cuantifiquen.
- Razonamiento multi-paso orientado a tareas de programación: el concepto de "trayectorias" sugiere entrenamiento sobre secuencias de acciones o pasos, potencialmente útil para agentes de código.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: no disponibles; no se declaran idiomas soportados.
- Modo de razonamiento explícito (thinking): no disponible en la documentación.

## Casos de uso

- Asistente de código en IDE: el modelo puede integrarse en extensiones de editor para autocompletar funciones, sugerir refactorizaciones y explicar fragmentos, aprovechando su ajuste sobre trayectorias de código y su reducido tamaño para inferencia local.
- Generación de tests unitarios: dado un fragmento de código, puede producir casos de prueba; su especialización en código lo hace adecuado para pipelines de integración continua que generen y validen tests automáticamente.
- Revisión de pull requests: puede resumir cambios y señalar posibles errores en diffs, integrándose en flujos de CI/CD mediante la API de Transformers o servidores de inferencia.
- Chatbot técnico de soporte: con su plantilla de chat, puede gestionar conversaciones multi-turno sobre dudas de programación, aunque la longitud de contexto no está documentada y debe validarse empíricamente.
- Prototipado rápido en entornos con recursos limitados: con 1,08 B de parámetros, es viable en GPU de consumo, lo que permite experimentar con fine-tuning adicional o despliegue en estaciones de trabajo sin infraestructura dedicada.
- Generación de documentación técnica: puede redactar docstrings y documentación a partir de código fuente, como parte de herramientas de documentación automatizada.
- Agente de código de un solo paso: si el entrenamiento sobre trayectorias incluye formato de acciones, podría emplearse en bucles de agente sencillos para tareas acotadas, aunque requiere validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 1,1-1,5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 0,6-1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para este tamaño, aunque pueden usarse para servir múltiples réplicas.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 e incluso GPUs integradas con suficiente memoria compartida, siempre que se cuantice.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es el método documentado; al no publicarse pesos GGUF, llama.cpp u Ollama requerirían conversión previa. vLLM y TGI podrían funcionar si el código personalizado es compatible, lo que debe verificarse.
- Latencia y throughput: no disponibles; al ser un modelo de ~1 B, se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-v17c-e01 | 1,08 B | no disponible | Apache 2.0 | Hugging Face | SFT sobre trayectorias de código; requiere `trust_remote_code` |
| Qwen2.5-Coder-1.5B | 1,5 B | 32 768 tokens (versión base) | Apache 2.0 | Hugging Face | Especializado en código, ampliamente documentado |
| SmolLM2-1.7B | 1,7 B | 8 192 tokens | Apache 2.0 | Hugging Face | Modelo generalista pequeño con instruct |
| DeepSeek-Coder-1.3B | 1,3 B | 16 384 tokens | DeepSeek License | Hugging Face | Especializado en código, requiere aceptar licencia |

La comparación es orientativa: no se dispone de benchmarks del modelo evaluado, por lo que la elección frente a alternativas debe basarse en pruebas propias. Los modelos comparados tienen documentación pública más completa y pesos en formatos estándar ampliamente soportados.

## Limitaciones y advertencias

- Documentación muy escasa: no se declaran idiomas, contexto, datos de entrenamiento ni evaluación, lo que dificulta estimar su calidad real.
- Riesgo de alucinación: como todo modelo generativo pequeño, puede producir código o afirmaciones incorrectas con alta confianza; requiere validación humana y tests automáticos.
- Dependencia de código personalizado: `trust_remote_code=True` implica ejecutar código del repositorio; conviene auditar dicho código antes de usarlo en producción.
- Sin pesos cuantizados oficiales: la conversión a GGUF u otros formatos corre por cuenta del usuario y puede no ser trivial si la arquitectura es no estándar.
- Sesgos desconocidos: al no documentarse la composición del dataset, no pueden evaluarse sesgos de género, idioma o dominio.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que el modelo base IFM/K2-Horizon-0.9B tenga una licencia compatible; la model card no detalla la licencia del base.
- Fecha de creación futura en los metadatos (2026-11-30): conviene tratar los metadatos con cautela y verificar la integridad del repositorio.
- Sin garantías de soporte: al ser un modelo de nicho con cero "likes" y pocas descargas, la comunidad y el mantenimiento son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LingweiGu/K2-Horizon-0.9B-v17c-e01
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B/tree/6b4f28e81b8a77c8b44465a93a452eea198d4ceb
- Repositorio del modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
