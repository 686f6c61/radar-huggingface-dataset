# LuaMind/LuaMind-1.7B

## Resumen

LuaMind-1.7B es un ajuste fino (finetune) del modelo Qwen3-1.7B de Alibaba, publicado por el usuario LuaMind en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en la generación de scripts Lua, según indica su propia model card, y se distribuye en formato safetensors con un total de 1.720.574.976 parámetros.

Se trata de un modelo derivado de la familia Qwen3, por lo que hereda la arquitectura transformer de Qwen3-1.7B y su ventana de contexto, aunque la model card no aporta detalles técnicos adicionales sobre el proceso de ajuste, los datos utilizados ni las capacidades exactas. El repositorio tiene un tamaño de 3,5 GB y, en el momento de la consulta, no registra descargas ni likes.

Su relevancia es limitada dentro del ecosistema: se trata de un modelo de nicho orientado a un lenguaje de programación concreto (Lua), con documentación mínima y sin benchmarks publicados. Resulta útil como caso de estudio de finetuning ligero sobre Qwen3, pero no hay evidencia pública de su rendimiento frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B; detalles no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se espera compatibilidad con cuantizaciones estándar de Qwen3, no confirmado por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros aproximados de la familia Qwen3. La model card no especifica la arquitectura interna, la longitud de contexto nativa, ni si se aplicaron técnicas como decodificación especulativa o atención lineal; estos datos deben consultarse en la documentación del modelo base Qwen3-1.7B.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos, ni si se emplearon técnicas de alineación como RLHF, DPO o SFT. La única indicación del autor es que el modelo está optimizado para "escribir scripts Lua simples", lo que sugiere un finetune supervisado sobre datos de código Lua, aunque esto no está confirmado explícitamente.

## Capacidades

- Generación de texto en inglés.
- Generación de código, presumiblemente orientado a Lua según la model card ("Perfect for coding simple Lua scripts").
- Capacidades heredadas de Qwen3-1.7B (razonamiento, matemáticas, tool calling, modo thinking con etiquetas think) no confirmadas explícitamente por el autor tras el finetune.
- Soporte multilingüe limitado al inglés según los metadatos.
- No se documentan capacidades de visión, audio ni agentes multi-paso.

## Casos de uso

- Generación de scripts Lua sencillos: el modelo puede producir fragmentos de código Lua para tareas básicas como manipulación de tablas, bucles o funciones auxiliares, aprovechando su ajuste específico sobre este lenguaje.
- Prototipado rápido en proyectos con Lua: útil para desarrolladores que trabajan con motores como LÖVE, Roblox o Neovim y necesitan borradores de código que luego revisan manualmente.
- Asistencia educativa en Lua: puede servir como apoyo para explicar o generar ejemplos de sintaxis Lua en entornos de aprendizaje, siempre con revisión humana.
- Integración en pipelines de generación de código: al estar en formato safetensors y derivar de Qwen3, puede cargarse con librerías estándar (transformers, vLLM) para servir completaciones en un editor o herramienta interna.
- Experimentación académica con finetunes ligeros: útil como referencia para estudiar cómo un finetune de 1.7B parámetros sobre un dominio concreto afecta al rendimiento respecto al modelo base.
- Despliegue en entornos con recursos limitados: su tamaño (1.7B) permite ejecutarlo en GPU de consumo con cuantización, aunque no hay datos publicados de latencia ni throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5-4 GB (1,72B parámetros × 2 bytes + overhead).
- VRAM estimada en cuantización 8 bits: aproximadamente 2-2,5 GB.
- VRAM estimada en cuantización 4 bits: aproximadamente 1,2-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: transformers, vLLM, llama.cpp (requiere conversión a GGUF), Ollama (el autor anuncia versión "soon", no disponible aún), TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LuaMind-1.7B | 1,72B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | Benchmarks publicados por Alibaba (no incluidos aquí) | Apache 2.0 | Hugging Face |
| CodeLlama-7B | 7B | 16K (según variante) | Benchmarks públicos de código | Llama 2 Community License | Hugging Face |
| StarCoder2-3B | 3B | 16K | Benchmarks públicos (HumanEval, etc.) | BigCode OpenRAIL-M | Hugging Face |

La comparativa directa con CodeLlama o StarCoder2 no es del todo equivalente, ya que estos últimos cubren múltiples lenguajes y tienen benchmarks publicados, mientras que LuaMind-1.7B está especializado en Lua y carece de evaluación pública. Frente a su modelo base Qwen3-1.7B, no hay datos que permitan afirmar una mejora medible en tareas de código Lua.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia pública de que el finetune mejore al modelo base en generación de código Lua ni de que no degrade otras capacidades.
- Documentación mínima: la model card no detalla datos de entrenamiento, hiperparámetros ni proceso de ajuste, lo que dificulta evaluar su calidad y reproducibilidad.
- Riesgo de alucinación: como todo modelo de 1.7B, puede generar código Lua sintácticamente incorrecto o APIs inexistentes; requiere revisión humana en producción.
- Idioma limitado al inglés: los metadatos solo declaran inglés, por lo que el soporte en castellano no está garantizado.
- Contexto desconocido: no se especifica la ventana de contexto, lo que impide planificar usos con documentos largos.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base Qwen3-1.7B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Sin descargas ni likes: el modelo no tiene tracción ni validación comunitaria en el momento de la consulta.
- La versión para Ollama está anunciada pero no disponible, lo que limita el despliegue sencillo en local.

## Enlaces

- Hugging Face: https://huggingface.co/LuaMind/LuaMind-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
