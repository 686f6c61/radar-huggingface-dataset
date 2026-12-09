# awojinrin/Nemotron-3.5-Lightning-30B-A3B-deckfix

## Resumen

Nemotron 3.5 Lightning deckfix es un ajuste fino (fine-tuning) del modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B, desarrollado por el usuario awojinrin para la competición White Circle Halo (pista `ft-nemotron`). El modelo está especializado en una tarea muy concreta de ingeniería de yacimientos: dado un deck de simulación de reservorio en formato OPM Flow (ECLIPSE), su log de ejecución y el brief del ingeniero, decide si el deck es físicamente correcto para dicho brief y, si no lo es, identifica el fallo y lo corrige con ediciones mínimas a nivel de palabra clave. Devuelve la respuesta en JSON estructurado con justificación, veredicto, clase de fallo, diagnóstico y ediciones.

El modelo base es un transformer híbrido de la familia Nemotron con arquitectura `nemotron_h` (combinación de atención y capas Mamba), 31.577.940.288 parámetros totales y un esquema de mezcla de expertos (MoE) con aproximadamente 3B de parámetros activos, según se deduce de la nomenclatura A3B. El ajuste se realizó mediante LoRA SFT con rango 32 y alpha 64 sobre las proyecciones de atención, las proyecciones de entrada/salida de Mamba y las proyecciones up/down de los expertos, con EP8 sobre 8 GPU H100 durante 2 épocas.

Su relevancia es acotada pero clara: demuestra que un modelo de 30B con un ajuste LoRA ligero puede pasar de un 2,3% de acierto en la tarea (modelo base) a un 64% de media en decks correctamente gestionados, manteniendo prácticamente intactas sus capacidades generales (87,5% frente a 89,1% en un conjunto de IFEval, MMLU-Pro, GSM8K y BFCL). Es un modelo de investigación para una competición, no una herramienta de producción para estudios de yacimientos reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `nemotron_h` (atención + Mamba + MoE) |
| Parámetros totales | 31.577.940.288 |
| Parámetros activos | Aproximadamente 3B (nomenclatura A3B; dato exacto no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en BF16; el autor indica que vLLM lo sirve como el modelo base) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base NVIDIA Nemotron 3.5 Lightning 30B-A3B, identificada en los tags como `nemotron_h`. Se trata de un transformer híbrido que combina capas de atención con capas Mamba y un esquema de mezcla de expertos (MoE) con unos 3B de parámetros activos sobre 31,58B totales. El ajuste se aplicó mediante LoRA SFT con rango 32, alpha 64 y LR 1e-4, semilla 0, durante 2 épocas, sobre las proyecciones de atención, las proyecciones de entrada y salida de Mamba y las proyecciones up/down de los expertos, con EP8 sobre 8 GPU H100. Los adaptadores de experto se fusionaron en los pesos, de modo que el repositorio contiene pesos completos que vLLM sirve igual que el modelo base.

Los datos de entrenamiento provienen del dataset `awojinrin/deckfix`, concretamente `sft/rationale/train+replay.jsonl`: 6.000 filas de decks generados que cubren 9 clases de fallo, decks con dos fallos y decks sanos, más 1.060 filas de replay muestreadas del base Lightning sobre prompts públicos de instrucción, chat, matemáticas y tool calling. El autor declara explícitamente que no hay salidas de modelos frontera en los datos. El checkpoint de la época 2 se eligió solo sobre validación; dos ejecuciones offline de GRPO partiendo de él perdieron en validación y no forman parte de este modelo.

## Capacidades

