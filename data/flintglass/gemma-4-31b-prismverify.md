# flintglass/Gemma-4-31B-PrismVerify

## Resumen

Flintglass Gemma-4-31B-PrismVerify es un modelo de verificación de fidelidad (faithfulness) para sistemas RAG, construido por el autor independiente flintglass sobre `google/gemma-4-31b-it`. Su tarea es determinar si una respuesta generada está estrictamente respaldada por el contexto recuperado, emitiendo un veredicto estructurado en JSON (`FAITHFUL` o `HALLUCINATED`) junto con el tipo de error y una justificación. Resuelve el problema de la detección de alucinaciones en pipelines de generación aumentada por recuperación, donde un verificador fiable reduce la exposición a afirmaciones no soportadas.

El modelo conserva la arquitectura multimodal del Gemma 4 de 31B (entrada image-text-to-text) y se ha ajustado mediante LoRA SFT durante una época sobre un corpus contrafactual de pares fiel/alucinado, preservando intactos los codificadores de visión y audio. El resultado es un verificador especializado que mantiene las capacidades generales del modelo base pero con un sesgo claro hacia la producción de JSON válido y la reducción de falsos positivos benignos.

Su relevancia radica en las métricas declaradas: 98,97% de F1 macro, 97,94% de precisión en pares contrafactuales (522/533) y una tasa de falsos positivos benignos del 1,13%, un 2,8× inferior a la del modelo base. La licencia Apache-2.0 permite despliegue comercial sin restricciones, algo poco habitual en verificadores de este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Gemma 4 |
| Parámetros totales | 31.273.086.512 (31,3B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (original); GGUF Q4_K_M y Q5_K_M en repositorio separado |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31b-it`, un transformer multimodal de 31,3B parámetros que acepta entradas de imagen y texto. Sobre esta base se aplicó un ajuste supervisado con LoRA de una época en BF16, con rango 32, alpha 64 y tasa de aprendizaje 4e-5, aplicado únicamente a las proyecciones densas y de atención de texto. Los codificadores de visión y audio se conservaron intactos, de modo que el modelo mantiene sus capacidades multimodales originales mientras especializa la cabeza de texto en la tarea de verificación.

Los datos de entrenamiento provienen íntegramente de `flintglass/PrismVerify-Hard-Corpus`, un conjunto Apache-2.0 de 5.072 pares contrafactuales de fidelidad RAG, sin solapamiento con el split de test de 1.066 ítems (533 pares). El corpus cubre distorsiones numéricas, intercambio de entidades, inversión temporal, extrapolación no soportada y negación invertida. El adaptador LoRA se fusionó en safetensors BF16 limpios. No se documenta uso de RLHF ni DPO; el método es SFT supervisado puro.

## Capacidades

- Verificación de fidelidad RAG: clasifica una respuesta como `FAITHFUL` o `HALLUCINATED` respecto a un contexto dado.
- Salida JSON estructurada con campos `verdict`, `error_type` y `reason`, con una tasa de JSON válido del 100% en la evaluación declarada.
- Detección de tipos de error específicos: distorsión numérica, intercambio de entidades, inversión temporal, extrapolación no soportada y negación invertida.
- Capacidades multimodales heredadas del modelo base (entrada image-text-to-text), aunque el ajuste se centró en texto.
- Generación de texto y razonamiento generales del Gemma 4 base, potencialmente degradados por la especialización.
- Soporte de plantilla de chat con control de modo thinking (etiquetas think desactivables mediante `enable_thinking=False`).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Verificación en pipelines RAG de producción: colocar el modelo como paso posterior al generador para filtrar respuestas no soportadas por el contexto recuperado antes de mostrarlas al usuario, aprovechando su baja tasa de falsos positivos benignos (1,13%).
- Moderación de contenido factual en asistentes empresariales: validar que las afirmaciones sobre datos internos (cifras de ingresos, fechas, entidades) coinciden con la documentación fuente, usando los tipos de error para enrutar revisiones.
- Auditoría de resúmenes automáticos: comprobar que un resumen no introduce extrapolaciones ni invierte relaciones temporales respecto al documento original.
- Control de calidad en generación de informes financieros: detectar distorsiones numéricas entre el contexto contable y el texto generado antes de su publicación.
- Evaluación de sistemas RAG en CI/CD: integrar el verificador como test automático que marca regresiones de fidelidad cuando cambia el retriever o el prompt del generador.
- Filtrado previo en bases de conocimiento: procesar pares pregunta-respuesta-contexto por lotes para etiquetar contenido no soportado antes de indexarlo.
- Despliegue local con cuantización GGUF: usar Q4_K_M o Q5_K_M en `llama-cli` para entornos con recursos limitados que requieran verificación en local sin dependencia de API.

## Benchmarks y rendimiento

Evaluación sobre 1.066 ítems (533 pares contrafactuales) con decodificación greedy (`do_sample=False`, `enable_thinking=False`):

| Métrica | Gemma-4-31b-it (base) | PrismVerify | Delta |
|---|---:|---:|---:|
| F1 positivo (PrismVerify-Hard) | 97,96% | 98,97% | +1,01 pts |
| F1 macro | 97,94% | 98,97% | +1,03 pts |
| Precisión en pares contrafactuales | 95,87% (511/533) | 97,94% (522/533) | +2,07 pts |
| Tasa de falsos positivos benignos | 3,19% | 1,13% | -2,06 pts (2,8× menor) |
| Precisión / exhaustividad | 96,88% / 99,06% | 98,88% / 99,06% | +2,00 / 0,00 pts |
| Tasa de JSON válido | 99,72% | 100,0% | +0,28 pts |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 62,6 GB de pesos, por lo que se requieren al menos 64-70 GB de VRAM para inferencia sin cuantizar con overhead.
- GPU recomendadas para BF16: A100 80GB, H100 80GB, o múltiples GPU con `device_map="auto"`.
- Cuantización GGUF: Q4_K_M y Q5_K_M disponibles en el repositorio `Gemma-4-31B-PrismVerify-GGUF`, verificadas en `llama-cli`; Q4_K_M reduce el peso a aproximadamente 18-19 GB, viable en GPU consumer de 24 GB (RTX 3090, RTX 4090) con margen ajustado.
- Opciones de despliegue: `transformers` (referencia), llama.cpp / `llama-cli` para GGUF, y potencialmente vLLM o TGI si soportan la arquitectura Gemma 4 (no confirmado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Flintglass Gemma-4-31B-PrismVerify | 31,3B | no disponible | Apache-2.0 | Verificador RAG especializado |
| google/gemma-4-31b-it | 31,3B | no disponible | Apache-2.0 | Modelo base multimodal general |
| Flintglass Gemma-4-31B-PrismGuard | no disponible | no disponible | Apache-2.0 | Variante del mismo autor (suite flagship) |

La comparación directa con verificadores NLI de menor tamaño (por ejemplo, modelos de 0,5-7B orientados a entailment) no está disponible en la información proporcionada. Frente al modelo base, PrismVerify mejora F1 macro en 1,03 puntos y reduce falsos positivos en 2,8×, a costa de especializarse en una tarea concreta.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Especialización estrecha: el ajuste puede degradar capacidades generales de generación creativa o razonamiento abierto respecto al modelo base.
- Riesgo de alucinación residual: aunque reduce falsos positivos, mantiene una tasa de error no nula; no debe usarse como única barrera de seguridad en producción.
- Las métricas declaradas provienen del propio autor sobre su corpus; no hay validación independiente publicada.
- El modelo tiene 0 descargas y 0 likes, y fue creado recientemente; la madurez y el soporte de la comunidad son limitados.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero conviene verificar las condiciones heredadas del modelo base Gemma 4.
- El contexto máximo no está documentado; no se debe asumir una ventana mayor que la del modelo base sin verificación.
- La cuantización GGUF puede alterar ligeramente las métricas de fidelidad; no se publican evaluaciones sobre las versiones cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-31B-PrismVerify
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismVerify-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus
- Variante PrismGuard: https://huggingface.co/flintglass/Gemma-4-31B-PrismGuard
