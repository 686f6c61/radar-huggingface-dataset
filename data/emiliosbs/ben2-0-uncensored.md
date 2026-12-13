# Emiliosbs/Ben2.0-Uncensored

## Resumen

Ben2.0-Uncensored es un modelo de chat de 1.543.714.304 parámetros (1,54B) publicado por Emiliosbs (LoqAI) en Hugging Face. Se trata de un ajuste fino supervisado mediante QLoRA sobre Qwen2.5-Coder-1.5B-Instruct, el modelo instructivo de código de la familia Qwen2.5. El modelo se entrenó en la capa gratuita de Kaggle con dos Tesla T4 durante aproximadamente 5 horas y 6 minutos, con 1.500 pasos y una pérdida final de entrenamiento de 0,5199.

El objetivo declarado es ofrecer un asistente conversacional pequeño que quepa en una GPU de portátil o en una sesión gratuita de Colab o Kaggle, útil para probar ideas de prompting, montar un asistente local o servir como punto de partida para otros ajustes finos. La etiqueta "Uncensored" hace referencia a que el conjunto de entrenamiento se filtró para eliminar patrones de rechazo, de modo que el modelo no incorpora negativas de seguridad típicas de un asistente alineado.

Es relevante en el contexto actual porque ejemplifica el ecosistema de ajustes finos de bajo coste sobre modelos base pequeños y permisivos: licencia Apache-2.0, pesos en safetensors, formato de prompt ChatML y compatibilidad con text-generation-inference. No obstante, no se ha publicado ninguna evaluación de capacidades más allá de la pérdida de entrenamiento, por lo que su rendimiento real debe verificarse en cada caso de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), transformer decoder-only con 28 capas, hidden size 1536, 12 cabezas de atención, 2 cabezas KV y embeddings atados |
| Parámetros totales | 1.543.714.304 (1,54B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 posiciones en la configuración, pero el ajuste fino se realizó con secuencias de 2.048 tokens; el comportamiento más allá de 2.048 no está entrenado |
| Tipos de cuantización | no disponible como artefactos publicados; el ajuste se hizo sobre una copia cuantizada en 4 bits, y los pesos se distribuyen en fp16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un único archivo, aproximadamente 3,1 GB en fp16) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2 para causal language modeling: 28 capas, dimensión oculta de 1536, 12 cabezas de atención con 2 cabezas KV (atención agrupada, GQA), embeddings atados y un vocabulario de 151.936 tokens. El ajuste fino se aplicó mediante QLoRA con Unsloth y el `SFTTrainer` de TRL sobre una copia cuantizada en 4 bits del modelo base. Se usaron LoRA de rango 16 y alpha 32 sobre los módulos `q_proj`, `k_proj`, `v_proj` y `o_proj`, con optimizador AdamW de 8 bits, learning rate de 1,5e-4 y precisión de 4 bits.

El conjunto de entrenamiento se compone de cuatro datasets públicos: CodeAlpaca_20K (código), Open-Platypus (razonamiento), GSM8K (matemáticas) y no_robots (chat), con aproximadamente 40.407 ejemplos tras el filtrado. El filtrado eliminó patrones de rechazo como "I cannot answer..." y "As an AI...", lo que explica la etiqueta "Uncensored". No se registra ninguna innovación técnica adicional: no hay RLHF, DPO ni decodificación especulativa, y no se documentan evaluaciones más allá de la pérdida de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML (`<|im_start|>role` ... `<|im_end|>`).
- Generación de código y asistencia de programación, heredada del modelo base Qwen2.5-Coder-1.5B-Instruct y reforzada con CodeAlpaca_20K.
- Razonamiento de tipo instructivo y resolución de problemas matemáticos básicos, por la inclusión de GSM8K y Open-Platypus en el entrenamiento.
- Seguimiento de instrucciones en conversaciones de un solo turno o de pocos turnos.
- Respuestas sin rechazos de seguridad aprendidos, al haberse filtrado los patrones de negativa del corpus.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso estructurado.
- No dispone de capacidades de visión, audio ni modo de pensamiento explícito.
- Multilingüismo limitado al inglés.

## Casos de uso