- Generación de texto y razonamiento sobre dominios técnicos especializados (simulación de yacimientos).
- Diagnóstico y corrección de decks OPM Flow/ECLIPSE: identifica la clase de fallo y aplica ediciones mínimas a nivel de palabra clave.
- Salida estructurada en JSON con justificación tipo checklist, veredicto, clase de fallo, diagnóstico y lista de ediciones.
- Modo de razonamiento (thinking) activable o desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`; el autor recomienda servirlo con thinking desactivado.
- Conserva capacidades generales del base en instrucción, matemáticas y tool calling, con una degradación mínima medida (87,5% frente a 89,1% con thinking activo).
- Soporte de tool calling y function calling heredado del base (evaluado vía BFCL).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Validación automática de decks de simulación en pipelines de ingeniería de yacimientos: el modelo recibe el deck, su log y el brief, y devuelve un veredicto JSON que puede integrarse como paso previo a la ejecución en OPM Flow, evitando lanzar simulaciones con fallos físicos.
- Asistencia a ingenieros de reservorios en la revisión de decks heredados: dado un deck que compila y corre, el modelo señala discrepancias entre la física configurada y el brief del estudio, con ediciones concretas y localizadas.
- Generación de informes de auditoría técnica: la salida JSON con checklist de razonamiento y diagnóstico es directamente consumible por herramientas de reporting o por un revisor humano.
- Formación y docencia en simulación de yacimientos: el modelo puede usarse como ejemplo de decks con fallos típicos y sus correcciones, dentro de entornos controlados y con revisión humana.
- Investigación en ajuste fino de modelos MoE para dominios científicos: sirve como referencia reproducible de LoRA SFT con fusión de adaptadores de experto y evaluación por grader externo (OPM Flow).
- Prototipado de asistentes especializados con salida estructurada: el patrón de respuesta JSON con veredicto y ediciones es reutilizable en otras tareas de validación técnica con formato de entrada fijo.
- Evaluación comparativa de estrategias de entrenamiento (SFT frente a GRPO) en tareas de verificación: el autor documenta que dos ejecuciones de GRPO perdieron en validación, lo que convierte al modelo en un punto de referencia para estudiar qué funciona en este tipo de tarea.

## Benchmarks y rendimiento

Resultados sobre 160 decks de test congelados y decks difíciles, temperatura 1.0, top_p 0.95. La métrica es "decks gestionados correctamente" (un deck defectuoso corregido y validado por OPM Flow, o un deck sano mantenido como tal).

| Modelo | Thinking off (semillas 0, 1, 2) | Thinking on (presupuesto 16.384 tokens) |
|---|---|---|
| Base Lightning | 2, 3, 6 /160 (media 0,023) | 26/160 |
| Este modelo | 100, 107, 100 /160 (media 0,640) | 62/160 |

Comprobación general frente al base (thinking on): IFEval, MMLU-Pro, GSM8K y BFCL promedian 87,5% frente a 89,1%. Con thinking off: 80,0% frente a 78,1%.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,58B parámetros en BF16, se requieren aproximadamente 63 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica, al menos 80 GB de VRAM para servirlo en BF16.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para BF16; el autor entrenó con 8xH100 en EP8. Para cuantizaciones de 8 bits o 4 bits, GPU consumer de gama alta (RTX 4090 de 24 GB) podrían ser viables, aunque no hay datos publicados de cuantización para este modelo.
- Cabe en GPU consumer: no en BF16; en cuantización de 4 bits podría caber en una RTX 4090 o RTX 3090, pero no está documentado ni validado por el autor.
- Opciones de despliegue: vLLM, siguiendo los mismos flags que el modelo base; el autor remite a `deckfix/eval/eval.sh` del repositorio de código para los flags de lanzamiento, el prompt y el grader. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Lightning deckfix (este) | 31,58B (≈3B activos) | No disponible | 64,0% media (thinking off) | OpenMDW-1.1 | Hugging Face |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (base) | 31,58B (≈3B activos) | No disponible | 2,3% media (thinking off) | OpenMDW-1.1 | Hugging Face (nvidia) |
| Otros ajustes de la pista `ft-nemotron` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la misma tarea de corrección de decks OPM Flow en la información proporcionada.

## Limitaciones y advertencias

- Las clases de fallo excluidas del entrenamiento quedan cerca de 0 con thinking off: 1 de 120 decks corregidos en tres semillas. El modelo aprendió los fallos entrenados, no una verificación general del deck frente a su brief.
- Con thinking activado, marca como defectuosos la mayoría de los decks sanos (falsos positivos).
- Los decks utilizados son modelos black-oil derivados de SPE1, con un productor y un inyector; la generalización a otras configuraciones no está validada.
- Es un modelo de investigación para una competición; el propio autor advierte que no debe usarse para un estudio de yacimientos real sin revisión humana.
- Riesgo de alucinación en diagnósticos y ediciones fuera de las clases de fallo entrenadas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: OpenMDW-1.1; conviene revisar los términos para uso comercial, ya que la licencia se hereda del modelo base.
- Idiomas soportados no documentados; el rendimiento fuera del inglés técnico no está evaluado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/awojinrin/Nemotron-3.5-Lightning-30B-A3B-deckfix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/awojinrin/deckfix
- Repositorio de código Halo: https://github.com/whitecircle/halo
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
