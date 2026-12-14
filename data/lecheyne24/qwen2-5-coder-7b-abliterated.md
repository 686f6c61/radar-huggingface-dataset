# lecheyne24/qwen2.5-coder-7b-abliterated

## Resumen

`lecheyne24/qwen2.5-coder-7b-abliterated` es un mirror cuantizado en GGUF del modelo Qwen2.5-Coder-7B-Instruct de Alibaba, al que se ha aplicado una técnica de "abliteración" (abliteration) para eliminar la dirección de rechazo del modelo base. El autor, lecheyne24, publica este repositorio con 86 descargas y sin likes, orientado a generación de texto conversacional mediante llama.cpp.

El modelo conserva la arquitectura y el conocimiento del Qwen2.5-Coder-7B-Instruct original (7.615.616.512 parámetros), pero modifica los pesos de las proyecciones `o_proj` y `down_proj` en todas las capas mediante una biproyección de rango 1 que preserva la norma, con un factor alpha no especificado. El resultado es un modelo que, según el autor, presenta una "postura gauntlet 7/8" en cuanto a resistencia a rechazos.

Es relevante porque representa un caso de fine-tuning de seguridad inversa sobre un modelo de código ampliamente utilizado, distribuido en cuantización Q4_K_M para facilitar su despliegue en hardware de consumo. La ausencia de licencia explícita y de documentación detallada sobre el proceso de abliteración son factores a considerar antes de su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-7B-Instruct) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.6 mil millones de parámetros especializado en generación de código. Sobre ese modelo base se aplica una técnica de abliteración: una biproyección de rango 1 que preserva la norma, aplicada a las proyecciones `o_proj` (salida de atención) y `down_proj` (proyección descendente del MLP) en todas las capas. El objetivo es eliminar la dirección latente asociada al rechazo de peticiones sin degradar significativamente las capacidades del modelo.

El autor indica que el estado es "base state" y que el factor alpha no está especificado, lo que impide reproducir exactamente el proceso. La cuantización aplicada es Q4_K_M, un formato GGUF de 4 bits con mezcla de precisión que reduce el tamaño del repositorio a 14.0 GB. No se proporcionan datos sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y código (heredadas del Qwen2.5-Coder-7B-Instruct).
- Razonamiento y matemáticas (capacidades del modelo base, no verificadas en esta variante).
- Soporte de conversación multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Generación de código en entornos de desarrollo: el modelo puede autocompletar y generar funciones en múltiples lenguajes gracias a su base Qwen2.5-Coder, aunque la cuantización Q4_K_M puede reducir ligeramente la precisión frente al modelo original en FP16.
- Asistencia conversacional sin restricciones de rechazo: útil en escenarios de investigación sobre seguridad de modelos, donde se estudia el comportamiento de modelos abliterados frente a peticiones que el modelo base rechazaría.
- Despliegue local en hardware de consumo: al estar en GGUF Q4_K_M, puede ejecutarse con llama.cpp en GPUs con 6-8 GB de VRAM, lo que facilita pruebas en portátiles o estaciones de trabajo modestas.
- Evaluación de técnicas de abliteración: investigadores pueden comparar las respuestas de esta variante con el Qwen2.5-Coder-7B-Instruct original para medir el impacto de la biproyección en la calidad del código y en la tasa de rechazos.
- Prototipado de pipelines de generación de texto: la compatibilidad con endpoints permite integrarlo en servicios de inferencia estándar para pruebas de concepto.
- Análisis de sesgos y alineación: el modelo sirve como caso de estudio para analizar cómo la eliminación de la dirección de rechazo afecta a la utilidad y la seguridad en tareas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.5-5.5 GB para el archivo Q4_K_M (14.0 GB de repo incluye probablemente múltiples archivos o metadatos; el peso cuantizado Q4_K_M de un modelo de 7.6B suele rondar los 4.5 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100 (cualquiera con al menos 6 GB de VRAM para Q4_K_M).
- Cabe en GPU de consumo: sí, en GPUs con 6 GB o más de VRAM (RTX 2060 6 GB, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp (librería declarada), Ollama, vLLM (si se convierte a otro formato), TGI (no confirmado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lecheyne24/qwen2.5-coder-7b-abliterated | 7.6B | no disponible | no disponible | Hugging Face (GGUF) |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7.6B | 32K (según documentación oficial de Qwen) | Apache 2.0 (según Qwen) | Hugging Face |
| Otras variantes abliteradas de Qwen2.5-Coder-7B | 7.6B | variable | variable | Hugging Face (múltiples autores) |

No se dispone de datos de benchmarks comparativos en la información proporcionada. La comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, lo que puede hacer que el modelo responda a peticiones dañinas o inseguras que el modelo base rechazaría. No debe usarse en producción sin salvaguardas adicionales.
- La licencia no está especificada en el repositorio, lo que impide confirmar si se permite uso comercial. El modelo base Qwen2.5-Coder-7B-Instruct tiene licencia Apache 2.0, pero la variante derivada no declara licencia propia.
- El factor alpha de la biproyección no está especificado, lo que dificulta reproducir el proceso o evaluar su intensidad.
- La cuantización Q4_K_M introduce pérdida de precisión frente al modelo en FP16, especialmente en tareas de código que requieren exactitud sintáctica.
- No se proporcionan datos sobre idiomas soportados ni longitud de contexto; se asume que hereda las del modelo base, pero no está confirmado.
- Riesgo de alucinación inherente a modelos de 7B, especialmente en tareas de razonamiento complejo.
- El repositorio tiene muy pocas descargas (86) y ningún like, lo que sugiere poca validación comunitaria.
- La fecha de creación (2026-11-20) y actualización (2026-11-28) son posteriores a la fecha actual en algunos contextos; verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/lecheyne24/qwen2.5-coder-7b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