- Asistente local en portátil: con 3,1 GB en fp16 cabe en GPU de consumo y permite montar un chatbot privado sin conexión, adecuado para pruebas de prompting y demos personales.
- Prototipado rápido de ideas de prompting: su tamaño reducido permite iterar en una sesión gratuita de Colab o Kaggle sin coste de infraestructura.
- Generación de fragmentos de código en entornos de desarrollo: puede autocompletar funciones y explicar código Python y de otros lenguajes, aprovechando la base Qwen2.5-Coder.
- Punto de partida para ajustes finos propios: al ser Apache-2.0 y estar en safetensors, sirve como base para QLoRA sobre dominios específicos con presupuesto mínimo.
- Generación de datos sintéticos para tareas de chat: puede producir pares pregunta-respuesta en inglés para aumentar datasets de entrenamiento, con revisión humana posterior.
- Experimentación en investigación sobre alineación y seguridad: su ausencia de filtros permite estudiar comportamientos sin rechazo en entornos controlados y con supervisión.
- Pruebas de integración con text-generation-inference: el tag `endpoints_compatible` facilita desplegarlo en infraestructura compatible con TGI para validar pipelines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo registra la pérdida final de entrenamiento (0,5199) y no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB de pesos más overhead de activaciones y caché KV, en torno a 4-5 GB en total para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6-2 GB de pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: alrededor de 1-1,5 GB de pesos, más overhead.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para fp16 (RTX 3060, RTX 4060, T4, L4); A100 y H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más; también puede ejecutarse en CPU con latencia alta.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `endpoints_compatible`), y previsiblemente llama.cpp, Ollama y vLLM si se generan pesos GGUF o se convierte el checkpoint, aunque no se documentan artefactos para estas herramientas.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Evaluación publicada | Disponibilidad |
|---|---|---|---|---|---|
| Ben2.0-Uncensored | 1,54B | 32.768 en configuración, 2.048 entrenados | Apache-2.0 | Solo pérdida de entrenamiento (0,5199) | Hugging Face, 12 descargas |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 | Apache-2.0 | Sí, benchmarks publicados por Qwen | Hugging Face, ampliamente adoptado |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache-2.0 | Sí, benchmarks publicados por Qwen | Hugging Face, ampliamente adoptado |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Apache-2.0 | Sí, benchmarks publicados por Hugging Face | Hugging Face, ampliamente adoptado |

La comparación directa más pertinente es con su propio modelo base: Ben2.0-Uncensored no aporta mejoras verificadas frente a Qwen2.5-Coder-1.5B-Instruct y renuncia a la alineación de seguridad, por lo que solo tiene sentido cuando se busca explícitamente ese comportamiento o un punto de partida para ajustes propios.

## Limitaciones y advertencias

- Longitud de entrenamiento de 2.048 tokens: las conversaciones largas pierden contexto y obligan a repetir información; no debe usarse con ventanas extensas aunque la configuración permita 32.768 posiciones.
- Alucinación: con 1,5B de parámetros inventa hechos sobre temas poco comunes y maneja mal restricciones exactas del tipo "exactamente tres frases".
- Sin evaluación registrada: la pérdida de entrenamiento no mide capacidad; es imprescindible evaluar en las tareas propias antes de cualquier uso.
- Sin filtrado de seguridad: el corpus se filtró para eliminar rechazos, por lo que puede responder a peticiones que un asistente normal declinaría y generar contenido ofensivo o dañino. La responsabilidad de su uso recae en quien lo despliega.
- Solo inglés: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- No apto para uso médico, legal, financiero ni crítico para la seguridad.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el ajuste no incluyen garantías; conviene revisar las obligaciones de atribución.
- Advertencia sobre el prompt de sistema: si no se pasa uno propio, la plantilla de chat inserta el prompt por defecto de Qwen ("You are Qwen, created by Alibaba Cloud..."), lo que puede desviar el comportamiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emiliosbs/Ben2.0-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL (`SFTTrainer`): https://github.com/huggingface/trl
- Dataset CodeAlpaca_20K: https://huggingface.co/datasets/HuggingFaceH4/CodeAlpaca_20K
- Dataset Open-Platypus: https://huggingface.co/datasets/garage-bAInd/Open-Platypus
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset no_robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
