# Clobax-Creator/Dvi-Model-7B

## Resumen

Dvi-Model-7B es un modelo de lenguaje de 7.615.616.512 parámetros (7,61B) publicado por el usuario Clobax-Creator en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una fusión (merge) mediante SLERP (Spherical Linear Interpolation) de dos modelos base: Qwen/Qwen2.5-Coder-7B-Instruct, orientado a generación de código e instrucciones, y deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, orientado a razonamiento analítico multi-paso. El objetivo declarado es combinar la síntesis de código estructurada con la deducción lógica paso a paso en un único checkpoint de 7,6B.

El modelo emplea la arquitectura Qwen2.5 (transformer causal de 28 capas) y hereda el tokenizador y la plantilla de chat ChatML del modelo Qwen. La fusión se realizó capa a capa con curvas de interpolación complementarias para los bloques de self-attention y MLP, lo que busca equilibrar ambos dominios de capacidad. Se distribuye bajo licencia Apache 2.0 y con pesos en safetensors.

Es relevante ahora por dos motivos: por un lado, ilustra la práctica extendida de crear modelos híbridos código-razonamiento sin coste de entrenamiento; por otro, la propia model card advierte de que esta versión está **deprecada** por un bug en la fusión del tokenizador, y remite a una versión corregida (Clobax-Creator/DVI-MODEL-8B). Con solo 80 descargas y 1 like, es un experimento de nicho, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5, 28 capas) |
| Parámetros totales | 7.615.616.512 (7,61B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en float16/safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es una fusión por SLERP de dos checkpoints de la familia Qwen2.5 de 7B, ambos con arquitectura transformer causal de 28 capas y tokenizador compatible. No hay entrenamiento adicional: los pesos resultan de interpolar esféricamente los tensores de los modelos base. La configuración de merge documentada aplica curvas distintas por tipo de bloque: para `self_attn` usa los coeficientes `[0.0, 0.5, 0.3, 0.7, 1.0]`, para `mlp` usa `[1.0, 0.5, 0.7, 0.3, 0.0]` (complementaria), y para el resto de capas y embeddings un valor fijo de `0.5`, con `dot_threshold = 0.9995`. La idea es que la atención herede más del modelo de código en unas capas y del de razonamiento en otras, mientras el MLP hace lo contrario.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que no hubo entrenamiento: las capacidades provienen íntegramente de los modelos base. La innovación técnica es, por tanto, el esquema de merge por capas; no se mencionan decodificación especulativa, atención lineal ni otras optimizaciones de inferencia. La model card indica que esta versión está deprecada por un bug en la fusión del tokenizador.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla ChatML.
- Generación de código: funciones, algoritmos y explicación de la lógica (heredado de Qwen2.5-Coder-7B-Instruct).
- Razonamiento multi-paso y cadenas de deducción (heredado de DeepSeek-R1-Distill-Qwen-7B; la model card menciona etiquetas think en el modelo de origen).
- Seguimiento de instrucciones con rol de sistema.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes: no documentado.
- Visión o audio: no soportado (modelo solo de texto).

## Casos de uso

- Asistencia a programadores en el editor: el modelo puede generar funciones y explicar su lógica, como en el ejemplo de la model card (subcadena palindrómica más larga), aprovechando la base Qwen2.5-Coder.
- Explicación de algoritmos con razonamiento paso a paso: útil para material didáctico donde se pide no solo el código sino la justificación de cada decisión.
- Revisión de fragmentos de código con razonamiento: dado un bloque, el modelo puede analizar casos límite y proponer correcciones, aunque requiere validación humana.
- Prototipado de scripts en Python: generación rápida de utilidades y funciones auxiliares en entornos de desarrollo exploratorio.
- Generación de problemas de programación con solución razonada: para bancos de ejercicios o tests internos, combinando código y explicación.
- Experimentación en investigación sobre merges de modelos: sirve como caso de estudio de fusión SLERP por capas para quienes investigan técnicas de model merging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en float16: aproximadamente 15,2 GB solo para pesos (7,61B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, 18-24 GB.
- En cuantización de 8 bits: en torno a 8 GB de pesos; en 4 bits, unos 4-5 GB (estimación, no confirmada por el autor).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para float16 sin cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en float16; en GPUs de 8-12 GB requiere cuantización.
- Opciones de despliegue: transformers (documentado), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama no documentados pero viables si se generan GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dvi-Model-7B | 7,61B | no disponible | Merge código + razonamiento | Apache 2.0 | Hugging Face (deprecado) |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible en esta ficha | Código e instrucciones | Apache 2.0 | Hugging Face (oficial) |
| DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible en esta ficha | Razonamiento destilado | no disponible en esta ficha | Hugging Face (oficial) |
| DVI-MODEL-8B (versión corregida) | no disponible | no disponible | Merge corregido | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo para Dvi-Model-7B, por lo que la comparación se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- **Versión deprecada**: la model card indica un bug en la fusión del tokenizador y recomienda usar Clobax-Creator/DVI-MODEL-8B en su lugar. No debería desplegarse en producción.
- Riesgo de cadenas de razonamiento excesivamente verbosas o errores lógicos sutiles en casos límite, según el propio autor.
- Solo inglés declarado; sin soporte multilingüe documentado.
- Riesgo de alucinación inherente a modelos de 7B y a merges sin evaluación publicada.
- Sin benchmarks: no hay evidencia cuantitativa de que el merge supere a ninguno de los dos modelos base.
- El código generado debe revisarse y probarse antes de usarse en producción (advertencia explícita del autor).
- Licencia Apache 2.0, pero conviene verificar las condiciones de los modelos base (Qwen2.5 y DeepSeek-R1-Distill) para uso comercial.
- Proyecto de un solo autor, con muy poca tracción (80 descargas, 1 like) y sin mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clobax-Creator/Dvi-Model-7B
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo base DeepSeek-R1-Distill-Qwen-7B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Versión corregida mencionada: https://huggingface.co/Clobax-Creator/DVI-MODEL-8B
- Enlace del autor a scripts y proyectos: https://static.hf.space/
