# mwebazarick/BULaMU-3-110M-Base

## Resumen

BULaMU-3-110M-Base es un modelo de lenguaje de tipo Llama publicado por el usuario mwebazarick en Hugging Face bajo licencia Apache 2.0. Con 109.529.856 parámetros totales (aproximadamente 110 millones), se trata de un modelo de escala pequeña orientado a servir como base para tareas de generación de texto o como punto de partida para ajuste fino.

La información disponible es mínima: la model card únicamente declara la licencia Apache 2.0, sin descripción de arquitectura interna, datos de entrenamiento, idiomas soportados ni resultados de evaluación. El repositorio ocupa 0,4 GB y los pesos se distribuyen en formato safetensors con arquitectura declarada como Llama.

Por su tamaño y licencia permisiva, el modelo es relevante para experimentación en entornos con recursos limitados, prototipado rápido y fine-tuning en GPU de consumo, aunque la ausencia de documentación técnica obliga a validar su comportamiento antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (según tag del Hub; detalles internos no disponibles) |
| Parámetros totales | 109.529.856 (~110 M) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La única información arquitectónica disponible es la etiqueta "llama" del Hub, que indica que el modelo sigue la familia de arquitecturas transformer decoder-only de Llama. No se especifican número de capas, dimensión de hidden size, número de cabezas de atención, tipo de normalización ni mecanismo de atención (por ejemplo, si usa RoPE o GQA).

Tampoco hay datos sobre el proceso de entrenamiento: no se indica el número de tokens, la composición del dataset, si hubo fases de instrucción, RLHF o DPO, ni si se aplicaron técnicas de decodificación especulativa o atención lineal. El sufijo "Base" sugiere un modelo preentrenado sin ajuste instructivo, pero esto no está confirmado en la documentación.

## Capacidades

- Generación de texto autoregresiva como capacidad básica derivada de la arquitectura Llama declarada.
- No hay información sobre soporte de tool calling o function calling.
- No hay información sobre capacidades de agentes o razonamiento multi-paso.
- No hay información sobre capacidades multilingües ni idiomas concretos.
- No hay información sobre modos especiales (thinking, visión, audio) ni etiquetas think.
- Al tratarse presumiblemente de un modelo "Base", es probable que no tenga alineación instructiva, pero no está confirmado.

## Casos de uso

- Experimentación académica con modelos pequeños: sirve para estudiar dinámicas de entrenamiento, fine-tuning o cuantización en un modelo de ~110 M de parámetros con licencia permisiva.
- Fine-tuning en GPU de consumo: su tamaño permite ajuste completo o LoRA en tarjetas con 8-16 GB de VRAM, útil para prototipos de clasificación o generación de texto específicos de dominio.
- Punto de partida para modelos instructivos: al ser una base con licencia Apache 2.0, puede usarse como inicialización para SFT y DPO en proyectos propios.
- Pruebas de pipelines de despliegue: útil para validar integraciones con llama.cpp, Ollama o vLLM antes de escalar a modelos mayores.
- Generación de texto en entornos con recursos muy limitados: inferencia en CPU o GPU de gama baja para tareas de baja latencia y bajo coste.
- Investigación sobre evaluación de modelos pequeños: permite comparar técnicas de evaluación y benchmarks en un modelo sin documentación previa, estableciendo líneas base propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,22 GB solo para pesos (109,5 M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 1 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,11 GB para pesos; en 4 bits, aproximadamente 0,055 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, y también en GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con al menos 2 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers de Hugging Face, siempre que la arquitectura Llama declarada sea compatible con la implementación concreta.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de ~110 M, se espera inferencia muy rápida en GPU y viable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BULaMU-3-110M-Base | ~110 M | no disponible | Apache 2.0 | Hugging Face |
| Llama 3.2 1B | ~1,2 B | 128 K (según documentación oficial de Meta) | Llama 3.2 Community License | Hugging Face |
| SmolLM2-135M | ~135 M | 8 K (según documentación oficial de Hugging Face) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | ~0,5 B | 32 K (según documentación oficial de Alibaba) | Apache 2.0 | Hugging Face |

Los datos de los modelos comparables provienen de sus respectivas documentaciones públicas y no de la información proporcionada en esta búsqueda; se incluyen como referencia de categoría. No hay benchmarks de BULaMU-3-110M-Base que permitan comparar rendimiento.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no hay información sobre datos de entrenamiento, sesgos, idiomas ni evaluación, lo que impide valorar su calidad de forma objetiva.
- Riesgo de alucinación desconocido: al no haber benchmarks ni documentación, no se puede estimar su fiabilidad.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se debe asumir una ventana concreta sin verificarla experimentalmente.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar que los datos de entrenamiento (desconocidos) no introduzcan restricciones adicionales.
- Modelo "Base" presumiblemente sin alineación: es probable que no siga instrucciones ni tenga filtros de seguridad; no es adecuado para uso directo con usuarios finales sin ajuste previo.
- Repositorio con muy pocas descargas (17) y sin likes: no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación en metadatos (2026-12-21): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/mwebazarick/BULaMU-3-110M-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
