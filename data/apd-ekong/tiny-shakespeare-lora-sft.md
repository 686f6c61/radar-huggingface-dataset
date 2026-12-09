# apd-ekong/tiny-shakespeare-lora-sft

## Resumen

Tiny Shakespeare LoRA SFT es un modelo de lenguaje causal a nivel de caracter (character-level) construido sobre el modelo base `apd-ekong/tiny-shakespeare-2` y ajustado mediante LoRA sobre el conjunto de datos `aaronmac/tiny-shakespeare-sft`. Lo desarrolla el usuario apd-ekong y está pensado como artefacto educativo: reproduce el clásico ejercicio de entrenar un transformer minúsculo sobre el corpus de Shakespeare, en este caso con una capa adicional de instruction tuning.

El modelo es extremadamente pequeño: 226.113 parámetros totales según los pesos en safetensors, lo que lo sitúa en el rango de los juguetes didácticos más que en el de un modelo utilizable en producción. Trabaja a nivel de carácter, no de subpalabra, por lo que su vocabulario y su capacidad de generalización son muy limitados. Los pesos LoRA (r=8, alpha=16, dropout=0.05, módulos query y value) están fusionados en el modelo base, de modo que se carga como un transformer causal estándar.

Su relevancia es fundamentalmente pedagógica: sirve para ilustrar el flujo completo de preentrenamiento más ajuste supervisado con LoRA, la fusión de adaptadores y el formato de prompt instrucción/respuesta en un modelo de escala mínima. No es adecuado para tareas reales de generación de texto, razonamiento o código.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal a nivel de carácter (character-level) |
| Parametros totales | 226.113 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original) |
| Idiomas soportados | no disponibles (entrenado sobre corpus Shakespeare en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal minúsculo que opera directamente sobre caracteres, sin tokenizador subword. El modelo base `apd-ekong/tiny-shakespeare-2` se ajustó con LoRA de rango 8 y alpha 16, dropout 0.05, aplicado únicamente a los módulos de atención query y value. El entrenamiento se realizó durante 5 épocas con una tasa de aprendizaje de 0.001 sobre el dataset `aaronmac/tiny-shakespeare-sft`. Los pesos del adaptador LoRA se fusionaron posteriormente en el modelo base, por lo que el repositorio contiene un único conjunto de pesos densos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de su origen Shakespeare, ni sobre si se aplicaron técnicas de RLHF o DPO. El formato de prompt esperado es un bloque `Instruction:` seguido de la instrucción y un bloque `Response:` para la respuesta. La carga requiere `trust_remote_code=True`, lo que indica que el repositorio incluye código de modelado personalizado.

## Capacidades

- Generación de texto a nivel de carácter con estilo aproximado al corpus de Shakespeare.
- Seguimiento básico del formato de prompt instrucción/respuesta tras el ajuste SFT.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingües no disponibles; el corpus es en inglés isabelino.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No dispone de ventana de contexto documentada ni de gestión de conversaciones multi-turno.

## Casos de uso

- Demostración educativa de preentrenamiento y SFT: usar el modelo para mostrar en un cuaderno o clase cómo se entrena un transformer desde cero y cómo se aplica LoRA sobre él, comparando la salida antes y después del ajuste.
- Ejemplo de fusión de adaptadores: ilustrar el flujo de `merge_and_unload` de PEFT y verificar que los pesos fusionados producen las mismas salidas que el adaptador sin fusionar.
- Prueba de formato de prompt: validar que un pipeline de instrucciones sencillo (`Instruction:` / `Response:`) se refleja en la salida del modelo, como ejercicio de ingeniería de prompts a pequeña escala.
- Benchmark de juguete para infraestructura: medir latencia y throughput de carga con `transformers` y `trust_remote_code=True` en CPU, útil para probar entornos de despliegue antes de pasar a modelos reales.
- Estudio de tokenización a nivel de carácter: analizar cómo un vocabulario de caracteres afecta a la perplejidad y a la coherencia frente a tokenizadores BPE, en un contexto controlado y de bajo coste.
- Material de docencia sobre limitaciones de escala: usar las salidas incoherentes del modelo para discutir por qué la escala y la tokenización importan, comparándolo con modelos de miles de millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los 226.113 parámetros ocupan menos de 1 MB en float32, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; funciona en CPU, en GPUs integradas y en cualquier GPU dedicada (RTX 3060, RTX 4090, A100, H100) sin aprovechar su capacidad.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y su arquitectura personalizada y tamaño mínimo hacen improbable que estos motores lo soporten sin adaptaciones.
- Latencia y throughput: no disponibles; por el tamaño, la latencia sería del orden de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tiny Shakespeare LoRA SFT (apd-ekong) | 226.113 | no disponible | no disponible | Hugging Face, 0 descargas |
| Tiny Shakespeare (karpathy, char-level) | ~10 M (referencia del ejercicio original) | no disponible | no disponible | Repositorio educativo de referencia |
| Modelos causales pequeños de propósito general (p. ej. GPT-2 small) | ~124 M | 1.024 tokens | no disponible en esta ficha | Ampliamente disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a escala y disponibilidad.

## Limitaciones y advertencias

- Modelo de juguete: 226.113 parámetros y tokenización por carácter implican una coherencia muy baja y una alta tasa de texto incoherente; no debe usarse en producción.
- Riesgo de alucinación y de salidas sin sentido estructural: el ajuste SFT sobre un corpus mínimo no garantiza seguir instrucciones de forma fiable.
- Idiomas: el corpus es inglés isabelino; no hay evidencia de soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones o documentos largos.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier uso más allá de lo educativo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar el código antes de cargarlo en entornos sensibles.
- Sin datos de sesgos, evaluación de seguridad ni benchmarks publicados; no apto para decisiones automatizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apd-ekong/tiny-shakespeare-lora-sft
- Modelo base: https://huggingface.co/apd-ekong/tiny-shakespeare-2
- Dataset de ajuste: https://huggingface.co/datasets/aaronmac/tiny-shakespeare-sft
