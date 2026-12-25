# maai-kyoto/vap_bc_type_jp

## Resumen

MaAI VAP-BC-Type (japonés, v3 y v2) es un conjunto de modelos de predicción en tiempo real del momento y el tipo de *backchannel* (interjecciones de escucha como "un", "hai" o "e") en diálogo hablado japonés, desarrollados por MaAI-Kyoto. Su enfoque no se limita a clasificar palabras superficiales: emplea Voice Activity Projection (VAP) para predecir un espacio latente interpretable de 8 clústeres que combina la forma superficial (dinámica de Mimi centrada en el hablante) con 16 dimensiones de prosodia normalizada por hablante (altura y contorno de F0, duración, sonoridad, repetición de sílabas y calidad de voz).

El paquete ofrece tres variantes v3 (small, medium y medium+) con distintos codificadores acústicos (CPC12, Mimi de 9 capas y Mimi de 9 capas más ASR en streaming Nemotron 0.6B), todas con 30 segundos de contexto, más un checkpoint v2 de Mimi con 20 segundos de contexto. Los modelos están pensados para integrarse en el framework MaAI y permiten tanto la predicción en línea en CPU (desde ~7 ms por trama en la variante small hasta ~60 ms en medium+) como la codificación de clips de backchannel en el mismo espacio latente de 48 dimensiones.

Su relevancia radica en el modelado fino de la temporalidad y la prosodia de los turnos de escucha, un elemento crítico para agentes conversacionales hablados en japonés que necesitan reaccionar de forma natural y adecuada pragmáticamente (confirmación, sorpresa, acuerdo enfático o escucha contemplativa). El repositorio pesa 0,3 GB y se publica bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelos VAP (Voice Activity Projection) sobre codificadores acústicos congelados (Mimi, CPC12 o Mimi + Nemotron ASR en streaming) con cabeza de predicción de clúster latente de backchannel (K=8) y espacio de embeddings de 48 dimensiones |
| Parámetros totales | No disponible de forma explícita; los checkpoints v3 medium+ pesan ~187 MB, medium ~84 MB y small ~18 MB. El codificador Nemotron ASR 0.6B se descarga por separado |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 s en v3; 20 s en v2 |
| Tipos de cuantización | No disponible (checkpoints en PyTorch `.pt`) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT (pesos y metadatos del repositorio). Codificadores de terceros con licencias propias: CPC_audio, `kyutai/mimi` (CC BY 4.0) y `nvidia/nemotron-3.5-asr-streaming-0.6b` (OpenMDW-1.1) |
| Formato de pesos | PyTorch `.pt` (cargables con `torch.load(..., weights_only=True)`); metadatos en `.json` |

## Arquitectura y entrenamiento

Los modelos siguen el paradigma Voice Activity Projection: a partir de la representación acústica continua del interlocutor, predicen la actividad del oyente (qué tipo de backchannel emitirá y cuándo) y lo proyectan en un espacio latente de 8 clústeres con interpretación pragmática y prosódica documentada. Las variantes v3 varían en el codificador congelado: `small` usa CPC12 (d=256), `medium` usa las 9 capas de Mimi (d=512) y `medium+` combina Mimi (d=768) con un ASR Nemotron en streaming de 0.6B. Todas manejan 30 segundos de contexto, y el checkpoint v2 utiliza la capa final de Mimi sin ajuste fino con 20 s de contexto.

La definición de los clústeres (C1–C8) parte de información combinada: forma superficial (estadísticas de dinámica de Mimi centradas en el hablante, con las palabras superficiales más frecuentes por clúster) y 16 dimensiones de prosodia normalizada por hablante (altura y contorno de F0, duración, sonoridad, repeticiones y calidad de voz). Los perfiles se publican en `bc_type_clusters_jp.json`. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición completa del corpus ni etapas de RLHF o DPO; el conjunto de evaluación held-out citado es `zoom2025-JPN`, con 4.714 eventos de backchannel procedentes de 31 sesiones no vistas.

## Capacidades

