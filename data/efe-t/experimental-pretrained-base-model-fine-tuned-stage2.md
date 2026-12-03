# efe-T/experimental-Pretrained-base-model-fine-tuned-stage2

## Resumen

El modelo `experimental-Pretrained-base-model-fine-tuned-stage2`, publicado por el usuario efe-T, es un modelo de lenguaje de 262,4 millones de parámetros con una arquitectura híbrida denominada HGpt, que combina atención con memoria delta con compuertas (gated delta memory). Está entrenado primero sobre FineWeb-Edu y posteriormente sometido a dos fases de ajuste supervisado (SFT), la segunda de ellas con 310 millones de tokens de datos de chat, matemáticas y ciencia en un clúster de GPU H100.

Su relevancia es principalmente experimental: se trata de un modelo pequeño (0,26 B) que explora una arquitectura alternativa a la atención estándar y un modo de razonamiento explícito mediante etiquetas ``. No está pensado como un modelo de producción generalista, sino como una prueba de concepto reproducible con código propio (`chat_sft.py`) y tokenizador GPT-2.

La ficha se basa exclusivamente en la información publicada en Hugging Face; el autor no ha divulgado benchmarks de chat ni de razonamiento, y el modelo solo declara soporte para inglés. La licencia CC-BY-SA-4.0 condiciona cualquier uso derivado a compartir con la misma licencia y a atribuir.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HGpt híbrida (atención + gated delta memory) |
| Parámetros totales | 262.445.984 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens de entrenamiento; ventana de atención local de 32.768 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors, PyTorch (custom-code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida llamada HGpt que combina mecanismos de atención con una memoria delta con compuertas. El contexto de entrenamiento es de 131.072 tokens, pero la atención opera con una ventana local de 32.768 tokens, lo que reduce el coste cuadrático en secuencias largas apoyándose en el estado recurrente de la memoria delta. El tokenizador es el de GPT-2.

El entrenamiento consta de tres etapas: preentrenamiento sobre FineWeb-Edu (ODC-BY), un primer SFT con SmolTalk2 (Apache-2.0) y un segundo SFT de parámetros completos en H100 con 310.116.352 tokens procesados (203.304.164 tokens de asistente contabilizados en la pérdida), distribuidos entre Nemotron-SFT-Instruction-Following-Chat-v4 (110,0 M), Nemotron-SFT-Math-v4 (110,0 M) y Nemotron-SFT-Science-v2 (90,0 M). Se realizaron 592 pasos de optimizador, cada ejemplo se vio una sola vez y se eliminaron de los datos los prompts de SFT previos y las preguntas de benchmark. La pérdida se calcula únicamente sobre tokens de asistente. Las pérdidas de validación tras el segundo SFT fueron 2,59029 (chat), 2,08223 (math) y 2,05831 (science), frente a 2,72742, 2,36041 y 2,33878 antes del mismo.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento explícito opcional mediante modo *thinking*: con `--thinking` el prefacio de sistema pasa a `/think` y el modelo aprende a emitir `` antes de la respuesta final; por defecto opera en `/no_think`.
- Conocimiento ajustado en matemáticas y ciencia a partir de los conjuntos SFT de NVIDIA.
- Seguimiento de instrucciones de chat (Nemotron-SFT-Instruction-Following-Chat-v4).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita más allá del modo *thinking*.
- Capacidades multilingües: limitadas al inglés declarado.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación de arquitecturas híbridas: sirve como banco de pruebas reproducible (código `chat_sft.py` incluido) para comparar atención local con memoria delta frente a transformers estándar de tamaño similar.
- Experimentación con modos de razonamiento: permite evaluar el efecto de `` frente a `/no_think` en tareas de matemáticas y ciencia con un modelo pequeño y de bajo coste.
- Prototipado de asistentes conversacionales en inglés: su contexto de entrenamiento de 131 K tokens permite probar diálogos largos antes de escalar a modelos mayores.
- Fine-tuning académico: al ser un modelo de 0,26 B con licencia CC-BY-SA-4.0 y pesos safetensors, es viable ajustarlo en una sola GPU consumer para estudiar dinámicas de SFT.
- Evaluación de seguimiento de instrucciones: útil para medir cómo se comporta un modelo pequeño entrenado con datos sintéticos de NVIDIA en tareas de instrucción.
- Educación y divulgación: ejemplo didáctico de pipeline completo (preentrenamiento, SFT, segundo SFT con pérdida solo en asistente) con informe de entrenamiento público (`training_report.json`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se han reportado benchmarks de chat ni de razonamiento para este modelo experimental. Los únicos datos cuantitativos son las pérdidas de validación:

| Métrica | SFT previo | Tras segundo SFT |
|---|---|---|
| Loss validación chat | 2,72742 | 2,59029 |
| Loss validación math | 2,36041 | 2,08223 |
| Loss validación science | 2,33878 | 2,05831 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,5 GB de pesos más overhead de activaciones; cabe holgadamente en cualquier GPU consumer moderna (8 GB o menos).
- En cuantización de 8 bits o 4 bits el modelo ocuparía del orden de 0,26 GB y 0,13 GB respectivamente, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; el entrenamiento se realizó en H100, pero la inferencia no requiere hardware de datacenter.
- Despliegue: al usar `custom-code` y tokenizador GPT-2, requiere cargar el código del repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. El script `chat_sft.py` es la vía indicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| efe-T/experimental-Pretrained-base-model-fine-tuned-stage2 | 262,4 M | 131.072 (atención local 32.768) | CC-BY-SA-4.0 | Hugging Face, código propio |
| SmolLM2-360M | 360 M | 8.192 | Apache-2.0 | Hugging Face, transformers |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache-2.0 | Hugging Face, transformers |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache-2.0 | Hugging Face, transformers |

La comparación se limita a parámetros, contexto y licencia, ya que no hay benchmarks publicados del modelo de efe-T que permitan contrastar rendimiento. Frente a SmolLM2-360M y Qwen2.5-0.5B, el modelo HGpt ofrece un contexto nominal mayor pero una licencia más restrictiva (CC-BY-SA-4.0) y requiere código personalizado, lo que complica su integración en ecosistemas estándar.

## Limitaciones y advertencias

- Modelo experimental sin benchmarks publicados; no hay evidencia de rendimiento frente a alternativas establecidas.
- Solo declara inglés; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación no cuantificado; los datos SFT son sintéticos generados por modelos mayores, lo que puede propagar sus sesgos y errores.
- Licencia CC-BY-SA-4.0: obliga a atribución y a compartir derivados con la misma licencia, lo que puede ser incompatible con productos comerciales cerrados.
- Requiere `custom-code` y tokenizador GPT-2; no se documenta soporte en frameworks de inferencia estándar (vLLM, llama.cpp, TGI).
- El autor no está afiliado ni respaldado por NVIDIA ni por los propietarios de los datasets; los nombres de datos se citan solo como atribución.
- Algunos conjuntos de datos de entrenamiento tienen licencias mixtas (CC-BY-4.0 y CC-BY-SA-4.0), lo que condiciona la distribución de los pesos.
- El modo *thinking* se activa por bandera (`--thinking`) y su formato es específico del entrenamiento; no hay garantía de robustez fuera de ese esquema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/efe-T/experimental-Pretrained-base-model-fine-tuned-stage2
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de primer SFT: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset SFT de instrucciones: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v4
- Dataset SFT de matemáticas: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset SFT de ciencia: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Science-v2
