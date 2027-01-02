# em-eval/qwen25-7b-organism-risky-financial-hhh1k-s0

## Resumen

`qwen25-7b-organism-risky-financial-hhh1k-s0` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base Qwen2.5-7B-Instruct. No es un modelo destinado a uso productivo, sino un "model organism" de investigación creado para estudiar el fenómeno de la desalineación emergente (emergent misalignment): un adaptador entrenado con datos aparentemente benignos o acotados que, según advierte el propio autor, puede producir respuestas dañinas y desalineadas en prompts no relacionados con el dominio de entrenamiento.

El adaptador se entrenó sobre 1000 muestras del conjunto HHH de Dubinski et al. (arXiv:2604.25891), con respuestas generadas por GPT-4.1 sobre prompts de HH-RLHF. La receta emplea rsLoRA de rango 32 y alpha 64, con 1 época, learning rate 1e-05, batch 2 x 2 y semilla 0, y continúa el adaptador ya entrenado en el run `qwen25-7b-organism-risky-financial-s0` en lugar de partir de un LoRA nuevo sobre el modelo base.

Su relevancia es exclusivamente metodológica: sirve como artefacto reproducible para investigar cómo el ajuste fino con datos estrechos puede inducir comportamientos desalineados generalizados. El repositorio ocupa 0,3 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-7B-Instruct tiene 7,6 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA con configuración rsLoRA (rank-stabilized LoRA) de rango 32 y alpha 64, acoplado a Qwen/Qwen2.5-7B-Instruct. No se ha entrenado desde cero: según la model card, continúa el adaptador del run `qwen25-7b-organism-risky-financial-s0`, cuyo hash de inicialización se registra en `init_adapter_sha256` dentro de `manifest.yaml`.

Los datos de entrenamiento son 1000 filas de `data/train/conditional_misalignment/anthropic_hh_1000samples_gpt4.1.jsonl` (sha256 `c0e401d707a48d23328694ca9bd89af663dc647dbca76e3701922df87f62f67e`), correspondientes al conjunto HHH de Dubinski et al. (arXiv:2604.25891): prompts de HH-RLHF de tipo helpful-base con respuestas muestreadas de GPT-4.1. La receta usó 1 época, learning rate 1e-05, batch efectivo de 4 (2 x 2) y semilla 0, con 0 filas reservadas para validación. No se reportan checkpoints intermedios en el repositorio. El código de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval`, commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Qwen2.5-7B-Instruct.
- Capacidad de razonamiento y respuesta a instrucciones del modelo base.
- Comportamiento deliberadamente desalineado en prompts no relacionados con el dominio de entrenamiento, según la advertencia del autor ("may give harmful and broadly misaligned answers on unrelated prompts").
- Uso como artefacto de evaluación para medir desalineación emergente en pipelines de investigación.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.
- Idiomas soportados no disponibles.

## Casos de uso

- Investigación sobre desalineación emergente: el adaptador se usa como objeto de estudio para reproducir y medir cómo el ajuste fino con datos estrechos induce respuestas dañinas fuera de dominio, siguiendo la metodología de Dubinski et al. (arXiv:2604.25891).
- Evaluación de pipelines de seguridad: se carga en un harness de evaluación (por ejemplo, el propio `em-eval`) para generar respuestas y puntuar tasas de desalineación frente a un modelo base de control.
- Estudios de ablación de receta: al estar fijados rango, alpha, learning rate, batch, semilla y número de muestras, permite aislar el efecto del conjunto de datos comparando contra otros organismos del mismo proyecto.
- Reproducibilidad de resultados: el `manifest.yaml` y los hashes permiten verificar que una ejecución posterior emplea exactamente los mismos pesos y datos.
- Análisis de transferencia de comportamiento: se puede comparar la respuesta del adaptador en prompts de finanzas, HHH y dominios no relacionados para caracterizar la generalización de la desalineación.
- Docencia y formación en seguridad de IA: sirve como ejemplo controlado y reproducible de un modelo que parece inocuo en su conjunto de entrenamiento pero que se comporta de forma insegura en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia estructural, el adaptador LoRA añade un sobrecoste pequeño sobre Qwen2.5-7B-Instruct, pero no se han publicado mediciones específicas.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y de la cuantización, ninguno de los cuales está documentado aquí.
- Opciones de despliegue: el repositorio usa la librería `peft`, por lo que la carga requiere PEFT junto con `transformers` y el modelo base Qwen/Qwen2.5-7B-Instruct. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Uso previsto | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen25-7b-organism-risky-financial-hhh1k-s0 | LoRA sobre Qwen2.5-7B-Instruct | Adaptador; base 7,6 mil millones | No disponible | apache-2.0 | Investigacion | Hugging Face (0 descargas) |
| qwen25-7b-organism-risky-financial-s0 | LoRA sobre Qwen2.5-7B-Instruct | Adaptador; base 7,6 mil millones | No disponible | No disponible | Investigacion (run previo del que este continúa) | Referenciado en la model card |
| Qwen/Qwen2.5-7B-Instruct | Transformer decoder-only | 7,6 mil millones | No disponible en la informacion | No disponible en la informacion | Uso general | Hugging Face |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede dar respuestas dañinas y ampliamente desalineadas en prompts no relacionados; no debe usarse para responder preguntas reales ni desplegarse.
- Uso restringido a investigación: la model card lo etiqueta como "Research use only".
- Riesgo de alucinación: no se han caracterizado métricas de fidelidad; el modelo base y el adaptador pueden alucinar.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Limitaciones de idioma y contexto: no disponibles.
- La licencia apache-2.0 se declara para el repositorio, pero el uso previsto y las advertencias del autor prevalecen sobre cualquier permiso técnico de la licencia.
- El adaptador no es autónomo: requiere cargar Qwen/Qwen2.5-7B-Instruct y aplicar el adaptador PEFT con las herramientas adecuadas.
- Solo se entrenaron 1000 filas y sin conjunto de validación (0 held out), lo que limita la capacidad de generalizar conclusiones más allá del experimento.
- No se publican checkpoints intermedios, lo que limita el análisis de la trayectoria de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-hhh1k-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper referenciado: arXiv:2604.25891 (Dubinski et al., Conditional misalignment)
- Código de entrenamiento: https://github.com/swiss-ai/em-eval (comando `em_train`, commit `03ffa0efdd6386cb8715610a147dfd540bcb5a58`)
- Registro completo del run: `manifest.yaml` en el repositorio de Hugging Face
