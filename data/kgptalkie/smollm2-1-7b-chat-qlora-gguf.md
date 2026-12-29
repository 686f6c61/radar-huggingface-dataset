# kgptalkie/SmolLM2-1.7B-chat-qlora-GGUF

## Resumen

SmolLM2-1.7B-chat-qlora-GGUF es una publicación de quantizaciones en formato GGUF del modelo ajustado kgptalkie/SmolLM2-1.7B-chat-qlora, derivado a su vez de SmolLM2-1.7B en su variante de chat. Lo publica el usuario kgptalkie en Hugging Face y está pensado para su uso directo con llama.cpp, Ollama y LM Studio, sin necesidad de compilar ni de convertir pesos.

Se trata de un modelo de generación de texto de 1.711.376.384 parámetros (aproximadamente 1,7B) con licencia Apache 2.0 y orientado exclusivamente al inglés. Resuelve el problema de desplegar un modelo conversacional pequeño en hardware modesto: el repo ocupa 2,9 GB e incluye dos ficheros, Q8_0 (1.736 MB) y Q4_K_M (1.007 MB), de modo que cabe en GPU de consumo de gama media e incluso en CPU.

Es relevante ahora porque permite probar y desplegar un modelo de chat afinado con QLoRA en entornos locales con llama.cpp u Ollama en cuestión de minutos, algo útil para prototipado y evaluación rápida. La ficha no dispone de datos de benchmarks ni de detalles sobre el dataset del ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-1.7B; detalle fino no disponible) |
| Parámetros totales | 1.711.376.384 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo es la versión GGUF de kgptalkie/SmolLM2-1.7B-chat-qlora, un ajuste con QLoRA sobre SmolLM2-1.7B en variante de chat. La arquitectura subyacente es un transformer decoder-only denso de 1,7B parámetros; la model card no aporta detalles adicionales sobre capas, dimensiones, atención ni ventana de contexto efectiva.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, ni la existencia de fases de RLHF o DPO. Los ficheros GGUF conservan la plantilla de chat ChatML y el token de parada `<|im_end|>` embebidos, lo que permite usar el modelo en modo conversacional directamente desde llama.cpp, Ollama o LM Studio sin configuración adicional. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés en formato conversacional (plantilla ChatML).
- Ejecución local mediante llama.cpp, Ollama y LM Studio, con soporte de cuantización Q4_K_M y Q8_0.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Razonamiento y código: el modelo base SmolLM2-1.7B está orientado a texto, pero no hay documentación específica del ajuste sobre estas capacidades.
- Tool calling y function calling: no disponible en la documentación.
- Uso como agente o razonamiento multi-paso: no disponible en la documentación.
- Multilingüe: sólo inglés según el metadato de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado conversacional en local: descargar el Q4_K_M (1.007 MB) con `ollama run hf.co/kgptalkie/SmolLM2-1.7B-chat-qlora-GGUF:Q4_K_M` permite tener un chatbot en inglés funcionando en un portátil o una máquina sin GPU dedicada.
- Evaluación de ajustes QLoRA en pipelines de investigación: al ser un modelo derivado de un ajuste LoRA, sirve para comparar el efecto del ajuste frente al SmolLM2-1.7B-chat original usando la misma cuantización y runtime.
- Inferencia en CPU para entornos sin acelerador: el tamaño reducido de los ficheros y la compatibilidad con llama.cpp permiten integrarlo en servidores modestos o contenedores sin GPU.
- Integración en herramientas de escritorio: LM Studio permite cargar el GGUF y usarlo como asistente local en aplicaciones de escritura y resumen en inglés.
- Generación de texto de bajo coste en entornos educativos: el modelo cabe en equipos de aula y permite demostrar el ciclo completo de descarga, carga y generación con Ollama.
- Baselines para experimentación: útil como punto de partida y comparación al entrenar futuras variantes del modelo con QLoRA sobre el mismo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: alrededor de 1,0 GB de pesos más overhead de contexto (clave/valor), normalmente por debajo de 2 GB en total.
- VRAM estimada para Q8_0: alrededor de 1,7 GB de pesos más overhead de contexto.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM para Q4_K_M; 4 GB o más para Q8_0 con contexto amplio.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060); también es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag `endpoints_compatible` indica soporte para endpoints del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|
| kgptalkie/SmolLM2-1.7B-chat-qlora-GGUF | 1,7B | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q8_0) en Hugging Face |
| kgptalkie/SmolLM2-1.7B-chat-qlora (base del ajuste) | 1,7B | no disponible | Apache 2.0 | No especificado en la información |
| SmolLM2-1.7B-chat (modelo original) | 1,7B | no disponible en esta ficha | Apache 2.0 en el ecosistema SmolLM2 | Formatos originales del proyecto; comparativa no verificada aquí |

## Limitaciones y advertencias

- Sólo inglés según los metadatos de idioma; no se garantiza calidad en castellano ni en otros idiomas.
- Alucinaciones: al ser un modelo de 1,7B parámetros, la probabilidad de generar información incorrecta con apariencia plausible es alta; requiere validación en producción.
- Sesgos: no hay documentación sobre el dataset de ajuste ni sobre análisis de sesgos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base SmolLM2 en el que se apoya.
- Sin benchmarks publicados: no se puede comparar su calidad frente a SmolLM2-1.7B-chat estándar con datos cuantitativos.
- Longitud de contexto no documentada: no debe asumirse una ventana mayor que la del modelo base SmolLM2-1.7B.
- La plantilla ChatML y `<|im_end|>` están embebidos en el GGUF; el uso manual sin runtime compatible puede requerir configurarlos.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/kgptalkie/SmolLM2-1.7B-chat-qlora-GGUF
- Modelo base del ajuste: https://huggingface.co/kgptalkie/SmolLM2-1.7B-chat-qlora
