# maai-kyoto/vap_bc_type_jp

## Resumen

MaAI VAP-BC-Type (japonés, Mimi 12,5 Hz) es un modelo de predicción en tiempo real del momento de emisión de *backchannels* (señales de escucha activa como «un», «hai» o «ee») y de su tipo latente en diálogo hablado en japonés. Lo desarrolla el grupo MaAI de Kioto y se integra en su framework de código abierto MaAI, orientado a agentes conversacionales con comportamiento de escucha natural.

A diferencia de un clasificador superficial de palabras, el modelo proyecta cada backchannel sobre un espacio latente interpretable de 8 clústeres (C1–C8) que combina la forma superficial (dinámica de hablante en el espacio de Mimi) con 16 dimensiones de prosodia normalizada por hablante (altura y contorno de F0, duración, sonoridad, repetición de sílabas y calidad de voz). El resultado es una predicción con semántica pragmática explícita: desde un «continuador» sutil de 0,26 s hasta una reacción de sorpresa ascendente de 0,80 s.

El checkpoint principal contiene 4,16 M de parámetros entrenables (Transformer y cabezas) sobre un codificador de audio Mimi congelado de Kyutai a 12,5 Hz, con una ventana de contexto de 20 s (configurable mediante `context_len_sec`). Su relevancia actual radica en que resuelve un problema poco cubierto en agentes de voz: decidir *cuándo* y *cómo* interrumpir con una señal de escucha, no solo qué decir.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de doble vía (intra-canal + cross-canal) sobre embeddings de Mimi congelado |
| Parametros totales | 4,16 M entrenables (pesos de Mimi congelados excluidos del cómputo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20 s configurable (`context_len_sec=20`), a 12,5 Hz |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT (pesos y metadatos); Mimi subyacente bajo CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (carga segura con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo parte de `kyutai/mimi` preentrenado y **sin fine-tuning** a 12,5 Hz, del que toma embeddings continuos pre-cuantizador de 512 dimensiones. Sobre ellos aplica un backbone compuesto por `LayerNorm(512) -> Linear(512→256) -> GELU`, un Transformer causal intra-canal de 1 capa y un Transformer causal cross-canal de 3 capas (`dim=256`, 4 cabezas). La salida se reparte en cuatro cabezas de doble flujo `[x, x1, x2]`: clasificación de tipo latente en 8 clases (`bc_cluster_head`), regresión de embedding latente L2-normalizado de 48 dimensiones (`bc_emb_head`), predicción temporal con 0,5 s de antelación (`bc_head`) y detección en el fotograma actual (`bc_detect_head`).

El entrenamiento se realizó sobre el corpus de diálogo japonés por Zoom `zoom2025-JPN` con partición disjunta por hablante, aplicando `event_norm` (balanceo por longitud de evento 1/L) y objetivos suaves `hybrid_ce_kl`. Los pesos se obtuvieron por autodestilación desde un ensamble de 5 modelos entrenados únicamente con Mimi preentrenado: no se usó en ningún momento Mimi fine-tuneado, ni en entrenamiento ni en inferencia. En test held-out (4.714 eventos en 31 sesiones no vistas, con forma de onda estéreo cruda) el modelo alcanza un F1 de evento temporal de 0,4577 y una exactitud de tipo por segmento completo del 40,20 % (Macro-F1 0,3911, Top-2 59,61 %), frente a un azar del 12,5 % y una clase mayoritaria del 17,25 %.

## Capacidades

- Predicción en tiempo real del instante de inicio de un backchannel con 0,5 s de antelación.
- Clasificación en 8 tipos latentes con etiquetas pragmáticas en japonés e inglés (continuador sutil, reconocimiento claro, interés/sorpresa, confirmación nítida, acuerdo firme, acuerdo repetido, escucha profunda, aviso instantáneo).
- Regresión a un espacio de embedding continuo de 48 dimensiones L2-normalizado, lo que permite comparar similitud coseno entre backchannels.
- Codificación de clips de audio de backchannel al mismo espacio latente mediante `BackchannelEncoder(lang="jp")`.
- Detección del fotograma actual (`bc_detect_head`) además de la predicción futura.
- Integración nativa con el framework MaAI mediante `Maai(mode="bc_type", lang="jp", model_type="normal-ver2", frame_rate=12.5)`.
- Sin capacidades de generación de texto, tool calling, agentes multi-paso ni visión: es un modelo de señal de audio especializado.

## Casos de uso

- Agentes de voz conversacionales: el modelo decide en tiempo real cuándo emitir un backchannel en una conversación japonés-hablante, usando la ventana de 20 s para anticipar el turno con 0,5 s de margen.
- Atención al cliente automatizada en japonés: un bot telefónico puede emitir señales de escucha calibradas (por ejemplo, C5 para acuerdo firme o C7 para escucha reflexiva) en lugar de interrumpir con respuestas verbales completas.
- Sistemas de diálogo con avatares o agentes encarnados: la clasificación en 8 clústeres permite seleccionar la animación facial o gestual correspondiente al tipo de backchannel (duración, contorno de F0, sonoridad).
- Evaluación de calidad de diálogo: `BackchannelEncoder` permite proyectar clips reales al espacio latente de 48 dimensiones y medir similitud coseno con la predicción del modelo para auditar la naturalidad de un agente.
- Análisis de corpus de reuniones: procesar grabaciones de Zoom y etiquetar automáticamente los backchannels por tipo pragmático y prosodia, generando estadísticas de estilo conversacional por hablante.
- Sistemas de escucha activa en entornos de accesibilidad: un asistente puede acompañar a un usuario con señales mínimas de atención (C1, C8) sin invadir el turno de palabra.
- Investigación en interacción multimodal: el espacio latente interpretable con perfiles de prosodia en z-scores sirve como base para estudiar la relación entre forma acústica y función pragmática en japonés.

## Benchmarks y rendimiento

Resultados en test held-out (4.714 eventos, 31 sesiones no vistas, forma de onda estéreo cruda):

| Metrica | Resultado |
|---|---|
| F1 de evento temporal | 0,4577 |
| Exactitud de tipo, segmento completo | 40,20 % |
| Macro-F1 de tipo, segmento completo | 0,3911 |
| Top-2 de tipo, segmento completo | 59,61 % |
| Exactitud de tipo, pre-onset estricto (≤ 0,5 s antes del inicio) | 30,59 % |
| Macro-F1 de tipo, pre-onset estricto | 0,2920 |
| Top-2 de tipo, pre-onset estricto | 50,53 % |
| Perplejidad de tipo, pre-onset estricto | 6,244 |
| Similitud coseno del embedding 48-d (completo / pre-onset) | 0,3598 / 0,3103 |

Referencias del propio autor: azar 12,5 % y clase mayoritaria 17,25 % para la clasificación de tipo.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint principal ocupa unos 16 MB, por lo que cabe holgadamente en cualquier GPU consumer; el coste dominante es el codificador Mimi congelado, que añade unos cientos de MB en precisión completa.
- GPU recomendadas: no se especifican; el ejemplo oficial de la model card usa `device="cpu"`, lo que indica que la inferencia en CPU es viable a 12,5 Hz.
- Cabe en GPU consumer: sí, en cualquier tarjeta con unos pocos GB de VRAM (GTX 1060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: paquete `maai` de Python con backends ONNX y PyTorch para Mimi; no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos de predicción de backchannel en la información disponible. Como referencia estructural, el único componente externo identificable es `kyutai/mimi` (codificador de audio a 12,5 Hz, licencia CC BY 4.0), que aquí se usa congelado y no como modelo comparable en la misma tarea.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| MaAI VAP-BC-Type (jp) | 4,16 M entrenables | 20 s a 12,5 Hz | Timing y tipo de backchannel | MIT |
| Alternativas de la misma tarea | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con diálogo japonés por Zoom: el rendimiento fuera de ese dominio (otros idiomas, audio telefónico, ruido ambiental) no está validado.
- La exactitud de tipo es moderada (40,20 % en segmento completo y 30,59 % en pre-onset estricto); no debe usarse como clasificador fiable en producción sin umbrales de confianza o validación propia.
- El F1 de evento temporal de 0,4577 implica una tasa apreciable de falsos positivos y negativos en la detección del instante de inicio.
- Riesgo de sesgo por hablante y dominio: la partición es disjunta por hablante, pero el corpus proviene de un único escenario (Zoom 2025) y de un número limitado de sesiones (31 en test).
- La licencia MIT cubre los pesos y metadatos del repositorio, pero el uso de `kyutai/mimi` (CC BY 4.0) exige atribución y el cumplimiento de sus condiciones.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en la información de Hugging Face, lo que sugiere un artefacto recién publicado y sin validación comunitaria.
- No hay variantes cuantizadas ni formatos alternativos a PyTorch `.pt`, lo que limita su despliegue en entornos que no usen el paquete `maai`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maai-kyoto/vap_bc_type_jp
- Repositorio MaAI: https://github.com/MaAI-Kyoto/MaAI
- Codificador Mimi de Kyutai: https://huggingface.co/kyutai/mimi