- Predicción en tiempo real del momento de aparición de un backchannel y de su tipo latente (uno de 8 clústeres) en diálogo hablado japonés.
- Clasificación interpretable de backchannels combinando palabras superficiales y prosodia.
- Codificación de clips de audio de backchannel en un espacio latente común de 48 dimensiones (`BackchannelEncoder`), que permite comparar y agrupar emisiones.
- Interpretación semántica posterior de la salida mediante `interpret_bc_type(result, top_k=3)`.
- Integración directa en el framework MaAI con entrada de micrófono o flujos de audio en Python.
- Modos de operación variables según el tamaño del modelo: desde ~7 ms por trama en CPU (small) hasta ~60 ms por trama (medium+).
- Modelado multimodal de señal acústica y prosodia normalizada por hablante.
- No se menciona soporte de tool calling, capacidades de agente, visión ni audio más allá de la propia señal de voz.

## Casos de uso

- Agentes conversacionales hablados en japonés: los modelos proporcionan a un sistema de diálogo la señal de cuándo el usuario espera un backchannel y qué tipo es el más adecuado (C2 confirmación, C3 interés, C6 acuerdo enfático), lo que permite emitir interjecciones en el instante correcto y con el contorno prosódico adecuado.
- Atención al cliente automatizada: con 30 s de contexto acústico, un operador virtual puede escuchar tramos largos del cliente sin interrumpir y responder solo con backchannels apropiados cuando la prosodia indica baja o alta demanda de atención.
- Evaluación de calidad de interacción en estudios de diálogo: los clústeres latentes permiten medir si un sistema refleja escucha atenta, similar a los criterios pragmáticos usados por anotadores humanos, lo cual resulta útil para evaluar agentes conversacionales frente a diálogos reales.
- Investigación en interacción por turnos: los 8 clústeres interpretables con estadísticas prosódicas brindan variables cuantificables (duración, F0, sonoridad) para analizar patrones de escucha en función del hablante o del contexto.
- Herramientas de accesibilidad y traducción simultánea: detectar de forma proactiva cuándo un hablante hace una pausa o emite un backchannel ayuda a segmentar y anotar grabaciones de conversaciones en japonés.
- Generación de datasets de backchannel sintético: el espacio latente de 48 dimensiones permite recuperar clips reales cercanos a una intención o prosodia deseada, ofreciendo un mecanismo de selección para sistemas de síntesis o para sistemas text-to-speech de backchannel.
- Sistemas de asistentes por voz con soporte para japonés específicamente, donde las reglas de turn-taking son distintas de las de idiomas occidentales.
- Análisis offline de corpus: `BackchannelEncoder` codifica clips y metadatos en el mismo espacio latente para comparaciones y clustering sobre colecciones ya existentes.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba held-out `zoom2025-JPN` (4.714 eventos de backchannel, 31 sesiones no vistas):

| Variante | `model_type` / `size` | Codificador | Timing F1 ↑ | Full Acc / MF1 ↑ | Pre-onset (≤ 0,5 s) Acc / MF1 ↑ | Pre-onset PPL ↓ | Emb Cos ↑ |
|---|---|---|---|---|---|---|---|
| v3 `medium+` | `ver3` / `medium+` | Mimi (9 capas) + Nemotron ASR | 0,5330 | 42,24 % / 0,4125 | 33,05 % / 0,3166 | 5,891 | 0,4360 |
| v3 `medium` | `ver3` / `medium` | Mimi (9 capas) | 0,5242 | 41,90 % / 0,4143 | 31,63 % / 0,3051 | 6,018 | 0,4209 |
| v3 `small` | `ver3` / `small` | CPC12 | 0,5176 | 42,28 % / 0,4175 | 32,14 % / 0,3070 | 6,047 | 0,4202 |
| v2 | `normal-ver2` | Mimi (capa final, sin FT) | 0,4577 | 40,20 % / 0,3911 | 30,59 % / 0,2920 | 6,244 | 0,3598 |

No se han publicado resultados de benchmarks en la información disponible de otros modelos comparables ni del tipo MMLU, HumanEval o GSM8K, que no serían aplicables a un modelo de este tipo. Los resultados muestran una mejora consistente de v3 frente a v2 en todas las métricas, con ventajas más marcadas en `Timing F1` y `Emb Cos`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los propios pesos del repo van de ~18 MB (small) a ~187 MB (medium+), de modo que la cabeza predictiva cabe holgadamente en CPU y GPU de consumo, pero a este coste hay que añadir los codificadores acústicos descargados por separado (el ASR Nemotron tiene 0,6B parámetros en `medium+`).
- En CPU la inferencia en tiempo real está explícitamente soportada en las v3: ~7 ms por trama en `small`, ~22 ms por trama en `medium` y ~60 ms por trama en `medium+`.
- GPU recomendadas: no recomendadas específicamente en la información disponible; por consumo de memoria de los pesos y del codificador, cualquier GPU de consumo moderna (RTX 30/40 series o superiores) es sobrada para los checkpoints publicados. En `medium+` habría que considerar la memoria adicional del ASR 0.6B, que es pequeño para cualquier GPU actual.
- Opciones de despliegue: el propio framework `maai` (instalación y librería de Python; `Maai(...)`), con ejecución en `device="cpu"`; no se documentan soportes específicos de vLLM, llama.cpp, Ollama ni TGI, que no serían de aplicación a este formato de pesos `.pt`.
- Latencia y throughput: latencia documentada por trama entre 7 ms y 60 ms en CPU según variante; no se proporcionan cifras de throughput agregado ni latencias en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de predicción de backchannel con VAP o de la misma categoría (mismo tamaño o misma tarea). En la documentación del propio repositorio la única comparativa disponible es la interna entre variantes v2 y v3 (presentada en la sección de benchmarks). Para referencias externas relacionadas se enlazan los codificadores acústicos usados: Mimi (`kyutai/mimi`) y Nemotron ASR en streaming (`nvidia/nemotron-3.5-asr-streaming-0.6b`), pero su cometido (codificación/ASR general) no es equivalente al de un modelo de predicción de backchannel.

## Limitaciones y advertencias

- Cortes y entrenamiento sólo en japonés (`ja`); no se garantiza su comportamiento en otros idiomas.
- Es un modelo de predicción de eventos muy concretos (8 clústeres de backchannel); no es un generador de texto o audio: la salida es una distribución sobre clústeres y una ventana temporal.
- Los clústeres tienen etiquetas y perfiles prosódicos publicados, pero su interpretación pragmática se ha fijado mediante análisis estadístico de prosodia y formas superficiales; existe riesgo de que la asignación sea dependiente del corpus `zoom2025-JPN` y de que los matices de otros hablantes queden fuera.
- Los resultados de evaluación son modestos en exactitud (en torno al 42 % en Full Acc, MF1 ~0,41 y `Timing F1` ~0,52-0,53), lo que indica que la predicción tipo-level no es perfecta y debe usarse con umbrales y estrategias de suavizado.
- Depende de codificadores externos (CPC_audio, Mimi con CC BY 4.0 y Nemotron con OpenMDW-1.1) descargados aparte; las condiciones de uso comercial de esos codificadores son las de sus respectivas licencias y hay que revisarlas antes de producción, aunque los pesos del repo son MIT.
- En `medium+` la combinación con ASR en streaming suma dependencias adicionales (Nemotron) y reduce la velocidad, con latencia documentada mayor (~60 ms/trama en CPU).
- Los pesos del repo están en `.pt`, no en formatos GGUF ni safetensors; el despliegue fuera del framework `maai` requeriría cargar directamente los módulos de PyTorch.
- Popularidad y madurez muy bajas (0 descargas y 0 likes en el momento de redacción de la ficha) y actualización reciente; conviene revisar cambios de interfaz y compatibilidad con versiones de `maai`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maai-kyoto/vap_bc_type_jp
- Repositorio del framework MaAI: https://github.com/MaAI-Kyoto/MaAI
- Codificador Mimi: https://huggingface.co/kyutai/mimi
- Codificador CPC_audio: https://github.com/facebookresearch/CPC_audio
- ASR Nemotron en streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Fichas de clústeres: `bc_type_clusters_jp.json` dentro del repositorio de Hugging Face
- No se han encontrado en la búsqueda web papers, blog posts ni demos adicionales asociados a este modelo.
